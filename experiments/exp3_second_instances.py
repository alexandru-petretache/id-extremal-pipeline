"""Table II rows c=4 (11,6) and c=5 (13,7): factorized full-band scans."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from fractions import Fraction
from src.candidates import defic1_multisets
from src.factorized import exists_alpha_s
for (n, c, s) in [(11, 4, 6), (13, 5, 7)]:
    cands = sorted(((sum(Fraction(1, d) for d in ms), ms) for ms in defic1_multisets(n, c, s)), reverse=True)
    excl = 0
    for idv, ms in cands:
        f, cp = exists_alpha_s(ms); assert not cp
        if f:
            print(f"c={c} ({n},{s}): OPTIMUM {ms} ID={idv} ({excl} of {len(cands)} excluded above)")
            break
        excl += 1
