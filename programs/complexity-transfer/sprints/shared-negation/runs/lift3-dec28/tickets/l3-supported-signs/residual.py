"""Exhaust the two-bit star lists on a four-cycle. No instance data needed."""
from collections import Counter
from functools import lru_cache
from itertools import product
from supports import bits, parity

counts = Counter()
n = 4
vertices = range(n)
full = frozenset(vertices)
orders = tuple(product(range(2), repeat=n))


def stars(edges):
    return tuple(edges[(v-1) % n] + 2 * edges[v] for v in vertices)


@lru_cache(None)
def labels(row, mark, shift):
    # A label is a pair of incident slopes and the shifted right side.
    return tuple(s + 4*b for s in range(4) for b in range(2)
                 if (not mark or s & 2)
                 and all(parity(s & (x ^ shift)) == b for x in bits(row)))


def isbox(A):
    return len(A) == 1 << sum(len({a >> i & 1 for a in A}) == 2 for i in range(3)) if A else True


def parts(green, t):
    out = []
    while green:
        block = {min(green)}
        while True:
            new = block | {u for u in green if (u-1) % n in block or (u+1) % n in block}
            if new == block:
                break
            block = new
        if len(block) <= t:
            out.append(tuple(sorted(block)))
        green -= block
    return tuple(sorted(out + [(u,) for u in full.difference(*out)]))


partitions = {t: {parts(frozenset(bits(g)),t) for g in range(1 << n)} for t in (2,4)}


@lru_cache(None)
def partial(block, local):
    # Each retained bit must have support at the opposite end.
    # Local lists already passed that one-step marginal check.
    ans = set()
    for entries in product(*local):
        sel = dict(zip(block, entries))
        if all((sel[u] >> 1 & 1) == (sel[(u+1) % n] & 1)
               for u in block if (u+1) % n in block):
            ans.add(sum(a >> 2 for a in entries) % 2)
    return ans


def match(lists, t):
    permitted = []
    for v in vertices:
        left = {x >> 1 & 1 for x in lists[(v-1) % n]}
        right = {x & 1 for x in lists[(v+1) % n]}
        permitted.append(tuple(z for z in lists[v] if z & 1 in left and z >> 1 & 1 in right))
    for partition in partitions[t]:
        total = {0}
        for block in partition:
            add = partial(block, tuple(permitted[u] for u in block))
            total = {a ^ b for a in total for b in add}
        if 1 not in total:
            return False
    return True


@lru_cache(None)
def compare(lists):
    # Independent reference with an address for each slope and local
    # shifted contributions of odd total.
    exact = any(all(s + 4*b in A for s,b,A in zip(stars(m), c, lists))
                for m in orders for c in orders if sum(c) % 2)
    bad = sum(not isbox(A) for A in lists)
    tests = {w:match(lists,2*w) for w in (1,2)}
    for w,val in tests.items():
        assert val or not exact
        if bad <= 2*w:
            assert val == exact
    return exact,bad,tests


def run():
    for w in (1,2):
        for mask in range(1 << n):
            bad = set(bits(mask))
            if len(bad) <= 2*w:
                assert any(all(any({v,(v+1)%n} <= set(C) for C in p)
                               for v in bad if (v+1)%n in bad) for p in partitions[2*w])
    for mark,shift in ((0,0),(1,3)):
        data = {}
        for row in range(16):
            for u in vertices:
                A = labels(row, u == 0 and mark, shift)
                score = row.bit_count() + int(not isbox(A))
                data[u,row] = A
                for k in bits(row):
                    low = row ^ (1 << k)
                    B = data[u,low]
                    assert set(A) <= set(B)
                    assert score >= low.bit_count() + int(not isbox(B))
                    counts["site_steps"] += 1
        for rows in product(range(16),repeat=n):
            X = sum(r << (4*v) for v,r in enumerate(rows))
            positive = any(w & X == w for w in row_masks)
            lists = tuple(data[v,r] for v,r in enumerate(rows))
            exact,bad,tests = compare(lists)
            assert not (positive and exact)
            for w,relax in tests.items():
                a = X.bit_count() // w * w
                high = X.bit_count() + bad >= a+2*w
                accept = high or not relax
                assert accept or not positive
                assert not (accept and exact and bad <= w)
                counts["decisions"] += 1
                counts["covered"] += int(exact and bad <= w)
                counts["false_relaxations"] += int(relax and not exact)
                if not mark and w == 2:
                    second[X] = accept
    for X in second:
        for k in bits(X):
            if X.bit_count() % 2:
                # Both endpoints use the same width-two selector value.
                Y = X ^ (1 << k)
                assert X.bit_count() // 2 == Y.bit_count() // 2
                assert not second[Y] or second[X]
                counts["same_window_edges"] += 1
    # With a width-one guard omitted, two separated odd demands can
    # be placed in different parts at every partition of size at most two.
    A = tuple((0, 3+4*int(v % 2 == 0)) for v in vertices)
    truth,bad,test = compare(A)
    assert not truth and test[1] and not test[2] and bad == 4
    print(dict(counts))


row_masks = [sum(1 << (4*i+x) for i,x in enumerate(stars(edge))) for edge in orders]
second = {}
if __name__ == "__main__":
    run()
