"""Resumable c=9 (20,10) frontier scan (open). Usage: python exp8_c9_frontier.py [seconds]"""
import sys, time, json, os; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from fractions import Fraction
from src.candidates import defic1_multisets
from src.factorized import exists_alpha_s
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 60
STATE = "c9_state.json"
cands = sorted(((float(sum(Fraction(1,d) for d in ms)), ms) for ms in defic1_multisets(20, 9, 10)), reverse=True)
st = json.load(open(STATE)) if os.path.exists(STATE) else {"done": {}, "opt": None}
t0 = time.time()
for idv, ms in cands:
    if st["opt"] or time.time() - t0 > budget: break
    if str(ms) in st["done"]: continue
    f, cp = exists_alpha_s(ms, tguard=90)
    st["done"][str(ms)] = {"ID": idv, "found": f, "capped": cp}
    if f and not cp: st["opt"] = str(ms)
    json.dump(st, open(STATE, "w"))
excl = sum(1 for v in st["done"].values() if not v["found"] and not v.get("capped"))
print(f"c=9 (20,10): {excl} of {len(cands)} leading multisets exhaustively excluded; optimum: {st['opt']}")
