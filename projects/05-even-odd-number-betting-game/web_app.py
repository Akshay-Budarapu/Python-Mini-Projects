"""FastAPI Browser Arcade Interface for the Even-Odd & Number Betting Game."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from src.engine import GameService

app = FastAPI(title="Even-Odd & Number Arcade", version="2.0.0")
game = GameService(Path(__file__).parent / "data" / "game.db", seed=42)
game.seed_demo_data()


class PlayRequest(BaseModel):
    username: str = "Akshay"
    mode: str = "even_odd"
    choice: str = "even"
    bet: int = 100


@app.get("/api/state")
def api_state(username: str = "Akshay"):
    return {
        "player": game.ensure_player(username),
        "leaderboard": game.leaderboard(8),
        "rounds": game.recent_rounds(10),
    }


@app.post("/api/play")
def api_play(req: PlayRequest):
    try:
        res = game.play_round(req.username, req.mode, req.choice, req.bet)
        return res.__dict__
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/reset/{username}")
def api_reset(username: str):
    return game.reset_player(username)


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Even-Odd & Number Arcade (Virtual Coins)</title>
<style>
  :root { --bg:#0b1021; --card:#141c33; --line:#263253; --text:#f8fafc; --muted:#94a3b8; --gold:#facc15; --ok:#22c55e; --bad:#ef4444; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1180px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); padding-bottom:14px; margin-bottom:20px; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .grid { display:grid; grid-template-columns:1.1fr 1fr; gap:18px; margin-bottom:18px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px; }
  .panel h2 { font-size:15px; margin-bottom:12px; color:#e2e8f0; }
  .balance { font-size:32px; font-weight:800; color:var(--gold); margin:8px 0; }
  .row2 { display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-bottom:10px; }
  input, select { width:100%; background:#0b1021; border:1px solid var(--line); color:#fff; padding:9px 10px; border-radius:8px; font-size:13px; }
  button { background:#2563eb; color:#fff; border:none; border-radius:8px; padding:10px 14px; font-weight:700; cursor:pointer; }
  .badge { display:inline-block; background:#1e3a8a; color:#bfdbfe; padding:4px 9px; border-radius:999px; font-size:11px; margin:3px 4px 0 0; }
  .result { margin-top:12px; padding:12px; border-radius:9px; background:#0b1021; border:1px solid var(--line); font-size:14px; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:8px; border-bottom:1px solid var(--line); }
  th { color:var(--muted); font-size:12px; text-transform:uppercase; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div><h1>Even-Odd & Number Arcade</h1><p>3 Game Modes · Virtual Coins Only · Persistent Leaderboard & Achievements</p></div>
  </header>
  <div class="grid">
    <div class="panel">
      <h2>Play Round</h2>
      <div class="balance" id="p-bal">1,000 Coins</div>
      <div id="p-stats" style="color:#94a3b8;font-size:13px;margin-bottom:12px"></div>
      <div class="row2">
        <input id="u-name" value="Akshay" placeholder="Player name">
        <input id="u-bet" type="number" value="100" min="10" placeholder="Virtual bet">
      </div>
      <div class="row2">
        <select id="u-mode"><option value="even_odd">Even / Odd (2x)</option><option value="high_low">High / Low (2x)</option><option value="number_0_9">Exact Number 0-9 (10x)</option></select>
        <input id="u-choice" value="even" placeholder="even / odd / high / low / 0-9">
      </div>
      <button style="width:100%" onclick="play()">Spin & Reveal Number</button>
      <div class="result" id="res-box">Ready to play! Choose a mode and place a virtual wager.</div>
      <div style="margin-top:10px" id="ach-box"></div>
    </div>
    <div class="panel">
      <h2>Leaderboard</h2>
      <table><thead><tr><th>Player</th><th>Coins</th><th>W / L</th><th>Best Streak</th><th>Badges</th></tr></thead><tbody id="lb-tb"></tbody></table>
    </div>
  </div>
  <div class="panel">
    <h2>Recent Round History</h2>
    <table><thead><tr><th>Player</th><th>Mode</th><th>Choice</th><th>Bet</th><th>System #</th><th>Outcome</th><th>Balance</th></tr></thead><tbody id="rnd-tb"></tbody></table>
  </div>
</div>
<script>
async function load() {
  const u = encodeURIComponent(document.getElementById('u-name').value || 'Akshay');
  const r = await fetch('/api/state?username=' + u);
  const d = await r.json();
  document.getElementById('p-bal').textContent = d.player.balance.toLocaleString() + ' Coins';
  document.getElementById('p-stats').textContent = `Wins: ${d.player.wins} · Losses: ${d.player.losses} · Current Streak: ${d.player.streak}`;
  document.getElementById('ach-box').innerHTML = d.player.achievements.map(a => `<span class="badge">${a}</span>`).join('');
  document.getElementById('lb-tb').innerHTML = d.leaderboard.map(p => `
    <tr><td><strong>${p.username}</strong></td><td style="color:#facc15">${p.balance}</td><td>${p.wins} / ${p.losses}</td><td>${p.best_streak}</td><td>${p.achievements.length}</td></tr>`).join('');
  document.getElementById('rnd-tb').innerHTML = d.rounds.map(x => `
    <tr><td>${x.username}</td><td>${x.mode}</td><td>${x.choice}</td><td>${x.bet}</td><td><strong>${x.system_number}</strong></td>
    <td style="color:${x.won?'#22c55e':'#ef4444'}">${x.won?'WIN (+'+x.net_change+')':'LOSS ('+x.net_change+')'}</td><td>${x.balance_after}</td></tr>`).join('');
}
async function play() {
  const payload = {
    username: document.getElementById('u-name').value,
    mode: document.getElementById('u-mode').value,
    choice: document.getElementById('u-choice').value,
    bet: parseInt(document.getElementById('u-bet').value, 10),
  };
  const r = await fetch('/api/play', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)});
  const d = await r.json();
  document.getElementById('res-box').textContent = r.ok
    ? `System rolled ${d.system_number} -> ${d.won ? 'YOU WON +' + d.net_change : 'LOST ' + d.net_change} coins! Balance: ${d.balance_after}`
    : 'Error: ' + d.detail;
  load();
}
load();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML
