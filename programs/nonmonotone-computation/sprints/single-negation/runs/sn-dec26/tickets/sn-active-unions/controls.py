"""Small structural controls. Run with Python 3.10+ and assertions enabled."""
from functools import lru_cache
from itertools import combinations, product
from math import comb


def subsets(m, k):
    return [sum(1 << i for i in row) for row in combinations(range(m), k)]


def blocks(t, ell):
    # Each side has t bad blocks of length ell, then k good positions.
    k = (t-1)*ell+1
    b = t*ell
    m = b+k
    all_bad = (1 << b)-1
    all_good = ((1 << k)-1) << b
    blocks = [((1 << ell)-1) << (ell*j) for j in range(t)]

    def classify(x, y):
        D = min(x.bit_count(), y.bit_count()) >= k
        G = min((x & all_bad).bit_count(), (y & all_bad).bit_count()) >= k
        A = D and any(v & all_good and v.bit_count() > k and all(v & a for a in blocks)
                      for v in (x, y))
        f = D and bool((x | y) & all_good)
        return D, bool(A), G, f

    return m, k, all_bad, all_good, classify


def extra(k):
    # The extra threshold can fire without any enabled rejected pair.
    b, ell = 2*k, k//2
    all_bad = (1 << b)-1
    all_good = ((1 << k)-1) << b

    def classify(x, y):
        D = min(x.bit_count(), y.bit_count()) >= k
        ax, ay = bool(x & all_good), bool(y & all_good)
        hit = ax or ay
        large = y.bit_count() > k+ell
        V = min((x & all_bad).bit_count(), (y & all_bad).bit_count()) >= k
        A = D and ((ax and x.bit_count() > k) or (ay and y.bit_count() > k)
                   or (hit and large))
        return D, A, V or large, D and hit

    return b+k, k, all_bad, all_good, classify


def cube(instance, width, extra_guard):
    m, k, bad, good, classify = instance
    n = 2*m
    # Represent each gate value on the whole cube by a bit vector.
    ones = (1 << (1 << n))-1
    D = A = target = G = 0
    for x, y in product(range(1 << m), repeat=2):
        d, a, g, f = classify(x, y)
        assert (not a or d) and f == (a or (d and not g))
        if x.bit_count() == y.bit_count() == k:
            assert not a and f == (not g)
        bit = 1 << (x | (y << m))
        if d:
            D |= bit
        if a:
            A |= bit
        if g:
            G |= bit
        if f:
            target |= bit

    leaves = [sum(1 << x for x in range(1 << n) if x & (1 << i)) for i in range(n)]
    for signal in (D, A, G, target):
        for i in range(n):
            assert not ((signal & ~leaves[i]) << (1 << i)) & ~signal
    ops = [None] * (n+2)

    def wire(kind, u, v):
        ops.append((kind, u, v))
        return len(ops)-1

    def threshold(bits, j):
        # The two n,n+1 slots are constants zero and one.
        row = [n+1] + [n]*j
        for i in bits:
            for h in range(j, 0, -1):
                row[h] = wire("or", row[h], wire("and", row[h-1], i))
        return row[j]

    b = bad.bit_count()
    v = wire("and", threshold(range(b), k), threshold(range(m, m+b), k))
    root = wire("or", v, threshold(range(m, 2*m), k+k//2+1)) if extra_guard else v
    truth = leaves + [0, ones]
    for op, i, j in ops[n+2:]:
        truth.append(truth[i] & truth[j] if op == "and" else truth[i] | truth[j])
    assert truth[root] == G

    def response(output, t):
        @lru_cache(None)
        def F(request):
            assert len(request) <= t
            if not request or max(request) < n+2:
                if n in request:
                    return ones
                answer = A
                for i in request:
                    if i < n:
                        part = answer & leaves[i]
                        answer = part | (part >> (1 << i))
                return answer
            g = max(request)
            op, i, j = ops[g]
            rest = request - {g}
            if op == "or":
                return F(rest | {i}) & F(rest | {j})
            return C(rest | {i, j})

        @lru_cache(None)
        def C(request):
            acc = F(request) if len(request) <= t else 0
            for j in request:
                acc |= C(request - {j})
            return acc

        result = A | (D & F(frozenset({output})))
        assert not result & ~target
        return result

    if extra_guard:
        assert response(root, 1) != target
        assert response(v, 1) == target
    else:
        assert response(root, width-1) != target
        assert response(root, width) == target
    print("cube", m, k, "extra", extra_guard, 1 << n, "inputs,", len(ops)-n-2, "guard gates")


def probe_checks():
    for t, ell in ((2, 2), (2, 4), (3, 3), (4, 4)):
        m, k, bad, good, classify = blocks(t, ell)
        assert classify(good, good) == (True, False, False, True)
        assert classify(bad, bad) == (True, False, True, False)
        assert bad.bit_count() - (t-1) >= k
        for i in range(t):
            for change in subsets(m, i):
                assert not classify(good | change, good)[1]
                assert classify(bad & ~change, bad)[0]
        assert (bad.bit_count()-ell) == k-1
        # One representative from each group is enough to turn on A.
        touch = sum(1 << (i*ell) for i in range(t))
        assert classify(good | touch, good)[1]
        print("probe cutoff", t, "rejecting excess per side", ell-1)
    for k in range(2, 11):
        _, _, bad, good, classify = extra(k)
        base = (1 << k)-1
        words = [base | (s << k) for s in subsets(k, k//2)]
        assert len(words) == comb(k, k//2)
        for w in words:
            assert classify(good, w) == (True, False, False, True)
        for u, v in combinations(words, 2):
            assert classify(good, u | v)[2]
        assert classify(0, bad)[2]
    print("extra threshold through k=10")


def completion():
    # For every layer relation at m=3,k=2, include all partial supports
    # forcing it, and all over-budget supports with no completions.
    m, k = 3, 2
    pairs = [(x, y) for x in subsets(m, k) for y in subsets(m, k)]
    words = list(product(range(1 << m), repeat=2))
    for mask in range(1 << len(pairs)):
        def T(x, y):
            return all(mask >> i & 1 for i, (p, q) in enumerate(pairs)
                       if x & p == x and y & q == y)
        small = [(u, v) for u, v in words if T(u, v) and max(u.bit_count(), v.bit_count()) <= k]
        for x, y in words:
            union = any(mask >> i & 1 for i, (p, q) in enumerate(pairs)
                        if x & p == p and y & q == q)
            extracted = min(x.bit_count(), y.bit_count()) >= k and any(
                x & u == u and y & v == v for u, v in small)
            assert union == extracted
    print("short-support identity", 1 << len(pairs), "relations,", len(words), "words each")


def rows():
    # Every relation with OR sections on m=3,k=2. Test both orientations.
    m, k = 3, 2
    pairs = list(product(subsets(m, k), repeat=2))
    words = list(product(range(1 << m), repeat=2))
    tested = 0
    for mask in range(1 << len(pairs)):
        table = {pq: bool(mask >> i & 1) for i, pq in enumerate(pairs)}
        if any(sum(table[p, q] for q in subsets(m, k)) == 1 for p in subsets(m, k)):
            continue
        if any(sum(table[p, q] for p in subsets(m, k)) == 1 for q in subsets(m, k)):
            continue
        tested += 1
        for flip in (False, True):
            def K(p, q):
                return table[q, p] if flip else table[p, q]

            section = {p: next(s for s in range(1 << m)
                               if all(K(p, q) == bool(s & q) for q in subsets(m, k)))
                       for p in subsets(m, k)}

            def answers(x, y):
                return {K(p, q) for p, q in pairs if x & p == p and y & q == q}

            for x, y in words:
                current = answers(x, y)
                if not current:
                    continue
                for h in range(k+1):
                    for S in subsets(m, k-h):
                        enlarged = answers(x | S, y)
                        # Use the smallest mixed-word mask and a stricter one.
                        hits = any(not (u & S) and (u & x) == u and section[u | S] & y
                                   for u in subsets(m, h))
                        for cap in (2*k, 2*m):
                            shifted = len(enlarged) == 2 or (x | S).bit_count()+y.bit_count() > cap
                            assert (shifted or hits) == (shifted or True in current)
    print("section tests", tested, "relations in both orientations")

if __name__ == "__main__":
    cube(blocks(2, 2), 2, False)
    cube(extra(2), 1, True)
    probe_checks()
    completion()
    rows()
