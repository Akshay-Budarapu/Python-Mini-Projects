"""FastAPI Web Operations Dashboard for the Ride-Sharing OOP System."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from src.ride_sharing import RidePlatform, estimate_fare

app = FastAPI(title="Ride-Sharing Management Console", version="2.0.0")
platform = RidePlatform(Path(__file__).parent / "data" / "rides.db")
platform.seed_demo_data()


class BookRideRequest(BaseModel):
    rider_name: str
    phone: str = "0000000000"
    pickup: str
    dropoff: str
    distance_km: float
    vehicle_type: str = "SEDAN"


@app.get("/api/overview")
def api_overview():
    return {
        "analytics": platform.analytics(),
        "drivers": platform.list_drivers(),
        "rides": [r.__dict__ for r in platform.list_rides()],
    }


@app.get("/api/estimate")
def api_estimate(distance_km: float, vehicle_type: str = "SEDAN"):
    try:
        return {"estimated_fare": estimate_fare(distance_km, vehicle_type)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/rides")
def api_book_ride(req: BookRideRequest):
    try:
        rid = platform.register_rider(req.rider_name, req.phone)
        ride = platform.request_ride(rid, req.pickup, req.dropoff, req.distance_km, req.vehicle_type)
        return ride.__dict__
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/rides/{ride_id}/complete")
def api_complete(ride_id: int):
    try:
        return platform.update_ride_status(ride_id, "COMPLETED").__dict__
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/rides/{ride_id}/rate/{rating}")
def api_rate(ride_id: int, rating: int):
    try:
        return platform.rate_ride(ride_id, rating).__dict__
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Ride-Sharing Management Console</title>
<style>
  :root { --bg:#0c1222; --card:#162033; --line:#293852; --text:#f8fafc; --muted:#94a3b8; --accent:#f59e0b; --ok:#22c55e; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1240px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); padding-bottom:14px; margin-bottom:20px; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:20px; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px; }
  .kpi .l { color:var(--muted); font-size:12px; text-transform:uppercase; }
  .kpi .v { font-size:24px; font-weight:700; margin-top:6px; color:var(--accent); }
  .grid { display:grid; grid-template-columns:1.1fr 1.3fr; gap:18px; margin-bottom:18px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px; }
  .panel h2 { font-size:15px; margin-bottom:12px; }
  form { display:grid; gap:10px; }
  .row2 { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  input, select { background:#0c1222; border:1px solid var(--line); color:#fff; padding:9px 10px; border-radius:8px; font-size:13px; width:100%; }
  button { background:var(--accent); color:#111827; border:none; padding:9px 12px; border-radius:8px; font-weight:700; cursor:pointer; }
  button.sm { background:#334155; color:#fff; padding:4px 9px; font-size:11px; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:8px 9px; border-bottom:1px solid #24324a; }
  th { color:var(--muted); font-size:12px; text-transform:uppercase; }
  .tag { padding:2px 8px; border-radius:6px; font-size:11px; font-weight:600; background:#1e3a5f; color:#93c5fd; }
  .tag.ok { background:#14532d; color:#86efac; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div><h1>Ride-Sharing Management Console</h1><p>Simulated Dispatch · Tiered Fare Estimation · Driver Performance & Revenue Analytics (No Live GPS)</p></div>
  </header>
  <div class="kpis">
    <div class="kpi"><div class="l">Completed Revenue</div><div class="v" id="k-rev">—</div></div>
    <div class="kpi"><div class="l">Active Rides</div><div class="v" id="k-act" style="color:#38bdf8">—</div></div>
    <div class="kpi"><div class="l">Available Drivers</div><div class="v" id="k-drv" style="color:#4ade80">—</div></div>
    <div class="kpi"><div class="l">Average Rating</div><div class="v" id="k-rat">—</div></div>
  </div>
  <div class="grid">
    <div class="panel">
      <h2>Request a Simulated Ride</h2>
      <form id="book-form">
        <div class="row2">
          <input id="r-name" placeholder="Rider name" value="Karan Mehta" required>
          <select id="r-tier"><option value="HATCHBACK">Hatchback (Rs.15/km)</option><option value="SEDAN" selected>Sedan (Rs.20/km)</option><option value="SUV">SUV (Rs.28/km)</option></select>
        </div>
        <div class="row2">
          <input id="r-pick" placeholder="Pickup" value="Citylight" required>
          <input id="r-drop" placeholder="Dropoff" value="Airport" required>
        </div>
        <input id="r-dist" type="number" step="0.5" value="11.5" required>
        <button type="submit">Dispatch Available Driver</button>
      </form>
      <div id="book-msg" style="margin-top:10px;font-size:13px;color:#86efac"></div>
    </div>
    <div class="panel">
      <h2>Driver Fleet & Performance</h2>
      <table><thead><tr><th>Driver</th><th>Vehicle</th><th>Location</th><th>Status</th><th>Trips</th><th>Avg Rating</th><th>Revenue</th></tr></thead><tbody id="drv-tb"></tbody></table>
    </div>
  </div>
  <div class="panel">
    <h2>Ride History & Status Control</h2>
    <table><thead><tr><th>ID</th><th>Rider</th><th>Driver</th><th>Route</th><th>Distance</th><th>Fare</th><th>Status</th><th>Rating</th><th>Action</th></tr></thead><tbody id="ride-tb"></tbody></table>
  </div>
</div>
<script>
async function load() {
  const res = await fetch('/api/overview');
  const d = await res.json();
  document.getElementById('k-rev').textContent = 'Rs. ' + d.analytics.total_revenue.toFixed(2);
  document.getElementById('k-act').textContent = d.analytics.active_rides;
  document.getElementById('k-drv').textContent = d.analytics.available_drivers;
  document.getElementById('k-rat').textContent = d.analytics.avg_rating + ' / 5.0';
  document.getElementById('drv-tb').innerHTML = d.drivers.map(dr => `
    <tr><td><strong>${dr.name}</strong></td><td>${dr.car_model} (${dr.vehicle_type})</td><td>${dr.location}</td>
    <td><span class="tag ${dr.available?'ok':''}">${dr.available?'AVAILABLE':'ON TRIP'}</span></td>
    <td>${dr.completed_rides}</td><td>${dr.avg_rating || '—'}</td><td>Rs. ${Number(dr.revenue).toFixed(0)}</td></tr>`).join('');
  document.getElementById('ride-tb').innerHTML = d.rides.map(r => `
    <tr><td>#${r.ride_id}</td><td>${r.rider_name}</td><td>${r.driver_name}</td><td>${r.pickup} -> ${r.dropoff}</td>
    <td>${r.distance_km} km</td><td>Rs. ${r.fare.toFixed(2)}</td><td><span class="tag ${r.status==='COMPLETED'?'ok':''}">${r.status}</span></td>
    <td>${r.rating ? r.rating + ' / 5' : '—'}</td>
    <td>${r.status==='IN_PROGRESS' ? `<button class="sm" onclick="completeRide(${r.ride_id})">Complete</button>` : 'Done'}</td></tr>`).join('');
}
async function completeRide(id) {
  await fetch('/api/rides/' + id + '/complete', {method:'POST'});
  load();
}
document.getElementById('book-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const payload = {
    rider_name: document.getElementById('r-name').value,
    pickup: document.getElementById('r-pick').value,
    dropoff: document.getElementById('r-drop').value,
    distance_km: parseFloat(document.getElementById('r-dist').value),
    vehicle_type: document.getElementById('r-tier').value,
  };
  const r = await fetch('/api/rides', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)});
  const d = await r.json();
  document.getElementById('book-msg').textContent = r.ok ? `Dispatched Ride #${d.ride_id} with ${d.driver_name} (Rs. ${d.fare})` : d.detail;
  load();
});
load();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML
