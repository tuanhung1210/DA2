#!/usr/bin/env python3
"""Đọc báo cáo .docx theo từng mục để KHÔNG phải đọc cả file.
  python docx_peek.py FILE.docx --toc                 # mục lục (chỉ tiêu đề + chỉ số)
  python docx_peek.py FILE.docx --sec 3.3             # in mục theo SỐ MỤC TỰ TÍNH (đếm theo cấp tiêu đề; có thể lệch số hiển thị trong Word)
  python docx_peek.py FILE.docx --sec "Làm sạch dữ liệu"   # hoặc theo một phần tên mục
  python docx_peek.py FILE.docx --grep "5.852|Hàng trả"   # tìm đoạn chứa regex, in mục chứa nó
  --max N giới hạn số ký tự in (mặc định 6000)"""
import sys, re, argparse
from docx import Document
ap = argparse.ArgumentParser(); ap.add_argument("f"); ap.add_argument("--toc", action="store_true")
ap.add_argument("--sec"); ap.add_argument("--grep"); ap.add_argument("--max", type=int, default=6000); a = ap.parse_args()
d = Document(a.f); P = d.paragraphs
def lvl(p):
    m = re.match(r"Heading (\d)", p.style.name or ""); return int(m.group(1)) if m else None
heads = [(i, lvl(p), p.text.strip()) for i, p in enumerate(P) if lvl(p) and p.text.strip()]
cnt = [0] * 10; labels = []
for _, l, _t in heads:
    cnt[l - 1] += 1
    for k in range(l, 10): cnt[k] = 0
    labels.append(".".join(str(c) for c in cnt[:l]))
if a.toc:
    for (i, l, t), lab in zip(heads, labels):
        try: print(f"{i:>5} {lab:<8}{'  '*(l-1)}{t[:90]}")
        except BrokenPipeError: break
    print(f"\n{len(P)} đoạn, {len(d.tables)} bảng, {len(heads)} tiêu đề"); sys.exit()
def span(h):  # đoạn [bắt đầu, kết thúc) của tiêu đề thứ h
    i, l, _ = heads[h]; j = len(P)
    for k in range(h + 1, len(heads)):
        if heads[k][1] <= l: j = heads[k][0]; break
    return i, j
out = []
if a.sec:
    hs = [h for h, (i, l, t) in enumerate(heads) if labels[h] == a.sec] or [h for h, (i, l, t) in enumerate(heads) if a.sec.lower() in t.lower()]
    if not hs: print("Không thấy mục", a.sec); sys.exit(1)
    i, j = span(hs[0]); out = [f"[{k}] {P[k].text}" for k in range(i, j) if P[k].text.strip()]
if a.grep:
    r = re.compile(a.grep)
    for k, p in enumerate(P):
        if r.search(p.text):
            sec = [t for (i, l, t) in heads if i <= k][-1:] or ["?"]; out.append(f"[{k}] ({sec[0][:50]}) {p.text[:220]}")
s = "\n".join(out); print(s[:a.max] + ("\n...(cắt, dùng --max lớn hơn)" if len(s) > a.max else ""))
