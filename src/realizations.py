"""Exhaustive labelled realization enumeration for a fixed degree sequence.
Each labelled simple graph arises exactly once: vertex i commits its residual
neighbours only among later vertices."""
import itertools, time
import networkx as nx
from .indices import alpha_leaf_decomposed

def enumerate_realizations(deg, cap=None, stop_at_alpha=None, tguard=None):
    """Returns (min_alpha_over_connected, n_connected, found_stop_alpha, capped)."""
    n = len(deg); best = [None]; cnt = [0]; found = [False]; capped = [False]
    t0 = time.time(); adj = [set() for _ in range(n)]
    def rec(i, res):
        if capped[0] or (stop_at_alpha is not None and found[0]): return
        if tguard and time.time() - t0 > tguard:
            capped[0] = True; return
        if i == n:
            if all(r == 0 for r in res):
                G = nx.Graph(); G.add_nodes_from(range(n))
                for u in range(n):
                    for v in adj[u]:
                        if v > u: G.add_edge(u, v)
                if nx.is_connected(G):
                    cnt[0] += 1
                    if cap and cnt[0] > cap:
                        capped[0] = True; return
                    a = alpha_leaf_decomposed(G)
                    if best[0] is None or a < best[0]: best[0] = a
                    if stop_at_alpha is not None and a == stop_at_alpha: found[0] = True
            return
        r = res[i]; pool = [j for j in range(i + 1, n) if res[j] > 0]
        if r > len(pool): return
        if r == 0:
            rec(i + 1, res); return
        for comb in itertools.combinations(pool, r):
            for j in comb: adj[i].add(j); adj[j].add(i); res[j] -= 1
            res[i] = 0
            rec(i + 1, res)
            res[i] = r
            for j in comb: adj[i].discard(j); adj[j].discard(i); res[j] += 1
    rec(0, list(deg))
    return best[0], cnt[0], found[0], capped[0]
