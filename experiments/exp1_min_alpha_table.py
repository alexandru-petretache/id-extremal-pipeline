"""Table I: exhaustive minimum alpha over all connected realizations of D_2..D_5."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from src.realizations import enumerate_realizations
CASES = [("D_2 (9,5)",  (6,3,3,2,2,1,1,1,1), 5),
         ("D_3 (11,5)", (7,3,3,3,2,2,2,1,1,1,1), 5),
         ("D_4 (10,5)", (8,3,3,3,3,2,1,1,1,1), 5),
         ("D_5 (12,6)", (10,3,3,3,3,3,2,1,1,1,1,1), 6)]
for name, deg, s in CASES:
    ma, cnt, _, cp = enumerate_realizations(deg)
    assert not cp
    print(f"{name}: min-alpha={ma} (target s={s}; realizable at s: {ma==s}); connected realizations={cnt}")
