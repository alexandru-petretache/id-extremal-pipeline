"""Independence number and degree-based index utilities."""
import networkx as nx

def alpha_exact(G):
    """Independence number via maximum clique of the complement (exact)."""
    return max((len(c) for c in nx.find_cliques(nx.complement(G))), default=1)

def alpha_leaf_decomposed(G):
    """Exact alpha for connected graphs with >= 1 leaf, via alpha = L + alpha(G[F]),
    F = non-leaf vertices supporting no leaf. Falls back to alpha_exact if leafless.
    Justification: some maximum independent set contains every leaf (swap a support
    for its leaves without loss)."""
    deg = dict(G.degree())
    leaves = [v for v, d in deg.items() if d == 1]
    if not leaves:
        return alpha_exact(G)
    sup = {next(iter(G[l])) for l in leaves}
    F = [v for v in G if deg[v] > 1 and v not in sup]
    if not F:
        return len(leaves)
    return len(leaves) + alpha_exact(G.subgraph(F))

def validate_alpha_decomposition(trials=400, seed=7):
    """Cross-validate alpha_leaf_decomposed against alpha_exact on random leafy graphs."""
    import random
    rng = random.Random(seed); ok = 0
    for t in range(trials):
        n = rng.randint(7, 12); m = rng.randint(n - 1, n + 5)
        G = nx.gnm_random_graph(n, m, seed=t)
        if not nx.is_connected(G) or min(d for _, d in G.degree()) != 1:
            continue
        ok += 1
        assert alpha_leaf_decomposed(G) == alpha_exact(G), (t, sorted(G.edges()))
    return ok

def ID(degrees):
    from fractions import Fraction
    return Fraction(sum(Fraction(1, d) for d in degrees))

BATTERY = {
    'x^-1':   lambda x: 1 / x,
    'x^-2':   lambda x: x ** -2.0,
    'x^-0.5': lambda x: x ** -0.5,
    'x^2':    lambda x: float(x) ** 2,
    'x^3':    lambda x: float(x) ** 3,
    'x^1.5':  lambda x: x ** 1.5,
    'geo.53': lambda x: 0.53 ** x,
    'hand':   lambda x: {1: 10.0, 2: 5.0, 3: 2.0, 4: 1.5, 5: 1.2, 6: 1.0, 7: 0.9, 8: 0.85,
                         9: 0.825, 10: 0.8125, 11: 0.80625, 12: 0.803125, 13: 0.8015625,
                         14: 0.80078125}[x],
}

def H_f(f, degrees):
    return sum(f(d) for d in degrees)
