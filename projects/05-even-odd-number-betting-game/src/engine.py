"""Arcade Number & Parity Game Engine with SQLite Profiles, Achievements & Leaderboard.

Upgraded from `Untitled5.ipynb` (Cells 13-16). Virtual coins only — no real-money
gambling or payment features.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import random
import sqlite3
from typing import Dict, List, Optional

DIFFICULTY_START_BALANCE = {
    "easy": 2000,
    "standard": 1000,
    "high_stakes": 500,
}


@dataclass(frozen=True)
class RoundResult:
    player: str
    mode: str
    choice: str
    bet: int
    system_number: int
    won: bool
    net_change: int
    balance_after: int
    new_achievements: List[str]


class GameService:
    """SQLite-backed virtual-coin arcade engine with deterministic RNG support."""

    def __init__(self, db_path: str | Path = "data/game.db", seed: Optional[int] = None) -> None:
        self.db_path = Path(db_path)
        if str(self.db_path) != ":memory:":
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._rng = random.Random(seed)
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS players (
                username TEXT PRIMARY KEY,
                difficulty TEXT NOT NULL DEFAULT 'standard',
                balance INTEGER NOT NULL,
                wins INTEGER NOT NULL DEFAULT 0,
                losses INTEGER NOT NULL DEFAULT 0,
                streak INTEGER NOT NULL DEFAULT 0,
                best_streak INTEGER NOT NULL DEFAULT 0,
                achievements_json TEXT NOT NULL DEFAULT '[]'
            );
            CREATE TABLE IF NOT EXISTS rounds (
                round_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                mode TEXT NOT NULL,
                choice TEXT NOT NULL,
                bet INTEGER NOT NULL,
                system_number INTEGER NOT NULL,
                won INTEGER NOT NULL,
                net_change INTEGER NOT NULL,
                balance_after INTEGER NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> "GameService":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    def ensure_player(self, username: str, difficulty: str = "standard") -> Dict[str, object]:
        uname = username.strip()
        if not uname:
            raise ValueError("Username cannot be empty.")
        diff = difficulty.strip().lower()
        if diff not in DIFFICULTY_START_BALANCE:
            raise ValueError(f"Difficulty must be one of {list(DIFFICULTY_START_BALANCE)}.")
        row = self._conn.execute("SELECT * FROM players WHERE username = ?", (uname,)).fetchone()
        if row is None:
            with self._conn:
                self._conn.execute(
                    "INSERT INTO players (username, difficulty, balance) VALUES (?, ?, ?)",
                    (uname, diff, DIFFICULTY_START_BALANCE[diff]),
                )
            row = self._conn.execute("SELECT * FROM players WHERE username = ?", (uname,)).fetchone()
        d = dict(row)
        d["achievements"] = json.loads(d.pop("achievements_json"))
        return d

    def reset_player(self, username: str, difficulty: str = "standard") -> Dict[str, object]:
        diff = difficulty.strip().lower()
        if diff not in DIFFICULTY_START_BALANCE:
            raise ValueError("Invalid difficulty.")
        with self._conn:
            self._conn.execute(
                "UPDATE players SET difficulty = ?, balance = ?, streak = 0 WHERE username = ?",
                (diff, DIFFICULTY_START_BALANCE[diff], username.strip()),
            )
        return self.ensure_player(username, diff)

    def play_round(self, username: str, mode: str, choice: str, bet: int) -> RoundResult:
        player = self.ensure_player(username)
        balance = int(player["balance"])
        if balance <= 0:
            raise RuntimeError("Out of virtual coins! Reset your profile to play again.")
        if bet <= 0:
            raise ValueError("Bet must be greater than zero.")
        if bet > balance:
            raise ValueError(f"Insufficient virtual coins (available: {balance}).")

        m = mode.strip().lower()
        c = str(choice).strip().lower()
        if m == "even_odd":
            if c not in ("even", "odd"):
                raise ValueError("Choice must be 'even' or 'odd'.")
            sys_num = self._rng.randrange(0, 1000)
            won = (sys_num % 2 == 0 and c == "even") or (sys_num % 2 != 0 and c == "odd")
            net = bet * 2 if won else -bet
        elif m == "number_0_9":
            guess = int(c)
            if guess < 0 or guess > 9:
                raise ValueError("Number guess must be between 0 and 9.")
            sys_num = self._rng.randrange(0, 10)
            won = guess == sys_num
            net = bet * 10 if won else -bet
        elif m == "high_low":
            if c not in ("high", "low"):
                raise ValueError("Choice must be 'high' (50-99) or 'low' (0-49).")
            sys_num = self._rng.randrange(0, 100)
            won = (sys_num >= 50 and c == "high") or (sys_num < 50 and c == "low")
            net = bet * 2 if won else -bet
        else:
            raise ValueError("Mode must be 'even_odd', 'number_0_9', or 'high_low'.")

        new_bal = balance + net
        wins = int(player["wins"]) + (1 if won else 0)
        losses = int(player["losses"]) + (0 if won else 1)
        streak = (int(player["streak"]) + 1) if won else 0
        best_streak = max(int(player["best_streak"]), streak)
        achievements = list(player["achievements"])
        unlocked: List[str] = []

        checks = [
            ("First Win", wins >= 1),
            ("Hot Streak x3", streak >= 3),
            ("High Roller", bet >= 250 and won),
            ("Bullseye 10x", m == "number_0_9" and won),
        ]
        for title, cond in checks:
            if cond and title not in achievements:
                achievements.append(title)
                unlocked.append(title)

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._conn:
            self._conn.execute(
                "UPDATE players SET balance=?, wins=?, losses=?, streak=?, best_streak=?, achievements_json=? WHERE username=?",
                (new_bal, wins, losses, streak, best_streak, json.dumps(achievements), player["username"]),
            )
            self._conn.execute(
                "INSERT INTO rounds (username, mode, choice, bet, system_number, won, net_change, balance_after, created_at) VALUES (?,?,?,?,?,?,?,?,?)",
                (player["username"], m, c, bet, sys_num, int(won), net, new_bal, now),
            )

        return RoundResult(
            player=str(player["username"]), mode=m, choice=c, bet=bet,
            system_number=sys_num, won=won, net_change=net, balance_after=new_bal,
            new_achievements=unlocked,
        )

    def leaderboard(self, limit: int = 10) -> List[Dict[str, object]]:
        rows = self._conn.execute(
            "SELECT username, difficulty, balance, wins, losses, best_streak, achievements_json FROM players ORDER BY balance DESC LIMIT ?",
            (limit,),
        ).fetchall()
        out = []
        for r in rows:
            d = dict(r)
            d["achievements"] = json.loads(d.pop("achievements_json"))
            out.append(d)
        return out

    def recent_rounds(self, limit: int = 12) -> List[Dict[str, object]]:
        rows = self._conn.execute("SELECT * FROM rounds ORDER BY round_id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

    def seed_demo_data(self) -> None:
        if self.leaderboard(1):
            return
        self.ensure_player("Akshay", "standard")
        self.ensure_player("Riya", "easy")
        self.play_round("Akshay", "even_odd", "even", 200)
        self.play_round("Akshay", "high_low", "high", 150)
        self.play_round("Riya", "even_odd", "odd", 250)
