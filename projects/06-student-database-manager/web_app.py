"""FastAPI Academic Management Portal for Student Database Manager."""

from __future__ import annotations

import hmac
import os
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse
from pydantic import BaseModel
from src.database import Student, StudentDatabase

BASE = Path(__file__).parent
app = FastAPI(title="Student Information Management Portal", version="2.0.0")
db = StudentDatabase(backend="sqlite", sqlite_path=os.getenv("STUDENT_DB_PATH", str(BASE / "data" / "students.db")))
db.seed_demo_data()

# Local educational API token (override via STUDENT_PORTAL_API_KEY env var).
# NOTE: Local educational demonstration only — do NOT expose student records publicly without production auth & TLS.
API_TOKEN = os.getenv("STUDENT_PORTAL_API_KEY", "local-student-demo-key")


def require_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    if not x_api_key or not hmac.compare_digest(x_api_key, API_TOKEN):
        raise HTTPException(status_code=401, detail="Unauthorized: missing or invalid X-API-Key header.")



class AddStudentRequest(BaseModel):
    student_id: int
    name: str
    city: str
    phone: str
    email: str


class GradeRequest(BaseModel):
    student_id: int
    course_code: str
    score: float


class AttendanceRequest(BaseModel):
    student_id: int
    course_code: str
    status: str


@app.get("/api/overview", dependencies=[Depends(require_api_key)])
def api_overview(q: str = ""):
    return {"summary": db.summary(), "students": db.list_students(q)}


@app.post("/api/students", dependencies=[Depends(require_api_key)])
def api_add_student(req: AddStudentRequest):
    try:
        db.insert_student(Student(req.student_id, req.name, req.city, req.phone, req.email))
        return {"status": "created"}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/grades", dependencies=[Depends(require_api_key)])
def api_add_grade(req: GradeRequest):
    try:
        db.record_grade(req.student_id, req.course_code, req.score)
        return {"status": "recorded"}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/attendance", dependencies=[Depends(require_api_key)])
def api_add_attendance(req: AttendanceRequest):
    try:
        db.record_attendance(req.student_id, req.course_code, req.status)
        return {"status": "recorded"}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/export/csv", response_class=PlainTextResponse, dependencies=[Depends(require_api_key)])
def api_export_csv():
    return db.export_csv()


@app.get("/api/export/pdf", dependencies=[Depends(require_api_key)])
def api_export_pdf():
    pdf_path = db.generate_pdf_report(BASE / "outputs" / "student_report.pdf")
    return FileResponse(str(pdf_path), media_type="application/pdf", filename="student_report.pdf")


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Information Management Portal</title>
<style>
  :root { --bg:#0f172a; --card:#1e293b; --line:#334155; --text:#f8fafc; --muted:#94a3b8; --accent:#0ea5e9; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1240px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); padding-bottom:14px; margin-bottom:20px; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .actions a { background:#0284c7; color:#fff; text-decoration:none; padding:8px 12px; border-radius:8px; font-size:12px; font-weight:600; margin-left:8px; }
  .kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:20px; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px; }
  .kpi .l { color:var(--muted); font-size:12px; text-transform:uppercase; }
  .kpi .v { font-size:24px; font-weight:700; margin-top:6px; color:#38bdf8; }
  .grid { display:grid; grid-template-columns:1.4fr 1fr; gap:18px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px; }
  .panel h2 { font-size:15px; margin-bottom:12px; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:9px; border-bottom:1px solid #2a374c; }
  th { color:var(--muted); font-size:12px; text-transform:uppercase; }
  input { width:100%; background:#0f172a; border:1px solid var(--line); color:#fff; padding:8px 10px; border-radius:8px; font-size:13px; margin-bottom:8px; }
  button { background:var(--accent); color:#082f49; border:none; padding:9px 12px; border-radius:8px; font-weight:700; cursor:pointer; width:100%; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div><h1>Student Information Management Portal</h1><p>SQLite & MySQL Ready · Courses, Attendance & Grades · Parameterized SQL · CSV & PDF Export</p></div>
    <div class="actions"><a href="/api/export/csv" target="_blank">Export CSV</a><a href="/api/export/pdf" target="_blank">Download PDF Report</a></div>
  </header>
  <div class="kpis">
    <div class="kpi"><div class="l">Enrolled Students</div><div class="v" id="k-stu">—</div></div>
    <div class="kpi"><div class="l">Active Courses</div><div class="v" id="k-crs">—</div></div>
    <div class="kpi"><div class="l">Average Score</div><div class="v" id="k-scr" style="color:#4ade80">—</div></div>
    <div class="kpi"><div class="l">Average Attendance</div><div class="v" id="k-att" style="color:#facc15">—</div></div>
  </div>
  <div class="grid">
    <div class="panel">
      <h2>Student Directory & Performance</h2>
      <input id="q" placeholder="Search by name, city, or email..." oninput="load()">
      <table><thead><tr><th>ID</th><th>Name</th><th>City</th><th>Email</th><th>Avg Score</th><th>Attendance</th></tr></thead><tbody id="stu-tb"></tbody></table>
    </div>
    <div class="panel">
      <h2>Quick Record Grade</h2>
      <input id="g-id" type="number" value="101" placeholder="Student ID">
      <input id="g-crs" value="CS101" placeholder="Course Code (CS101 / DS201 / DB301)">
      <input id="g-scr" type="number" step="0.5" value="95" placeholder="Score (0-100)">
      <button onclick="saveGrade()">Save Grade Record</button>
      <div id="msg" style="margin-top:10px;font-size:13px;color:#4ade80"></div>
    </div>
  </div>
</div>
<script>
async function load() {
  const q = encodeURIComponent(document.getElementById('q').value || '');
  const r = await fetch('/api/overview?q=' + q, {headers:{'X-API-Key': 'local-student-demo-key'}});
  const d = await r.json();
  document.getElementById('k-stu').textContent = d.summary.total_students;
  document.getElementById('k-crs').textContent = d.summary.total_courses;
  document.getElementById('k-scr').textContent = d.summary.avg_score + '%';
  document.getElementById('k-att').textContent = d.summary.avg_attendance_pct + '%';
  document.getElementById('stu-tb').innerHTML = d.students.map(s => `
    <tr><td>${s.student_id}</td><td><strong>${s.name}</strong></td><td>${s.city}</td><td>${s.email}</td>
    <td>${s.avg_score}%</td><td>${s.attendance_pct}%</td></tr>`).join('');
}
async function saveGrade() {
  const payload = {
    student_id: parseInt(document.getElementById('g-id').value, 10),
    course_code: document.getElementById('g-crs').value,
    score: parseFloat(document.getElementById('g-scr').value),
  };
  const r = await fetch('/api/grades', {method:'POST', headers:{'Content-Type':'application/json', 'X-API-Key': 'local-student-demo-key'}, body:JSON.stringify(payload)});
  const d = await r.json();
  document.getElementById('msg').textContent = r.ok ? 'Grade saved and average updated.' : d.detail;
  load();
}
load();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML
