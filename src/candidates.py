"""Deficiency-one candidate degree multisets."""
def defic1_multisets(n, c, s):
    """All degree multisets of connected c-cyclic graphs on n vertices with
    independence number target s and exactly L = s-1 leaves (deficiency one):
    non-leaf degrees exceed 2 by a total of s + 2c - 3."""
    L = s - 1; k = n - L
    exc = 2 * (n - 1 + c) - L - 2 * k
    out = set()
    def parts(rem, mx, cur):
        if len(cur) > k: return
        if rem == 0:
            degs = sorted([2 + e for e in cur] + [2] * (k - len(cur)) + [1] * L, reverse=True)
            if degs[0] <= n - 1:
                out.add(tuple(degs))
            return
        for e in range(min(rem, mx), 0, -1):
            parts(rem - e, e, cur + [e])
    parts(exc, exc, [])
    return out
