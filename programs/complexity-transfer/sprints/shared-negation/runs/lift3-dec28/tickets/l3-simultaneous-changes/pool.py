"""Finite tests of common ascent, cross-trial comparisons and the square charge."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

stats = Counter()


def pairings(bits):
    if not bits:
        yield []
        return
    i, *tail = bits
    for j in tail:
        for more in pairings([x for x in tail if x != j]):
            yield [(i, j), *more]


def trajectory(q, k, trials):
    # Binary search with a positive input cone at each digit.
    # Replacing an actual output by c uses 1-c in the guessed high part.
    got = 0
    hit = set()
    for power in reversed(range(k)):
        j = 1 << power
        digit = q >= got+j
        if j in trials:
            i, c = trials[j]
            altered = (got & ~i) | ((1-c)*i)
            next_digit = q >= altered+j
            if next_digit != digit:
                assert next_digit == c
                hit.add(j)
            digit = next_digit
        got |= digit*j
    return got, hit


def forecast(S, i, j):
    # Integer bit positions are place values, with the first bit largest.
    out = set()
    for y in S:
        if y & i or not (y & j):
            continue
        high = (y & -(2*i)) | i
        allowed = (y & (i-1)) & -(2*j)
        sub = allowed
        while True:
            out.add(high | sub)
            if not sub:
                break
            sub = (sub-1) & allowed
    return out


def predicts(pred, w, j):
    return w & -(2*j) in pred


def check_rule(S, k, sites, check_error):
    alerts = {(i, j): forecast(S, i, j) for i, j in sites}
    occupied = set(S)
    hits = errors = mass = 0
    for w in range(1 << k):
        score = 1
        for (i, j), pred in alerts.items():
            fire = predicts(pred, w, j)
            score *= (3 if w & j else 1) if fire else 2
            if w not in S:
                continue
            if fire:
                witness = next(y for y in S if (y ^ w) < 2*i and not (y & i)
                               and y & j and (w & ~y & -(2*j)) == i)
                if w & j:
                    hits += 1
                else:
                    check_error(w, witness, i, j)
                    errors += 1
            elif w & i and w & j:
                assert w ^ i not in occupied
                occupied.add(w ^ i)
        mass += score
    assert mass == 1 << (k+len(sites))
    assert hits <= 2*errors + (1 << k)
    stats["forecasts on members"] += hits+errors
    stats["errors on members"] += errors
    return alerts


def pooled(k, pairs, cut, rev):
    # Use the same collection of raw ranks for all versions. No assumption
    # of lexicographic agreement between two different versions.
    n = 1 << k
    order = sorted(pairs, key=lambda pr: -pr[1])
    H, J = order[:cut], order[cut:]
    trials = {(): {}}
    for (i, j), c in product(H, (0, 1)):
        trials[j, c] = {j: (i, c)}
        for u, v in J:
            trials[j, c, v] = {j: (i, c), v: (u, 1)}
    runs = {p: [trajectory(x, k, rules) for x in range(n)]
            for p, rules in trials.items()}
    prev = None
    chain = []
    for x in (reversed(range(n)) if rev else range(n)):
        if prev is None or all(col[prev][0] != col[x][0] for col in runs.values()):
            chain.append(x)
            prev = x
    chain.sort()
    for col in runs.values():
        assert all(col[x][0] < col[y][0] for x, y in zip(chain, chain[1:]))
    for c in (0, 1):
        first, double = {}, {}
        for q in chain:
            for i, j in H:
                w, hit = runs[j, c][q]
                if not hit:
                    continue
                assert w not in first
                first[w] = (q, j)
                for u, v in J:
                    t, diff = runs[j, c, v][q]
                    assert j in diff
                    if v in diff:
                        assert t not in double
                        double[t] = q, j, v

        def certify(w, y, i, j):
            q, f = first[w]
            assert first[y][0] < q
            t, hit = runs[f, c, j][q]
            assert hit == {f, j} and double[t] == (q, f, j)
            stats["forced second changes"] += 1

        check_rule(first, k, J, certify)
        assert len(first)*len(J) <= 35*n
        stats["first incidences"] += len(first)
        stats["double incidences"] += len(double)
        stats["lex reversals across trials"] += sum(
            first[y][0] > first[z][0] for y, z in combinations(sorted(first), 2))

        def ordinary(w, y, i, j):
            actual = w if c else n-1-w
            assert runs[j, c][actual][1] == {j}
        check_rule({x if c else n-1-x for x in chain}, k, H, ordinary)
    stats["chains"] += 1
    stats["single and double trial rank slots"] += len(trials)*n


def reversals():
    # Four distinct matched sources, three early targets, one late.
    # The raw chain changes only a direct final digit. At a source,
    # the prefix still orders points, but pooled lex order need not.
    for c in (0, 1):
        S = {}
        for raw in (0, 1):
            for j in (0, 1, 2):
                # d_i = c at the first three sources. The first three
                # targets ordinarily see 1-c via their own supplies.
                src = [c, c, c, raw]
                tgt = [1-c]*3 + [1-raw]
                tgt[j] = c
                w = sum(bit << (8-h) for h, bit in enumerate(src[:3]+tgt[:3]+
                        [src[3], tgt[3], raw]))
                assert w not in S
                S[w] = raw

        def cross(w, y, i, j):
            assert S[y] < S[w]
            stats["ordered at source despite reversals"] += 1
        check_rule(S, 9, [(4, 2)], cross)
        inv = sum(S[y] > S[z] for y, z in combinations(sorted(S), 2))
        assert inv
        stats["lex reversals across trials"] += inv


def squares(S, k, pairs):
    # Here S is unrestricted. Only the untriggered positions are used.
    n = 1 << k
    A, D = pairs[:len(pairs)//2], pairs[len(pairs)//2:]
    skip = {}
    for s in (0, 1):
        oriented = S if s else {n-1-w for w in S}
        for i, j in pairs:
            pred = forecast(oriented, i, j)
            skip[i, s] = {w if s else n-1-w for w in oriented
                          if w & i and w & j and not predicts(pred, w, j)}
    triples = []
    labels = {}
    for idx, (p, jp) in enumerate(A, 1):
        for w in skip[p, 1]:
            y = w ^ p
            assert y not in labels
            labels[y] = idx
            for (q, jq), (u, ju) in product(D, repeat=2):
                if w in skip[q, 1] and w in skip[u, 0]:
                    triples.append((w, y, q, u))
    F = [labels.get(x, 0) for x in range(n)]
    for b, _ in D:
        for x in range(n):
            if not x & b:
                F[x] = max(F[x], F[x | b])
    assert all(F[y] == idx for y, idx in labels.items())
    rare = defaultdict(int)
    low, high = {}, {}
    for w, y, q, u in triples:
        z, v, x = y ^ q, y ^ u, y ^ q ^ u
        assert low.setdefault((z, F[y]), y) == y
        assert high.setdefault((v, F[y]), y) == y
        rare[(z, x) if F[y] >= F[x] else (x, v)] += 1
    drop = 0
    for b, _ in D:
        for x in range(n):
            if not x & b:
                h = F[x]-F[x | b]
                assert h >= 0 and rare[x, x | b] <= 2*h+1
                drop += h
    assert drop**2 <= (n*len(A))**2 * len(D)
    assert len(triples) <= 2*drop + n*len(D)//2
    stats["sets for square test"] += 1
    stats["untriggered marked words"] += len(labels)
    stats["charged squares"] += len(triples)


if __name__ == "__main__":
    reversals()
    rng = Random(591)
    for k in [4, 6, 8]:
        for pairs in pairings([1 << i for i in reversed(range(k))]):
            for cut in range(1, len(pairs)):
                for rev in (False, True):
                    pooled(k, pairs, cut, rev)
            if k > 4:
                for density in (0.03, 0.12, 0.6):
                    squares({w for w in range(1 << k) if rng.random() < density},
                            k, pairs)
    for _ in range(25):
        bits = [1 << i for i in reversed(range(10))]
        pairs = rng.choice(list(pairings(bits)))
        pooled(10, pairs, 3, True)
        squares({w for w in range(1024) if rng.randrange(10) == 0}, 10, pairs)
    for key, total in sorted(stats.items()):
        print(key, total)
