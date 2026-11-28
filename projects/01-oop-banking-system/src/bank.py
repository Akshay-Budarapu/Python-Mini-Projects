"""OOP Banking Management System — Domain & SQLite Persistence Layer.

Upgraded from `bank.py` and `Oops.ipynb` while preserving encapsulated
authentication, salted SHA-256 hashing, and 3-attempt lockout. Adds multi-account
management, Savings/Checking account types, Decimal money arithmetic, atomic
account-to-account transfers, interest posting, searchable transaction history,
and account statements.
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path
from typing import Dict, List, Optional

TWO_PLACES = Decimal("0.01")
ACCOUNT_INTEREST_RATES: Dict[str, Decimal] = {
    "SAVINGS": Decimal("0.045"),   # 4.5% APY
    "CHECKING": Decimal("0.005"),  # 0.5% APY
}


class AuthenticationError(PermissionError):
    """Raised on invalid credentials or unauthenticated access."""


class AccountLockedError(PermissionError):
    """Raised after 3 consecutive failed login attempts."""


class InsufficientFundsError(ValueError):
    """Raised when withdrawal or transfer exceeds available balance."""


def to_money(value: int | float | str | Decimal) -> Decimal:
    """Convert a numeric input to a 2-decimal-place Decimal safely."""
    try:
        dec = Decimal(str(value)).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"Invalid monetary amount: {value}") from exc
    return dec


@dataclass(frozen=True)
class AccountRecord:
    account_number: str
    holder_name: str
    email: str
    account_type: str
    balance: Decimal
    interest_rate: Decimal
    is_locked: bool
    created_at: str


@dataclass(frozen=True)
class TransactionRecord:
    tx_id: int
    account_number: str
    tx_type: str
    amount: Decimal
    balance_after: Decimal
    counterparty: str
    note: str
    created_at: str


class BankingService:
    """SQLite-backed multi-account banking service with secure password hashing."""

    MAX_FAILED_ATTEMPTS = 3

    def __init__(self, db_path: str | Path = "data/banking.db") -> None:
        self.db_path = Path(db_path)
        if str(self.db_path) != ":memory:":
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        cur = self._conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS accounts (
                account_number TEXT PRIMARY KEY,
                holder_name TEXT NOT NULL,
                email TEXT NOT NULL,
                account_type TEXT NOT NULL,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                balance TEXT NOT NULL,
                interest_rate TEXT NOT NULL,
                failed_attempts INTEGER NOT NULL DEFAULT 0,
                is_locked INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS transactions (
                tx_id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_number TEXT NOT NULL,
                tx_type TEXT NOT NULL,
                amount TEXT NOT NULL,
                balance_after TEXT NOT NULL,
                counterparty TEXT NOT NULL DEFAULT '',
                note TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY (account_number) REFERENCES accounts(account_number)
            );
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> "BankingService":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    PBKDF2_ITERATIONS = 260_000

    @classmethod
    def _hash_password(cls, password: str, salt: str) -> str:
        """Derive a strong password hash using PBKDF2-HMAC-SHA256 (260,000 iterations)."""
        dk = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            cls.PBKDF2_ITERATIONS,
        ).hex()
        return f"pbkdf2_sha256${cls.PBKDF2_ITERATIONS}${dk}"

    @classmethod
    def _verify_password(cls, password: str, salt: str, stored_hash: str) -> tuple[bool, bool]:
        """Verify password against PBKDF2-HMAC-SHA256 (with legacy SHA-256 migration support).

        Returns (is_valid, needs_rehash).
        """
        if stored_hash.startswith("pbkdf2_sha256$"):
            parts = stored_hash.split("$")
            if len(parts) != 3:
                return False, False
            iters = int(parts[1])
            expected_hex = parts[2]
            candidate_hex = hashlib.pbkdf2_hmac(
                "sha256", password.encode("utf-8"), bytes.fromhex(salt), iters
            ).hex()
            return hmac.compare_digest(candidate_hex, expected_hex), iters < cls.PBKDF2_ITERATIONS
        # Legacy salted SHA-256 fallback (auto-upgraded on login)
        legacy = hashlib.sha256(f"{salt}:{password}".encode("utf-8")).hexdigest()
        return hmac.compare_digest(legacy, stored_hash), True

    def _generate_account_number(self) -> str:
        cur = self._conn.execute("SELECT COUNT(*) FROM accounts")
        seq = cur.fetchone()[0] + 1001
        return f"ACC-{seq}"

    def create_account(
        self,
        holder_name: str,
        email: str,
        password: str,
        account_type: str = "SAVINGS",
        initial_deposit: int | float | str | Decimal = "0.00",
    ) -> AccountRecord:
        if not holder_name or not holder_name.strip():
            raise ValueError("Account holder name cannot be empty.")
        if "@" not in email:
            raise ValueError("A valid email address is required.")
        if not password or len(password) < 4:
            raise ValueError("Password must be at least 4 characters long.")

        acct_type = account_type.strip().upper()
        if acct_type not in ACCOUNT_INTEREST_RATES:
            raise ValueError(f"Account type must be one of {list(ACCOUNT_INTEREST_RATES)}.")

        deposit = to_money(initial_deposit)
        if deposit < Decimal("0.00"):
            raise ValueError("Initial deposit cannot be negative.")

        acc_num = self._generate_account_number()
        salt = secrets.token_hex(16)
        pw_hash = self._hash_password(password, salt)
        rate = ACCOUNT_INTEREST_RATES[acct_type]
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with self._conn:
            self._conn.execute(
                """
                INSERT INTO accounts (
                    account_number, holder_name, email, account_type,
                    salt, password_hash, balance, interest_rate, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (acc_num, holder_name.strip(), email.strip().lower(), acct_type, salt, pw_hash, str(deposit), str(rate), now),
            )
            self._record_tx(acc_num, "OPENING_DEPOSIT", deposit, deposit, "", f"Opened {acct_type} account")

        return self.get_account(acc_num)

    def _record_tx(
        self,
        account_number: str,
        tx_type: str,
        amount: Decimal,
        balance_after: Decimal,
        counterparty: str = "",
        note: str = "",
    ) -> None:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._conn.execute(
            """
            INSERT INTO transactions (account_number, tx_type, amount, balance_after, counterparty, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (account_number, tx_type, str(amount), str(balance_after), counterparty, note, now),
        )

    def _row_to_account(self, row: sqlite3.Row) -> AccountRecord:
        return AccountRecord(
            account_number=row["account_number"],
            holder_name=row["holder_name"],
            email=row["email"],
            account_type=row["account_type"],
            balance=Decimal(row["balance"]),
            interest_rate=Decimal(row["interest_rate"]),
            is_locked=bool(row["is_locked"]),
            created_at=row["created_at"],
        )

    def get_account(self, account_number: str) -> AccountRecord:
        row = self._conn.execute(
            "SELECT * FROM accounts WHERE account_number = ?", (account_number.strip(),)
        ).fetchone()
        if row is None:
            raise KeyError(f"Account '{account_number}' not found.")
        return self._row_to_account(row)

    def list_accounts(self) -> List[AccountRecord]:
        rows = self._conn.execute("SELECT * FROM accounts ORDER BY account_number").fetchall()
        return [self._row_to_account(r) for r in rows]

    def authenticate(self, account_number: str, password: str) -> bool:
        row = self._conn.execute(
            "SELECT * FROM accounts WHERE account_number = ?", (account_number.strip(),)
        ).fetchone()
        if row is None:
            raise KeyError(f"Account '{account_number}' not found.")
        if row["is_locked"]:
            raise AccountLockedError(f"Account {account_number} is locked after 3 failed login attempts.")

        is_valid, needs_rehash = self._verify_password(password, row["salt"], row["password_hash"])
        if is_valid:
            with self._conn:
                if needs_rehash:
                    upgraded = self._hash_password(password, row["salt"])
                    self._conn.execute(
                        "UPDATE accounts SET failed_attempts = 0, password_hash = ? WHERE account_number = ?",
                        (upgraded, account_number),
                    )
                else:
                    self._conn.execute(
                        "UPDATE accounts SET failed_attempts = 0 WHERE account_number = ?",
                        (account_number,),
                    )
            return True

        attempts = row["failed_attempts"] + 1
        locked = 1 if attempts >= self.MAX_FAILED_ATTEMPTS else 0
        with self._conn:
            self._conn.execute(
                "UPDATE accounts SET failed_attempts = ?, is_locked = ? WHERE account_number = ?",
                (attempts, locked, account_number),
            )
        if locked:
            raise AccountLockedError(f"Account {account_number} locked after 3 failed login attempts.")
        raise AuthenticationError(f"Invalid credentials ({attempts}/{self.MAX_FAILED_ATTEMPTS} failed attempts).")

    def deposit(self, account_number: str, amount: int | float | str | Decimal, note: str = "Cash deposit") -> AccountRecord:
        amt = to_money(amount)
        if amt <= Decimal("0.00"):
            raise ValueError("Deposit amount must be greater than zero.")
        acc = self.get_account(account_number)
        if acc.is_locked:
            raise AccountLockedError("Cannot deposit into a locked account.")
        new_bal = (acc.balance + amt).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        with self._conn:
            self._conn.execute(
                "UPDATE accounts SET balance = ? WHERE account_number = ?",
                (str(new_bal), acc.account_number),
            )
            self._record_tx(acc.account_number, "DEPOSIT", amt, new_bal, "", note)
        return self.get_account(acc.account_number)

    def withdraw(
        self, account_number: str, password: str, amount: int | float | str | Decimal, note: str = "Cash withdrawal"
    ) -> AccountRecord:
        self.authenticate(account_number, password)
        amt = to_money(amount)
        if amt <= Decimal("0.00"):
            raise ValueError("Withdrawal amount must be greater than zero.")
        acc = self.get_account(account_number)
        if amt > acc.balance:
            raise InsufficientFundsError(f"Insufficient balance (available: Rs. {acc.balance:.2f}).")
        new_bal = (acc.balance - amt).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        with self._conn:
            self._conn.execute(
                "UPDATE accounts SET balance = ? WHERE account_number = ?",
                (str(new_bal), acc.account_number),
            )
            self._record_tx(acc.account_number, "WITHDRAWAL", amt, new_bal, "", note)
        return self.get_account(acc.account_number)

    def transfer(
        self,
        from_account: str,
        password: str,
        to_account: str,
        amount: int | float | str | Decimal,
        note: str = "Account transfer",
    ) -> tuple[AccountRecord, AccountRecord]:
        if from_account.strip() == to_account.strip():
            raise ValueError("Source and destination accounts must be different.")
        self.authenticate(from_account, password)
        amt = to_money(amount)
        if amt <= Decimal("0.00"):
            raise ValueError("Transfer amount must be greater than zero.")
        src = self.get_account(from_account)
        dst = self.get_account(to_account)
        if dst.is_locked:
            raise AccountLockedError("Destination account is locked.")
        if amt > src.balance:
            raise InsufficientFundsError(f"Insufficient balance for transfer (available: Rs. {src.balance:.2f}).")

        src_new = (src.balance - amt).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        dst_new = (dst.balance + amt).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        with self._conn:
            self._conn.execute("UPDATE accounts SET balance = ? WHERE account_number = ?", (str(src_new), src.account_number))
            self._conn.execute("UPDATE accounts SET balance = ? WHERE account_number = ?", (str(dst_new), dst.account_number))
            self._record_tx(src.account_number, "TRANSFER_OUT", amt, src_new, dst.account_number, note)
            self._record_tx(dst.account_number, "TRANSFER_IN", amt, dst_new, src.account_number, note)
        return self.get_account(src.account_number), self.get_account(dst.account_number)

    def apply_monthly_interest(self, account_number: str) -> Decimal:
        acc = self.get_account(account_number)
        monthly_interest = (acc.balance * acc.interest_rate / Decimal("12")).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        if monthly_interest <= Decimal("0.00"):
            return Decimal("0.00")
        new_bal = (acc.balance + monthly_interest).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        with self._conn:
            self._conn.execute("UPDATE accounts SET balance = ? WHERE account_number = ?", (str(new_bal), acc.account_number))
            self._record_tx(acc.account_number, "INTEREST", monthly_interest, new_bal, "", f"Monthly interest ({acc.interest_rate*100:.1f}% APY)")
        return monthly_interest

    def get_transactions(self, account_number: Optional[str] = None, query: str = "") -> List[TransactionRecord]:
        sql = "SELECT * FROM transactions WHERE 1=1"
        params: list[str] = []
        if account_number:
            sql += " AND account_number = ?"
            params.append(account_number.strip())
        if query:
            sql += " AND (LOWER(tx_type) LIKE ? OR LOWER(note) LIKE ? OR LOWER(counterparty) LIKE ?)"
            q = f"%{query.strip().lower()}%"
            params.extend([q, q, q])
        sql += " ORDER BY tx_id DESC"
        rows = self._conn.execute(sql, params).fetchall()
        return [
            TransactionRecord(
                tx_id=r["tx_id"],
                account_number=r["account_number"],
                tx_type=r["tx_type"],
                amount=Decimal(r["amount"]),
                balance_after=Decimal(r["balance_after"]),
                counterparty=r["counterparty"],
                note=r["note"],
                created_at=r["created_at"],
            )
            for r in rows
        ]

    def format_statement(self, account_number: str) -> str:
        acc = self.get_account(account_number)
        txs = self.get_transactions(account_number)
        lines = [
            f"ACCOUNT STATEMENT — {acc.account_number}",
            f"Holder: {acc.holder_name} ({acc.email}) | Type: {acc.account_type} | APY: {acc.interest_rate*100:.1f}%",
            f"Current Balance: Rs. {acc.balance:,.2f}",
            "-" * 74,
            f"{'Date':<20} {'Type':<16} {'Amount':>12} {'Balance':>12}  Note",
            "-" * 74,
        ]
        for t in txs:
            lines.append(f"{t.created_at:<20} {t.tx_type:<16} {t.amount:>12.2f} {t.balance_after:>12.2f}  {t.note}")
        return "\n".join(lines)

    def summary(self) -> Dict[str, object]:
        accounts = self.list_accounts()
        txs = self.get_transactions()
        total_bal = sum((a.balance for a in accounts), Decimal("0.00"))
        return {
            "total_accounts": len(accounts),
            "total_deposits": f"{total_bal:.2f}",
            "total_transactions": len(txs),
            "locked_accounts": sum(1 for a in accounts if a.is_locked),
        }

    def seed_demo_data(self) -> None:
        if self.list_accounts():
            return
        a1 = self.create_account("Aarav Patel", "aarav@example.com", "demo1234", "SAVINGS", "25000.00")
        a2 = self.create_account("Priya Nair", "priya@example.com", "demo1234", "CHECKING", "14500.00")
        a3 = self.create_account("Rohan Mehta", "rohan@example.com", "demo1234", "SAVINGS", "42000.00")
        self.deposit(a1.account_number, "5000.00", "Salary credit")
        self.transfer(a1.account_number, "demo1234", a2.account_number, "3500.00", "Rent split")
        self.apply_monthly_interest(a1.account_number)
        self.apply_monthly_interest(a3.account_number)
