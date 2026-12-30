#!/usr/bin/env python3
"""Chạy các ô code của notebook như một script, CÓ LƯU TRẠNG THÁI giữa các lần gọi (vì mỗi lệnh bash chỉ sống <=300s).
Dùng:
  python run_nb.py NB.ipynb --list                          # liệt kê ô code: chỉ số + dòng đầu
  python run_nb.py NB.ipynb --cells 2-9 --save s1           # chạy ô 2..9 rồi lưu trạng thái s1
  python run_nb.py NB.ipynb --cells 10-30 --load s1 --save s2
  thêm --env KEY=VAL ... để đặt biến môi trường (vd DA2_CUT=2010-06-01); --sub "cũ=>mới" để thay chuỗi trong code trước khi chạy
Mặc định: DA2_XLSX=/home/claude/work/online_retail_II.xlsx, DA2_DATA=/home/claude/work, DA2_OUT=/home/claude/work/out/Data, DA2_FIG=.../out/Figures, DA2_TAB=.../out/Tables.
Mỗi ô in ra "[ô N xong Xs]". Dừng ngay ở ô lỗi (in traceback ngắn)."""
import sys, os, json, time, argparse, traceback, types
W = os.environ.get("DA2_WORK", "/home/claude/work")
ap = argparse.ArgumentParser()
ap.add_argument("nb"); ap.add_argument("--list", action="store_true"); ap.add_argument("--cells", default="")
ap.add_argument("--load"); ap.add_argument("--save"); ap.add_argument("--env", nargs="*", default=[]); ap.add_argument("--sub", nargs="*", default=[])
a = ap.parse_args()
nbp = a.nb if os.path.exists(a.nb) else os.path.join(W, a.nb)
nb = json.load(open(nbp, encoding="utf-8"))
cells = []
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code": continue
    s = "".join(c["source"]); s = "\n".join(l for l in s.split("\n") if not l.lstrip().startswith(("%", "!")))
    cells.append((i, s))
if a.list:
    for i, s in cells: print(i, "|", s.strip().split("\n")[0][:90], f"({len(s)} ký tự)")
    sys.exit()
os.environ.setdefault("DA2_DATA", W); os.environ.setdefault("DA2_OUT", W + "/out/Data")
os.environ.setdefault("DA2_XLSX", W + "/online_retail_II.xlsx"); os.environ.setdefault("DA2_FIG", W + "/out/Figures"); os.environ.setdefault("DA2_TAB", W + "/out/Tables")
for kv in a.env: k, v = kv.split("=", 1); os.environ[k] = v
os.makedirs(W + "/state", exist_ok=True); os.chdir(W)
import matplotlib; matplotlib.use("Agg")
import dill
g = {"__name__": "__main__"}
try:
    from IPython.display import display
except Exception:
    def display(x): print(x.head(15).to_string() if hasattr(x, "head") else x)
g["display"] = display
if a.load:
    g.update(dill.load(open(f"{W}/state/{a.load}.pkl", "rb")))
    for name, modname in g.pop("__modules__", {}).items():
        try: g[name] = __import__(modname, fromlist=["x"])
        except Exception: pass
    # dill khôi phục hàm với bản sao biến toàn cục riêng -> gắn lại hàm của notebook vào đúng không gian g (giống Jupyter)
    for k, v in list(g.items()):
        if isinstance(v, types.FunctionType) and v.__module__ == "__main__" and v.__globals__ is not g:
            nf = types.FunctionType(v.__code__, g, v.__name__, v.__defaults__, v.__closure__)
            nf.__kwdefaults__ = v.__kwdefaults__; nf.__dict__.update(v.__dict__); nf.__doc__ = v.__doc__; g[k] = nf
lo, hi = (a.cells.split("-") + [None])[:2] if a.cells else (None, None)
lo = int(lo) if lo else 0; hi = int(hi) if hi else (int(lo) if a.cells and "-" not in a.cells else 10**9)
t0 = time.time()
for i, s in cells:
    if i < lo or i > hi: continue
    for sub in a.sub:
        old, new = sub.split("=>", 1); s = s.replace(old, new)
    t = time.time()
    try: exec(compile(s, f"ô{i}", "exec"), g)
    except Exception:
        print(f"\n!!! LỖI ở ô {i}:"); print("".join(traceback.format_exc().splitlines(True)[-8:])); sys.exit(2)
    print(f"[ô {i} xong {time.time()-t:.1f}s]")
if a.save:
    mods = {k: v.__name__ for k, v in g.items() if isinstance(v, types.ModuleType)}
    keep = {}; skipped = []
    for k, v in g.items():
        if k.startswith("__") or isinstance(v, types.ModuleType) or k == "display": continue
        try: dill.dumps(v); keep[k] = v
        except Exception: skipped.append(k)
    keep["__modules__"] = mods
    dill.dump(keep, open(f"{W}/state/{a.save}.pkl", "wb"))
    print(f"Đã lưu trạng thái '{a.save}' ({len(keep)} biến; bỏ qua không lưu được: {skipped[:8]})")
print(f"Tổng {time.time()-t0:.0f}s")
