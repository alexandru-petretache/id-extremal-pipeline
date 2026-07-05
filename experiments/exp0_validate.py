"""Pre-flight validations: the alpha decomposition (random cross-check) and the two
enumerator implementations against ten known verdicts."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from src.indices import validate_alpha_decomposition
from src.factorized import exists_alpha_s
n = validate_alpha_decomposition()
print(f"alpha decomposition: validated on {n} random leafy connected graphs")
CHECKS = [((9,5,2,2,2,2,1,1,1,1), False), ((8,3,3,3,3,2,1,1,1,1), False),
          ((6,4,4,4,2,2,1,1,1,1), True), ((8,4,4,4,3,2,2,1,1,1,1,1), True),
          ((7,4,4,4,2,2,1,1,1,1,1), True), ((9,4,4,4,3,2,2,1,1,1,1,1,1), True),
          ((10,3,3,3,3,3,2,1,1,1,1,1), False), ((10,4,4,4,4,2,2,2,1,1,1,1,1,1), True),
          ((10,4,4,4,3,3,2,2,1,1,1,1,1,1), False), ((11,6,2,2,2,2,2,1,1,1,1,1), False)]
for ms, expect in CHECKS:
    f, cp = exists_alpha_s(ms); assert f == expect and not cp, ms
print(f"factorized enumerator: {len(CHECKS)}/{len(CHECKS)} known verdicts reproduced")
