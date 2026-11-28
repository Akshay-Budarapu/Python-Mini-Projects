"""Automated tests for the OOP Banking Management System."""

import unittest
from decimal import Decimal

from src.bank import (
    AccountLockedError,
    AuthenticationError,
    BankingService,
    InsufficientFundsError,
)


class TestBankingService(unittest.TestCase):
    def setUp(self) -> None:
        self.svc = BankingService(":memory:")
        self.a1 = self.svc.create_account("Aarav", "aarav@example.com", "pass1234", "SAVINGS", "1000.00")
        self.a2 = self.svc.create_account("Priya", "priya@example.com", "pass5678", "CHECKING", "500.00")

    def tearDown(self) -> None:
        self.svc.close()

    def test_deposit_and_decimal_precision(self) -> None:
        updated = self.svc.deposit(self.a1.account_number, "100.15")
        self.assertEqual(updated.balance, Decimal("1100.15"))

    def test_withdraw_with_auth_and_overdraft_protection(self) -> None:
        updated = self.svc.withdraw(self.a1.account_number, "pass1234", "250.50")
        self.assertEqual(updated.balance, Decimal("749.50"))
        with self.assertRaises(InsufficientFundsError):
            self.svc.withdraw(self.a1.account_number, "pass1234", "9999.00")

    def test_atomic_account_transfer(self) -> None:
        src, dst = self.svc.transfer(self.a1.account_number, "pass1234", self.a2.account_number, "300.00")
        self.assertEqual(src.balance, Decimal("700.00"))
        self.assertEqual(dst.balance, Decimal("800.00"))

    def test_self_transfer_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.svc.transfer(self.a1.account_number, "pass1234", self.a1.account_number, "10.00")

    def test_account_locks_after_three_failed_attempts(self) -> None:
        with self.assertRaises(AuthenticationError):
            self.svc.authenticate(self.a1.account_number, "bad1")
        with self.assertRaises(AuthenticationError):
            self.svc.authenticate(self.a1.account_number, "bad2")
        with self.assertRaises(AccountLockedError):
            self.svc.authenticate(self.a1.account_number, "bad3")
        self.assertTrue(self.svc.get_account(self.a1.account_number).is_locked)

    def test_monthly_interest_and_statement(self) -> None:
        credited = self.svc.apply_monthly_interest(self.a1.account_number)
        self.assertEqual(credited, Decimal("3.75"))
        stmt = self.svc.format_statement(self.a1.account_number)
        self.assertIn("ACCOUNT STATEMENT", stmt)
        self.assertIn("INTEREST", stmt)

    def test_invalid_inputs_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.svc.deposit(self.a1.account_number, "-10")
        with self.assertRaises(ValueError):
            self.svc.create_account("", "a@b.com", "1234")
        with self.assertRaises(ValueError):
            self.svc.create_account("Bob", "invalid-email", "1234")



    def test_pbkdf2_hash_format_and_legacy_migration(self) -> None:
        row = self.svc._conn.execute(
            "SELECT salt, password_hash FROM accounts WHERE account_number = ?",
            (self.a1.account_number,),
        ).fetchone()
        self.assertTrue(row["password_hash"].startswith("pbkdf2_sha256$260000$"))

        # Simulate legacy salted SHA-256 hash and verify transparent upgrade on login
        import hashlib
        legacy = hashlib.sha256(f"{row['salt']}:pass1234".encode("utf-8")).hexdigest()
        with self.svc._conn:
            self.svc._conn.execute(
                "UPDATE accounts SET password_hash = ? WHERE account_number = ?",
                (legacy, self.a1.account_number),
            )
        self.assertTrue(self.svc.authenticate(self.a1.account_number, "pass1234"))
        upgraded = self.svc._conn.execute(
            "SELECT password_hash FROM accounts WHERE account_number = ?",
            (self.a1.account_number,),
        ).fetchone()["password_hash"]
        self.assertTrue(upgraded.startswith("pbkdf2_sha256$260000$"))

    def test_api_auth_guard_rejects_unauthenticated(self) -> None:
        import os
        os.environ["BANK_DB_PATH"] = ":memory:"
        from fastapi import HTTPException
        from web_app import API_TOKEN, require_api_key

        with self.assertRaises(HTTPException) as ctx:
            require_api_key(None)
        self.assertEqual(ctx.exception.status_code, 401)
        with self.assertRaises(HTTPException):
            require_api_key("wrong-key")
        self.assertIsNone(require_api_key(API_TOKEN))


if __name__ == "__main__":
    unittest.main()
