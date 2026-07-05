"""Table I walk columns: reduced replication, unbiased vs alpha-guided walks vs
exhaustive ground truth. Full: 6 seeds x 4000 steps; --quick: 2 x 1500."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from src.walks import walk_min_alpha
seeds, steps = (2, 1500) if '--quick' in sys.argv else (6, 4000)
CASES = [("D_2 (9,5)",  (6,3,3,2,2,1,1,1,1), 5), ("D_3 (11,5)", (7,3,3,3,2,2,2,1,1,1,1), 5),
         ("D_4 (10,5)", (8,3,3,3,3,2,1,1,1,1), 6), ("D_5 (12,6)", (10,3,3,3,3,3,2,1,1,1,1,1), 7)]
print(f"replication: {seeds} seeds x {steps} steps")
for name, deg, truth in CASES:
    ub = sorted({walk_min_alpha(deg, steps, s) for s in range(seeds)})
    gd = sorted({walk_min_alpha(deg, steps, 100 + s, guided=True) for s in range(seeds)})
    print(f" {name}: truth={truth} unbiased={ub} guided={gd}")
