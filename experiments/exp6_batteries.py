"""Case study III batteries: bicyclic (exact) and tricyclic (WL-assisted) trichotomy
checks at n in {9,10} over the 8-function battery, plus deficiency-two regime checks."""
import sys, math; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from src.classes import class_pairs
from src.indices import BATTERY, H_f
A2 = lambda n,s: tuple(sorted([s,4,3,3]+[2]*(n-s-4)+[1]*s, reverse=True))
D2 = lambda n,s: tuple(sorted([s+1,3,3]+[2]*(n-s-2)+[1]*(s-1), reverse=True))
B2 = lambda n,s: tuple(sorted([s+2]+[2]*(n-s+1)+[1]*(s-2), reverse=True))
A3 = lambda n,s: tuple(sorted([s,4,4,4]+[2]*(n-s-4)+[1]*s, reverse=True))
D3 = lambda n,s: tuple(sorted([s+2,3,3,3]+[2]*(n-s-3)+[1]*(s-1), reverse=True))
B3 = lambda n,s: tuple(sorted([s+3]+[2]*(n-s+2)+[1]*(s-3), reverse=True))
tot = bad = 0
for c, ns, exact, cands in [(2, [9,10], True, (A2,D2,B2)), (3, [9,10], False, (A3,D3,B3))]:
    for n in ns:
        P = class_pairs(n, c, exact=exact); by = {}
        for ms, a in P: by.setdefault(a, set()).add(ms)
        for name, f in BATTERY.items():
            for s in range(math.ceil(n/2), n-3):
                if s not in by: continue
                mx = max(H_f(f, m) for m in by[s])
                arg = {m for m in by[s] if abs(H_f(f, m) - mx) < 1e-9}
                CV = [(H_f(f, C(n, s)), C(n, s)) for C in cands]
                pm = max(v for v, _ in CV); pred = {m for v, m in CV if abs(v - pm) < 1e-9}
                tot += 1; bad += (arg != pred)
print(f"trichotomy batteries: {tot} (n,s,f) cases, {bad} mismatches")
P = class_pairs(9, 3, exact=True); by = {}
for ms, a in P: by.setdefault(a, set()).add(ms)
viol = npairs = 0
for s in range(5, 7):
    for ms in by.get(s, ()):
        if sum(1 for d in ms if d == 1) != s - 2: continue
        npairs += 1
        exc = sorted((d - 2 for d in ms if d >= 3), reverse=True)
        ok = len(exc) >= 3 and exc[0] <= s and exc[0] + exc[1] <= s + 1
        viol += (not ok)
print(f"deficiency-2 checks (n=9 exact): {npairs} regime multisets, {viol} violations")
