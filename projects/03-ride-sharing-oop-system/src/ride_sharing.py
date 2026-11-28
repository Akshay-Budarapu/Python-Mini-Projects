"""Ride-Sharing Management System — Domain Models & SQLite Persistence.

Upgraded from `Oops.ipynb` (Cells 13-25). Preserves OOP inheritance (`User` ->
`Rider`, `Driver`) and masked phone encapsulation while adding persistent SQLite
storage, vehicle-tier fare rates, explicit ride state transitions, ratings,
driver performance summaries, and revenue analytics. (Simulated dispatch only;
no live GPS or payment integration.)
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

VEHICLE_RATES: Dict[str, float] = {
    "HATCHBACK": 15.0,
    "SEDAN": 20.0,   # Preserves original Rs. 20/km rate
    "SUV": 28.0,
}
BASE_FARE = 30.0
VALID_TRANSITIONS = {
    "REQUESTED": {"IN_PROGRESS", "CANCELLED"},
    "IN_PROGRESS": {"COMPLETED", "CANCELLED"},
    "COMPLETED": set(),
    "CANCELLED": set(),
}


def mask_phone(phone: str) -> str:
    cleaned = str(phone).strip()
    if len(cleaned) <= 4:
        return "****"
    return "*" * (len(cleaned) - 4) + cleaned[-4:]


def estimate_fare(distance_km: float, vehicle_type: str = "SEDAN") -> float:
    if distance_km <= 0:
        raise ValueError("Distance must be greater than zero.")
    vtype = vehicle_type.strip().upper()
    if vtype not in VEHICLE_RATES:
        raise ValueError(f"Vehicle type must be one of {list(VEHICLE_RATES)}.")
    return round(BASE_FARE + distance_km * VEHICLE_RATES[vtype], 2)


@dataclass(frozen=True)
class RideRecord:
    ride_id: int
    rider_name: str
    driver_name: str
    vehicle_type: str
    pickup: str
    dropoff: str
    distance_km: float
    fare: float
    status: str
    rating: Optional[int]
    created_at: str


class RidePlatform:
    """SQLite-backed ride dispatch, lifecycle tracking, ratings, and analytics."""

    def __init__(self, db_path: str | Path = "data/rides.db") -> None:
        self.db_path = Path(db_path)
        if str(self.db_path) != ":memory:":
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS riders (
                rider_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone_masked TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS drivers (
                driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone_masked TEXT NOT NULL,
                car_model TEXT NOT NULL,
                vehicle_type TEXT NOT NULL,
                location TEXT NOT NULL,
                available INTEGER NOT NULL DEFAULT 1
            );
            CREATE TABLE IF NOT EXISTS rides (
                ride_id INTEGER PRIMARY KEY AUTOINCREMENT,
                rider_id INTEGER NOT NULL,
                driver_id INTEGER NOT NULL,
                vehicle_type TEXT NOT NULL,
                pickup TEXT NOT NULL,
                dropoff TEXT NOT NULL,
                distance_km REAL NOT NULL,
                fare REAL NOT NULL,
                status TEXT NOT NULL,
                rating INTEGER,
                created_at TEXT NOT NULL
            );
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> "RidePlatform":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    def register_rider(self, name: str, phone: str) -> int:
        if not name.strip() or not str(phone).strip():
            raise ValueError("Rider name and phone are required.")
        with self._conn:
            cur = self._conn.execute(
                "INSERT INTO riders (name, phone_masked) VALUES (?, ?)",
                (name.strip(), mask_phone(phone)),
            )
            return int(cur.lastrowid)

    def register_driver(self, name: str, phone: str, car_model: str, vehicle_type: str, location: str) -> int:
        vtype = vehicle_type.strip().upper()
        if vtype not in VEHICLE_RATES:
            raise ValueError(f"Unsupported vehicle type: {vehicle_type}")
        with self._conn:
            cur = self._conn.execute(
                "INSERT INTO drivers (name, phone_masked, car_model, vehicle_type, location, available) VALUES (?, ?, ?, ?, ?, 1)",
                (name.strip(), mask_phone(phone), car_model.strip(), vtype, location.strip()),
            )
            return int(cur.lastrowid)

    def request_ride(self, rider_id: int, pickup: str, dropoff: str, distance_km: float, vehicle_type: str = "SEDAN") -> RideRecord:
        if not pickup.strip() or not dropoff.strip():
            raise ValueError("Pickup and dropoff locations are required.")
        vtype = vehicle_type.strip().upper()
        fare = estimate_fare(distance_km, vtype)

        driver = self._conn.execute(
            "SELECT * FROM drivers WHERE available = 1 AND vehicle_type = ? ORDER BY driver_id LIMIT 1",
            (vtype,),
        ).fetchone()
        if driver is None:
            driver = self._conn.execute(
                "SELECT * FROM drivers WHERE available = 1 ORDER BY driver_id LIMIT 1"
            ).fetchone()
        if driver is None:
            raise RuntimeError("No drivers are currently available.")

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._conn:
            self._conn.execute("UPDATE drivers SET available = 0 WHERE driver_id = ?", (driver["driver_id"],))
            cur = self._conn.execute(
                """
                INSERT INTO rides (rider_id, driver_id, vehicle_type, pickup, dropoff, distance_km, fare, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, 'IN_PROGRESS', ?)
                """,
                (rider_id, driver["driver_id"], driver["vehicle_type"], pickup.strip(), dropoff.strip(), float(distance_km), fare, now),
            )
            ride_id = int(cur.lastrowid)
        return self.get_ride(ride_id)

    def update_ride_status(self, ride_id: int, new_status: str) -> RideRecord:
        row = self._conn.execute("SELECT * FROM rides WHERE ride_id = ?", (ride_id,)).fetchone()
        if row is None:
            raise KeyError(f"Ride #{ride_id} not found.")
        target = new_status.strip().upper()
        if target not in VALID_TRANSITIONS[row["status"]]:
            raise ValueError(f"Invalid transition: {row['status']} -> {target}")

        with self._conn:
            self._conn.execute("UPDATE rides SET status = ? WHERE ride_id = ?", (target, ride_id))
            if target in ("COMPLETED", "CANCELLED"):
                new_loc = row["dropoff"] if target == "COMPLETED" else None
                if new_loc:
                    self._conn.execute("UPDATE drivers SET available = 1, location = ? WHERE driver_id = ?", (new_loc, row["driver_id"]))
                else:
                    self._conn.execute("UPDATE drivers SET available = 1 WHERE driver_id = ?", (row["driver_id"],))
        return self.get_ride(ride_id)

    def rate_ride(self, ride_id: int, rating: int) -> RideRecord:
        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5.")
        row = self._conn.execute("SELECT status FROM rides WHERE ride_id = ?", (ride_id,)).fetchone()
        if row is None:
            raise KeyError(f"Ride #{ride_id} not found.")
        if row["status"] != "COMPLETED":
            raise ValueError("Only completed rides can be rated.")
        with self._conn:
            self._conn.execute("UPDATE rides SET rating = ? WHERE ride_id = ?", (int(rating), ride_id))
        return self.get_ride(ride_id)

    def get_ride(self, ride_id: int) -> RideRecord:
        row = self._conn.execute(
            """
            SELECT r.*, ri.name AS rider_name, d.name AS driver_name
            FROM rides r
            JOIN riders ri ON r.rider_id = ri.rider_id
            JOIN drivers d ON r.driver_id = d.driver_id
            WHERE r.ride_id = ?
            """,
            (ride_id,),
        ).fetchone()
        if row is None:
            raise KeyError(f"Ride #{ride_id} not found.")
        return RideRecord(
            ride_id=row["ride_id"], rider_name=row["rider_name"], driver_name=row["driver_name"],
            vehicle_type=row["vehicle_type"], pickup=row["pickup"], dropoff=row["dropoff"],
            distance_km=row["distance_km"], fare=row["fare"], status=row["status"],
            rating=row["rating"], created_at=row["created_at"],
        )

    def list_rides(self) -> List[RideRecord]:
        rows = self._conn.execute("SELECT ride_id FROM rides ORDER BY ride_id DESC").fetchall()
        return [self.get_ride(r["ride_id"]) for r in rows]

    def list_drivers(self) -> List[Dict[str, object]]:
        rows = self._conn.execute(
            """
            SELECT d.*,
                   COUNT(CASE WHEN r.status = 'COMPLETED' THEN 1 END) AS completed_rides,
                   COALESCE(SUM(CASE WHEN r.status = 'COMPLETED' THEN r.fare ELSE 0 END), 0) AS revenue,
                   ROUND(AVG(r.rating), 2) AS avg_rating
            FROM drivers d
            LEFT JOIN rides r ON d.driver_id = r.driver_id
            GROUP BY d.driver_id
            ORDER BY d.driver_id
            """
        ).fetchall()
        return [dict(r) for r in rows]

    def analytics(self) -> Dict[str, object]:
        row = self._conn.execute(
            """
            SELECT COUNT(*) AS total_rides,
                   SUM(CASE WHEN status = 'COMPLETED' THEN 1 ELSE 0 END) AS completed,
                   SUM(CASE WHEN status = 'IN_PROGRESS' THEN 1 ELSE 0 END) AS active,
                   COALESCE(SUM(CASE WHEN status = 'COMPLETED' THEN fare ELSE 0 END), 0) AS total_revenue,
                   ROUND(AVG(rating), 2) AS avg_rating
            FROM rides
            """
        ).fetchone()
        avail = self._conn.execute("SELECT COUNT(*) FROM drivers WHERE available = 1").fetchone()[0]
        return {
            "total_rides": int(row["total_rides"] or 0),
            "completed_rides": int(row["completed"] or 0),
            "active_rides": int(row["active"] or 0),
            "available_drivers": int(avail),
            "total_revenue": round(float(row["total_revenue"] or 0.0), 2),
            "avg_rating": float(row["avg_rating"]) if row["avg_rating"] is not None else 0.0,
        }

    def seed_demo_data(self) -> None:
        if self.list_drivers():
            return
        r1 = self.register_rider("Aarav Shah", "0000000000")
        r2 = self.register_rider("Meera Joshi", "0000000001")
        self.register_driver("Rahul Verma", "0000000002", "Maruti Swift", "HATCHBACK", "Adajan")
        self.register_driver("Ronit Desai", "0000000003", "Honda City", "SEDAN", "Vesu")
        self.register_driver("Vikram Nair", "0000000004", "Toyota Innova", "SUV", "Piplod")

        ride1 = self.request_ride(r1, "Adajan", "Vesu", 10.0, "SEDAN")
        self.update_ride_status(ride1.ride_id, "COMPLETED")
        self.rate_ride(ride1.ride_id, 5)

        ride2 = self.request_ride(r2, "Piplod", "Surat Station", 12.5, "SUV")
        self.update_ride_status(ride2.ride_id, "COMPLETED")
        self.rate_ride(ride2.ride_id, 4)

        self.request_ride(r1, "Athwa", "Dumas Road", 8.0, "HATCHBACK")
