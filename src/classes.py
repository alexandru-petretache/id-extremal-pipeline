"""Exhaustive enumeration of connected c-cyclic classes as spanning trees + c extra edges.
Completeness: every connected (n, n-1+c)-graph contains a spanning tree, so iterating the
nonisomorphic trees and all c-subsets of non-edges covers every isomorphism class."""
import itertools
import networkx as nx
from .indices import alpha_exact

def class_pairs(n, c, exact=True):
    """Set of (degree multiset, alpha) pairs over connected c-cyclic graphs of order n.
    exact=True: no dedup needed for this quotient (value layer). exact=False: WL-assisted
    dedup of (multiset, WL-hash) keys to cut alpha computations; approximation tier,
    report as WL-assisted."""
    seen = set(); out = set()
    for T in nx.nonisomorphic_trees(n):
        ne = [(u, v) for u, v in itertools.combinations(range(n), 2) if not T.has_edge(u, v)]
        for extra in itertools.combinations(ne, c):
            G = T.copy(); G.add_edges_from(extra)
            ms = tuple(sorted((d for _, d in G.degree()), reverse=True))
            if exact:
                out.add((ms, alpha_exact(G)))
            else:
                key = (ms, nx.weisfeiler_lehman_graph_hash(G, iterations=3))
                if key in seen: continue
                seen.add(key); out.add((ms, alpha_exact(G)))
    return out
