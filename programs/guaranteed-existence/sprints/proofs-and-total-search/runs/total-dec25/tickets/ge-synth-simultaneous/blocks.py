"""Exact controls for the three independent blocks. No proof search."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, perm


def cube(pattern):
    """Simplify constants, repeated literals and conflicts."""
    out = {}
    for key, value in pattern:
        if isinstance(key, int):
            if key != value:
                return None
        elif out.setdefault(key, value) != value:
            return None
    return tuple(sorted(out.items()))


def link(name, left, right):
    """A weighted occurrence for each forbidden pattern of one link."""
    cuts = {}
    for a, (side, opposite) in enumerate(((left, right), (right, left))):
        for i, x in enumerate(side):
            path = [x] + [f'{name}.{a}.{i}.{j}' for j in range(1, len(opposite))] + [0]
            for j, pair in enumerate(zip(path, path[1:])):
                cuts[a, i, j] = pair
                bad = cube(zip(pair, (0, 1)))
                if bad is not None:
                    yield 2*a-1, bad
    for i, j in product(range(len(left)), range(len(right))):
        keys = cuts[0, i, j] + cuts[1, j, i]
        for a, b, c, d in product(range(2), repeat=4):
            sign = a*(1-b)-c*(1-d)
            if sign:
                bad = cube(zip(keys, (a, b, c, d)))
                if bad is not None:
                    yield sign, bad


def shrink(n):
    old = [1]*(n+1)
    for i in range(n):
        bits = [f'x{i}_{j}' for j in range(2*n)]
        for sign, w in link(f'L{i}', old+[1]*n, bits+bits):
            yield (1 << i)*sign, w
        old = bits
    for sign, w in link('end', old, [1]*n):
        yield (1 << n)*sign, w


def optional(n):
    return link('opt', [1]*(n+1), [f'z{v}' for v in range(n)])


def slack(n):
    return [(1, ((f'z{v}', 0),)) for v in range(n)]


def pyramid(n):
    for j in range(n):
        for i in range(j+1):
            key = f'p{i}_{j}'
            pred = [] if i == j else [(f'p{i+1}_{j}', 1), (f'p{i}_{j-1}', 1)]
            yield cube(pred + [(key, 0)])
    yield ((f'p0_{n-1}', 1),)


def lift(terms):
    for weight, w in terms:
        for choices in product(range(2), repeat=len(w)):
            yield weight, tuple((x+str(k), bit)
                                for (x, y), b in zip(w, choices)
                                for k, bit in enumerate((b, b ^ y)))


def polynomial(terms):
    ans = Counter()
    for weight, w in terms:
        pos = {x for x, v in w if v}
        neg = [x for x, v in w if not v]
        for r in range(len(neg)+1):
            for s in combinations(neg, r):
                ans[frozenset(pos.union(s))] += (-1)**r * weight
    return {k: v for k, v in ans.items() if v}


def upper(n):
    a, b, j = list(shrink(n)), list(optional(n)), slack(n)
    one = {frozenset(): 1}
    sa = b + [(-w, c) for w, c in j]
    assert polynomial(a) == polynomial(sa) == one
    assert polynomial(lift(a)) == polynomial(lift(sa)) == one
    # Forcing every right port active gives an exact short proof.
    assert polynomial(link('wrong', [1]*(n+1), [1]*n)) == one
    print('upper', n, 'raw occurrences', len(a), len(b), 'lifted',
          sum(2**len(w) for _, w in a), sum(2**len(w) for _, w in b))


def partial_matchings(rows, holes):
    """Inclusion-exclusion on the unused rows and holes, with formal total holes."""
    def generate(i, available, selected):
        if i < rows:
            yield from generate(i+1, available, selected)
            for v in sorted(available):
                yield from generate(i+1, available-{v}, selected+[(i, v)])
            return
        s = len(selected)
        weight = sum(Q((-1)**k * comb(rows-s, k)*perm(holes-s, k), perm(holes, s+k))
                     for k in range(holes-s+1))
        if weight:
            yield weight, dict(selected)
    yield from generate(0, set(range(holes)), [])


def raw_cut(name, left, right, matching):
    state = {}
    for a, (side, opposite) in enumerate(((left, right), (right, left))):
        m = matching if not a else {v:i for i, v in matching.items()}
        for i, x in enumerate(side):
            if not isinstance(x, int):
                state[x] = int(i in m)
            for j in range(1, len(opposite)):
                state[f'{name}.{a}.{i}.{j}'] = int(m.get(i, 0) >= j)
    return state


def matching_test(n):
    """Push the signed atoms onto the actual input bits, then test refinements."""
    errors = Counter()
    states = 0
    mean = total = Q(0)
    clauses = list(optional(n))
    for weight, edges in partial_matchings(n+1, n):
        state = raw_cut('opt', [1]*(n+1), [f'z{v}' for v in range(n)], edges)
        states += 1
        total += weight
        mean += (1-state['z0'])*weight
        for _, w in clauses:
            if all(state[x] == value for x, value in w):
                errors[w, ()] += weight
                for lit in state.items():
                    errors[w, lit] += weight
    assert total == 1 and mean == -Q(1, n)
    assert errors and not any(errors.values())
    print('optional', n, 'atoms', states, 'nonvacuous tests', len(errors), 'unused', mean)
    return mean


def terminal(n, t):
    """Terminal law on 2n left activities and their partial matches to n holes."""
    h = Q(n)+Q(1, 2**t)
    # Conditional on k active left ports the probability of a fixed j-edge
    # matching occurring is 1/(h)_j. Integrate over the activity slice directly.
    def fall(z, r):
        val = 1
        for i in range(r):
            val *= z-i
        return val

    def edges(k, r):
        return sum(Q((-1)**a * comb(k-r, a)*perm(n-r, a), fall(h, r+a))
                   for a in range(min(k, n)-r+1))

    total = miss = Q(0)
    for k in range(2*n+1):
        layer = comb(2*n, k)*fall(h, k)*fall(2*n-h, 2*n-k)/fall(2*n, 2*n)
        for r in range(min(k, n)+1):
            weight = layer*comb(k, r)*perm(n, r)*edges(k, r)
            total += weight
            miss += (k-r)*weight
    assert total == 1 and miss == h-n
    return miss/(2*n)


def reachable(n, budget):
    pred = {}
    for j in range(n):
        for i in range(j+1):
            pred[i, j] = set() if i == j else {(i+1, j), (i, j-1)}
    seen = {frozenset()}
    stack = list(seen)
    while stack:
        s = stack.pop()
        for v, parents in pred.items():
            z = s ^ {v}
            if parents <= s and len(z) <= budget and z not in seen:
                seen.add(z)
                stack.append(z)
    assert not any((0, n-1) in s for s in seen)
    assert frozenset({(0, 0)}) in seen
    return len(seen)


def restrictions():
    # Exhaustively compare all 3^2 pair tests with all four local choices.
    survive = []
    for a, b in product((None, 0, 1), repeat=2):
        count = 0
        for fixed, bit in product(range(2), repeat=2):
            want = (a, b)[fixed]
            if want is not None and want != bit:
                continue
            free = (a, b)[1-fixed]
            count += 1
            for x in (0, 1):
                pair = [x ^ bit, x ^ bit]
                pair[fixed] = bit
                assert (pair[0] ^ pair[1]) == x
                assert (free is None or free ^ bit == x) == all(
                    c is None or c == y for c, y in zip((a, b), pair))
        assert Q(count, 4) <= Q(3, 4)**sum(c is not None for c in (a, b))
        survive.append(count)
    return survive


def mixed(n):
    # A left unmatched indicator times an unused hole times a pebbled source.
    # For the last left port, the first descent to slot 0 but no reciprocal
    # descent is exactly this event on the signed support.
    unused = matching_test(n)
    defect = terminal(n, n)
    assert defect == Q(1, (2*n) << n)
    assert reachable(n, n-1)
    assert defect*unused == -Q(1, (2*n*n) << n)
    print('finite mixed moment', n, defect*unused)


def mixed_restriction(n):
    # Check a full lifted five-literal raw test on the last terminal port.
    # X_last=1, y_left,1=0, y_right,2n-1=0, z_0=0, source=1.
    q = 2*n//3
    assert 5 <= q
    # On the signed support mismatch implies that this left port is unmatched.
    # Integrating its activity and its n possible partners gives the raw moment.
    h = Q(n)+Q(1, 2**n)
    raw = (h/(2*n)-n*(h/(2*n))/h)*(-Q(1,n))*1
    assert raw == -Q(1, (2*n*n) << n)
    word = (1, 0, 0, 0, 1)
    pieces = list(lift([(1, tuple(zip('abcde', word)))]))
    for choice in product(range(4), repeat=5):
        survivors = []
        for _, w in pieces:
            if all(w[2*i+c//2][1] == c%2 for i, c in enumerate(choice)):
                survivors.append(tuple(w[2*i+1-c//2][1] ^ (c%2)
                                       for i, c in enumerate(choice)))
        assert survivors == [word]
    assert abs(raw) <= Q(3 * (1 << q), 1 << n)
    print('mixed at theorem scale', n, raw, 'local restrictions', 4**5)


if __name__ == '__main__':
    for n in (2, 3):
        upper(n)
    for n in (3, 4, 5):
        mixed(n)
    print('pair survival counts', restrictions())
    mixed_restriction(48)
