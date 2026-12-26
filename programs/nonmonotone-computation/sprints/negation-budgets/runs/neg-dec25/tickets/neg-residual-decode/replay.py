"""Finite controls for the Hall decoder. No search or external dependency."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, perm


def sets(xs, size):
    return tuple(map(frozenset, combinations(xs, size)))


def promise_and_merge():
    # Minimal positive and maximal negative boards on three rows.
    n, k = 3, 2
    cells = tuple(product(range(n), repeat=2))
    cube = [frozenset(e for i, e in enumerate(cells) if (x >> i) & 1)
            for x in range(1 << len(cells))]
    positives = [frozenset(enumerate(p)) for p in permutations(range(n))]
    negatives = [frozenset((i, j) for i, j in cells if i not in u or j in v)
                 for u in sets(range(n), k) for v in sets(range(n), k-1)]
    w = n*n-k*(n-k+1)
    yes, down, clips, count = 0, 0, 0, 0
    for x in cube:
        z = len(x)
        target = any(p <= x for p in positives)
        lower = any(x <= h for h in negatives)
        yes += target
        down += lower
        assert not (target and lower)
        promise = not z >= n+1
        sparse = z >= n and promise and all(
            len({edge[j] for edge in x}) == n for j in (0, 1))
        # A small positive table for the value at one weight is sufficient.
        dense = not z >= w or z >= w+1 or target
        assert sparse == (x in positives)
        assert not ((x in positives and not promise) or (x in negatives and promise))
        assert not (lower and sparse)
        assert not ((target and not dense) or (x in negatives and dense))
        for j in range(n*n+1):
            if j == z:
                assert all((len(x-{e}) >= j) == (e not in x) for e in cells)

        # Evaluate every internal clip, including both exterior tails.
        m = n*n
        for budget in (1, 2, 3, 4):
            fan = 2**budget
            layer = [(i, i, z > i or (z >= i and target)) for i in range(m+1)]
            levels = 0
            while len(layer) > 1:
                nxt = []
                for base in range(0, len(layer), fan):
                    group = layer[base:base+fan]
                    lo, hi = group[0][0], group[-1][1]
                    intervals = [(0, len(group), True)]
                    spent = 0
                    while any(b-a > 1 for a, b, _ in intervals):
                        # One shared complement per level of this merge.
                        test = any(flag and b-a > 1 and z >= group[(a+b)//2][0]
                                   for a, b, flag in intervals)
                        sign = not test
                        fresh = []
                        for a, b, active in intervals:
                            if b-a == 1:
                                fresh.append((a, b, active))
                            else:
                                mid = (a+b)//2
                                fresh.extend([(a, mid, active and sign), (mid, b, active and test)])
                        intervals = fresh
                        spent += 1
                    assert spent <= budget
                    assert sum(flag for _, _, flag in intervals) == 1
                    answer = any(active and group[a][2] for a, b, active in intervals)
                    assert answer == (z > hi or (z >= lo and target))
                    nxt.append((lo, hi, answer))
                    clips += 1
                layer = nxt
                levels += 1
            assert fan**(levels-1) < m+1 <= fan**levels
            assert layer[0][2] == target
            count += 1
    return len(cube), yes, down, clips, count


def auxiliary(a, b, c, d):
    # A single complemented b has two uses. Freezing it either way changes
    # the function on some input, but its actual output is increasing.
    sign = not b
    out = ((a or b) and sign) or (c and sign) or (b and (a or c or d))
    assert out == (a or c or (b and d))
    return out


def block(x, frozen=None):
    # Two parallel increasing blocks, another increasing block reading both,
    # then a nonmonotone final decoder with raw wires and reconvergence.
    a, b, c, d, e, f = x
    g = auxiliary(a, b, c, d)
    h = auxiliary(f, d, e, b)
    j = auxiliary(g, h, b, a)
    inputs = []

    def invert(bit):
        inputs.append(int(bit))
        return not (bit if frozen is None else frozen[len(inputs)-1])

    r = invert((j and d) or (h and b))
    s = invert((r or e) and (g or a))
    t = invert((r and s) or (h and c))
    y = (r and e) or (s and g) or (t and (a or h))
    return tuple(inputs), int(y)


def odd(x, word):
    signals, answer = block(x, word)
    for digit, wire in reversed(list(zip(word, signals))):
        answer = answer & wire if digit else answer | wire
    return answer


def comparisons():
    examples = list(product((0, 1), repeat=6))
    values = {x: block(x) for x in examples}
    # Include unattained as well as attained comparison words.
    words = list(product((0, 1), repeat=3))
    cuts = {(x, c): odd(x, c) for x in examples for c in words}
    drops = nested = 0
    for x, (rx, yx) in values.items():
        for c in words:
            assert cuts[x, c] == (rx > c or (rx == c and yx))
        for z, (rz, yz) in values.items():
            if all(i <= j for i, j in zip(x, z)):
                assert rx <= rz
                drops += yx > yz
                assert all(cuts[x, c] <= cuts[z, c] for c in words)
                nested += 1
    assert drops
    return len(cuts), nested, drops, len({r for r, _ in values.values()})


def joint_price():
    widths = (1, 0, 3, 2)
    joint = shift = 0
    for ranks in product(*(range(w+1) for w in widths)):
        total = sum(ranks)
        for answers in product((0, 1), repeat=len(widths)):
            for c in range(sum(widths)+1):
                replies = []
                for r, y, w in zip(ranks, answers, widths):
                    recovered = any(2*r+y >= 2*a+1 and total-r >= c-a
                                    for a in range(w+1))
                    replies.append(int(recovered))
                if c == total:
                    assert tuple(replies) == answers
                elif c > total:
                    assert not any(replies)
                joint += 1
    for c, w, r, y in product(range(5), range(6), range(14), (0, 1)):
        if r < c or (r > c+w and y == 0):
            continue
        for j in range(2*w+2):
            assert (2*r+y >= 2*c+j) == (2*min(r-c, w)+y >= j)
            shift += 1
    return joint, shift


def conditional_law():
    # Dependent row and column sets. The panel is drawn on only one shore.
    rows, cols = range(6), range(8)
    h, s = 2, 2
    choices = [(u, v) for u in sets(rows, h) for v in sets(cols, h-1)
               if (sum(u)+3*sum(v)+len(u & v)) % 5 != 0]
    pairs = {(u, v): F(sum(u <= U and v <= V for U, V in choices), len(choices))
             for a in range(h+1) for b in range(h)
             for u in sets(rows, a) for v in sets(cols, b)}
    panels = sets(rows, s)
    tr, tc, p = F(1, 2), F(1, 4), F(s, len(rows))
    moments = losses = terms = 0
    for (a, b), mass in pairs.items():
        assert mass <= tr**len(a) * tc**len(b)
        if len(a) == 2:
            continue
        if max(len(a), len(b)) < h:
            extensions = [prob for (i, j), prob in pairs.items()
                          if len(i) == len(j) == max(len(a), len(b)) and a <= i and b <= j]
            ratio = mass * F(perm(len(rows), len(a))*perm(len(cols), len(b)),
                             perm(h, len(a))*perm(h-1, len(b)))
            d = max(len(a), len(b))
            scale = F(perm(len(rows), d)*perm(len(cols), d), perm(h, d)*perm(h-1, d))
            assert sum(extensions) * scale == ratio*len(extensions)
        if len(a) > len(b):
            continue
        for size in range(len(rows)-len(a)+1):
            for old in sets(set(rows)-a, size):
                actual = sum(p**(-len(U & old)) for U, V in choices if a <= U and b <= V)
                price = tr**len(a)*tc**len(b)*(1+(1/p-1)*tr)**size
                assert actual <= len(choices)*price
                terms += 1
        masses = [F(sum(a <= u <= panel and b <= v for u, v in choices), len(choices))
                  for panel in panels]
        assert sum(masses)/len(panels) == mass * F(perm(s, h), perm(len(rows), h))
        for d in (1, 2, 5, 256):
            # Use the exact product bound before exponential relaxation.
            actual = sum(z**d for z in masses)/len(masses)
            price = (p**(h-len(a))*tr**len(a)*tc**len(b)*(1+(1/p-1)*tr)**(d*h))**d
            assert actual <= price
            moments += 1
    for S in panels:
        inside = [(u, v) for u, v in choices if u <= S]
        assert inside
        cap = max(sum(j in v for _, v in inside) for j in cols)
        for size in range(5):
            for used in sets(cols, size):
                keep = [(u, v) for u, v in inside if not v & used]
                assert len(keep) >= len(inside)-cap*size > 0
                losses += 1
    return len(choices), len(pairs), terms, moments, losses

def histories():
    # Expose two panels after one anchor. The active rectangle uses four
    # of five remaining rows. The sixth row is invisible and free.
    n = 6
    base = frozenset([(0, 0)])
    active, available = range(1, 5), frozenset(range(1, n))
    read = ((1, 1), (1, 3), (2, 2), (3, 3), (3, 2), (4, 4))

    def project(x):
        return tuple(int(cell in x) for cell in read)

    positive = negative = falls = 0
    counts = Counter()
    for first in sets(active, 2):
        order = (first, frozenset(active)-first)
        for images in permutations(available, len(active)):
            match = dict(zip(active, images))
            chosen = frozenset(match.items())
            current = base | frozenset(product(active, available))
            free = available
            for panel in order:
                word, _ = block(project(current))
                outside = frozenset(e for e in current if e[0] not in panel)
                for col in free:
                    bad = outside | frozenset((i, col) for i in panel)
                    rowset = panel | {0}
                    assert bad <= current and {j for i, j in bad if i in rowset} == {0, col}
                    x = project(bad)
                    assert odd(x, word) <= block(x)[1]
                    negative += 1
                test = outside | frozenset((i, match[i]) for i in panel)
                free = free-{match[i] for i in panel}
                after = (base | chosen) | frozenset(e for e in test if e[1] in free)
                assert base | chosen <= after <= test <= current
                rank, yes = block(project(after))
                assert rank <= word and yes <= odd(project(test), word) + int(rank < word)
                falls += rank < word
                positive += 1
                current = after
            assert current == base | chosen
            counts[images] += 1
    assert falls and len(counts) == perm(n-1, len(active))
    assert set(counts.values()) == {len(sets(active, 2))}
    return positive, negative, falls


def completions():
    m, h = 6, 3
    counts = Counter()
    for u in sets(range(4), h):
        for v in sets(range(m), h-1):
            for omitted in u:
                for images in permutations(v):
                    fixed = dict(zip(sorted(u-{omitted}), images))
                    for rest in permutations(set(range(m))-v):
                        all_pairs = fixed | dict(zip(sorted(set(range(m))-fixed.keys()), rest))
                        counts[tuple(all_pairs[i] for i in range(m))] += 1
    assert len(counts) == factorial(m)
    assert set(counts.values()) == {h*len(sets(range(4), h))}
    return len(counts), sum(counts.values())


def exponents():
    eta = F(1, 512)
    sigma, seed, product_bound = F(5, 4), F(33, 64), F(19, 50)
    assert F(3, 16)+1 < sigma
    assert F(4, 16)+sigma-1-seed == -F(1, 64) < -F(1, 100)
    assert seed+product_bound < F(9, 10)
    assert F(1, 8)+4*eta-seed-1 == -F(177, 128)
    assert F(1, 16)+2*eta-1 == -F(239, 256)
    assert 256*(F(177, 128)-F(4, 3)) > 10
    assert 256*(F(239, 256)-F(91, 100)) > 5
    assert F(4, 3)-F(1, 16) > sigma
    assert F(6, 16) < product_bound
    # Use log2 10 < 4 for the size comparison at the two board scales.
    assert 2-F(32*4, 200) > 1 and F(1, 16)-F(4, 200) > 0
    total = F(0)
    for j in range(1, 33):
        b = F(1, 10**(6+5*j))
        density = 10**4*b
        lam = 6*10**6*b
        assert 2*b+3*2000*b < density
        assert 2000*b+density/eta < lam
        total += lam
        assert total < F(1, 1000) and 3-6*total > F(299, 100)
    return 32


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Re-enable assertions before running the checks.")
    print("boards, yes, downward no, clips, roots", promise_and_merge())
    print("odd cuts, ordered pairs, output falls, words", comparisons())
    print("joint tables, shifted cuts", joint_price())
    print("law, prescriptions, products, moments, exclusions", conditional_law())
    print("panel steps, negatives, rank falls", histories())
    print("permutations, completions", completions())
    print("parameter levels", exponents())
