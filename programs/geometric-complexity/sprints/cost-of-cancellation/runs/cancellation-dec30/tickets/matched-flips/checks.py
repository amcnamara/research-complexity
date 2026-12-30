"""Exact small-instance checks of the matched-flips product. Standard library."""

from fractions import Fraction
from itertools import product
from math import comb


# Only the tiny choice of products in product.md and rewiring.md.
# Rows, columns, selectors and flags all have two possible indices.
SIDE = (0, 1)
PAIRS = tuple(product(SIDE, repeat=2))
OPTIONS = PAIRS + ((0, -1), (1, -1))
RAW = tuple((s, *p) for s in "xuv" for p in PAIRS) + tuple(
    ("z", *p) for p in OPTIONS) + (("nu",),)
X = (2, 4, 6, 8)  # multiply the open-box prices by ten
P = 80


def lin(*terms):
    out = {}
    for coeff, form in terms:
        if not coeff:
            continue
        for key, value in form.items():
            out[key] = out.get(key, 0) + coeff * value
    return {k: v for k, v in out.items() if v}


def add(*signals):
    return lin(*((1, x) for x in signals))


def sub(x, y):
    return lin((1, x), (-1, y))


def product_graph(modified):
    # A signal is an affine combination of raw prices and earlier hinges.
    # Keep the same object for every shared signal.
    gates, first = [], {}

    def raw(s, *ij):
        return {(s, *ij): 1}

    def hinge(gap):
        gates.append(gap)
        return {len(gates)-1: 1}

    def maximum(x, y):
        return add(y, hinge(sub(x, y)))

    def minimum(x, y):
        return sub(x, hinge(sub(x, y)))

    def absolute(x):
        return maximum(x, lin((-1, x)))

    def fold(op, terms):
        head, *tail = terms
        for other in tail:
            head = op(head, other)
        return head

    data = {(a, b): raw("x", a, b) for a, b in PAIRS}
    u = {(i, a): raw("u", i, a) for i, a in PAIRS}
    v = {(j, b): raw("v", j, b) for j, b in PAIRS}
    local = {}
    for i, j in PAIRS:
        terms = []
        for a, b in PAIRS:
            m = maximum(hinge(u[i, a]), v[j, b])
            terms.append(maximum(add(u[i, a], v[j, b], data[a, b]), m))
        local[i, j] = add(*terms)
    w = add(*local.values())
    bottom = fold(minimum, [absolute(x) for x in (*u.values(), *v.values())])
    radius = fold(maximum, [absolute(x) for x in data.values()])
    mu = hinge(lin((1, bottom), (-3, radius)))

    def offsets(bank, multiplier):
        terms = {}
        for col in SIDE:
            rank = add(*(minimum(hinge(bank[i, col]), bottom) for i in SIDE))
            for k in (1, 2):
                b = lin((2*multiplier, rank), (-(2*k-1)*multiplier, bottom))
                terms[col, k] = (b, hinge(b))
        return terms

    left = offsets(u, 1)
    right = offsets(v, Fraction(11, 2) if modified else 1)
    total = lin(*((4, hinge(x)) for x in (*u.values(), *v.values())))
    for a, b in PAIRS:
        y = {}
        for k in (1, 2):
            shift, base = left[a, k]
            first[a, b, k] = len(gates)
            y = add(y, sub(hinge(add(data[a, b], shift)), base))
        for j in (1, 2):
            shift, base = right[b, j]
            total = add(total, sub(hinge(add(y, shift)), base))
    lower = sub(w, mu)
    if modified:
        lower = maximum(add(w, raw("nu")), lower)
    common = maximum(lower, minimum(total, add(w, mu)))
    choices = {}
    for p in PAIRS:
        correction = add(*(t for r, t in local.items() if r != p))
        choices[p] = add(raw("z", *p), sub(common, correction))
    for i in SIDE:
        choices[i, -1] = lin((1, raw("z", i, -1)),
                             (2, add(*(hinge(u[i, a]) for a in SIDE))))
    output = fold(maximum, choices.values())
    for g, gap in enumerate(gates):
        assert all(not isinstance(k, int) or k < g for k in gap)
    return gates, output, first


def direct_scores(prices, modified):
    scores = {}
    for i, j in OPTIONS:
        value = prices["z", i, j]
        if j == -1:
            value += sum(2*max(0, prices["u", i, a]) for a in SIDE)
        else:
            for a, b in PAIRS:
                u, v = prices["u", i, a], prices["v", j, b]
                value += max(0, u, v, u+v+prices["x", a, b])
            if modified:
                value += max(0, prices["nu",])
        scores[i, j] = value
    return scores


def grid(graph, modified):
    gates, output, _ = graph
    # Two marker magnitudes, all signs, differing addresses, and the optional
    # bit. Include invalid margins, clamp switches and ties outside the tests.
    seen = 0
    for u0, v0, x, nu, extra in product((-6, -1, 0, 3), repeat=5):
        price = {k: 0 for k in RAW}
        price.update({("u", i, a): u0 + 2*i - a for i, a in PAIRS})
        price.update({("v", j, b): v0 - 2*j + b for j, b in PAIRS})
        price.update({("x", a, b): x*(a+1) + b for a, b in PAIRS})
        price["nu",] = nu
        price["z", 0, -1] = extra
        price["z", 1, 0] = -extra
        for g, gap in enumerate(gates):
            price[g] = max(0, sum(v*price[k] for k, v in gap.items()))
        assert sum(v*price[k] for k, v in output.items()) == max(direct_scores(price, modified).values())
        seen += 1
    print(f"all-price control: {seen} direct comparisons, modified={modified}")


def center(A, C):
    price = {("x", *h): x for h, x in zip(PAIRS, X)}
    price.update({("u", i, a): (2*A[i, a]-1)*(P//2) for i, a in PAIRS})
    price.update({("v", j, b): (2*C[j, b]-1)*(P//2) for j, b in PAIRS})
    price["nu",] = -2*P
    for i, j in OPTIONS:
        z = P - P*sum(A[i, a] for a in SIDE)
        if j >= 0:
            z -= P*sum(C[j, b] for b in SIDE)
            z -= sum(A[i, a]*C[j, b]*price["x", a, b] for a, b in PAIRS)
        price["z", i, j] = z
    return price


def incident(graph, A, C, price, option, parity):
    gates, output, _ = graph
    # Perturb this address upward first, then each raw axis in order.
    # This gives open continuations for the finite list of substituted forms.
    raw = RAW if parity == 1 else RAW[::-1]
    forms = {k: {k: 1} for k in raw}
    mask, forward = [], []
    for g, gap in enumerate(gates):
        grad = lin(*((v, forms[k]) for k, v in gap.items()))
        value = sum(v*price[k] for k, v in grad.items())
        tie = grad.get(("z", *option), 0)
        if not tie:
            tie = next((parity*grad[k] for k in raw if k in grad), 0)
        active = (value if value else tie) > 0
        mask.append(active)
        forms[g] = grad if active else {}
        slope = tuple(grad.get(("x", a, b), 0)
                      - sum(grad.get(("z", i, j), 0)*A[i, a]*C[j, b] for i, j in PAIRS)
                      for a, b in PAIRS)
        if not value:
            assert not any(slope)
        if any(slope):
            sign = 1 if value > 0 else -1
            forward.append((g, int(value < 0), tuple(sign*x for x in slope)))

    # Reverse recurrence through this single physical graph.
    adj = dict(output)
    reverse = {}
    for g in reversed(range(len(gates))):
        incoming = adj.pop(g, 0)
        delta = incoming if mask[g] else 0
        reverse[g, 0], reverse[g, 1] = incoming-delta, delta
        if delta:
            for k, v in gates[g].items():
                adj[k] = adj.get(k, 0) + v*delta
    i, j = option
    true = {("z", i, j): 1}
    true.update({("u", i, a): 2*A[i, a] for a in SIDE})
    if j >= 0:
        true.update({("v", j, b): 2*C[j, b] for b in SIDE})
        true.update({("x", a, b): A[i, a]*C[j, b] for a, b in PAIRS})
    assert all(adj.get(k, 0) == true.get(k, 0) for k in RAW)
    assert sum(adj.get(k, 0)*price[k] for k in RAW) == P
    return forward, reverse


def banks(mask):
    return {h: (mask >> k) & 1 for k, h in enumerate(PAIRS)}


def tables(graph, modified):
    gates, _, first = graph
    directions, records, slots = {}, {}, {}
    for left, right in product(range(16), repeat=2):
        A, C = banks(left), banks(right)
        price = center(A, C)
        assert set(direct_scores(price, modified).values()) == {P}
        words = {}
        for p in OPTIONS:
            forward, word = incident(graph, A, C, price, p, 1)
            assert (forward, word) == incident(graph, A, C, price, p, -1)
            words[p] = word
            assert forward == records.setdefault((left, right), forward)
        differences = {}
        for label in words[0, 0]:
            row = tuple(words[i, j][label] - words[i, -1][label] for i, j in PAIRS)
            differences[label] = row
            if any(row):
                scale = next(x for x in row if x)
                line = tuple(Fraction(x, scale) for x in row)
                assert line == directions.setdefault(label, line)
        slots[left, right] = differences

    # Check every calibration across every actual strict, nonzero-slope label.
    count = 0
    for (left, right), forward in records.items():
        A, C = banks(left), banks(right)
        for p, (i, j) in enumerate(PAIRS):
            for h, (a, b) in enumerate(PAIRS):
                left1 = left ^ (1 << (2*i+a))
                right1 = right ^ (1 << (2*j+b))
                both, lonly, ronly, base = (slots[left1, right1], slots[left1, right],
                                             slots[left, right1], slots[left, right])
                live = []
                for g, side, slope in forward:
                    key = g, side
                    z = both[key][p] - lonly[key][p] - ronly[key][p] + base[key][p]
                    if z:
                        live.append((g, z, slope))
                k = A[0, a] + A[1, a] + 1 - A[i, a]
                expected = tuple((2*A[i, a]-1)*int(h == pos) for pos in range(4))
                assert live == [(first[a, b, k], 1-2*C[j, b], expected)]
                count += 1
    print(f"triangular graph: {len(gates)} maxima, {len(records)} settings, "
          f"{count} forced assignments, {len(directions)} nonzero slot lines")
    # Compare actual joint readings with the single-pair calibrations of a
    # vertex-only section. For groups of size two all subsets occur below.
    changed = 0
    best = Fraction(0)
    for (left, right), forward in records.items():
        A, C = banks(left), banks(right)
        sides = {g: side for g, side, _ in forward}
        for perm in ((0, 1), (1, 0)):
            groups = {}
            for a, b in PAIRS:
                for i, j in enumerate(perm):
                    k = A[0, a] + A[1, a] + 1 - A[i, a]
                    g = first[a, b, k]
                    groups.setdefault((g, sides[g]), []).append(
                        (2*i+j, 2*i+a, 2*j+b, 1-2*C[j, b]))
            gain = Fraction(0)
            for label, group in groups.items():
                correct = 0
                for bits in product((0, 1), repeat=len(group)):
                    l1, r1, total = left, right, 0
                    for (_, ia, jb, sign), bit in zip(group, bits):
                        l1 ^= bit << ia
                        r1 ^= bit << jb
                        total += bit*sign
                    for (p, _, _, sign), bit in zip(group, bits):
                        def get(i, j):
                            return slots[i, j][label][p]
                        actual = get(l1, r1) - get(left, r1) - get(l1, right) + get(left, right)
                        auxiliary = sign*bit
                        assert actual == total
                        changed += int(actual != auxiliary)
                        correct += (actual*sign > 0) == bit
                gain += Fraction(correct, 2**len(group)) - Fraction(len(group), 2)
            best = max(best, gain/8)
    assert changed > 0 and best == Fraction(1, 2)
    print(f"joint readings: {changed} changes from the local section, best advantage {best}")


def paired_counts():
    # Exhaust both sign choices and all subsets in (10), including ties.
    maxima = [Fraction(0)]
    for k in range(1, 9):
        best = Fraction(0)
        for signs in product((-1, 1), repeat=k):
            score = [0]*k
            for subset in product((0, 1), repeat=k):
                change = sum(x*y for x, y in zip(signs, subset))
                for i, s in enumerate(signs):
                    score[i] += (s*change > 0) == subset[i]
            for s, good in zip(signs, score):
                assert good == 2**(k-1) + comb(k-1, signs.count(-s))
            r = signs.count(1)
            gain = Fraction(sum(score)-k*2**(k-1), 2**k)
            assert gain == Fraction(comb(k, r)*(r*r+(k-r)**2), k*2**k)
            best = max(best, gain)
        maxima.append(best)
    for size in (1, 2, 4, 8):
        gamma = max(maxima[i]+maxima[size-i] for i in range(size+1))/size
        print(f"best advantage for l={size}: {gamma}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require assertions enabled")
    for option_bit in (False, True):
        graph = product_graph(option_bit)
        grid(graph, option_bit)
        tables(graph, option_bit)
    paired_counts()
