"""Leaf-factorized exhaustive realizability test for the deficiency-one regime.

alpha(G) = L + alpha(G[F]) for connected G with L >= 1 leaves, where F is the set of
non-leaf vertices supporting no leaf; hence alpha = L+1 holds iff F is a nonempty clique.
Leaves are interchangeable, so it suffices to enumerate leaf-count distributions onto the
k non-leaf vertices and, per distribution, the labelled internal graphs with residual
degrees, pruning branches in which two finalized F-vertices are non-adjacent."""
import itertools, time
import networkx as nx
from .indices import alpha_exact

def exists_alpha_s(deg, tguard=None):
    """deg desc-sorted with L entries equal 1. Returns (found, capped): found=True iff some
    connected realization has alpha == L+1."""
    L = sum(1 for d in deg if d == 1); nl = [d for d in deg if d > 1]; k = len(nl)
    t0 = time.time(); found = [False]; capped = [False]
    seen = set()
    def try_internal(idg, F):
        # canonical key: equal-degree slots are interchangeable, so key by the
        # multiset of (residual degree, F-membership) pairs
        key = tuple(sorted((idg[i], i in set(F)) for i in range(len(idg))))
        if key in seen: return
        seen.add(key)
        # F-clique feasibility: every F-vertex needs internal degree >= |F|-1
        if any(idg[f] < len(F) - 1 for f in F): return
        m = len(idg); adj = [set() for _ in range(m)]; Fs = set(F)
        def ok(i):
            fv = [u for u in range(i + 1) if u in Fs]
            return all(fv[b] in adj[fv[a]] for a in range(len(fv)) for b in range(a + 1, len(fv)))
        def rec(i, res):
            if found[0] or capped[0]: return
            if tguard and time.time() - t0 > tguard:
                capped[0] = True; return
            if i == m:
                if all(r == 0 for r in res):
                    G = nx.Graph(); G.add_nodes_from(range(m))
                    for u in range(m):
                        for v in adj[u]:
                            if v > u: G.add_edge(u, v)
                    if nx.is_connected(G): found[0] = True
                return
            r = res[i]; pool = [j for j in range(i + 1, m) if res[j] > 0]
            if r > len(pool): return
            if r == 0:
                if ok(i): rec(i + 1, res)
                return
            for comb in itertools.combinations(pool, r):
                for j in comb: adj[i].add(j); adj[j].add(i); res[j] -= 1
                res[i] = 0
                if ok(i): rec(i + 1, res)
                res[i] = r
                for j in comb: adj[i].discard(j); adj[j].discard(i); res[j] += 1
                if found[0] or capped[0]: return
        rec(0, list(idg))
    def distr(u, rem, l):
        if found[0] or capped[0]: return
        if tguard and time.time() - t0 > tguard:
            capped[0] = True; return
        if u == k:
            if rem == 0:
                F = [i for i in range(k) if l[i] == 0]
                if F: try_internal([nl[i] - l[i] for i in range(k)], F)
            return
        lo = max(0, rem - sum(nl[v] - 1 for v in range(u + 1, k)))
        for lu in range(min(rem, nl[u] - 1), lo - 1, -1):
            distr(u + 1, rem - lu, l + [lu])
    distr(0, L, [])
    return found[0], capped[0]

def certificate(deg, s):
    """Return one connected realization of deg with alpha == s (deficiency one), as a graph,
    verified with the direct alpha computation; None if none exists."""
    L = sum(1 for d in deg if d == 1); nl = [d for d in deg if d > 1]; k = len(nl)
    out = [None]
    def try_internal(idg, F, l):
        m = len(idg); adj = [set() for _ in range(m)]; Fs = set(F)
        def ok(i):
            fv = [u for u in range(i + 1) if u in Fs]
            return all(fv[b] in adj[fv[a]] for a in range(len(fv)) for b in range(a + 1, len(fv)))
        def rec(i, res):
            if out[0] is not None: return
            if i == m:
                if all(r == 0 for r in res):
                    G = nx.Graph(); G.add_nodes_from(range(m))
                    for u in range(m):
                        for v in adj[u]:
                            if v > u: G.add_edge(u, v)
                    if nx.is_connected(G):
                        H = G.copy(); nxt = m
                        for u in range(m):
                            for _ in range(l[u]): H.add_edge(u, nxt); nxt += 1
                        if alpha_exact(H) == s: out[0] = H
                return
            r = res[i]; pool = [j for j in range(i + 1, m) if res[j] > 0]
            if r > len(pool): return
            if r == 0:
                if ok(i): rec(i + 1, res)
                return
            for comb in itertools.combinations(pool, r):
                for j in comb: adj[i].add(j); adj[j].add(i); res[j] -= 1
                res[i] = 0
                if ok(i): rec(i + 1, res)
                res[i] = r
                for j in comb: adj[i].discard(j); adj[j].discard(i); res[j] += 1
                if out[0] is not None: return
        rec(0, list(idg))
    def distr(u, rem, l):
        if out[0] is not None: return
        if u == k:
            if rem == 0:
                F = [i for i in range(k) if l[i] == 0]
                if F: try_internal([nl[i] - l[i] for i in range(k)], F, l)
            return
        lo = max(0, rem - sum(nl[v] - 1 for v in range(u + 1, k)))
        for lu in range(min(rem, nl[u] - 1), lo - 1, -1):
            distr(u + 1, rem - lu, l + [lu])
    distr(0, L, [])
    return out[0]
