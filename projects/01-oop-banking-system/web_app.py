"""FastAPI Web Management Interface for the OOP Banking System."""

from __future__ import annotations

import hmac
import os
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel
from src.bank import AccountLockedError, AuthenticationError, BankingService, InsufficientFundsError

DB_PATH = os.getenv("BANK_DB_PATH", str(Path(__file__).parent / "data" / "banking.db"))
app = FastAPI(title="OOP Banking Management System", version="2.0.0")
service = BankingService(DB_PATH)
service.seed_demo_data()

# Local educational API token (override via BANK_API_TOKEN env var).
# NOTE: Local educational demonstration only — do NOT expose publicly without TLS & full auth.
API_TOKEN = os.getenv("BANK_API_TOKEN", "local-bank-demo-key")


def require_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    if not x_api_key or not hmac.compare_digest(x_api_key, API_TOKEN):
        raise HTTPException(status_code=401, detail="Unauthorized: missing or invalid X-API-Key header.")



class CreateAccountRequest(BaseModel):
    holder_name: str
    email: str
    password: str
    account_type: str = "SAVINGS"
    initial_deposit: str = "0.00"


class DepositRequest(BaseModel):
    account_number: str
    amount: str
    note: str = "Web deposit"


class WithdrawRequest(BaseModel):
    account_number: str
    password: str
    amount: str
    note: str = "Web withdrawal"


class TransferRequest(BaseModel):
    from_account: str
    password: str
    to_account: str
    amount: str
    note: str = "Web transfer"


@app.get("/api/dashboard", dependencies=[Depends(require_api_key)])
def api_dashboard(account: Optional[str] = None, q: str = ""):
    return {
        "summary": service.summary(),
        "accounts": [
            {
                "account_number": a.account_number,
                "holder_name": a.holder_name,
                "email": a.email,
                "account_type": a.account_type,
                "balance": f"{a.balance:.2f}",
                "apy": f"{a.interest_rate * 100:.1f}%",
                "is_locked": a.is_locked,
            }
            for a in service.list_accounts()
        ],
        "transactions": [
            {
                "tx_id": t.tx_id,
                "account_number": t.account_number,
                "tx_type": t.tx_type,
                "amount": f"{t.amount:.2f}",
                "balance_after": f"{t.balance_after:.2f}",
                "counterparty": t.counterparty,
                "note": t.note,
                "created_at": t.created_at,
            }
            for t in service.get_transactions(account, q)[:25]
        ],
    }


@app.post("/api/accounts", dependencies=[Depends(require_api_key)])
def api_create_account(req: CreateAccountRequest):
    try:
        acc = service.create_account(req.holder_name, req.email, req.password, req.account_type, req.initial_deposit)
        return {"status": "created", "account_number": acc.account_number, "balance": f"{acc.balance:.2f}"}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/deposit", dependencies=[Depends(require_api_key)])
def api_deposit(req: DepositRequest):
    try:
        acc = service.deposit(req.account_number, req.amount, req.note)
        return {"status": "ok", "balance": f"{acc.balance:.2f}"}
    except (ValueError, KeyError, AccountLockedError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/withdraw", dependencies=[Depends(require_api_key)])
def api_withdraw(req: WithdrawRequest):
    try:
        acc = service.withdraw(req.account_number, req.password, req.amount, req.note)
        return {"status": "ok", "balance": f"{acc.balance:.2f}"}
    except (ValueError, KeyError, AuthenticationError, AccountLockedError, InsufficientFundsError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/transfer", dependencies=[Depends(require_api_key)])
def api_transfer(req: TransferRequest):
    try:
        src, dst = service.transfer(req.from_account, req.password, req.to_account, req.amount, req.note)
        return {"status": "ok", "from_balance": f"{src.balance:.2f}", "to_balance": f"{dst.balance:.2f}"}
    except (ValueError, KeyError, AuthenticationError, AccountLockedError, InsufficientFundsError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/interest/{account_number}", dependencies=[Depends(require_api_key)])
def api_interest(account_number: str):
    try:
        credited = service.apply_monthly_interest(account_number)
        return {"status": "ok", "interest_credited": f"{credited:.2f}"}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get("/api/statement/{account_number}", response_class=PlainTextResponse, dependencies=[Depends(require_api_key)])
def api_statement(account_number: str):
    try:
        return service.format_statement(account_number)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>OOP Banking Management System</title>
<style>
  :root { --bg:#0f172a; --card:#1e293b; --line:#334155; --text:#f8fafc; --muted:#94a3b8; --accent:#10b981; --accent2:#38bdf8; --danger:#ef4444; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,-apple-system,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1240px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; margin-bottom:22px; border-bottom:1px solid var(--line); padding-bottom:16px; }
  header h1 { font-size:22px; font-weight:700; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .badge { background:#064e3b; color:#6ee7b7; padding:5px 12px; border-radius:999px; font-size:12px; font-weight:600; }
  .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:22px; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px 18px; }
  .kpi .lbl { color:var(--muted); font-size:12px; text-transform:uppercase; letter-spacing:.05em; }
  .kpi .val { font-size:24px; font-weight:700; margin-top:6px; color:var(--accent); }
  .grid { display:grid; grid-template-columns:1.35fr 1fr; gap:18px; margin-bottom:20px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px; }
  .panel h2 { font-size:15px; font-weight:600; margin-bottom:14px; color:#e2e8f0; display:flex; justify-content:space-between; align-items:center; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:9px 10px; border-bottom:1px solid #293548; }
  th { color:var(--muted); font-weight:600; font-size:12px; text-transform:uppercase; }
  .num { text-align:right; font-variant-numeric:tabular-nums; }
  .pill { padding:2px 8px; border-radius:6px; font-size:11px; font-weight:600; background:#1e3a5f; color:#93c5fd; }
  .pill.sav { background:#064e3b; color:#6ee7b7; }
  form { display:grid; gap:10px; }
  .row2 { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  input, select { width:100%; background:#0f172a; border:1px solid var(--line); color:var(--text); padding:9px 11px; border-radius:8px; font-size:13px; }
  button { background:var(--accent); color:#052e16; border:none; padding:9px 14px; border-radius:8px; font-weight:700; cursor:pointer; font-size:13px; }
  button.sec { background:#334155; color:#f8fafc; font-weight:600; padding:5px 10px; font-size:12px; }
  .msg { margin-top:10px; font-size:13px; padding:9px 12px; border-radius:8px; display:none; }
  .msg.ok { display:block; background:#064e3b; color:#a7f3d0; }
  .msg.err { display:block; background:#7f1d1d; color:#fecaca; }
  .searchbar { display:flex; gap:10px; margin-bottom:12px; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>OOP Banking Management System</h1>
      <p>Persistent SQLite Ledger · Decimal Precision · Salted SHA-256 Auth · Educational Portfolio App</p>
    </div>
    <span class="badge">Demo PIN: demo1234</span>
  </header>

  <section class="kpis">
    <div class="kpi"><div class="lbl">Total Deposits</div><div class="val" id="k-dep">—</div></div>
    <div class="kpi"><div class="lbl">Active Accounts</div><div class="val" id="k-acc" style="color:var(--accent2)">—</div></div>
    <div class="kpi"><div class="lbl">Ledger Transactions</div><div class="val" id="k-tx" style="color:#e2e8f0">—</div></div>
    <div class="kpi"><div class="lbl">Locked Accounts</div><div class="val" id="k-lock" style="color:#fbbf24">—</div></div>
  </section>

  <section class="grid">
    <div class="panel">
      <h2>Customer Accounts</h2>
      <table>
        <thead><tr><th>Account</th><th>Holder</th><th>Type</th><th>APY</th><th class="num">Balance (Rs.)</th><th>Actions</th></tr></thead>
        <tbody id="accounts-body"></tbody>
      </table>
    </div>

    <div class="panel">
      <h2>Quick Transfer / Deposit</h2>
      <form id="transfer-form">
        <div class="row2">
          <input id="t-from" placeholder="From Account (e.g. ACC-1001)" value="ACC-1001" required>
          <input id="t-to" placeholder="To Account (e.g. ACC-1002)" value="ACC-1002" required>
        </div>
        <div class="row2">
          <input id="t-amt" placeholder="Amount (Rs.)" value="1250.00" required>
          <input id="t-pw" type="password" placeholder="Account PIN" value="demo1234" required>
        </div>
        <input id="t-note" placeholder="Transfer note" value="Monthly savings transfer">
        <button type="submit">Execute Atomic Transfer</button>
      </form>
      <div id="status-msg" class="msg"></div>
    </div>
  </section>

  <section class="panel">
    <h2>Searchable Transaction Ledger</h2>
    <div class="searchbar">
      <input id="tx-search" placeholder="Filter transactions by type, counterparty, or note...">
      <button class="sec" onclick="loadDashboard()">Search</button>
    </div>
    <table>
      <thead><tr><th>ID</th><th>Timestamp</th><th>Account</th><th>Type</th><th>Counterparty</th><th>Note</th><th class="num">Amount</th><th class="num">Balance After</th></tr></thead>
      <tbody id="tx-body"></tbody>
    </table>
  </section>
</div>
<script>
async function loadDashboard() {
  const q = encodeURIComponent(document.getElementById('tx-search').value || '');
  const res = await fetch('/api/dashboard?q=' + q, {headers:{'X-API-Key': 'local-bank-demo-key'}});
  const data = await res.json();
  document.getElementById('k-dep').textContent = 'Rs. ' + Number(data.summary.total_deposits).toLocaleString('en-IN', {minimumFractionDigits:2});
  document.getElementById('k-acc').textContent = data.summary.total_accounts;
  document.getElementById('k-tx').textContent = data.summary.total_transactions;
  document.getElementById('k-lock').textContent = data.summary.locked_accounts;

  document.getElementById('accounts-body').innerHTML = data.accounts.map(a => `
    <tr>
      <td><strong>${a.account_number}</strong></td>
      <td>${a.holder_name}<br><span style="color:#94a3b8;font-size:11px">${a.email}</span></td>
      <td><span class="pill ${a.account_type==='SAVINGS'?'sav':''}">${a.account_type}</span></td>
      <td>${a.apy}</td>
      <td class="num"><strong>${Number(a.balance).toLocaleString('en-IN',{minimumFractionDigits:2})}</strong></td>
      <td>
        <button class="sec" onclick="postInterest('${a.account_number}')">+Interest</button>
        <a href="/api/statement/${a.account_number}" target="_blank" style="color:#38bdf8;font-size:12px;margin-left:6px">Statement</a>
      </td>
    </tr>`).join('');

  document.getElementById('tx-body').innerHTML = data.transactions.map(t => `
    <tr>
      <td>#${t.tx_id}</td><td>${t.created_at}</td><td>${t.account_number}</td>
      <td><span class="pill">${t.tx_type}</span></td><td>${t.counterparty || '—'}</td><td>${t.note}</td>
      <td class="num">${Number(t.amount).toFixed(2)}</td>
      <td class="num">${Number(t.balance_after).toFixed(2)}</td>
    </tr>`).join('');
}

async function postInterest(acc) {
  const res = await fetch('/api/interest/' + acc, {method:'POST', headers:{'X-API-Key': 'local-bank-demo-key'}});
  const d = await res.json();
  showMsg(res.ok ? `Credited Rs. ${d.interest_credited} monthly interest to ${acc}` : d.detail, res.ok);
  loadDashboard();
}

function showMsg(txt, ok) {
  const el = document.getElementById('status-msg');
  el.textContent = txt;
  el.className = 'msg ' + (ok ? 'ok' : 'err');
}

document.getElementById('transfer-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const payload = {
    from_account: document.getElementById('t-from').value,
    to_account: document.getElementById('t-to').value,
    amount: document.getElementById('t-amt').value,
    password: document.getElementById('t-pw').value,
    note: document.getElementById('t-note').value,
  };
  const res = await fetch('/api/transfer', {method:'POST', headers:{'Content-Type':'application/json', 'X-API-Key': 'local-bank-demo-key'}, body:JSON.stringify(payload)});
  const d = await res.json();
  showMsg(res.ok ? `Transfer complete. New sender balance: Rs. ${d.from_balance}` : d.detail, res.ok);
  loadDashboard();
});

loadDashboard();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return DASHBOARD_HTML
