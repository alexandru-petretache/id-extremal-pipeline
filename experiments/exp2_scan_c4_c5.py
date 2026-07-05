"""Tables II (rows c=4 (10,5), c=5 (12,6)), the complete c=4 exclusion list, and the
c=5 strata: full-band scans with exhaustive labelled realization checks."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from fractions import Fraction
from src.candidates import defic1_multisets
from src.realizations import enumerate_realizations
for (n, c, s) in [(10, 4, 5), (12, 5, 6)]:
    cands = sorted(((sum(Fraction(1, d) for d in ms), ms) for ms in defic1_multisets(n, c, s)), reverse=True)
    print(f"--- c={c}, (n,s)=({n},{s}): {len(cands)} deficiency-one multisets ---")
    excl = 0
    for idv, ms in cands:
        ma, cnt, found, cp = enumerate_realizations(ms, stop_at_alpha=s)
        assert not cp
        if found:
            print(f"OPTIMUM: {ms}  ID={idv}  ({excl} excluded above)")
            break
        k = sum(1 for d in ms if d >= 3)
        print(f"  excluded: {ms} ID={float(idv):.4f} min-alpha={ma} realizations={cnt} branches={k}")
        excl += 1
