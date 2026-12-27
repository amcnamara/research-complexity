"""Rebuild balls, attach punctured cubes and test sparse starts. NetworkX 3.5."""
from collections import Counter
from itertools import product
import networkx as nx


def check(G):
    assert not G.is_directed() and not G.is_multigraph()
    assert not nx.number_of_selfloops(G)
    assert set(dict(G.degree()).values()) == {3}
    assert nx.is_connected(G) and nx.is_bipartite(G)
    ok, emb = nx.check_planarity(G)
    assert ok
    return emb


def cube():
    return nx.Graph((a, a ^ bit) for a in range(8) for bit in (1, 2, 4))


def pad(n):
    if n % 4 == 0:
        return nx.circular_ladder_graph(n//2)
    assert n >= 14 and n % 4 == 2
    P = nx.circular_ladder_graph((n-6)//2)
    G = nx.compose(cube(), nx.relabel_nodes(P, lambda v: 8+v))
    pairs = list(zip(G[0], G[8]))
    G.remove_nodes_from([0, 8])
    G.add_edges_from(pairs)
    return G


def cap(G, emb, z, r, counts):
    inner = set(nx.single_source_shortest_path_length(G, z, cutoff=r))
    if inner == set(G):
        return None
    H = G.subgraph(inner).copy()
    arcs = {(a, b) for a in inner for b in G[a] if b in inner}
    ports = []
    # Follow the rotation of each face in the restricted drawing. Record
    # every omitted incidence, including multiple ends at one vertex.
    while arcs:
        start = edge = min(arcs)
        face = []
        while True:
            arcs.remove(edge)
            a, b = edge
            row = list(emb.neighbors_cw_order(b))
            i = row.index(a)
            while True:
                i = (i+1) % len(row)
                if row[i] in inner:
                    break
                face.append(b)
            edge = (b, row[i])
            if edge == start:
                break
        assert len(face) % 3 == 0
        if face:
            ports.append(face)
    assert sum(map(len, ports)) == nx.cut_size(G, inner)
    counts["several faces"] += int(len(ports) > 1)
    nxt = max(inner)+1
    for face in ports:
        for i in range(0, len(face), 3):
            triple = face[i:i+3]
            counts["triples"] += 1
            counts["repeated end"] += int(len(set(triple)) < 3)
            H.add_edges_from((nxt+a, nxt+b) for a,b in cube().edges if a and b)
            H.add_edges_from(zip(triple, [nxt+1, nxt+2, nxt+4]))
            handle = (nxt+1, nxt+3)
            nxt += 8
    check(H)
    assert len(H) <= 8*len(inner)
    assert set(H)-inner and not (set(handle) & inner)
    assert set(nx.single_source_shortest_path_length(H,z,cutoff=r)) == inner
    assert nx.utils.graphs_equal(H.subgraph(inner), G.subgraph(inner))
    return H, handle


def splice(A, edge, B, other):
    offset = max(A)+1
    C = nx.compose(A, nx.relabel_nodes(B, lambda v: v+offset))
    x,y = edge
    u,v = (offset+k for k in other)
    C.remove_edges_from([(x,y),(u,v)])
    C.add_edges_from([(x,u),(y,v)])
    check(C)
    assert len(C) == len(A)+len(B)
    return C, (x,u), offset


def types(G, z, H, w, rank):
    # Refine two structures simultaneously by unary color and the sets
    # of types attainable by a neighbor and by a distinct nonneighbor.
    games = [(G,z),(H,w)]
    col = [{v:int(v==x) for v in g} for g,x in games]
    for _ in range(rank):
        code = {}
        new = []
        for (g,_), cs in zip(games,col):
            freq = Counter(cs.values())
            table = {}
            for a in g:
                near = Counter(cs[b] for b in g[a])
                used = near.copy()
                used[cs[a]] += 1
                key = (cs[a], frozenset(near), frozenset(freq-used))
                table[a] = code.setdefault(key,len(code))
            new.append(table)
        col = new
    assert col[0][z] == col[1][w]


def ring(j):
    G = nx.Graph()
    for i in range(j):
        block = cube()
        block.remove_edge(0,1)
        G = nx.compose(G,nx.relabel_nodes(block,lambda v: 8*i+v))
        G.add_edge(8*i+1,8*(i+1))
    P = nx.circular_ladder_graph(6)
    P.remove_edge(0,6)
    G = nx.compose(G,nx.relabel_nodes(P,lambda v:8*j+v))
    G.add_edge(8*j+6,0)
    return G


def transition(G, edge):
    p,z = edge
    A = set(G[z])-{p}
    T = {b for a in A for b in G[a]}-{z}
    U = {b for a in T for b in G[a]}-A
    options = [w for w in U if set(G[w])-T]
    if len(options) != 1:
        return None
    w, = options
    final = set(G[w])-T
    if len(final) == 1:
        return (w, next(iter(final)))
    return None


def trace(G,z,k):
    D = nx.single_source_shortest_path_length(G,z,cutoff=4)
    stopped = {a for a in D if D[a] == 3 and all(D[b] != 4 for b in G[a])}
    candidates = [p for p in G[z] if not any(
        D[x]==2 and set(G[x]) & stopped for x in G[p])]
    if len(candidates) != 1:
        return []
    p, = candidates
    if transition(G,(z,p)) is not None:
        return []
    edges = [(p,z)]
    for _ in range(k-1):
        nxt = transition(G,edges[-1])
        if nxt is None or transition(G,nxt[::-1]) != edges[-1][::-1]:
            return []
        edges.append(nxt)
    return edges


def main():
    counts = Counter()
    for n in [8]+list(range(12,102,2)):
        G = pad(n)
        check(G)
        assert n == len(G)
    assert Counter(nx.eccentricity(pad(14)).values()) == {4:12,5:2}
    # Remove a two-factor from the complete 5-by-5 bipartite graph.
    for parts in ([5],[2,3]):
        G = nx.complete_bipartite_graph(5,5)
        a = 0
        for h in parts:
            for i in range(h):
                G.remove_edge(a+i,5+a+i)
                G.remove_edge(a+i,5+a+((i+1)%h))
            a += h
        assert not nx.is_planar(G)
    graphs = [pad(n) for n in (8,12,14,18,20,26,32)] + [ring(8),ring(10)]
    for G in graphs:
        emb = check(G)
        for z in list(G)[:12]:
            for r in range(1,5):
                completed = cap(G,emb,z,r,counts)
                if completed is None:
                    continue
                H, edge = completed
                K, new, shift = splice(H,edge,H,edge)
                P = pad(14)
                K, _, _ = splice(K,new,P,next(iter(P.edges)))
                inside = set(nx.single_source_shortest_path_length(G,z,cutoff=r))
                for ofs in (0, shift):
                    now = set(nx.single_source_shortest_path_length(K,z+ofs,cutoff=r))
                    assert now == {x+ofs for x in inside}
                    assert nx.utils.graphs_equal(
                        K.subgraph(now), nx.relabel_nodes(G.subgraph(inside),lambda v:v+ofs))
                counts["completed and joined"] += 1
                if len(G)-len(nx.single_source_shortest_path_length(G,z,cutoff=r-1)) >= 5:
                    for w in (z,z+shift):
                        types(G,z,K,w,r-1)
                        counts["types"] += 1
    for j in range(8,21):
        G = ring(j)
        check(G)
        for k in (8,j,j+1,j+2):
            seen = set()
            for z in G:
                path = trace(G,z,k)
                if z == 0 and j >= k:
                    assert path
                if path:
                    assert len(set(path)) == k and not seen.intersection(path)
                    seen.update(path)
                    counts["sparse starts"] += 1
                counts["tested starts"] += 1
            assert len(seen) <= 3*len(G)
    for e,s in product(range(18), repeat=2):
        n = (1 << (e+1))*(2*s+1)
        assert ((n & -n).bit_length()-2, (n >> (e+1))//2) == (e,s)
        threshold = (n+e+1)//(e+2)
        assert 3*n//(4*(e+2)) < threshold
        counts["spike pairs"] += 1
    print(dict(counts))


if __name__ == "__main__":
    main()
