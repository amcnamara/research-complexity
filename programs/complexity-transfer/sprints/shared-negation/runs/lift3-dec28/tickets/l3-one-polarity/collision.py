"""Check the collision list, including the actual positive target cones."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product


def vocabulary(b, h):
    # Indices increase in the displayed order. All words are complemented.
    r = 8*b
    u = range(3*b, 4*b)
    row = [1, 0]*b + [1]*b + [0]*b + [0]*(4*b)
    series = []
    for ones in combinations(u, h):
        a = row.copy()
        for j in ones:
            a[j] = 1
        series.append((a, True))
    for j in u:
        row[j] = 1
    series.append((row.copy(), False))
    for i, j in product(range(0, 2*b, 2), range(2*b, 3*b)):
        a = row.copy()
        a[i:i+2] = [0, 1]
        a[j] = 0
        series.append((a, False))
    for a, regular in series:
        for t in product((0, 1), repeat=b):
            yield tuple(a+[1]*(3*b)) + t + (1,)*(4*b) + t, regular


def axis(k, i):
    return 1 << (k-1-i)


def to_int(word):
    return int("".join(map(str, word)), 2)


def charge(b, h):
    r = 8*b
    k = 2*r+b
    weight = lambda i: axis(k, i)
    allrows = {to_int(w): ok for w, ok in vocabulary(b, h)}
    assert len(allrows) == sum(1 for _ in vocabulary(b, h))
    pre = defaultdict(list)
    available = set()
    for i in range(4*b):
        j = r+i
        for w in allrows:
            if w & weight(j):
                available.add((i, w & -(2*weight(j))))
                if not (w & weight(i)):
                    pre[i, w & -(2*weight(i))].append(w)

    @lru_cache(None)
    def predicted(w, i):
        a, z = weight(i), weight(r+i)
        return w & a and any((w & ~y & -(2*z)) == a
                             for y in pre[i, w & -(2*a)])

    labels = defaultdict(list)
    active = sum(weight(i) for i in range(2*b, 4*b))
    for w in allrows:
        for i in range(2*b):
            if w & weight(i) and not predicted(w, i):
                y = w ^ weight(i)
                labels[y & ~active].append((y, i+1))

    @lru_cache(None)
    def F(z):
        return max([0]+[p for y, p in labels[z & ~active] if not z & ~y])

    loads = defaultdict(list)
    for w, ordinary in allrows.items():
        if not ordinary:
            continue
        bad = {j for j in range(4*b)
               if predicted(w, j) and not w & weight(r+j)}
        assert len(bad) <= h
        for p in range(0, 2*b, 2):
            assert not predicted(w, p)
            y = w ^ weight(p)
            for q in range(2*b, 3*b):
                assert not predicted(w, q)
                for u in range(3*b, 4*b):
                    if w & (weight(u) | weight(r+u)):
                        continue
                    assert (u, w & -(2*weight(r+u))) in available
                    v = y | weight(u)
                    x = v ^ weight(q)
                    assert F(y) == F(v) == p+1 and F(x) == p+2
                    loads[x, v].append((u, bad))

    # Earlier erasure forces a genuine prediction error on every later one.
    for preimages in loads.values():
        prior = set()
        for i, bad in sorted(preimages):
            assert i not in prior and prior <= bad
            prior.add(i)
    hist = Counter(map(len, loads.values()))
    assert max(hist) == h+1
    print("b,h,rows,unit drops by load", b, h, len(allrows), dict(sorted(hist.items())))


def physical(b, h):
    # Insert short variable gaps and then reverse and complement for the DAG.
    data = []
    for z, (w, _) in enumerate(sorted(vocabulary(b, h))):
        for off in range(1+z % 3):
            data.append(w + divmod(off, 2))
    seq = [tuple(1-t for t in w) for w in reversed(data)]
    r, K = 8*b, len(seq[0])
    stable = lambda i: i < r or i >= 2*r
    keys = [tuple(t for i, t in enumerate(w) if stable(i)) for w in seq]
    assert all(x < y for x, y in zip(keys, keys[1:]))
    all_on = (1 << len(seq))-1
    terms = []
    truth = [sum(z << ix for ix, z in enumerate(c)) for c in zip(*seq)]
    for j in range(K):
        terms.append([(all_on & (-1 << t),
                       [i for i in range(j) if not w[i] and (not stable(j) or stable(i))])
                      for t, w in enumerate(seq) if w[j]])

    def producer(j, out, repl):
        val = 0
        for term, idx in terms[j]:
            for i in idx:
                term &= all_on * repl if repl is not None and i == j-r else out[i]
            val |= term
        return val

    # All single changes and all subsets of a small set of active targets.
    tests = [{}] + [{j: c} for j in range(r) for c in (0, 1)]
    chosen = [0, 2*b] + list(range(3*b, 4*b))
    tests.extend(dict(zip(chosen, pattern)) for pattern in
                 product((None, 0, 1), repeat=len(chosen)))
    effects = Counter()
    for rules in tests:
        out = []
        for j in range(K):
            y = producer(j, out, rules.get(j-r))
            if stable(j) or not rules:
                assert y == truth[j]
            if len(rules) == 1 and j-r in rules:
                effects[rules[j-r]] += (y ^ truth[j]).bit_count()
            out.append(y ^ all_on)
        # Verify the positive stable conjunctions without using target outputs.
        for t, w in enumerate(seq):
            live = all_on
            for i, x in enumerate(w):
                if stable(i):
                    live &= all_on ^ out[i] if x else out[i]
            assert live == 1 << t
    assert min(effects[0], effects[1]) > 0
    print("physical b,h,labels,trials,individual effects", b, h, len(seq), len(tests),
          dict(effects))


if __name__ == "__main__":
    for size, weight in [(2, 1), (4, 2), (6, 3), (8, 4)]:
        charge(size, weight)
    physical(2, 1)
    physical(3, 1)
