"""Automated tests for RestaurantPOS."""

from decimal import Decimal
import unittest

from src.billing import RestaurantPOS, build_upi_uri, mask_card_number


class TestRestaurantPOS(unittest.TestCase):
    def setUp(self) -> None:
        self.pos = RestaurantPOS(":memory:")

    def tearDown(self) -> None:
        self.pos.close()

    def test_decimal_billing_and_coupons(self) -> None:
        bill = self.pos.calculate_bill({"Pizza": 2, "Tea": 2}, coupon_code="WELCOME10")
        self.assertEqual(bill.subtotal, Decimal("530.00"))
        self.assertEqual(bill.gst, Decimal("95.40"))
        self.assertEqual(bill.discount, Decimal("62.54"))
        self.assertEqual(bill.final_amount, Decimal("562.86"))

    def test_order_deducts_stock_and_updates_analytics(self) -> None:
        order = self.pos.place_order({"Biryani": 2}, "qr code", "Test Guest")
        self.assertEqual(order["final_amount"], "519.20")
        self.assertIn("upi://pay?", order["upi_uri"])
        self.assertEqual(self.pos.sales_analytics()["total_orders"], 1)

    def test_invalid_coupon_and_excess_stock_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.pos.calculate_bill({"Pizza": 1}, coupon_code="FAKE99")
        with self.assertRaises(ValueError):
            self.pos.calculate_bill({"Chocolate Cake": 500})

    def test_card_masking_and_demo_upi(self) -> None:
        self.assertEqual(mask_card_number("4111-1111-1111-4242"), "**** **** **** 4242")
        self.assertIn("demo-restaurant%40upi", build_upi_uri(Decimal("100.00")))


if __name__ == "__main__":
    unittest.main()
