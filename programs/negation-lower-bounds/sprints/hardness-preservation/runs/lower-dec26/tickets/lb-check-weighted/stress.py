"""Exact small controls for the three quantifier changes in the review."""
from math import comb, isqrt


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def ordered():
    # One order represents every permutation by renaming coordinates.
    m, T, D = 7, 3, 6
    words = range(1 << m)
    prefixes = range(1, m + 1)
    count = [[(w & ((1 << d) - 1)).bit_count() for d in range(m + 1)]
             for w in words]
    up = [sum(1 << y for y in words if all(count[x][d] <= count[y][d]
                                              for d in prefixes)) for x in words]
    inc = [sum(1 << y for y in words if not ((up[y] >> x | up[x] >> y) & 1))
           for x in words]

    def upsets(left):
        # The minimal elements of a nonempty upset form an antichain.
        yield 0
        while left:
            b = left & -left
            left ^= b
            x = b.bit_length() - 1
            for rest in upsets(left & inc[x]):
                yield up[x] | rest

    def sparse(w, start):
        return all(3*count[w][d] <= d for d in range(start, m + 1))

    def dense(w, start, stop=m):
        return all(2*count[w][d] >= d for d in range(start, stop + 1))

    slots = list(upsets((1 << len(words)) - 1))
    assert len(slots) == len(set(slots)) == 44315
    all_slots = (1 << len(slots)) - 1
    yes = [int(''.join('1' if f >> x & 1 else '0' for f in slots), 2)
           for x in words]
    need = enough = all_slots
    for w in words:
        if not w & 1 and sparse(w, T):
            need &= ~yes[w]
        if w & 1 and dense(w, T):
            enough &= yes[w]
    guard = need & enough
    assert all((guard, need & ~guard, all_slots & ~need))
    totals = dict.fromkeys(('late', 'earlier', 'sparse', 'dense', 'guard'), 0)
    omitted = [0, 0]

    def check(label, group, failure):
        assert not group & failure
        totals[label] += group.bit_count()

    for e in words:
        if not sparse(e, D):
            continue
        for x in bits(e):
            r = x.bit_length()
            for R in words:
                if R & x or not dense(R, D):
                    continue
                failure = yes[e] & ~yes[(e ^ x) | R]
                if r > D:
                    check('late', all_slots, failure)
                    continue
                if r > 1 and sparse(e, T) and (not (e & 1) or dense(R, max(r, T))):
                    check('guard', guard, failure)
                one = count[e][D] == 1
                earlier = bool(R & (x-1))
                if r > 1:
                    if one and earlier:
                        check('earlier', all_slots, failure)
                    if one and not earlier:
                        omitted[0] += failure.bit_count()
                    if earlier and not one:
                        omitted[1] += failure.bit_count()
                elif one:
                    if (R | 1) & ((1 << (T-1))-1) == (1 << (T-1))-1 and dense(R, T, D):
                        check('sparse', all_slots & ~need, failure)
                    check('dense', need & ~enough, failure)
    assert all(totals.values()) and all(omitted)
    print('slots, branch counts, falls without earlier hit / isolation',
          len(slots), totals, omitted)


def deficits():
    # Maximize the upper count over W *separately* on every background.
    m, k = 11, 4
    B = 1 << m
    cases = adaptive = fixed = actual = 0
    for Y in ((0, 1, 2, 3), (0, 1, 4, 8)):
        for d in (5, 8, 10):
            A = (6, 4, 7, 2, 0, 5, 1, 8, 9, 3, 10)[:d]
            p = A[0]
            Q = sum(comb(d-1, i) for i in range(d) if 4*i < d) << (m-d+1)
            for x in A[1:]:
                supports = []
                for z in range(m):
                    terms = []
                    for y in Y:
                        if y == z:
                            continue
                        a = (y-z) * pow(x-p, -1, m) % m
                        mask = sum(1 << ((z+a*(v-p)) % m) for v in A[1:])
                        assert mask.bit_count() == d-1 and not mask >> z & 1
                        terms.append((y, mask))
                    supports.append(terms)
                sums, squares = [0]*m, [0]*m
                upper = true = 0
                for R in range(B):
                    Z = [sum(4*(R & s).bit_count() < d for _, s in row)
                         for row in supports]
                    W = set(sorted(range(m), key=Z.__getitem__)[-k:])
                    upper += sum(Z[z] for z in W)
                    true += sum(4*(R & (s | (1 << z))).bit_count() < d
                                for z in W for y, s in supports[z]
                                if y in W and not R >> y & 1)
                    for z, val in enumerate(Z):
                        sums[z] += val
                        squares[z] += val*val
                V = [B*t - s*s for s, t in zip(sums, squares)]
                assert all(sums[z] == len(supports[z])*Q for z in range(m))
                assert max(V) <= B*k*(d-1)**2*Q
                excess = max(0, upper - k*k*Q)
                assert excess**2 <= k*sum(V)
                assert 4*excess**2 <= (k*k+m)**2*(d-1)**2*Q*B
                best = sum(sorted(sums)[-k:])
                assert true <= upper and best < upper
                adaptive += upper
                actual += true
                fixed += best
                cases += 1
    print('prefix cases, backgrounds, actual, adaptive upper, best fixed',
          cases, B, actual, adaptive, fixed)


def rare_control():
    # Deliberately keep just one minimal winner outside the control.
    m, k, t = 11, 4, 3
    images = {sum(1 << ((a+i*d) % m) for i in range(k))
              for a in range(m) for d in range(1, m)}
    target = (1 << k) - 1
    assert target in images

    def covers(E, family):
        return any(E & C == C for C in family)

    words = range(1 << m)
    seed = [covers(E, images) for E in words]
    control = [covers(E, images - {target}) for E in words]
    assert all(b <= a for a, b in zip(seed, control))
    P = [E for E in words if seed[E] and not control[E]]
    N = [E for E in words if not seed[E]]
    # Each reader sees all but its own singleton. Its extra disjunct
    # forces the next visible coordinate on the common loser.
    ans = [tuple(seed[E & ~(1 << j)] or bool(E >> ((j+1) % t) & 1)
                 for j in range(t)) for E in words]
    assert all(all(ans[E]) for E in P)
    common = [E for E in N if all(ans[E])]
    assert common == [E for E in N if E & 7 == 7]
    assert len(P) and len(common)
    assert all(E & F != E for E in P for F in N)
    print('rare control, supports, surviving positives, negatives, common negatives',
          len(images), len(P), len(N), len(common))


def row_example():
    # All nonconstant polynomials for c=2 give six-term progressions.
    m, k, t = 1021, 6, 3
    assert all(m % d for d in range(2, isqrt(m)+1))
    R = {115, 133, 558, 611, 729, 760}
    starts = [(182, 232), (135, 654), (475, 782), (427, 216), (218, 148),
              (401, 167), (862, 979), (134, 621), (192, 207), (245, 72),
              (97, 431), (1008, 920), (132, 181), (925, 956), (518, 533),
              (277, 628), (238, 940)]
    rows = [tuple((a+i*d) % m for i in range(k)) for a, d in starts]
    X = R.union(*rows)
    assert len(X) == len(R) + k*len(rows)

    def supports(E):
        return {frozenset((a+i*(b-a)) % m for i in range(k))
                for a in E for b in E if a != b
                if all((a+i*(b-a)) % m in E for i in range(2, k))}

    assert supports(X) == set(map(frozenset, rows))
    # g(E) = h(E) AND [E meets the complement of X] is zero throughout X.
    colors = list(range(1 << t))*2 + [7]
    omissions = [{r[j] for r in rows} for j in range(t)]
    assert len(set.union(*omissions)) == t*len(rows)
    anchor = sorted(R)
    readers = []
    for j in range(t):
        single = set(range(m)) - omissions[j]
        active = [i for i, color in enumerate(colors) if color >> j & 1]
        gates = []
        for i in active:
            # True on the missing point alone or on the two anchors together.
            # All lower ranks have distinct powers of two totaling less than B.
            x = rows[i][j]
            a, b = anchor[2*j:2*j+2]
            tail = [(v+x) % m for v in range(m) if (v+x) % m not in (x, a, b)]
            B = 1 << len(tail)
            weights = {v: 1 << r for r, v in enumerate(tail)}
            weights.update({x: 4*B, a: (2+i%2)*B, b: (2-i%2)*B})
            assert len(weights) == m
            gates.append((i, weights, 4*B))
        assert len(single) + len(gates) <= m-k
        readers.append((single, gates))
    assert set.union(*(s for s, _ in readers)) == set(range(m))

    def data(E, j):
        single, gates = readers[j]
        return E & single, {i for i, weights, q in gates
                            if sum(weights[x] for x in E) >= q}

    def answer(E, j):
        raw, high = data(E, j)
        return any((set(rows[i]) - omissions[j]) <= raw for i in high)

    def dominates(E, H, j):
        return all(a <= b for a, b in zip(data(E, j), data(H, j)))

    winners = list(map(set, rows))
    for i, E in enumerate(winners):
        assert sum(answer(E, j) << j for j in range(t)) == colors[i]
        for j in range(t):
            H = R | (E - {rows[i][j]})
            assert dominates(E, H, j)
    same = [i for i, color in enumerate(colors) if colors.count(color) >= t]
    assert len(same) == t
    assign = dict(zip(same, range(t)))
    N = X - {row[assign.get(i, 0)] for i, row in enumerate(rows)}
    assert not supports(N)
    for i, E in enumerate(winners):
        assert [j for j in range(t) if dominates(E, N, j)] == [assign.get(i, 0)]
    assert all(answer(N, j) for j in range(t))
    assert all(all(answer(winners[i], j) for j in range(t)) for i in same)
    print('rows, slots per reader, common rows, loser weight',
          len(rows), len(readers[0][0])+len(readers[0][1]), same, len(N))


if __name__ == '__main__':
    ordered()
    deficits()
    rare_control()
    row_example()
