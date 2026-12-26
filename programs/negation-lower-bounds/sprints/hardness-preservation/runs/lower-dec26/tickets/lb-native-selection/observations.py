"""Small incidence and transcript checks for probes.md."""

from collections import Counter
from itertools import combinations, permutations
from math import comb


def spare():
    # Selector construction at t=2 in checks.py. Two transcripts of
    # at most three names fix a pattern on at most six vertices.
    k, h, f = 48, 6, 12
    m = k+h-f
    # At t=2 eight ports have degree two and four interior vertices degree two.
    fixed = comb(k-h-1,2)+(k-h-1)*(f+1)+comb(f,2)-12
    a0, span = 7*k*k//10, 83
    cycle = [x for pair in zip(range(6), range(6,12)) for x in pair]+list(range(12,m))
    must = {tuple(sorted(edge)) for edge in zip(cycle, cycle[1:]+cycle[:1])}
    assert len(must) == m and len(set(cycle)) == m and m < k
    seen = list(combinations(range(6),2))
    assert not must.intersection(seen)
    free = sorted(set(combinations(range(m),2)) - must - set(seen))
    for pattern in range(1<<len(seen)):
        ones = {edge for i, edge in enumerate(seen) if pattern>>i & 1}
        count = a0-fixed-len(must)-len(ones)
        assert 0 <= count and count+span+f <= len(free)
        start = must | ones | set(free[:count])
        end = start | set(free[count:count+span])
        assert start.intersection(seen) == end.intersection(seen) == ones
        assert fixed+len(start) == a0 and fixed+len(end) == a0+span
    print("six-name patterns and complete pin intervals", 1<<len(seen), span+1)


def endpoints():
    # Four sets of 12 names. A single array realizes the terminal flags
    # on selector zero and the initial flags on selector one. Signs are
    # those of the four-cycle. This checks only the edits of the array,
    # filler and isolate edges, with the other pins suppressed.
    m, length = 12, 3
    rows, cols, fillers, spare = [range(j*m, (j+1)*m) for j in range(4)]
    data = {(i,j) for i in rows for j in cols}
    join = {(i,j) for i in rows for j in fillers}
    vs = set(combinations(spare,2))
    x, y = (1,0,1,0,1,0), (1,1,0,0,1,0,1,1,0,0,0,0)
    bits = {0:x+x, 1:y}
    ones = {(i,j) for i,j in data if (bits[i][j-m] if i in bits else (i+j)%2)}
    assigned = lambda i: {(i,j) for j in cols if (j-m)%6 != 5}
    keep = ones & assigned(0)
    full = ones | (data - assigned(1))
    assert len(keep) == 6 and len(full & assigned(1)) == 5
    alpha, beta = len(join)+6, len(join)+m*m-10+5
    original = ones | join
    count = xloss = yloss = 0
    for names in combinations(range(4*m),4):
        seen = set(combinations(names,2))
        # X-side compensation by deleting high pins.
        retained = keep | (ones & seen)
        missing = len(retained)-6
        assert missing >= 0
        fresh = next(r for r in rows if r not in names)
        xloss = max(xloss, missing)
        # Y-side compensation by adding edges among spare vertices.
        raised = full - (seen-ones)
        need = len(full)-len(raised)
        yloss = max(yloss, need)
        external = [r for r in spare if r not in names][1:]
        extra = list(combinations(external,2))
        for j in range(length):
            deleted = {(fresh,r) for r in fillers[:missing+length-1-j]}
            added = set(extra[:need+j])
            assert not (seen & (added|deleted)) and added <= vs
            left = retained | (join-deleted)
            right = raised | join | added
            assert left <= original <= right
            assert left & seen == original & seen == right & seen
            assert len(left) == alpha-length+1+j and len(right) == beta+j
            assert len(left & assigned(0)) >= 6 and len(right & assigned(1)) < 6
            count += 1
    print("endpoint comparisons, largest two compensations",count,xloss,yloss)


def adaptive():
    # Rook and Shrikhande graphs. Check transcript laws directly.
    def a(x,y):
        return (x//4==y//4 or x%4==y%4)
    def b(x,y):
        diff = ((x//4-y//4)%4, (x%4-y%4)%4)
        return diff in {(0,1),(1,0),(0,3),(3,0),(1,1),(3,3)}
    dists = []
    for edge in (a,b):
        observed, full = Counter(), Counter()
        for image in permutations(range(16),4):
            i,j = image[:2]
            # Adaptive choice of the next name from two as-yet unobserved.
            k = image[2 if edge(i,j) else 3]
            observed[edge(i,j), edge(i,k), edge(j,k)] += 1
            full[tuple(edge(u,v) for u,v in combinations(image,2))] += 1
        dists.append((observed,full))
    assert dists[0][0] == dists[1][0]
    cliques = [dist[1][(True,)*6] for dist in dists]
    assert cliques == [192,0]
    print("ordered placements per graph, adaptive transcripts, fourth-name clique counts",
          sum(dists[0][0].values()),len(dists[0][0]),cliques)


if __name__ == "__main__":
    assert __debug__
    spare()
    endpoints()
    adaptive()
