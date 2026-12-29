"""Ternary contacts and the common score. Small exhaustive controls."""
from collections import Counter
from itertools import product
from math import comb
from supports import parity

counts = Counter()


def contacts():
    # Triangle with a three-vertex pendant path at vertices 0 and 1.
    edges = [(0,1),(1,2),(2,0),(0,3),(3,4),(4,5),(1,6),(6,7),(7,8)]
    inc = [sum(1 << j for j,e in enumerate(edges) if v in e) for v in range(9)]
    tuples = [[x for x in range(512) if x & mask == x] for mask in inc]

    def word(a,b):
        rows = []
        for v,dom in enumerate(tuples):
            vals = set()
            for z in dom:
                if v in (0,1):
                    bit = (z >> (3+3*v)) & 1
                    value = (a,b)[v]
                    ok = (value != -1 or bit == 0) and parity(z & 7) == (value == 1 and bit)
                else:
                    ok = parity(z) == int(v == 2)
                if ok:
                    vals.add(z)
            rows.append(vals)
        return rows

    for ab in product((-1,0,1),repeat=2):
        rows = word(*ab)
        for k,symbol in enumerate(ab):
            if symbol == -1:
                for bit in (0,1):
                    x = list(ab)
                    x[k] = bit
                    assert all(u <= v for u,v in zip(rows,word(*x)))
                    counts["inclusions"] += 1
        witnesses = set()
        defects = set()
        for x in range(512):
            par = [{parity(x & z) for z in row} for row in rows]
            if all(len(vals) == 1 for vals in par) and sum(next(iter(V)) for V in par)%2:
                witnesses.add(x)
            missing = [v for v in range(9) if (x & inc[v]) not in rows[v]]
            assert missing
            if len(missing) == 1:
                defects.add(missing[0])
            counts["vectors"] += 1
        expected = {7 + 56*i + 448*j for i,j in product((0,1),repeat=2)
                    if all(s in (-1,b) for s,b in zip(ab,(i,j)))}
        assert witnesses == expected
        assert {0,1,2} <= defects
        for v in (0,1):
            # All three equations of a tree force the contact to zero.
            branches = range(3+3*v,6+3*v)
            allowed = [x for x in range(512) if all(x & inc[i] in rows[i] for i in branches)]
            assert {x >> (3+3*v) & 1 for x in allowed} == {0}
        counts["words"] += 1


def paired_cells(remaining):
    if not remaining:
        yield []
        return
    v = min(remaining)
    for choice in [{v}] + [{v,u} for u in remaining-{v}]:
        for other in paired_cells(remaining-choice):
            yield [choice]+other


def trees():
    parts = list(paired_cells(set(range(6))))
    # Every labelled tree via its Pruefer code. Include noncontiguous cells.
    for code in product(range(6),repeat=4):
        live = set(range(6))
        edges = []
        for i,v in enumerate(code):
            u = min(live-set(code[i:]))
            edges.append({u,v})
            live.remove(u)
        edges.append(live)
        for p in parts:
            # Two cut edges can touch one vertex of the cell or opposite
            # ends of a retained edge in a connected two-site cell.
            assert any(sum(bool(e & C and e - C) for e in edges) >= 2
                       for part in p
                       for C in ([part] if len(part)==1 or part in edges else [{u} for u in part]))
            counts["partitions"] += 1


def hit():
    for q in range(1,33):
        for f in range((q+1)//2,q+1):
            for h in range(1,q+1):
                num = sum(comb(f,t)*comb(q-f,h-t)*(1 << (h-t))
                          for t in range(h+1))
                den = comb(q,h) * (1 << h)
                assert num * (4**h) <= den * (3**h)
                counts["probabilities"] += 1


def scores(m=9):
    # At rank j trial j keeps all fixed values and defaults open bits to 0.
    # Earlier it allows both on open bits, later its lists are empty.
    words = sorted(product((-1,0,1),repeat=m),key=lambda x:-x.count(-1))
    data = {}
    for x in words:
        d = x.count(-1)
        rank = m-d
        available = tuple(tuple(0 if rank>trial else
                                1 << bit if bit>=0 else
                                3 if rank<trial else 1 for bit in x)
                          for trial in range(m+1))
        assert all(available[rank])
        dep = [row.count(3) for row in available]
        S = 0
        for i,bit in enumerate(x):
            if bit == -1:
                continue
            old = x[:i]+(-1,)+x[i+1:]
            oldS,oldD,oldA = data[old]
            assert all(u & v == v for r,t in zip(oldA,available) for u,v in zip(r,t))
            S = max(S,oldS,max(oldS+a-b for a,b in zip(oldD,dep)))
            counts["score_steps"] += 1
        assert S == m*(m+1)//2 - d*(d+1)//2
        data[x] = S,dep,available
    counts["score_words"] = len(data)
    counts["score_range"] = max(item[0] for item in data.values())


if __name__ == "__main__":
    contacts()
    trees()
    hit()
    scores()
    print(dict(counts))
