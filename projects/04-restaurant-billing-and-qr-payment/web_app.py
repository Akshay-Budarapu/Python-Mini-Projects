"""FastAPI Restaurant POS & Sales Analytics Interface."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from src.billing import RestaurantPOS

app = FastAPI(title="Akshay Restaurant POS", version="2.0.0")
pos = RestaurantPOS(Path(__file__).parent / "data" / "restaurant.db")
pos.seed_demo_orders()


class PlaceOrderRequest(BaseModel):
    customer_name: str = "Walk-in Guest"
    cart: Dict[str, int]
    payment_method: str = "qr code"
    coupon_code: str = ""


@app.get("/api/overview")
def api_overview(category: str = ""):
    return {
        "menu": pos.list_menu(category),
        "orders": pos.list_orders(12),
        "analytics": pos.sales_analytics(),
    }


@app.post("/api/orders")
def api_place_order(req: PlaceOrderRequest):
    try:
        order = pos.place_order(req.cart, req.payment_method, req.customer_name, req.coupon_code)
        return {"order": order, "receipt": pos.format_receipt(order)}
    except (ValueError, KeyError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Akshay Restaurant — POS & Billing</title>
<style>
  :root { --bg:#181210; --card:#241c19; --line:#3d302a; --text:#faf5f0; --muted:#b8a69d; --accent:#ea580c; --ok:#22c55e; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1240px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); padding-bottom:14px; margin-bottom:20px; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:20px; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px; }
  .kpi .l { color:var(--muted); font-size:12px; text-transform:uppercase; }
  .kpi .v { font-size:23px; font-weight:700; margin-top:6px; color:#fb923c; }
  .grid { display:grid; grid-template-columns:1.35fr 1fr; gap:18px; margin-bottom:20px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px; }
  .panel h2 { font-size:15px; margin-bottom:12px; }
  .menu-grid { display:grid; grid-template-columns:repeat(2,1fr); gap:10px; max-height:360px; overflow:auto; }
  .item { background:#181210; border:1px solid var(--line); border-radius:9px; padding:10px 12px; display:flex; justify-content:space-between; align-items:center; }
  .item small { color:var(--muted); font-size:11px; }
  button { background:var(--accent); color:#fff; border:none; border-radius:7px; padding:7px 11px; font-weight:600; cursor:pointer; font-size:12px; }
  input, select { width:100%; background:#181210; border:1px solid var(--line); color:#fff; padding:8px 10px; border-radius:8px; font-size:13px; margin-bottom:8px; }
  pre { background:#120d0b; border:1px solid var(--line); border-radius:8px; padding:12px; font-size:12px; overflow:auto; margin-top:10px; color:#fed7aa; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:8px 9px; border-bottom:1px solid var(--line); }
  th { color:var(--muted); font-size:12px; text-transform:uppercase; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div><h1>Akshay Restaurant — POS & Billing System</h1><p>Decimal Accounting · Inventory Stock · 18% GST · Coupon Codes (WELCOME10, SAVE15) · Demo UPI URI</p></div>
  </header>
  <div class="kpis">
    <div class="kpi"><div class="l">Total Revenue</div><div class="v" id="k-rev">—</div></div>
    <div class="kpi"><div class="l">Orders Placed</div><div class="v" id="k-ord" style="color:#fde68a">—</div></div>
    <div class="kpi"><div class="l">GST Collected (18%)</div><div class="v" id="k-gst" style="color:#86efac">—</div></div>
    <div class="kpi"><div class="l">Avg Order Value</div><div class="v" id="k-aov">—</div></div>
  </div>
  <div class="grid">
    <div class="panel">
      <h2>Menu & Live Stock</h2>
      <div class="menu-grid" id="menu-grid"></div>
    </div>
    <div class="panel">
      <h2>Cart & Checkout</h2>
      <div id="cart-list" style="font-size:13px;margin-bottom:10px;color:#fed7aa">Cart: Biryani x1, Cold Coffee x1</div>
      <input id="c-name" placeholder="Customer name" value="Guest Table 4">
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
        <input id="c-coupon" placeholder="Coupon (WELCOME10 / SAVE15)" value="WELCOME10">
        <select id="c-pay"><option value="qr code">QR Code (Demo URI)</option><option value="upi">UPI</option><option value="credit card">Credit Card</option><option value="cash">Cash</option></select>
      </div>
      <button style="width:100%;padding:10px" onclick="checkout()">Generate Bill & Receipt</button>
      <pre id="receipt-box">Place an order to preview the itemized receipt and safe demo UPI URI.</pre>
    </div>
  </div>
  <div class="panel">
    <h2>Recent Order History</h2>
    <table><thead><tr><th>Order #</th><th>Customer</th><th>Payment</th><th>Coupon</th><th>Subtotal</th><th>GST</th><th>Total</th><th>Date</th></tr></thead><tbody id="orders-tb"></tbody></table>
  </div>
</div>
<script>
let cart = {"Biryani": 1, "Cold Coffee": 1};
function addToCart(name) {
  cart[name] = (cart[name] || 0) + 1;
  renderCart();
}
function renderCart() {
  const parts = Object.entries(cart).map(([k,v]) => `${k} x${v}`);
  document.getElementById('cart-list').textContent = parts.length ? 'Cart: ' + parts.join(', ') : 'Cart is empty';
}
async function load() {
  const res = await fetch('/api/overview');
  const d = await res.json();
  document.getElementById('k-rev').textContent = 'Rs. ' + d.analytics.total_revenue;
  document.getElementById('k-ord').textContent = d.analytics.total_orders;
  document.getElementById('k-gst').textContent = 'Rs. ' + d.analytics.total_gst_collected;
  document.getElementById('k-aov').textContent = 'Rs. ' + d.analytics.avg_order_value;
  document.getElementById('menu-grid').innerHTML = d.menu.map(m => `
    <div class="item"><div><strong>${m.name}</strong><br><small>${m.category} · Stock: ${m.stock}</small></div>
    <div style="text-align:right"><strong>Rs.${m.price}</strong><br><button onclick="addToCart('${m.name}')">+ Add</button></div></div>`).join('');
  document.getElementById('orders-tb').innerHTML = d.orders.map(o => `
    <tr><td>#${o.order_id}</td><td>${o.customer_name}</td><td>${o.payment_method}</td><td>${o.coupon_code || '—'}</td>
    <td>Rs.${o.subtotal}</td><td>Rs.${o.gst}</td><td><strong>Rs.${o.final_amount}</strong></td><td>${o.created_at}</td></tr>`).join('');
}
async function checkout() {
  const payload = {
    customer_name: document.getElementById('c-name').value,
    cart,
    payment_method: document.getElementById('c-pay').value,
    coupon_code: document.getElementById('c-coupon').value,
  };
  const r = await fetch('/api/orders', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)});
  const d = await r.json();
  document.getElementById('receipt-box').textContent = r.ok ? d.receipt : 'Error: ' + d.detail;
  if (r.ok) { cart = {}; renderCart(); load(); }
}
renderCart();
load();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML
