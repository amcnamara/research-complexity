"""Small adversarial controls for the transcript proof. Standard library only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod


def running(records, R, W):
    """Rows are in reverse score order. Check the budget step by step."""
    peaks = [row[0] for row in records]
    jumps = 0
    for t in range(1, W+1):
        new = [max(p, row[t]+t) for p, row in zip(peaks, records)]
        assert all(p <= q <= p+1 for p, q in zip(peaks, new))
        if t > R:
            for j in range(R):
                for i in range(j):
                    a = j-i
                    if records[j][t] != records[i][t]:
                        continue
                    if all(records[i+k][t-k] < records[i+k+1][t-k-1] for k in range(a)):
                        assert new[j] == peaks[j]
                        jumps += 1
        peaks = new
    return jumps


def tiny_grids():
    # Enumerate full column states without fixing the support between scores.
    counts = []
    for M, m in ((1, 1), (2, 1), (3, 2), (4, 2), (5, 2)):
        R = 2*m
        cols = [x for x in product(range(M), repeat=R) if len(set(x)) <= m]
        # Last column -> number of legal paths ending there, assuming
        # a strict rise for every adjacent pair. Stop when no extension exists.
        walk = dict.fromkeys(cols, 1)
        levels = 0
        paths = 0
        while walk:
            levels += 1
            assert levels <= R+2*M
            paths += sum(walk.values())
            nxt = Counter()
            for x, v in walk.items():
                for y in cols:
                    if all(y[i] <= x[i] for i in range(R)) and all(
                            y[i] < x[i+1] for i in range(R-1)):
                        nxt[y] += v
            walk = nxt
        counts.append((M, m, len(cols), levels, paths))
    print("grids (alphabet, support, columns, maximum length, paths)", counts)


def direct_product():
    # Two rows, two binary columns (possibly equal or zero), three blocks.
    # Directly enumerate the augmented column sums and independent bypasses.
    def span(cols, z):
        return {a ^ b for a in (0, cols[0])[:1+(z & 1)]
                for b in (0, cols[1])[:1+(z >> 1)]}
    cases = 0
    for cols in product(range(4), repeat=2):
        for target in range(4):
            f = [target in span(cols, x) for x in range(4)]
            augmented = [a << (2*i) for i in range(3) for a in cols] + [target, target << 2]
            for mask in range(256):
                sums = {0}
                for j, a in enumerate(augmented):
                    if (mask >> j) & 1:
                        sums |= {x ^ a for x in sums}
                answer = all(f[(mask >> (2*i)) & 3] or (mask >> (6+i)) & 1 for i in range(3))
                assert ((21*target) in sums) == answer
                cases += 1
    print("three-block bypass checks", cases)


def sampled_tails():
    # Data predicate first bit on weights 1 and 2. Three true and three
    # false words, including incomparable words with a wide range of masses.
    # Change the entire pair of allowed codes at every score of a short band.
    X, Y = (1, 3, 5), (2, 4, 6)
    laws = [((1, 1, 1), (1, 1, 1)), ((23, 1, 0), (3, 0, 31)),
            ((0, 1, 0), (0, 0, 1)), ((1, 5, 3), (1, 1, 2))]
    ctr = Counter()
    for k, m in ((0, 1), (2, 1), (1, 2), (3, 2), (4, 2)):
        M, R, d = 2**k, 2*m, 2
        L, W = 6*M*d, R+2*M
        scores = [R+L-t*d for t in range(W+1)]
        assert scores[-1] >= 3*R-1
        center = scores[W//2]

        @lru_cache(None)
        def transcript(stage, data, score):
            assert 0 <= score-stage-sum(x.bit_count() for x in data) <= L
            # Increasing threshold of tagged bits and bypass flags.
            tag = int(m > 1 and sum(bool(x & 2) for x in data) + stage >= R)
            return min(M-m, max(0, score-center+(M-m)//2)) + tag

        def comparison(stage, data, score, a):
            # Binary search for the transcript by monotone threshold gates.
            # Each uses the earlier NOT outputs. Freeze the *proposed* bits,
            # with no use of the true suffix. Test the final output separately.
            value = transcript(stage, data, score)
            out = int(all(x & 1 for x in data[stage:]))
            result = out
            for bit in range(k):
                prior = a >> (bit+1)
                cut = int(value >= (2*prior+1) << bit)
                result = (cut & result) if a & (1 << bit) else (cut | result)
            assert result == int(value > a or (value == a and out))
            return result

        support = [set() for _ in scores]
        for left, right in laws:
            mu, nu = dict(zip(X, left)), dict(zip(Y, right))
            U, V = sum(left), sum(right)
            D = (U*V)**R
            curves, tails = [], []
            for i in range(R):
                weights = [nu]*i + [mu]*(R-i)
                choices = [(z, prod(w[x] for w, x in zip(weights, z)))
                           for z in product(*weights)]
                scale = R * (D // (V**i*U**(R-i)))
                row, f = [], []
                for t, score in enumerate(scores):
                    hist = Counter()
                    for data, mass in choices:
                        val = transcript(i, data, score)
                        support[t].add(val)
                        hist[val] += mass*scale
                    tail = [sum(x for c, x in hist.items() if c >= j) for j in range(M+1)]
                    assert tail[0] == R*D and tail[-1] == 0
                    a = max(j for j in range(M) if tail[j] >= (R-i)*D)
                    assert hist[a] > 0
                    row.append(a)
                    f.append(tail)
                assert row == sorted(row, reverse=True)
                curves.append(row)
                tails.append(f)
            assert max(map(len, support)) <= m
            ctr["repeated values charged"] += running(curves, R, W)
            found = False
            for i, t in product(range(R-1), range(W)):
                a = curves[i][t+1]
                if curves[i+1][t] > a:
                    ctr["strict rises"] += 1
                    continue
                found = True
                assert tails[i][t+1][a] > tails[i+1][t][a+1] + D
                ctr["stalls"] += 1
                good = False
                for others in product(*([nu]*i + [mu]*(R-i-1))):
                    context = i+sum(z.bit_count() for z in others)
                    pad = scores[t+1]-context-1
                    assert 0 <= pad <= L
                    masses = []
                    for law in (mu, nu):
                        total = 0
                        for x, wt in law.items():
                            data = others[:i] + (x,) + others[i:]
                            score = context+pad+x.bit_count()
                            accept = comparison(i, data, score, a)
                            if x & 1:
                                assert accept >= (transcript(i, data, scores[t+1]) >= a)
                            else:
                                assert score+1 <= scores[t]
                                assert accept <= (transcript(i+1, data, scores[t]) > a)
                            total += accept*wt
                        masses.append(total)
                    good |= R*(masses[0]*V-masses[1]*U) > U*V
                    ctr["fixed contexts"] += 1
                assert good
            assert found
        if m == 2 and M >= 8:
            assert any(len(s) == 2 for s in support)
            assert any(x.isdisjoint(y) for x, y in zip(support, support[1:]))
            ctr["models with moving supports"] += 1
        transcript.cache_clear()
    assert ctr["strict rises"] and ctr["stalls"] and ctr["repeated values charged"]
    print("tail and circuit checks", dict(ctr))


def amplify():
    # On the middle layer of six variables the two classes of the first
    # bit each have ten words. Realize each accepted subset by its minterms.
    # Ten rotations each take 7 true and 4 false points. No rotation solves
    # the question alone. Their mean gap is 3/10 against any pair of laws.
    n, R = 6, 4
    T = 2*n*(4*R**2-2)
    layer = [x for x in range(1 << n) if x.bit_count() == 3]
    words = sorted(layer, key=lambda x: -(x & 1))
    assert [x & 1 for x in words] == [1]*10+[0]*10
    tests = [[int((j+r) % 10 < (7 if j < 10 else 4)) for j in range(20)]
             for r in range(10)]
    weights, hits, seq = [1]*20, [0]*20, []
    for t in range(T):
        U, V = sum(weights[:10]), sum(weights[10:])
        options = []
        for r, bits in enumerate(tests):
            uv = [x*w for x, w in zip(bits, weights)]
            margin = sum(uv[:10])*V-sum(uv[10:])*U
            if R*margin >= U*V:
                options.append((margin, r))
        _, r = min(options)
        seq.append(r)
        for j, bit in enumerate(tests[r]):
            hits[j] += bit
            weights[j] *= 2*R + (-bit if j < 10 else bit)
        assert sum(weights[:10])*sum(weights[10:]) <= (4*R**2-2)*U*V
    cutoff = min(hits[:10])
    assert max(hits[10:]) < cutoff
    # Evaluate all 20 words in parallel through the prefix count table.
    gates, one = 0, (1 << 20)-1
    tab = [one]
    for r in seq:
        mask = sum(x << i for i, x in enumerate(tests[r]))
        tab.append(0)
        for j in reversed(range(1, len(tab))):
            tab[j] |= mask & tab[j-1]
            gates += 2
    assert gates == T*(T+1) and tab[cutoff] == (1 << 10)-1
    print("updates", T, "counts", cutoff, max(hits[10:]), "threshold gates", gates)


def paths():
    # One optional row at the end of a path. The entering bit is free
    # before the first path vertex. The other three incident positions at
    # an endpoint (two at an interior) are pinned. Translate all path edges.
    # Every subset is checked, including all cuts followed by reentry.
    checked = alternating = 0
    for length in range(1, 9):
        for addr in range(16):
            # Make the optional address equal to addr in the last star.
            shift = ((addr ^ 1) << (length-1)) | ((1 << (length-1))-1)
            rows, stars = [], []
            for j in range(length):
                if j == length-1:
                    star, live = 15 << j, 1 << j
                else:
                    star, live = 3 << j, 3 << j
                stars.append(star)
                rows.append((shift & star, (shift & star) ^ live))
            assert rows[-1][1] >> (length-1) == addr
            for mask in range(1, 1 << length):
                def boundary(opened):
                    cut, strings = 0, {0}
                    for j in range(length):
                        if mask >> j & 1:
                            row = rows[j] if opened or j < length-1 else rows[j][:1]
                            overlap = cut & stars[j]
                            strings = {a ^ b for a in strings for b in row
                                       if (a ^ b) & overlap == 0}
                            cut ^= stars[j]
                    assert strings
                    return strings
                closed, opened = boundary(False), boundary(True)
                assert closed <= opened
                assert len(opened) == len(closed) << (mask >> (length-1))
                checked += 1
                alternating += bin(mask)[2:].count("01") >= 2
    assert alternating > 0
    print("path fragments", checked, "at least two reentries", alternating)


if __name__ == "__main__":
    tiny_grids()
    direct_product()
    sampled_tails()
    amplify()
    paths()
