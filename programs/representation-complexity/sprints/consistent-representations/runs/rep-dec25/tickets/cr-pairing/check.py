"""Independent exact checks of clipped block parities. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def B(n):
    return comb(n, n//2)


def labels(sizes):
    # Bit i is set when sign i is negative. The j-th label bit
    # counts the negative signs of block j modulo two.
    masks, start = [], 0
    for r in sizes:
        masks.append(((1 << r)-1) << start)
        start += r
    return [sum((((x & mask).bit_count() % 2) << i) for i, mask in enumerate(masks))
            for x in range(1 << start)], masks


def row_check():
    # Three labels with two atoms each, including zero measures and ties.
    # Use the smallest nonnegative coefficient S for each column law.
    cases = heavy = fractional = 0
    for g in product(range(4), repeat=6):
        tot = sum(g)
        margin = [2*sum(g[2*i:2*i+2])-tot for i in range(3)]
        active = max(range(3), key=margin.__getitem__)
        e = max(0, margin[active])
        heavy += int(e > 0)
        cap = Q(0)
        for i in range(3):
            for t in g[2*i:2*i+2]:
                if t:
                    charge = margin[i]-sum(max(0, x-t) for x in g[2*i:2*i+2])
                    cap = max(cap, Q(charge, t))
        fractional += int(cap.denominator > 1)
        for w in (0, 1, 3):
            for t in {0, 1, 7, *(w*x for x in g)}:
                for i in range(3):
                    row = sum(min(w*x, t) if j//2 == i else -w*x for j, x in enumerate(g))
                    bound = min(w*e, cap*t) if i == active else -w*e
                    assert row <= bound
                    cases += 1
    print("column laws, heavy, fractional caps, row comparisons:",
          4**6, heavy, fractional, cases)


def all_caps(values, code, count, budget):
    # For integral budget, checking the tail is equivalent to testing
    # every cap. Also count strict upper sets before including each
    # tied band. The latter is only a search for a stronger assertion.
    total = sum(values)
    for c in range(count):
        inside = sorted((v for v, k in zip(values, code) if k == c), reverse=True)
        outside = total - sum(inside)
        assert sum(inside[budget:]) <= outside
        if len(inside) > budget:
            # The maximum of sum min(v,t) - budget*t is at this breakpoint.
            t = inside[budget]
            assert sum(min(v, t) for v in inside) - budget*t == sum(inside[budget:])
    levels = sorted(zip(values, code), reverse=True)
    per_cell = Counter()
    best = 0
    for j, (v, k) in enumerate(levels):
        per_cell[k] += 1
        if j+1 == len(levels) or levels[j+1][0] < v:
            best = max(best, 2*max(per_cell.values())-(j+1))
    return best


def score_cases():
    # Each of the nine cross couplings takes an independent value in
    # {-1,0,1}. Within-side interactions and fields are fixed per family.
    words = list(product((-1, 1), repeat=6))
    code = [int(prod(w[:3]) < 0) + 2*int(prod(w[3:]) < 0) for w in words]
    target = B(3)**2
    pairs = [tuple(x*y for x in w[:3] for y in w[3:]) for w in words]
    centers = [-((w[:3].count(-1)-1)**2 + (w[3:].count(-1)-1)**2)*9 for w in words]
    fields = [2*x[0] - x[1] + x[3] + x[4]*x[5] - 2*x[0]*x[2] for x in words]
    maximum = [0, 0]
    for cross in product((-1, 0, 1), repeat=9):
        score = [sum(a*b for a, b in zip(cross, row)) for row in pairs]
        for i, offset in enumerate((fields, centers)):
            # Add one constant in the log weight to keep all masses integral.
            values = [1 << (s+h+100) for s, h in zip(score, offset)]
            maximum[i] = max(maximum[i], all_caps(values, code, 4, target))
    print("cross matrices, score families, max threshold excesses, budget:",
          3**9, 2, maximum, target)


def compare_cuts(sizes, scores):
    # Use the cartesian square of words, not a loop over allowed masks.
    code, masks = labels(sizes)
    count, budget = 1 << len(sizes), prod(B(r) for r in sizes)
    values = [1 << (s-min(scores)) for s in scores]
    assert len(code) == len(values)
    all_caps(values, code, count, budget)
    words = range(len(code))
    by_mask = {}
    for x, y in product(words, repeat=2):
        if code[x] == code[y]:
            by_mask.setdefault(x ^ y, []).append((x, y))
    whole = len(code)-1
    assert set(by_mask) == {d for d in words if code[d] == 0}
    # Count central pairs directly as a second source for the budgets.
    central = [x for x in words if all((x & m).bit_count() == r//2
                                       for m, r in zip(masks, sizes))]
    hist = Counter(x ^ y for x, y in product(central, repeat=2))
    assert sum(hist.values()) == budget**2 and set(hist) == set(by_mask)
    for d, block in by_mask.items():
        assert len(block) == len(code)
        assert hist[d] == prod(B((d & m).bit_count())*B((~d & m).bit_count()) for m in masks)
        for x, y in block:
            assert (scores[x]+scores[y]+scores[0]+scores[d] ==
                    scores[x & d]+scores[y & d]+scores[x & ~d]+scores[(x & ~d) ^ d])
    exceptional = {0, whole} & set(by_mask)
    k = len(exceptional)
    assert sum(hist[d] for d in by_mask if d not in exceptional) == budget**2-k*budget
    # Integer thresholds on both sides of representative ties.
    top = max(values)
    tests = 0
    for t in {0, 1, top//2, top, top+1}:
        upper, lower = [min(v, t) for v in values], values
        charged = Counter()
        for d, block in by_mask.items():
            pos, neg, paired = Counter(), Counter(), Counter()
            for x, y in block:
                j = code[x]
                pos[j] += upper[x]*upper[y]
                neg[j] += lower[x]*lower[y]
                paired[j] += min(lower[x]*lower[y], t*t)
            outside = sum(neg.values())
            for c in range(count):
                cost = pos[c] - (outside-neg[c])
                charged[c] += cost
                if d in exceptional:
                    assert cost <= t*sum(v for v, z in zip(upper, code) if z == c)
                else:
                    assert cost <= paired[c]-(outside-neg[c]) <= hist[d]*t*t
                tests += 1
        for c in range(count):
            a = sum(v for v, z in zip(upper, code) if z == c)
            b = sum(v for v, z in zip(lower, code) if z != c)
            assert a*a-b*b <= charged[c] <= (budget**2-k*budget)*t*t + k*a*t
            assert (a-budget*t)**2 + (2*budget-k)*t*(a-budget*t) <= b*b
            assert a-b <= budget*t
    return len(by_mask), tests


def cuts():
    masks = tests = cases = 0
    for sizes in ((0,), (0, 0, 0), (1,), (2,), (0, 1, 0, 1), (3, 3),
                  (2, 3, 0), (3, 4), (2, 3, 3), (4, 4), (3, 3, 3)):
        signs = list(product((-1, 1), repeat=sum(sizes)))
        # Opposite sign encodings do not matter here. The block masks
        # use the low bits first, so reverse each tuple explicitly.
        signs = [x[::-1] for x in signs]
        slope = [-sum((i+1)*z for i, z in enumerate(x))**2 for x in signs]
        coupled = [sum((1+(5*i+3*j) % 7)*(-1)**(i*j+j)*z*x[j]
                       for i, z in enumerate(x) for j in range(i))
                   + sum((i-3)*z for i, z in enumerate(x)) for x in signs]
        equality = [sum(a*b for a, b in zip(x, x[len(x)//2:])) for x in signs]
        for scores in ([0]*len(signs), slope, coupled, equality):
            d, n = compare_cuts(sizes, scores)
            masks += d
            tests += n
            cases += 1
    print("cut examples, masks, cell/mask/threshold comparisons:", cases, masks, tests)


def controls():
    # Quadratic thresholds do not inherit the pair comparison simply by
    # substituting indicators. In the negative sum the direction is wrong.
    # Two outside words with opposite scores -1 and 3 demonstrate the issue.
    assert int(-1 > 0) * int(3 > 0) < int(-1 + 3 > 0)
    # Cubic log weights on three signs break the claimed quadratic cap.
    code, _ = labels((3,))
    weights = [1 if c == 0 else Q(1, 16) for c in code]
    charge = sum(w if c == 0 else -w for w, c in zip(weights, code))
    assert charge == Q(15, 4) > B(3)
    # Clipping the negative side would invalidate the heavy-row estimate.
    assert -min(4, 1) > -4
    print("cubic charge and quadratic budget:", charge, B(3))


def list_check():
    # First check the actual full-word mixture with finite penalties at
    # small n. Add an unequal weight on a dense component and one zero.
    total_words = labels_used = 0
    for n in range(1, 6):
        size = 1 << (2*n)
        counts = [(i.bit_count(), j.bit_count())
                  for i, j in product(range(1 << n), repeat=2)]
        masses = Counter(counts)
        P = [Q((3-2*(i % 2))*(3-2*(j % 2)), 4*size) for i, j in counts]
        cap = Q(9, 4*size)
        assert sum(P) == 1
        chosen = {h: mult*Q((3-2*(h[0] % 2))*(3-2*(h[1] % 2)), 4*size)
                  for h, mult in masses.items() if all((2*k-n)**2 <= 64*n for k in h)}
        normal = sum(chosen.values())
        Qmix, components = [Q(0)]*size, []
        for (a, b), mass in chosen.items():
            weight = mass/normal
            raw = [Q(1, 1 << ((2*n+8)*((i-a)**2+(j-b)**2))) for i, j in counts]
            z = sum(raw)
            assert Q(1) - Q(masses[a, b])/z <= Q(1, 256)
            terms = [weight*x/z for x in raw]
            Qmix = [x+y for x, y in zip(Qmix, terms)]
            components.append(terms)
        assert sum(abs(x-y) for x, y in zip(P, Qmix))/2 <= Q(1, 256)
        # All-to-all coupling, with fields. The extra component is a stress test.
        extra = [1 << ((2*i+2*j-2*n)**2 + 2*i) for i, j in counts]
        alpha = Q(1, 200)
        zz = sum(extra)
        components = [[(1-alpha)*x for x in u] for u in components]
        components.extend([[alpha*x/zz for x in extra], [Q(0)]*size])
        proposal = [sum(v) for v in zip(*components)]
        tv = sum(abs(p-v) for p, v in zip(P, proposal))/2
        assert sum(proposal) == 1 and 0 < tv <= Q(1, 100)
        def charge(law):
            return sum(min(x, cap) if i%2 == j%2 == 0 else -x
                       for x, (i, j) in zip(law, counts))
        charges = list(map(charge, components))
        bound = B(n)**2 * cap
        assert max(charges) <= bound
        assert Q(1, 8)-2*tv <= charge(proposal) <= sum(charges) <= len(components)*bound
        labels_used += len(components)
        total_words += size
    print("explicit mixtures, words, labels incl. stress terms:", 5, total_words, labels_used)

    # Large n: exact target truncation and fourth moment only.
    for n in (1, 2, 3, 64, 65, 66, 199, 200, 1024, 2048):
        assert (n+1)*B(n)**2 <= 4**n
        weights = [comb(n, k) for k in range(n+1)]
        assert sum(w*(2*k-n)**4 for k, w in enumerate(weights)) == (3*n*n-2*n)*2**n
        keep = [k for k in range(n+1) if (2*k-n)**2 <= 64*n]
        inside = sum(weights[k]*(3-2*(k % 2)) for k in keep)
        tail = 1-Q(inside, 2**(n+1))**2
        assert tail <= Q(27, 8192)
        assert (len(keep)-1)**2 <= 64*n
        if n > 64:
            assert tail > 0
    assert Q(27, 8192) + Q(1, 256) == Q(59, 8192) < Q(1, 100)
    print("truncation and moments: 10 cases through n = 2048")

if __name__ == "__main__":
    controls()
    cuts()
    row_check()
    score_cases()
    list_check()
