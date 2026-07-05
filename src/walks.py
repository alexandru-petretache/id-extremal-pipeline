"""Double-edge-swap walk estimators for min alpha over realizations of a degree sequence.
Validated against exhaustive ground truth before any open-range use (see experiments)."""
import itertools, random
import networkx as nx
from .indices import alpha_exact

def first_realization(deg):
    n = len(deg); adj = [set() for _ in range(n)]; out = [None]
    def rec(i, res):
        if out[0] is not None: return
        if i == n:
            if all(r == 0 for r in res):
                G = nx.Graph(); G.add_nodes_from(range(n))
                for u in range(n):
                    for v in adj[u]:
                        if v > u: G.add_edge(u, v)
                if nx.is_connected(G): out[0] = G
            return
        r = res[i]; pool = [j for j in range(i + 1, n) if res[j] > 0]
        if r > len(pool): return
        if r == 0:
            rec(i + 1, res); return
        for comb in itertools.combinations(pool, r):
            for j in comb: adj[i].add(j); adj[j].add(i); res[j] -= 1
            res[i] = 0; rec(i + 1, res); res[i] = r
            for j in comb: adj[i].discard(j); adj[j].discard(i); res[j] += 1
            if out[0] is not None: return
    rec(0, list(deg)); return out[0]

def walk_min_alpha(deg, steps, seed, guided=False):
    """Unbiased (or alpha-guided, hypothesis-generation only) double-edge-swap walk;
    returns min alpha observed over connected realizations."""
    rng = random.Random(seed); G = first_realization(deg).copy()
    best = alpha_exact(G); cur = best
    for _ in range(steps):
        (a, b), (c, d) = rng.sample(list(G.edges()), 2)
        if len({a, b, c, d}) < 4: continue
        if rng.random() < 0.5: p1, p2 = (a, c), (b, d)
        else: p1, p2 = (a, d), (b, c)
        if G.has_edge(*p1) or G.has_edge(*p2): continue
        G.remove_edge(a, b); G.remove_edge(c, d); G.add_edge(*p1); G.add_edge(*p2)
        if not nx.is_connected(G):
            G.remove_edge(*p1); G.remove_edge(*p2); G.add_edge(a, b); G.add_edge(c, d); continue
        na = alpha_exact(G)
        if guided and na > cur:
            G.remove_edge(*p1); G.remove_edge(*p2); G.add_edge(a, b); G.add_edge(c, d); continue
        cur = na; best = min(best, na)
    return best
