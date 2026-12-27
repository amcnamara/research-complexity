"""Finite structural checks of summary addresses, protected paths and clocks."""

from itertools import product


def lg(x):
    """Ceiling log at least one."""
    return max(1, (x - 1).bit_length())


def slower(x):
    return lg(lg(x))


def exponent(g, length):
    return length * max(2, g(length))


def address(g, i, k):
    # i is the integer with digits 1 followed by the source bits.
    length = i.bit_length() + 1
    h = max(exponent(g, length), 2 * k)
    return 4 * (2**h + k * 2**(h // 2) + i) + 1


def decode(g, q):
    """Decode a candidate all-ones word and check canonical form."""
    if q < 65 or q % 4 != 1:
        return None
    z = q // 4
    h = z.bit_length() - 1
    k, i = divmod(z - 2**h, 2**(h // 2))
    if not i or k > h // 2 or address(g, i, k) != q:
        return None
    return i, k


def packing():
    tests = 0
    for g in (lg, slower, int):
        lengths = set()
        for i, k in product(range(1, 1024), range(17)):
            length = i.bit_length() + 1
            q = address(g, i, k)
            assert decode(g, q) == (i, k) and q not in lengths
            assert q % 4 == 1 and 4 * (2**k)**2 < q
            assert q < 8 * (2 ** exponent(g, length) + (2**k)**2)
            lengths.add(q)
            tests += 1
        stop = 65536
        assert {q for q in range(stop) if decode(g, q)} == {q for q in lengths if q < stop}
    print("distinct-address tests across three rates", tests)


def horizons():
    cases = 0
    for i, first in product([1, 2, 5, 63, 2047, 2**28], [None, *range(259)]):
        length = i.bit_length() + 1
        fallback = set()
        for n in range(258):
            def by(t):
                return first is not None and first <= t

            if n == 0:
                answer = by(0)
            else:
                k = n.bit_length() - 1
                low = 2**k
                total = address(lg, i, k) + address(lg, i, k + 1)
                assert total < 40 * (2 ** exponent(lg, length) + (n + 1)**2)
                if by(low) or low == n:
                    answer = by(low)
                elif not by(2 * low):
                    answer = False
                else:
                    assert low < first <= 2 * low
                    fallback.add(k)
                    answer = by(n)
            assert answer == by(n)
            cases += 1
        assert len(fallback) <= int(first is not None)
    print("description, threshold, horizon triples", cases)


def largest_length(g, K):
    lo, hi = 1, K + 1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if exponent(g, mid) <= K:
            lo = mid
        else:
            hi = mid
    return lo if lo >= 2 else 0


def scales():
    # Compute only r=log2(m), K=log2(T), and bounds on log2(H+1).
    for g, d, e, r in [(lg, 1, 0, 2**12), (lg, 3, 1, 2**80),
                       (lg, 8, 2, 2**300), (slower, 1, 0, 2**32),
                       (slower, 1, 1, 2**128)]:
        K = 2 * d * r
        s = largest_length(g, K)
        assert exponent(g, s) <= K < exponent(g, s + 1)
        log_base = s + 1 + (K + 1).bit_length()
        log_D = lg(2 * d) * log_base
        assert (e + 2) * log_D <= r
        # H < m, so log2((m+H)T) <= 1+r+K. Compare without expanding m.
        assert (1 + r + K + e + 2).bit_length() <= r
        assert (e + d).bit_length() <= r - 4 - log_D
    print("symbolic trial scales", 5)


def weight_rank(rows, base):
    x = 0
    for row in rows:
        x = base * x + sum(row)
    return x


def rank_tests():
    # At the first changed layer every old true bit must be retained.
    cases = 0
    for p, width in [(2, 2), (2, 4), (3, 3)]:
        row = list(product((False, True), repeat=width))
        states = list(product(row, repeat=p))
        base = width + 1
        ranks = {s: weight_rank(s, base) for s in states}
        for a, b in product(states, repeat=2):
            for old, new in zip(a, b):
                if old != new:
                    if all(x <= y for x, y in zip(old, new)):
                        assert ranks[b] > ranks[a]
                    break
            else:
                assert a == b
            cases += 1
        # Every rank can be attained by a chain of abstract legal transitions.
        unary = [tuple(j < k for j in range(width)) for k in range(base)]
        chain = list(product(unary, repeat=p))
        assert [ranks[t] for t in chain] == list(range(base**p))
        for a, b in zip(chain, chain[1:]):
            x, y = next((x, y) for x, y in zip(a, b) if x != y)
            assert all(u <= v for u, v in zip(x, y))
    print("abstract ordered table pairs", cases)


def adaptive():
    """An abstract query example with negative, adaptive and nested dependencies."""
    # Summary indices model slots. They do not purport to encode the test
    # predicates as short machine descriptions. All query lengths are charged.
    r, e = 9, 3
    m = 2**r
    cap = m**16
    a, b, c = layers = [
        tuple(address(lg, i, k) for i in ids)
        for ids, k in [(range(4, 9), r + 1), (range(9, 13), 2*r + 6),
                       (range(13, 15), 4*r + 16)]]
    depth = {q: j for j, row in enumerate(layers, 2) for q in row}
    for q, j in depth.items():
        assert m**(2**(j-1)) < q <= m**(2**j)
    H = len(depth)

    def length(word):
        return word if isinstance(word, int) else word[0]

    def slot(j):
        return 2 * m - 4 - 4 * j

    raw = {}

    def observe():
        bits, proofs = {}, {}

        def reply(word):
            if isinstance(word, int):
                return bits[word]
            return raw.get(word[0]) == word[1]

        def record(q, value, *probes):
            horizon = 2**decode(lg, q)[1]
            assert sum(length(w) + 1 for w in probes) <= horizon
            assert all(not isinstance(w, int) or depth[w] < depth[q] for w in probes)
            bits[q] = value
            if value:
                proofs[q] = tuple((w, reply(w)) for w in probes)

        # Existence of a witness at a given length can rise. A true
        # nonmembership bit chooses the very word that must stay absent.
        for q, j in zip(a[:4], (6, 30, 60, 105)):
            l = slot(j)
            if l in raw:
                record(q, True, (l, raw[l]))
            else:
                record(q, False)
        neg = (slot(40), 0)
        record(a[4], not reply(neg), neg)
        for q in b[:3]:
            record(q, not reply(a[0]), a[0])
        branch = a[3] if reply(a[2]) else a[1]
        record(b[3], reply(branch), a[2], branch)
        record(c[0], not reply(b[0]), b[0])
        branch = b[3] if reply(b[2]) else b[1]
        record(c[1], reply(branch), b[2], branch)
        rows = tuple(tuple(bits[q] for q in layer) for layer in layers)
        rank = weight_rank(((),) + rows, H + 1)

        def inspector(n):
            branch = b[1] if reply(c[0]) else b[3]
            leaf = a[1] if reply(branch) else a[3]
            word = (4 * (n // 4), 1 + int(reply(leaf)))
            path = (c[0], branch, leaf, word)
            assert sum(length(w) + 1 for w in path) <= cap
            return tuple((w, reply(w)) for w in path)

        traces = tuple(inspector(n) for n in range(m, 2*m))
        return bits, proofs, rank, traces

    bits, proofs, rank, traces = observe()
    runs, falls, decreases, flips = [], 0, 0, 0
    for j in range(m // 4):
        l = slot(j)
        avoid = {w for path in (*proofs.values(), *traces) for w, _ in path}
        payload = 0
        while (l, payload) in avoid:
            payload += 1
        assert payload < 2**(l-e-2) and l % 4 == 0 and l not in raw
        if j == 40:
            assert (l, 0) in avoid and payload >= 2
        raw[l] = payload
        new, paths, new_rank, new_traces = observe()
        for q in bits:
            if bits[q] and not new[q]:
                falls += 1
                assert any(isinstance(w, int) and depth[w] < depth[q] and new[w] != y
                           for w, y in proofs[q])
        decreases += sum(new.values()) < sum(bits.values())
        if new != bits:
            flips += 1
            assert new_rank > rank
        else:
            assert new_rank == rank and new_traces == traces
        if not runs or new_rank != rank:
            runs.append([])
        runs[-1].append(min(raw) + 1)
        bits, proofs, rank, traces = new, paths, new_rank, new_traces
    assert len(runs) <= (H + 1)**4 and falls >= 3 and decreases > 0
    times = list(reversed(max(runs, key=len)))
    w = (len(times) - 1) // 2
    assert w > 0
    lo, mid, hi = times[0], times[w], times[2*w]
    for n in range(lo, hi):
        for answer in (True, False):
            wrong = hi if answer else lo
            assert answer != (wrong <= n)
    assert lo <= mid-w < mid <= mid+w < hi
    print("insertions, changes, dropped bits, total-count decreases, longest piece",
          len(raw), flips, falls, decreases, len(times))


def signals():
    # Adversarially nonmonotone witness lengths and durations of stages.
    ticks = []
    lengths = [2, 101, 3, 2, 40, 500, 23, 2, 897, 30]
    for stage, size in enumerate(lengths, 1):
        ticks.append((ticks[-1] if ticks else 0) + (stage % 3)**2 + size + 1)

    def g(n):
        return 1 + sum(t <= n for t in ticks)

    for n in range(1, ticks[-1] + 1):
        assert 1 <= g(n) <= n and g(n) <= g(n + 1)
    for stage, size in enumerate(lengths, 1):
        for length in range(2, size + 1):
            assert g(length) <= stage
            for c in range(1, stage + 1):
                assert c * length * g(length) <= stage**2 * length
    print("mock stages, final tick", len(lengths), ticks[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run these checks")
    packing()
    horizons()
    scales()
    rank_tests()
    adaptive()
    signals()
