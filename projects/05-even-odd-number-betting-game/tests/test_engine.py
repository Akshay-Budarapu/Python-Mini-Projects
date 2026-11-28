"""Automated tests for GameService."""

import unittest

from src.engine import GameService


class TestGameService(unittest.TestCase):
    def setUp(self) -> None:
        self.svc = GameService(":memory:", seed=42)

    def tearDown(self) -> None:
        self.svc.close()

    def test_all_three_modes_and_leaderboard(self) -> None:
        r1 = self.svc.play_round("Alice", "even_odd", "even", 100)
        r2 = self.svc.play_round("Alice", "high_low", "high", 50)
        r3 = self.svc.play_round("Alice", "number_0_9", "3", 25)
        self.assertEqual(len(self.svc.recent_rounds()), 3)
        self.assertEqual(self.svc.leaderboard()[0]["username"], "Alice")
        self.assertIsInstance(r1.won, bool)
        self.assertIsInstance(r2.won, bool)
        self.assertIsInstance(r3.won, bool)

    def test_validation_rejects_bad_bets_and_choices(self) -> None:
        with self.assertRaises(ValueError):
            self.svc.play_round("Bob", "even_odd", "prime", 50)
        with self.assertRaises(ValueError):
            self.svc.play_round("Bob", "number_0_9", "12", 50)
        with self.assertRaises(ValueError):
            self.svc.play_round("Bob", "even_odd", "even", 5000)

    def test_reset_restores_balance(self) -> None:
        self.svc.play_round("Cara", "even_odd", "even", 200)
        reset = self.svc.reset_player("Cara", "easy")
        self.assertEqual(reset["balance"], 2000)


if __name__ == "__main__":
    unittest.main()
