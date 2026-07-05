"""Table II rows c=6 (14,7), c=7 (16,8), c=8 (18,9), including the two out-of-sample
falsification checks (F_6 prediction; block-parity c=7 prediction). The c=8 row had no
public prediction --- by then we had stopped guessing."""
import sys, time; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from fractions import Fraction
from src.candidates import defic1_multisets
from src.factorized import exists_alpha_s
PRED = {6: (10,4,4,4,3,3,2,2,1,1,1,1,1,1), 7: (12,4,4,4,4,3,2,2,2,1,1,1,1,1,1,1)}
for (n, c, s) in [(14, 6, 7), (16, 7, 8), (18, 8, 9)]:
    t0 = time.time()
    cands = sorted(((sum(Fraction(1, d) for d in ms), ms) for ms in defic1_multisets(n, c, s)), reverse=True)
    excl = 0
    for idv, ms in cands:
        f, cp = exists_alpha_s(ms, tguard=150); assert not cp
        if f:
            print(f"c={c} ({n},{s}): OPTIMUM {ms} ID={idv} ({excl} of {len(cands)} excluded; {time.time()-t0:.0f}s)")
            if c in PRED:
                print(f"   conjectured {PRED[c]}: FALSIFIED" if ms != PRED[c] else "   prediction CONFIRMED")
            break
        excl += 1
