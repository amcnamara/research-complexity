"""Finite checks of the layer charge and record. Uses prescribed witnesses only."""

from collections import Counter, defaultdict, deque
from itertools import combinations_with_replacement, product
from math import log2


def check_tables(limit=9):
    # All multiplicity tables between the three zones of one residual block.
    # Equal row and column sums allow two witnesses on the same shore sets.
    checked = reverse = tight = 0
    for size in range(1, limit + 1):
        bucket = defaultdict(lambda: [[], []])
        for entries in combinations_with_replacement(range(9), size):
            a, b, c, d, e, f, g, j, k = map(entries.count, range(9))
            if f and c:
                continue
            rows = a+b+c, d+e+f, g+j+k
            cols = a+d+g, b+e+j, c+f+k
            if cols[2] <= rows[2]:
                continue
            # zone 0 is front, 1 back, 2 outside. Only front or only
            # back has outgoing edges, depending on the word.
            bucket[rows, cols][int(bool(f))].append((b-d, b+d, g, j))
        for (rows, cols), (xs, ys) in bucket.items():
            delta = cols[2] - rows[2]
            for (px, qx, _, rx), (py, qy, ry, _) in product(xs, ys):
                cap = max(qx, qy)
                assert 0 < delta + rx + ry == py - px <= 2 * cap
                checked += 1
                reverse += bool(rx + ry)
                tight += py - px == 2 * cap
    assert reverse and tight
    print("paired tables, reverse, tight", checked, reverse, tight)


def build(m, p):
    # Group i has two parallel tests on alternating cycles. Their Hall
    # intervals each have one more left vertex. A third four-cycle has
    # just one right vertex inside. Bridge that vertex to a midpoint.
    assert p >= 8 and p % 2 == 0
    V = set()
    edges = set()
    marks = {}
    groups = []
    cuts = []
    aux = {}
    options = {}
    for i in range(m):
        start = len(V)
        hall = set()
        for k in range(2):
            base = len(V)
            n = 4*p + 2
            V.update(range(base, base+n))
            hall.update(range(base, base+2*p+1))
            for j in range(n):
                u, v = base+j, base+(j+1) % n
                edge = (v, u) if j % 2 else (u, v)
                edges.add(edge)
                options[edge] = i, j % 2
                if j in (2*p, n-1):
                    marks[edge] = i, j % 2
        base = len(V)
        V.update(range(base, base+4))
        hall.add(base+1)
        for j in range(4):
            u, v = base+j, base+(j+1) % 4
            edge = (v, u) if j % 2 else (u, v)
            edges.add(edge)
            aux[edge] = i, j % 2
        edges.add((start+p, base+1))
        groups.append(set(range(start, len(V))))
        cuts.append(hall)
    # Alternate which orientation of a small Hall side is used.
    for i in range(1, m, 2):
        cuts[i].update(V - groups[i])
    # Force an initial double-large split when running the smaller threshold.
    cuts[0].update(groups[1])
    for i, S in enumerate(cuts):
        assert sum(1-2*(v%2) for v in S) == 1
        assert all(marks[u, v][0] == i for u, v in edges if u in S and v not in S)
    adj = defaultdict(set)
    for u, v in edges:
        assert u % 2 == 0 and v % 2
        adj[u].add(v)
        adj[v].add(u)
    assert max(map(len, adj.values())) == 3
    witnesses = {}
    for w in product(range(2), repeat=m):
        M = {e for e, (i, b) in options.items() if w[i] == b}
        M.update(e for e, (i, b) in aux.items() if w[i] ^ w[(i+2) % m] == b)
        assert len(M)*2 == len(V) == len(set().union(*M))
        assert all(w[marks[e][0]] == marks[e][1] for e in M & marks.keys())
        assert len(M & marks.keys()) == 2*m
        witnesses[w] = M
    distances = []
    for i in range(m):
        first, last = ({v for e, key in marks.items() if key == (i, b) for v in e}
                       for b in range(2))
        q = deque(first)
        d = dict.fromkeys(first, 0)
        while q:
            v = q.popleft()
            for u in adj[v]:
                if u not in d:
                    d[u] = d[v] + 1
                    q.append(u)
        assert min(d[v] for v in last) == 2*p
        distances.append({v: min(d.get(v, 2*p), 2*p) for v in V})
    return V, edges, adj, cuts, distances, witnesses


def split(parts, cuts, threshold):
    for U in cuts:
        out = []
        for B in parts:
            if min(len(B & U), len(B - U)) >= threshold:
                out.extend((B & U, B - U))
            else:
                out.append(B)
        parts = out
    return parts


def pieces(A, adj, D, rate):
    rest = A.copy()
    while rest:
        ball = {min(rest)}
        for _ in range(D//4):
            add = (set().union(*(adj[v] for v in ball)) & rest) - ball
            if len(add) <= rate * len(ball):
                break
            ball |= add
        else:
            raise AssertionError("no slow step")
        yield ball
        rest -= ball


def audit(m, p, threshold):
    V, edges, adj, cuts, dist, M = build(m, p)
    initial = split([V], cuts, threshold)
    D = 2*p
    assert D >= 8*log2(threshold)
    rate = 16*log2(threshold)/D
    counts = Counter()

    def read(oracle, collect):
        live = initial[:]
        record = set()
        asked = set()
        words = list(M)
        trace = []

        def query(Q):
            nonlocal words
            assert not Q & asked
            asked.update(Q)
            answer = oracle & Q
            words = [w for w in words if M[w] & Q == answer]
            assert words
            record.update(answer)
            trace.append((frozenset(Q), frozenset(answer)))
            return answer

        which = {v: j for j, B in enumerate(live) for v in B}
        query({e for e in edges if which[e[0]] != which[e[1]]})
        while len(words) > 1:
            i = next(j for j in range(m) if len({w[j] for w in words}) > 1)
            U = cuts[i]
            deleted = set().union(*record)
            for idx, block in enumerate(live):
                B = block - deleted
                if sum(1-2*(v%2) for v in B & U) > 0:
                    break
            else:
                raise AssertionError("lost positive live block")
            flip = len(B & U) > len(B - U)
            S = B - U if flip else B & U
            assert 0 < len(S) < threshold
            d = dist[i]
            for j in range(D//4):
                k, l = D//2-j-1, D//2+j
                A = {v for v in S if k < d[v] <= l}
                if sum(d[v] in (k, l+1) for v in S) <= rate*len(A):
                    break
            else:
                raise AssertionError("no band")
            assert A
            P = list(pieces(A, adj, D, rate))
            index = {v: j for j, part in enumerate(P) for v in part}
            Q = {(u, v) for u, v in edges if u in B and v in B and
                 index.get(u) != index.get(v)}
            used = query(Q)
            two = sum(u in S and v in S and ((u in A) != (v in A))
                      for u, v in edges)
            entering = [(u, v) for u, v in used if (u in A and v not in S)
                        or (v in A and u not in S)]
            assert all((u in A) == flip for u, _ in entering)
            assert len(entering) <= 2*two
            assert len(used) <= 12*rate*len(A)
            live[idx] = block - A
            if collect:
                counts["bands"] += 1
                counts["reversed"] += flip
                counts["entrances"] += len(entering)
        return words[0], record, trace

    seen = set()
    for w, witness in M.items():
        v, answers, trace = read(witness, True)
        assert v == w and frozenset(answers) not in seen
        seen.add(frozenset(answers))
        assert read(answers, False) == (v, answers, trace)
    assert counts["entrances"] and counts["reversed"]
    print("threshold, initial blocks, unique words, counts",
          threshold, len(initial), len(seen), dict(counts))


if __name__ == "__main__":
    check_tables()
    for cutoff in (6*64, 1 << 15):
        audit(5, 64, cutoff)
