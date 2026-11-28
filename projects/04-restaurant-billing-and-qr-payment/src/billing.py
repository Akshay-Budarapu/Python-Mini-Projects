"""Restaurant POS Billing, Inventory & Sales Analytics System.

Upgraded from `basic.ipynb` (Cells 62-63: "Akshay Restaurant").
Uses `decimal.Decimal` for all currency calculations, adds categorized menu
items with stock tracking, coupon codes, persistent SQLite order history,
sales analytics, and safe environment-configured UPI payment URIs.
Note: Generating a UPI URI/QR does not verify or process live payments.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import json
import os
from pathlib import Path
import sqlite3
from typing import Dict, List, Optional, Tuple
from urllib.parse import quote

TWO_PLACES = Decimal("0.01")
GST_RATE = Decimal("0.18")
COUPONS: Dict[str, Decimal] = {
    "WELCOME10": Decimal("0.10"),
    "SAVE15": Decimal("0.15"),
}
VALID_PAYMENT_METHODS = ("credit card", "debit card", "upi", "qr code", "cash")

INITIAL_MENU: List[Tuple[str, str, str, int]] = [
    ("Burger", "Snacks", "120.00", 30),
    ("Pizza", "Mains", "250.00", 25),
    ("Pasta", "Mains", "180.00", 25),
    ("Sandwich", "Snacks", "90.00", 30),
    ("French Fries", "Snacks", "100.00", 40),
    ("Momos", "Starters", "80.00", 35),
    ("Biryani", "Mains", "220.00", 20),
    ("Fried Rice", "Mains", "150.00", 25),
    ("Noodles", "Mains", "140.00", 25),
    ("Paneer Tikka", "Starters", "200.00", 20),
    ("Dosa", "South Indian", "70.00", 30),
    ("Idli", "South Indian", "50.00", 35),
    ("Samosa", "Snacks", "20.00", 60),
    ("Kachori", "Snacks", "25.00", 50),
    ("Chole Bhature", "Mains", "110.00", 25),
    ("Pav Bhaji", "Mains", "130.00", 25),
    ("Ice Cream", "Desserts", "60.00", 40),
    ("Chocolate Cake", "Desserts", "300.00", 15),
    ("Cold Coffee", "Beverages", "90.00", 40),
    ("Tea", "Beverages", "15.00", 80),
]


def _money(val: Decimal | str | int | float) -> Decimal:
    return Decimal(str(val)).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def mask_card_number(card_number: str) -> str:
    digits = "".join(ch for ch in card_number if ch.isdigit())
    if len(digits) < 12 or len(digits) > 19:
        raise ValueError("Card number must contain between 12 and 19 digits.")
    return f"**** **** **** {digits[-4:]}"


def build_upi_uri(amount: Decimal) -> str:
    vpa = os.getenv("UPI_VPA", "demo-restaurant@upi")
    merchant = os.getenv("MERCHANT_NAME", "AkshayRestaurant")
    return f"upi://pay?pa={quote(vpa)}&pn={quote(merchant)}&am={amount:.2f}&cu=INR"


@dataclass(frozen=True)
class BillBreakdown:
    subtotal: Decimal
    gst: Decimal
    discount: Decimal
    final_amount: Decimal
    coupon_applied: str


class RestaurantPOS:
    """SQLite-backed restaurant POS with menu inventory, Decimal billing, and analytics."""

    def __init__(self, db_path: str | Path = "data/restaurant.db") -> None:
        self.db_path = Path(db_path)
        if str(self.db_path) != ":memory:":
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS menu_items (
                item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                category TEXT NOT NULL,
                price TEXT NOT NULL,
                stock INTEGER NOT NULL DEFAULT 25
            );
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                items_json TEXT NOT NULL,
                subtotal TEXT NOT NULL,
                gst TEXT NOT NULL,
                discount TEXT NOT NULL,
                final_amount TEXT NOT NULL,
                coupon_code TEXT NOT NULL DEFAULT '',
                payment_method TEXT NOT NULL,
                upi_uri TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL
            );
            """
        )
        cur = self._conn.execute("SELECT COUNT(*) FROM menu_items")
        if cur.fetchone()[0] == 0:
            self._conn.executemany(
                "INSERT INTO menu_items (name, category, price, stock) VALUES (?, ?, ?, ?)",
                INITIAL_MENU,
            )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> "RestaurantPOS":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    def list_menu(self, category: str = "") -> List[Dict[str, object]]:
        if category:
            rows = self._conn.execute(
                "SELECT * FROM menu_items WHERE LOWER(category) = LOWER(?) ORDER BY category, name",
                (category.strip(),),
            ).fetchall()
        else:
            rows = self._conn.execute("SELECT * FROM menu_items ORDER BY category, name").fetchall()
        return [dict(r) for r in rows]

    def calculate_bill(self, cart: Dict[str, int], coupon_code: str = "") -> BillBreakdown:
        if not cart:
            raise ValueError("Cart cannot be empty.")
        subtotal = Decimal("0.00")
        for item_name, qty in cart.items():
            if qty <= 0:
                raise ValueError(f"Quantity for '{item_name}' must be positive.")
            row = self._conn.execute(
                "SELECT price, stock FROM menu_items WHERE LOWER(name) = LOWER(?)",
                (item_name.strip(),),
            ).fetchone()
            if row is None:
                raise KeyError(f"Menu item '{item_name}' not found.")
            if qty > row["stock"]:
                raise ValueError(f"Insufficient stock for '{item_name}' (available: {row['stock']}).")
            subtotal += _money(row["price"]) * qty

        subtotal = _money(subtotal)
        gst = _money(subtotal * GST_RATE)
        gross = _money(subtotal + gst)
        code = coupon_code.strip().upper()
        discount = Decimal("0.00")
        applied = ""
        if code:
            if code not in COUPONS:
                raise ValueError(f"Invalid coupon code '{code}'. Valid: {list(COUPONS)}")
            discount = _money(gross * COUPONS[code])
            applied = code
        final_amount = _money(gross - discount)
        return BillBreakdown(subtotal=subtotal, gst=gst, discount=discount, final_amount=final_amount, coupon_applied=applied)

    def place_order(
        self,
        cart: Dict[str, int],
        payment_method: str,
        customer_name: str = "Walk-in Guest",
        coupon_code: str = "",
    ) -> Dict[str, object]:
        method = payment_method.strip().lower()
        if method not in VALID_PAYMENT_METHODS:
            raise ValueError(f"Payment method must be one of {VALID_PAYMENT_METHODS}.")

        bill = self.calculate_bill(cart, coupon_code)
        upi_uri = build_upi_uri(bill.final_amount) if method in ("upi", "qr code") else ""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        normalized_items = []
        with self._conn:
            for item_name, qty in cart.items():
                row = self._conn.execute(
                    "SELECT name, price FROM menu_items WHERE LOWER(name) = LOWER(?)",
                    (item_name.strip(),),
                ).fetchone()
                self._conn.execute(
                    "UPDATE menu_items SET stock = stock - ? WHERE name = ?",
                    (qty, row["name"]),
                )
                normalized_items.append(
                    {"name": row["name"], "qty": qty, "unit_price": row["price"], "line_total": str(_money(Decimal(row["price"]) * qty))}
                )
            cur = self._conn.execute(
                """
                INSERT INTO orders (
                    customer_name, items_json, subtotal, gst, discount, final_amount,
                    coupon_code, payment_method, upi_uri, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    customer_name.strip() or "Walk-in Guest",
                    json.dumps(normalized_items),
                    str(bill.subtotal),
                    str(bill.gst),
                    str(bill.discount),
                    str(bill.final_amount),
                    bill.coupon_applied,
                    method,
                    upi_uri,
                    now,
                ),
            )
            order_id = int(cur.lastrowid)

        return self.get_order(order_id)

    def get_order(self, order_id: int) -> Dict[str, object]:
        row = self._conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
        if row is None:
            raise KeyError(f"Order #{order_id} not found.")
        d = dict(row)
        d["items"] = json.loads(d.pop("items_json"))
        return d

    def list_orders(self, limit: int = 20) -> List[Dict[str, object]]:
        rows = self._conn.execute("SELECT order_id FROM orders ORDER BY order_id DESC LIMIT ?", (limit,)).fetchall()
        return [self.get_order(r["order_id"]) for r in rows]

    def sales_analytics(self) -> Dict[str, object]:
        orders = self.list_orders(limit=1000)
        total_rev = sum((Decimal(o["final_amount"]) for o in orders), Decimal("0.00"))
        total_gst = sum((Decimal(o["gst"]) for o in orders), Decimal("0.00"))
        item_counts: Dict[str, int] = {}
        for o in orders:
            for it in o["items"]:
                item_counts[it["name"]] = item_counts.get(it["name"], 0) + int(it["qty"])
        top_items = sorted(item_counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
        return {
            "total_orders": len(orders),
            "total_revenue": f"{total_rev:.2f}",
            "total_gst_collected": f"{total_gst:.2f}",
            "avg_order_value": f"{(total_rev / len(orders)).quantize(TWO_PLACES):.2f}" if orders else "0.00",
            "top_selling_items": [{"name": k, "qty": v} for k, v in top_items],
        }

    def format_receipt(self, order: Dict[str, object]) -> str:
        lines = [
            "============================================",
            f"     AKSHAY RESTAURANT — ORDER #{order['order_id']}",
            f"  Customer: {order['customer_name']} | {order['created_at']}",
            "============================================",
        ]
        for it in order["items"]:
            lines.append(f"  {it['name']:<18} x{it['qty']:<3}  Rs.{Decimal(it['line_total']):>7.2f}")
        lines.extend(
            [
                "--------------------------------------------",
                f"  Subtotal:                   Rs.{Decimal(order['subtotal']):>7.2f}",
                f"  GST (18%):                  Rs.{Decimal(order['gst']):>7.2f}",
            ]
        )
        if Decimal(order["discount"]) > 0:
            lines.append(f"  Discount ({order['coupon_code']}):        -Rs.{Decimal(order['discount']):>7.2f}")
        lines.extend(
            [
                "--------------------------------------------",
                f"  TOTAL PAYABLE:              Rs.{Decimal(order['final_amount']):>7.2f}",
                f"  Payment Method:             {order['payment_method'].title()}",
            ]
        )
        if order["upi_uri"]:
            lines.append(f"  UPI Payment URI:            {order['upi_uri']}")
            lines.append("  (Demo URI only — does not verify live payment)")
        lines.append("============================================")
        return "\n".join(lines)

    def seed_demo_orders(self) -> None:
        if self.list_orders(1):
            return
        self.place_order({"Biryani": 2, "Paneer Tikka": 1, "Cold Coffee": 2}, "qr code", "Aarav Patel", "WELCOME10")
        self.place_order({"Pizza": 1, "French Fries": 2, "Ice Cream": 2}, "upi", "Priya Nair")
        self.place_order({"Dosa": 2, "Idli": 2, "Tea": 3}, "credit card", "Rohan Mehta", "SAVE15")
