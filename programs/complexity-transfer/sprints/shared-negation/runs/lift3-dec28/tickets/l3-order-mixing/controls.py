"""Small deterministic checks of the order, gate and permission arguments."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb, prod
from random import Random


def cycle():
    # Entries at socket i use edge i-1 and edge i. Only the marked socket shifts.
    q, n = 3, 4
    allowed = [{(a, (a + (i == 0)) % q, 0) for a in range(q)}
               for i in range(n)]
    rows = list(product(range(q), repeat=n))
    for a in rows:
        assert any((a[i - 1], a[i], 0) not in allowed[i] for i in range(n))
    for i in range(n):
        left = allowed[i - 1]
        right = allowed[i]
        assert len(left) % 2 == 1
        assert Counter(b for _, b, _ in left) == Counter(a for a, _, _ in right)
        assert Counter(c for _, _, c in left) == {0: 3}
    print("cycle coherent rows excluded", len(rows), "odd witness sockets", n)


def marks():
    # Every positive nested list on three names of length four, with repetitions.
    n = 3
    changes = 0
    for order in permutations(range(n)):
        times = [order.index(a) for a in range(n)]
        for names in product(range(n), repeat=4):
            for ops in product([False, True], repeat=3):
                # True denotes OR. The final name is ANDed with one.
                vals = [times[a] for a in names]
                value = vals[-1]
                for t, op in zip(vals[-2::-1], ops[::-1]):
                    value = min(t, value) if op else max(t, value)
                trigger = vals.index(value)
                kinds = ops + (False,)
                kind = kinds[trigger]
                unused = [a for a in range(n)
                          if (times[a] <= value if kind else times[a] >= value)]
                first = next(a for a, op in zip(names, kinds)
                             if op == kind and a in unused)
                assert first == order[value]
                changes += 1
    assert sum(comb(n, j) ** 2 for j in range(n + 1)) == comb(2*n, n)
    print("first unused trigger tests", changes)


def clock():
    q = 8
    records = set()
    words = tuple(4*r + shift for r in range(q) for shift in (0, 2, 3))
    for bits in product((0, 1), repeat=q):
        chosen = []
        seen = []
        for r, flip in enumerate(bits):
            clocks = [j <= r for j in range(1, q)]
            for stage in range(3):
                b = [j < r or (j == r and stage >= 1 + flip) for j in range(q)]
                c = [j < r or (j == r and stage >= 2 - flip) for j in range(q)]
                flags = [True]
                idx = 0
                while len(flags) < q:
                    stride = q // (2 * len(flags))
                    digit = any(f and clocks[(2*i+1)*stride-1] for i, f in enumerate(flags))
                    flags = [f and d == digit for f in flags for d in (False, True)]
                    idx = 2*idx + digit
                assert sum(flags) == 1 and idx == r
                left, right = (any(f and x for f, x in zip(flags, side)) for side in (b, c))
                seen.append(4*idx + 2*(left or right) + (left and right))
                if stage == 1:
                    assert left != right
                    chosen.append(int(right))
        assert tuple(seen) == words
        records.add(tuple(chosen))
    assert len(records) == 2**q
    print("one clock OR, same attained set, distinct choice vectors", len(records))


def meetings():
    # Generate clamped supply changes and a shared three-digit decision. The
    # supply of each color is a prefix-length threshold depending on the
    # entire previous word. Compare real bin labels after simultaneous deletion.
    rng = Random(9133)
    m, d, k = 3, 4, 3
    choices = {(i, j, a, b): rng.randrange(1, d+1)
               for i in range(k) for j in range(m)
               for a in range(2) for b in range(2**i)}

    def settings(i, prefix):
        return [[choices[i, j, a, prefix] for a in range(2)] for j in range(m)]

    def label(lens, clamp=None):
        word = 0
        for i in range(k):
            prev = word if clamp is None else clamp >> (k-i)
            need = settings(i, prev)
            digit = any(all(pair[a] >= test[a] for a in range(2))
                        for pair, test in zip(lens, need))
            word = 2*word + digit
        return word

    total = multipair = changed = 0
    for lo in range(2**k):
        indices = [settings(i, lo >> (k-i)) for i in range(k)]
        sampled = [{a[0] for a in tests} & {d+1-a[1] for a in tests}
                   for tests in zip(*indices)]
        for t in product(range(1, d+1), repeat=m):
            base = [(v, d+1-v) for v in t]
            word = label(base)
            clamped = label(base, lo)
            assert (word >= lo) == (clamped >= lo)
            if word < lo:
                continue
            miss = {}
            for j in range(m):
                if t[j] not in sampled[j]:
                    side = next(a for a in range(2)
                                if all(v[j][a] != base[j][a] for v in indices))
                    miss[j] = side
            for flags in product([False, True], repeat=len(miss)):
                reduced = [list(pair) for pair in base]
                for (j, a), flag in zip(miss.items(), flags):
                    reduced[j][a] -= flag
                latest = label(reduced)
                assert label(reduced, lo) == clamped and lo <= latest <= word
                total += 1
                multipair += sum(flags) > 1
                changed += latest < word
        for z in range(1, 5):
            lhs = sum(z**sum(v in row for v, row in zip(t, sampled))
                      for t in product(range(1, d+1), repeat=m))
            assert lhs == prod(d+(z-1)*len(row) for row in sampled)
    assert multipair and changed
    print("deletion checks", total, "multiple pairs", multipair, "true label fell", changed)


def colored(available, bases, red, zero):
    # Entry (s,b) represents a witness of size s and parity b.
    table = {(0, 0)}
    for i, count in enumerate(available):
        local = [(j, int(i in red and j > (0 if zero else bases[i])))
                 for j in range(count + 1)]
        table = {(s+j, b^c) for s, b in table for j, c in local}
    return table


def submasks(mask):
    v = mask
    while v:
        yield v
        v = (v-1) & mask
    yield 0


def certificates():
    lengths, bases, red = (3, 3, 2, 2, 1), (1, 1, 1, 1, 0), {0, 2}
    p = sum(lengths)
    blocks = [((1 << n) - 1) << sum(lengths[:i]) for i, n in enumerate(lengths)]
    counts = [tuple((block & x).bit_count() for block in blocks) for x in range(1 << p)]
    cases = 0
    for x in range(1 << p):
        for zero in (False, True):
            q = x ^ ((1 << p)-1) if zero else x
            brute = {(t.bit_count(), sum(counts[t][j] > (0 if zero else bases[j])
                                        for j in red) % 2) for t in submasks(q)}
            table = colored(counts[q], bases, red, zero)
            assert table == brute
            for r in range(1, p+1):
                if zero:
                    value = all((p-r+1, c) not in table for c in range(2))
                else:
                    value = any((r, c) in table for c in range(2))
                assert value == (x.bit_count() >= r)
                cases += 1
    print("raw split threshold comparisons", cases, "masks", 1 << p)


def selector():
    # Six groups of two different sizes. For each order evaluate both possible
    # gates at the true first difference and record the forced choice at one
    # fixed depth for each direction, conditional on the entire size sequence.
    delta, g, d = (2, 2, 2, 3, 3, 3), 2, 2
    n, red = len(delta), {0, 3}
    base = (1,) * n
    sizes = tuple(1 + x for x in delta)
    p = sum(sizes)
    k = (p//g).bit_length()
    trials = Counter()
    classes = defaultdict(Counter)
    raw = {}
    for bits in product((0, 1), repeat=n):
        ones = [1 + x*m for x, m in zip(bits, delta)]
        zeros = [n-x for n, x in zip(sizes, ones)]
        raw[bits] = (colored(ones, base, red, False), colored(zeros, base, red, True))
    for order in permutations(range(n)):
        seq = tuple(delta[i] for i in order)
        old = (0,) * n
        u = sum(base)
        records = defaultdict(list)
        for task in order:
            new = tuple(b or int(i == task) for i, b in enumerate(old))
            v = u + delta[task]
            left, right = u//g, v//g
            j = (left ^ right).bit_length()-1
            parent = left >> (j+1)
            assert parent == right >> (j+1)
            r = (2*parent+1)*(2**j)*g
            assert u < r <= v
            use_zero = v-r >= d
            assert not use_zero or r-1-u < d
            table = raw[old][1] if use_zero else raw[new][0]
            count = p-r+1 if use_zero else r
            chosen = [c for c in range(2) if (count, c) in table]
            parity = sum(1-old[i] if use_zero else new[i] for i in red) % 2
            assert chosen == [parity]
            for zero in (False, True):
                for z, wt in ((old, u), (new, v)):
                    t = raw[z][int(zero)]
                    size = p-r+1 if zero else r
                    kids = [((size, c) in t) != zero for c in range(2)]
                    assert (all(kids) if zero else any(kids)) == (wt >= r)
            trials[j, use_zero] += 1
            records[j, use_zero].append(parity)
            old, u = new, v
        for j in range(k):
            for zero in (False, True):
                classes[seq, j, zero][tuple(records[j, zero])] += 1
    assert all(sum(counter.values()) == 36 for counter in classes.values())
    for (seq, j, zero), ctr in classes.items():
        s = len(next(iter(ctr)))
        assert all(len(v) == s for v in ctr)
        # One red name among three in each class. Each red word has four completions.
        assert max(ctr.values()) <= 4 * 2**(n - max(0, s-int(zero)))
    for zero in (False, True):
        depth = max(range(k), key=lambda j: trials[j, zero])
        distinct = max(len(ctr) for (_, j, b), ctr in classes.items() if (j, b) == (depth, zero))
        assert distinct > 1
        print("AND" if zero else "OR", "fixed bit", depth,
              "forced steps", trials[depth, zero], "vectors on one size sequence", distinct)
    print("full first differences", sum(trials.values()), "size/depth/direction classes", len(classes))


if __name__ == "__main__":
    cycle()
    marks()
    clock()
    meetings()
    certificates()
    selector()
