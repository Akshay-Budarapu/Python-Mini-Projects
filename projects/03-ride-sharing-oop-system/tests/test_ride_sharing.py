"""Automated tests for RidePlatform."""

import unittest

from src.ride_sharing import RidePlatform, estimate_fare, mask_phone


class TestRidePlatform(unittest.TestCase):
    def setUp(self) -> None:
        self.rp = RidePlatform(":memory:")
        self.rider_id = self.rp.register_rider("Test Rider", "0000003210")
        self.rp.register_driver("Rahul", "0000000000", "Swift", "SEDAN", "Adajan")

    def tearDown(self) -> None:
        self.rp.close()

    def test_phone_masking_and_fare_tiers(self) -> None:
        self.assertEqual(mask_phone("0000003210"), "******3210")
        self.assertEqual(estimate_fare(10, "SEDAN"), 230.0)
        self.assertEqual(estimate_fare(10, "SUV"), 310.0)

    def test_ride_lifecycle_and_rating(self) -> None:
        ride = self.rp.request_ride(self.rider_id, "Adajan", "Vesu", 10.0, "SEDAN")
        self.assertEqual(ride.status, "IN_PROGRESS")
        with self.assertRaises(RuntimeError):
            self.rp.request_ride(self.rider_id, "A", "B", 5.0, "SEDAN")
        with self.assertRaises(ValueError):
            self.rp.rate_ride(ride.ride_id, 5)

        done = self.rp.update_ride_status(ride.ride_id, "COMPLETED")
        self.assertEqual(done.status, "COMPLETED")
        rated = self.rp.rate_ride(ride.ride_id, 5)
        self.assertEqual(rated.rating, 5)
        self.assertEqual(self.rp.analytics()["total_revenue"], 230.0)

    def test_invalid_transition_rejected(self) -> None:
        ride = self.rp.request_ride(self.rider_id, "A", "B", 5.0)
        self.rp.update_ride_status(ride.ride_id, "CANCELLED")
        with self.assertRaises(ValueError):
            self.rp.update_ride_status(ride.ride_id, "COMPLETED")


if __name__ == "__main__":
    unittest.main()
