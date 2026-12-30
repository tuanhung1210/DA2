#!/usr/bin/env python3
"""Kiểm tra đầu vào của một task trong MỘT lệnh, chỉ in vấn đề (hoặc 1 dòng OK).  python preflight.py A1"""
import sys, os, json, glob
import pandas as pd
W = os.environ.get("DA2_WORK", "/home/claude/work"); here = os.path.dirname(os.path.abspath(__file__))
mf = json.load(open(next(p for p in (f"{W}/manifest.json", f"{here}/manifest.json") if os.path.exists(p)), encoding="utf-8"))
t = (sys.argv[1] if len(sys.argv) > 1 else "").upper()
if t not in mf["tasks"]: print("Task không hợp lệ. Có:", ", ".join(mf["tasks"])); sys.exit(1)
T = mf["tasks"][t]; bad = []; ok = 0
for need in ["CORE.md", f"{t}.md"] + T["needs"]:
    p = f"{W}/{need}"
    if not os.path.exists(p): bad.append(f"THIẾU  {need}"); continue
    spec = mf["files"].get(need, {}); real = os.path.realpath(p)
    if "min_mb" in spec and os.path.getsize(real) / 1e6 < spec["min_mb"]: bad.append(f"NHỎ BẤT THƯỜNG {need} ({os.path.getsize(real)/1e6:.1f} MB)"); continue
    if "shape" in spec:
        with open(real, "rb") as f: n = sum(1 for _ in f) - 1
        c = len(pd.read_csv(real, nrows=1).columns)
        if [n, c] != spec["shape"]: bad.append(f"SAI KÍCH THƯỚC {need}: có {n}x{c}, cần {spec['shape'][0]}x{spec['shape'][1]}"); continue
    ok += 1
dups = [os.path.basename(x) for x in glob.glob(f"{W}/*") if " (" in os.path.basename(x)]
bad += [f"TÊN LẠ (tải trùng?) {d}" for d in dups]
if T["deps"]: print("Phụ thuộc:", ", ".join(T["deps"]), "(cần đã DONE)")
print(("OK: đủ " + str(ok) + " file, đúng kích thước. Không cần kiểm tra lại.") if not bad else "VẤN ĐỀ:\n  " + "\n  ".join(bad))
sys.exit(1 if bad else 0)
