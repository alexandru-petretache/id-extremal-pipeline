"""Independently verify the four certificates printed in the paper."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
import networkx as nx
from src.indices import alpha_exact
CERTS = [
 ("(a) D_2 at alpha=5", [(0,1),(0,2),(1,2),(0,3),(0,4),(3,4),(0,5),(0,6),(1,7),(2,8)], (6,3,3,2,2,1,1,1,1), 2, 5),
 ("(b) c=4 optimum",    [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(1,2),(1,3),(1,4),(2,3),(2,7),(3,8),(5,9)],
                        (6,4,4,4,2,2,1,1,1,1), 4, 5),
 ("(c) c=5 optimum",    [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8),(1,2),(1,3),(1,4),(2,3),(2,4),(3,9),(5,10),(6,11)],
                        (8,4,4,4,3,2,2,1,1,1,1,1), 5, 6),
 ("(d) c=7 optimum",    [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,9),(0,10),(1,2),(1,3),(1,4),(1,11),
                         (2,3),(2,4),(2,12),(3,4),(3,8),(4,8),(5,13),(6,14),(7,15)],
                        (9,5,5,5,5,2,2,2,2,1,1,1,1,1,1,1), 7, 8),
 ("(e) c=8 optimum",    [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8),(0,9),(0,10),(0,11),(0,12),
                         (1,2),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,13),(4,5),(6,14),(7,15),(8,16),(9,17)],
                        (12,5,5,4,4,4,2,2,2,2,1,1,1,1,1,1,1,1), 8, 9)]
for name, E, degs, c, a in CERTS:
    G = nx.Graph(E)
    got = tuple(sorted((d for _, d in G.degree()), reverse=True))
    cc = G.number_of_edges() - G.number_of_nodes() + 1
    assert got == degs and cc == c and nx.is_connected(G) and alpha_exact(G) == a, name
    print(f"{name}: degrees/cyclomatic/connectivity/alpha all verified (alpha={a}, c={c})")
