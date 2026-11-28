"""Workspace File Management Utility — CLI-First Engine with Path Safety.

Upgraded from `my2.py` to support directory browsing, recursive search &
filtering, SHA-256 duplicate detection, file categorization, storage analytics,
dry-run batch renaming, safe UTF-8 previews, ZIP backup/restore, and JSONL
operation logging while preventing path traversal and silent overwrites.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import zipfile
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

CATEGORIES = {
    "Code": {".py", ".js", ".ts", ".html", ".css", ".sql", ".sh"},
    "Data": {".csv", ".json", ".xml", ".yaml", ".yml", ".db", ".sqlite"},
    "Documents": {".txt", ".md", ".pdf", ".docx", ".rtf", ".log"},
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"},
    "Archives": {".zip", ".tar", ".gz"},
}


@dataclass(frozen=True)
class FileInfo:
    rel_path: str
    name: str
    extension: str
    category: str
    size_bytes: int
    modified_at: str


def categorize_extension(ext: str) -> str:
    ext = ext.lower()
    for cat, exts in CATEGORIES.items():
        if ext in exts:
            return cat
    return "Other"


class WorkspaceFileManager:
    """Sandboxed file-management engine anchored to a workspace root directory."""

    def __init__(self, root_dir: str | Path, log_path: Optional[str | Path] = None) -> None:
        self.root = Path(root_dir).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.log_path = Path(log_path).resolve() if log_path else None

    def _safe_path(self, rel_path: str | Path) -> Path:
        candidate = (self.root / rel_path).resolve()
        if candidate != self.root and self.root not in candidate.parents:
            raise PermissionError(f"Path traversal blocked: '{rel_path}' escapes workspace root.")
        return candidate

    def _log(self, action: str, detail: str) -> None:
        if self.log_path is None:
            return
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "action": action,
            "detail": detail,
        }
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry) + "\n")

    def browse(self, subdir: str = "", recursive: bool = True) -> List[FileInfo]:
        base = self._safe_path(subdir)
        if not base.exists():
            raise FileNotFoundError(f"Directory not found: {subdir}")
        iterator = base.rglob("*") if recursive else base.iterdir()
        items: List[FileInfo] = []
        for p in sorted(iterator):
            if p.is_file():
                st = p.stat()
                items.append(
                    FileInfo(
                        rel_path=str(p.relative_to(self.root)).replace("\\", "/"),
                        name=p.name,
                        extension=p.suffix.lower(),
                        category=categorize_extension(p.suffix),
                        size_bytes=st.st_size,
                        modified_at=datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                    )
                )
        return items

    def search(self, query: str = "", extension: str = "", min_bytes: int = 0) -> List[FileInfo]:
        q = query.strip().lower()
        ext = extension.strip().lower()
        if ext and not ext.startswith("."):
            ext = "." + ext
        results = []
        for info in self.browse(recursive=True):
            if q and q not in info.rel_path.lower():
                continue
            if ext and info.extension != ext:
                continue
            if info.size_bytes < min_bytes:
                continue
            results.append(info)
        return results

    def create_file(self, rel_path: str, content: str, overwrite: bool = False) -> Path:
        target = self._safe_path(rel_path)
        if target.exists() and not overwrite:
            raise FileExistsError(f"Refusing to silently overwrite existing file: {rel_path}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        self._log("CREATE", rel_path)
        return target

    def rename_or_move(self, src_rel: str, dst_rel: str, overwrite: bool = False) -> Path:
        src = self._safe_path(src_rel)
        dst = self._safe_path(dst_rel)
        if not src.exists():
            raise FileNotFoundError(f"Source file not found: {src_rel}")
        if dst.exists() and not overwrite:
            raise FileExistsError(f"Destination already exists: {dst_rel}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        self._log("MOVE", f"{src_rel} -> {dst_rel}")
        return dst

    def delete_file(self, rel_path: str) -> None:
        target = self._safe_path(rel_path)
        if not target.exists() or not target.is_file():
            raise FileNotFoundError(f"File not found: {rel_path}")
        target.unlink()
        self._log("DELETE", rel_path)

    def batch_add_prefix(self, extension: str, prefix: str, dry_run: bool = True) -> List[Dict[str, str]]:
        """Safely prefix files matching an extension; supports dry_run preview."""
        ext = extension.lower() if extension.startswith(".") else f".{extension.lower()}"
        plan: List[Dict[str, str]] = []
        for info in self.search(extension=ext):
            if info.name.startswith(prefix):
                continue
            src = self._safe_path(info.rel_path)
            dst = src.with_name(prefix + src.name)
            dst_rel = str(dst.relative_to(self.root)).replace("\\", "/")
            plan.append({"from": info.rel_path, "to": dst_rel, "executed": str(not dry_run)})
            if not dry_run:
                if dst.exists():
                    raise FileExistsError(f"Batch rename collision: {dst_rel}")
                src.rename(dst)
                self._log("BATCH_RENAME", f"{info.rel_path} -> {dst_rel}")
        return plan

    def find_duplicates(self) -> Dict[str, List[str]]:
        """Detect exact duplicate files using SHA-256 content hashes."""
        by_hash: Dict[str, List[str]] = defaultdict(list)
        for info in self.browse(recursive=True):
            p = self._safe_path(info.rel_path)
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            by_hash[digest].append(info.rel_path)
        return {h: paths for h, paths in by_hash.items() if len(paths) > 1}

    def storage_analytics(self) -> Dict[str, object]:
        files = self.browse(recursive=True)
        by_cat: Dict[str, Dict[str, int]] = defaultdict(lambda: {"count": 0, "bytes": 0})
        total_bytes = 0
        for f in files:
            by_cat[f.category]["count"] += 1
            by_cat[f.category]["bytes"] += f.size_bytes
            total_bytes += f.size_bytes
        largest = sorted(files, key=lambda x: x.size_bytes, reverse=True)[:5]
        return {
            "total_files": len(files),
            "total_bytes": total_bytes,
            "duplicate_groups": len(self.find_duplicates()),
            "by_category": dict(by_cat),
            "largest_files": [{"path": f.rel_path, "bytes": f.size_bytes, "category": f.category} for f in largest],
        }

    def preview_text(self, rel_path: str, max_lines: int = 30) -> str:
        target = self._safe_path(rel_path)
        if not target.exists():
            raise FileNotFoundError(f"File not found: {rel_path}")
        raw = target.read_bytes()[:16384]
        if b"\x00" in raw:
            raise ValueError("Binary file preview is disabled for safety.")
        lines = raw.decode("utf-8", errors="replace").splitlines()
        return "\n".join(lines[:max_lines])

    def backup_workspace(self, backup_zip: str | Path) -> Path:
        out = Path(backup_zip).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for info in self.browse(recursive=True):
                zf.write(self._safe_path(info.rel_path), arcname=info.rel_path)
        self._log("BACKUP", str(out.name))
        return out

    def restore_backup(self, backup_zip: str | Path, target_subdir: str = "restored") -> int:
        target_dir = self._safe_path(target_subdir)
        target_dir.mkdir(parents=True, exist_ok=True)
        restored = 0
        with zipfile.ZipFile(backup_zip, "r") as zf:
            for member in zf.infolist():
                if member.is_dir():
                    continue
                dest = self._safe_path(Path(target_subdir) / member.filename)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(zf.read(member.filename))
                restored += 1
        self._log("RESTORE", f"{restored} files into {target_subdir}")
        return restored

    def read_logs(self, limit: int = 20) -> List[Dict[str, str]]:
        if self.log_path is None or not self.log_path.exists():
            return []
        lines = self.log_path.read_text(encoding="utf-8").splitlines()[-limit:]
        return [json.loads(ln) for ln in reversed(lines) if ln.strip()]
