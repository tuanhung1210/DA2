#!/usr/bin/env python3
"""Chạy trên máy bạn (hoặc trong chat): đọc các HANDOFF_*.md ở thư mục hiện tại -> in bảng tiến độ + task nào làm được ngay.
Dòng đầu mỗi handoff:  STATUS: DONE|PARTIAL|BLOCKED | TASK: A1 | FILES: a; b"""
import glob, json, os, re
here = os.path.dirname(os.path.abspath(__file__)); mf = json.load(open(os.path.join(here, "manifest.json"), encoding="utf-8"))["tasks"]
st = {}
for f in glob.glob("HANDOFF_*.md"):
    m = re.match(r"STATUS:\s*(\w+)\s*\|\s*TASK:\s*(\w+)", open(f, encoding="utf-8").readline())
    if m: st[m.group(2).upper()] = m.group(1).upper()
rows = ["| Task | Trạng thái | Việc | Chờ |", "|---|---|---|---|"]; ready = []
for k, v in mf.items():
    s = st.get(k, "CHƯA LÀM"); wait = [d for d in v["deps"] if st.get(d) != "DONE"]
    rows.append(f"| {k} | {s} | {v['title']} | {', '.join(wait) or '-'} |")
    if s in ("CHƯA LÀM", "PARTIAL") and not wait: ready.append(k)
out = "\n".join(rows) + "\n\nLàm được ngay: " + (", ".join(ready) or "không có") + "\n"
open("PROGRESS.md", "w", encoding="utf-8").write("# TIẾN ĐỘ\n\n" + out); print(out)
