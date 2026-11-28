"""Lightweight FastAPI Web Explorer for Workspace Storage Analytics & Safe Preview."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from src.file_manager import WorkspaceFileManager

BASE = Path(__file__).parent
DEMO_ROOT = BASE / "outputs" / "demo_workspace"
LOG_FILE = BASE / "outputs" / "operations.jsonl"

app = FastAPI(title="CLI File Manager — Web Explorer", version="2.0.0")
fm = WorkspaceFileManager(DEMO_ROOT, log_path=LOG_FILE)
if not fm.browse():
    fm.create_file("notes/todo.txt", "1. Audit archive\n2. Add tests\n3. Publish to GitHub\n", overwrite=True)
    fm.create_file("notes/todo_copy.txt", "1. Audit archive\n2. Add tests\n3. Publish to GitHub\n", overwrite=True)
    fm.create_file("reports/summary.md", "# Weekly Summary\nAll 11 projects verified.\n", overwrite=True)
    fm.create_file("scripts/helper.py", "print('hello from workspace')\n", overwrite=True)


@app.get("/api/overview")
def api_overview(q: str = ""):
    return {
        "analytics": fm.storage_analytics(),
        "files": [f.__dict__ for f in fm.search(query=q)],
        "duplicates": fm.find_duplicates(),
        "logs": fm.read_logs(10),
    }


@app.get("/api/preview")
def api_preview(path: str):
    try:
        return {"path": path, "content": fm.preview_text(path)}
    except (FileNotFoundError, PermissionError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CLI File Manager — Storage Explorer</title>
<style>
  :root { --bg:#111827; --card:#1f2937; --line:#374151; --text:#f9fafb; --muted:#9ca3af; --accent:#6366f1; }
  * { box-sizing:border-box; margin:0; padding:0; font-family:Inter,system-ui,sans-serif; }
  body { background:var(--bg); color:var(--text); padding:28px; }
  .wrap { max-width:1200px; margin:0 auto; }
  header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); padding-bottom:14px; margin-bottom:20px; }
  header p { color:var(--muted); font-size:13px; margin-top:4px; }
  .kpis { display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-bottom:20px; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:16px; }
  .kpi .l { color:var(--muted); font-size:12px; text-transform:uppercase; }
  .kpi .v { font-size:24px; font-weight:700; margin-top:6px; color:#818cf8; }
  .grid { display:grid; grid-template-columns:1.3fr 1fr; gap:18px; }
  .panel { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:18px; margin-bottom:18px; }
  .panel h2 { font-size:15px; margin-bottom:12px; }
  table { width:100%; border-collapse:collapse; font-size:13px; }
  th, td { text-align:left; padding:8px 10px; border-bottom:1px solid #2d3748; }
  th { color:var(--muted); font-size:12px; text-transform:uppercase; }
  pre { background:#0b1120; border:1px solid var(--line); border-radius:8px; padding:12px; font-size:12px; overflow:auto; max-height:220px; color:#e5e7eb; }
  button { background:var(--accent); color:#fff; border:none; border-radius:6px; padding:5px 10px; cursor:pointer; font-size:12px; }
  .dup { background:#312e81; padding:8px 10px; border-radius:8px; font-size:12px; margin-bottom:8px; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div><h1>Workspace File Manager & Storage Explorer</h1><p>Sandboxed Path Validation · SHA-256 Duplicate Detection · Dry-Run Batch Safety · Audit Logs</p></div>
  </header>
  <div class="kpis">
    <div class="kpi"><div class="l">Total Files</div><div class="v" id="k-files">—</div></div>
    <div class="kpi"><div class="l">Storage Used</div><div class="v" id="k-bytes">—</div></div>
    <div class="kpi"><div class="l">Duplicate Hash Groups</div><div class="v" id="k-dups" style="color:#f59e0b">—</div></div>
  </div>
  <div class="grid">
    <div class="panel">
      <h2>Workspace Files</h2>
      <table><thead><tr><th>Path</th><th>Category</th><th>Size</th><th>Preview</th></tr></thead><tbody id="files-tb"></tbody></table>
    </div>
    <div>
      <div class="panel"><h2>Safe Text Preview</h2><pre id="preview-box">Select a file to inspect its UTF-8 content safely.</pre></div>
      <div class="panel"><h2>SHA-256 Duplicate Detection</h2><div id="dup-box"></div></div>
    </div>
  </div>
</div>
<script>
async function load() {
  const res = await fetch('/api/overview');
  const d = await res.json();
  document.getElementById('k-files').textContent = d.analytics.total_files;
  document.getElementById('k-bytes').textContent = d.analytics.total_bytes + ' B';
  document.getElementById('k-dups').textContent = d.analytics.duplicate_groups;
  document.getElementById('files-tb').innerHTML = d.files.map(f => `
    <tr><td>${f.rel_path}</td><td>${f.category}</td><td>${f.size_bytes} B</td>
    <td><button onclick="prev('${f.rel_path}')">Inspect</button></td></tr>`).join('');
  const dups = Object.entries(d.duplicates);
  document.getElementById('dup-box').innerHTML = dups.length
    ? dups.map(([h, ps]) => `<div class="dup"><strong>SHA-256 ${h.slice(0,12)}...</strong><br>${ps.join(' , ')}</div>`).join('')
    : '<p style="color:#9ca3af;font-size:13px">No duplicate files found.</p>';
  if (d.files.length) prev(d.files[0].rel_path);
}
async function prev(path) {
  const r = await fetch('/api/preview?path=' + encodeURIComponent(path));
  const d = await r.json();
  document.getElementById('preview-box').textContent = r.ok ? `// ${d.path}\n` + d.content : d.detail;
}
load();
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML
