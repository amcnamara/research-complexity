"""Integer checks of the joint support factorization in translations.md."""
from collections import Counter, defaultdict
from itertools import combinations, product

counts = Counter()
D = 12  # pin denominators
SIGNS = (-1, 1)


def pivot(a, b, z, moving=False):
    n = len(a)
    j = next((i for i in range(n) if b[i] and z[i]), None)
    p = [int(i == j) for i in range(n)]
    null = int(j is None)
    cost = null
    for i in range(n):
        one = 1 - z[i] - null*b[i]
        assert one >= 0
        cost += (1-a[i])*p[i] + a[i]*one
        for h in range(n):
            if i == h:
                continue
            other = z[h] - p[h]*b[i] + moving*(1-z[i])
            assert other >= 0
            cost += a[i]*(1-a[h])*other
            if i < h:
                cost += a[i]*a[h]*b[i]*b[h]*(2-p[i]-p[h])
    t = sum(x*y for x, y in zip(a, b))
    lost = sum(x*(1-y) for x, y in zip(a, z))
    extra = sum((1-x)*y for x, y in zip(a, z))
    assert cost == (1-t)**2 + lost*(1 + moving*(n-sum(a))) + sum(a)*extra
    if moving and sum(a):
        prices = [(n+1)*x - sum(a) for x in a]
        assert cost == (1-t)**2 + sum(max(w, 0)-w*y for w, y in zip(prices, z))
    counts["pivot triples", moving] += 1


def power_rows(n, r, active, signs, variant):
    """Return the normalized signed singles and pairs, multiplied by 2D."""
    outside = sorted(set(range(n)) - set(active))
    sigma = dict(zip(active, signs))
    pins = {}
    for i in active:
        if not outside:
            continue
        if variant in (0, 1, 2, 3, 4):
            pins[i, outside[0]] = 3 * variant, 1
        else:
            for z in range(D):
                h = outside[(z*z + i*z + variant) % len(outside)]
                amount = pins.get((i, h), (0, 0))[0] + 1
                pins[i, h] = amount, (-1)**(h + i + variant)
    p, q = [0] * n, [[0] * n for _ in range(n)]
    for i in active:
        p[i] = 2*D*(2-r)*sigma[i]
        for j in active:
            if j != i:
                q[i][j] = -2*D*sigma[i]*sigma[j]
    for (i, j), (amount, sign) in pins.items():
        p[i] -= amount*sigma[i]
        p[j] += amount*sign
        q[i][j] = q[j][i] = amount*sigma[i]*sign
    return p, q, pins, sigma


def check_support(n, p, q, pins, sigma):
    """Compare bit scores at every word with the spin expansion up to a constant."""
    diffs, scores = set(), set()
    for word in product(SIGNS, repeat=n):
        chosen = {i for i, s in sigma.items() if s == word[i]}
        t = len(chosen)
        missed = sum(w for (i, j), (w, s) in pins.items() if i in chosen and word[j] != s)
        score = D*(2*t - t*t)-missed
        scores.add(score)
        linear = sum(p[i]*word[i] for i in range(n))
        pairs = sum(q[i][j]*word[i]*word[j] for i, j in combinations(range(n), 2))
        diffs.add(4*score - linear - pairs)
        counts["word scores"] += 1
    assert len(diffs) == 1 and max(scores) == D


def tests(p, q, r, i, sign):
    """Return all linear prices multiplied by 100*2D."""
    x = -sign * p[i]
    theta, gamma = {3: (155, 64), 4: (130, 36)}.get(r, (118, 0))
    others = [j for j in range(len(p)) if j != i]
    first = [theta*x + s*100*p[j] for j in others for s in SIGNS]
    second = [s*100*q[i][j] - gamma*x for j in others for s in SIGNS] if gamma else []
    return first, second


def certificate(first, second, member):
    margin = 2*D
    yes = min(first) >= margin and (not second or max(second) >= margin)
    no = min(first) <= -margin or (second and max(second) <= -margin)
    assert yes == member and bool(no) != member
    counts["literal certificates"] += 1


def leaf(first, second, member, corner):
    """Walk to one mismatch. Only the side choosing the next child looks at its data."""
    m = len(first)
    predicted = all(corner[:m]) and (not second or any(corner[m:]))
    if predicted == member:
        return None
    if member:
        if not all(corner[:m]):
            return corner.index(0)
        return m + next(i for i, x in enumerate(second) if x >= 2*D)
    if min(first) <= -2*D:
        return next(i for i, x in enumerate(first) if x <= -2*D)
    return m + corner[m:].index(1)


def rectangle_payments(n, r, rows):
    """Test a full rectangle partition for one literal over the indicated row sample."""
    width = len(rows[0][0]) + len(rows[0][1])
    cards, row_sets, col_sets = Counter(), defaultdict(set), defaultdict(set)
    for idx, (first, second, member) in enumerate(rows):
        values = first + second
        for corner in product((0, 1), repeat=width):
            debit = leaf(first, second, member, corner)
            counts["leaf decisions"] += 1
            if debit is None:
                continue
            key = member, debit
            row_sets[key].add(idx)
            col_sets[key].add(corner)
            cards[key] += 1
            val = values[debit]
            assert corner[debit] != member
            payment = n*(max(0, val) - val*corner[debit])
            reserve = 2*D*(1 if member else r)
            assert payment >= reserve
            counts["charged cells"] += 1
    for key, size in cards.items():
        assert len(row_sets[key])*len(col_sets[key]) == size
        counts["nonempty debit rectangles"] += 1


def main():
    for n in range(1, 6):
        for a, b, z in product(product((0, 1), repeat=n), repeat=3):
            pivot(a, b, z)
            pivot(a, b, z, moving=True)
    for n in range(3, 8):
        for r in range(3, n+1):
            sample = []
            for active in combinations(range(n), r):
                for signs in product(SIGNS, repeat=r):
                    for version in (range(7) if r < n else (0,)):
                        p, q, pins, sigma = power_rows(n, r, active, signs, version)
                        if n <= 5 or (len(set(signs)) == 1 and active[0] == 0):
                            check_support(n, p, q, pins, sigma)
                        for i, s in product(range(n), SIGNS):
                            first, second = tests(p, q, r, i, s)
                            member = sigma.get(i) == s
                            certificate(first, second, member)
                            if (i, s) == (0, 1) and len(set(signs)) == 1:
                                sample.append((first, second, member))
            if (n, r) in ((3, 3), (4, 3), (5, 5), (6, 5)):
                rectangle_payments(n, r, sample)
    for key, number in counts.items():
        print(f"{key} = {number}")


if __name__ == "__main__":
    main()
