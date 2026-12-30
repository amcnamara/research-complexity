"""Independent exact checks for the finite-box review. Use python3 -B."""
from fractions import Fraction as Fr
from itertools import product
from random import Random


def subsets(m):
    return [tuple(i for i in range(m) if bits >> i & 1) for bits in range(1 << m)]


def totals(x, shares):
    y = [[v * k // 2 for v, k in zip(row, r)] for row, r in zip(x, shares)]
    return (tuple(map(sum, y)), tuple(sum(a[j]-b[j] for a, b in zip(x, y))
                                    for j in range(len(x[0]))))


def exercise(x, b, c, n, shift, known=None):
    """Exact units 1/(2048n), step 2. An optional certified large optimizer."""
    unit = 2048*n
    p, q = len(b), len(c)
    xt = list(zip(*x))
    assert all(abs(w-unit)*128 <= unit for row in x for w in row)
    assert all(0 <= v <= sum(row) for m, t in ((x, b), (xt, c))
               for row, v in zip(m, t))

    def cut(a, j):
        return sum(x[u][v] for u in a for v in j)-sum(b[u] for u in a)-sum(c[v] for v in j)

    if known is None:
        table = {(a, j): cut(a, j) for a in subsets(p) for j in subsets(q)}
        opt = max(table.values())
        wins = [s for s, v in table.items() if v == opt]
    else:
        a, j, opt = known
        assert cut(a, j) == opt
        wins = [(a, j)]

    def floor_grid(v):
        return (v-shift)//2*2+shift

    def order(z):
        return sorted(range(len(z)), key=lambda i: (z[i], -i))

    def k(v, size):
        # Resolve half-integer ties downward, including on the unshifted grid.
        return max(0, min(size, (v+unit//2-1)//unit))

    def step(m, t, z, other):
        pi = order(other)
        return [floor_grid(v-sum(row[j]-unit for j in pi[:k(s, len(pi))]))
                for row, v, s in zip(m, t, z)]

    def cost(m, t, z, chosen):
        gaps = [v-sum(row[j] for j in chosen) for row, v in zip(m, t)]
        return sum(max(0, 2*abs(s-len(chosen)*unit-g)-abs(g)) for s, g in zip(z, gaps))

    def potential():
        return [cost(x, b, z, j)+cost(xt, c, w, a) for a, j in wins]

    def prefix(z, a):
        return set(order(z)[:len(a)]) == set(a)

    def allows(z, a, h, size):
        return all((k(v, size) <= h if i in a else k(v, size) >= h) for i, v in enumerate(z))

    z, w = list(map(floor_grid, b)), list(map(floor_grid, c))
    if known and a:
        assert not prefix(z, a) and not prefix(w, j)
        assert not allows(z, a, len(j), q) and not allows(w, j, len(a), p)
    prev = potential()
    for _ in range((2*n-1).bit_length()):
        z, w = step(x, b, z, w), step(xt, c, w, z)
        now = potential()
        assert all(16*new <= old+16*4*(p+q) for new, old in zip(now, prev))
        prev = now
    assert 8*max(prev) < unit
    for a, j in wins:
        assert prefix(z, a) or prefix(w, j)
        assert allows(z, a, len(j), q) and allows(w, j, len(a), p)

    def evaluate(m, t, other_t, z, w):
        pi = order(w)
        h = [k(v, len(w)) for v in z]
        d = [sum(row[j] for j in pi[:r])-v for row, v, r in zip(m, t, h)]
        e = [sum(row[j] for row, r in zip(m, h) if r < pos)-other_t[j]
             for pos, j in enumerate(pi, 1)]
        scores, penalties = [], 0
        for ell in range(len(w)+1):
            restricted = sum(e[:ell])+sum(v if r < ell else max(v, 0) if r == ell else 0
                                           for r, v in zip(h, d))
            arms = [sum(row[j] for j in pi[:ell])-v for row, v in zip(m, t)]
            charge = sum(other_t[j] for j in pi[:ell])
            assert restricted == sum(v if r < ell else max(v, 0) if r == ell else 0
                                     for r, v in zip(h, arms))-charge
            free = sum(max(v, 0) for v in arms)-charge
            assert restricted <= free <= opt
            penalties += restricted < free
            scores.append(restricted)
        return max(scores), penalties

    u, i = evaluate(x, b, c, z, w)
    v, j = evaluate(xt, c, b, w, z)
    assert max(u, v) == opt
    return len(wins), int(opt > 0), i+j


def small():
    counts = [0]*5
    for p, q, t in ((1, 1, 1), (1, 3, 2), (2, 2, 3)):
        n = t+p+q
        for weights in product((127, 129), repeat=p*q):
            x = [tuple(v*16*n for v in weights[a*q:(a+1)*q]) for a in range(p)]
            cases = set()
            for shares in product(range(3), repeat=p*q):
                r = totals(x, [shares[a*q:(a+1)*q] for a in range(p)])
                counts[4] += r in cases
                cases.add(r)
            # Include tables satisfying all the local bounds which may violate cuts.
            for v in product(range(3), repeat=p+q):
                s = [sum(row)*k//2 for row, k in zip(x+list(zip(*x)), v)]
                cases.add((tuple(s[:p]), tuple(s[p:])))
            for b, c in cases:
                for shift in [0, 1]:
                    result = exercise(x, b, c, n, shift)
                    counts[0] += 1
                    for i, x_i in enumerate(result, 1):
                        counts[i] += x_i
    # Two distinct directed cycles and the fractional center agree at all selectors.
    x = [[2048*7]*2 for _ in range(2)]
    alt = [totals(x, [[s, 2-s], [2-s, s]]) for s in range(3)]
    assert len(set(alt)) == 1
    assert [exercise(x, *pair, 7, 1) for pair in alt] == [(2, 0, 0)]*3
    print("small: instances, winners, positive optima, strict restrictions, duplicate splits", *counts)


def reversed_orders():
    # All internal edges are heavy. Two special inside vertices own all
    # incident internal weight except for their shared edge, split in half.
    m = 130
    n = 2*(m+1)+3
    x = [[(129 if max(a, j) < m else 127)*16*n for j in range(m+1)]
         for a in range(m+1)]

    def share(a, j):
        if a == j:
            return 1
        if a == m or j == m:
            return 2 if a == m else 0
        return 2 if a == 0 else 0 if j == 0 else 1

    b, c = totals(x, [[share(a, j) for j in range(m+1)] for a in range(m+1)])
    assert b == c
    inside = tuple(range(m))
    for move in [0, 4*n]:
        # A feasible cut has value at most zero. This perturbation
        # increases any cut by at most 2*move, attained at (inside,inside).
        v = (b[0]-move, *b[1:-1], b[-1]+move)
        _, _, missed = exercise(x, v, v, n, 1, (inside, inside, 2*move))
        print("two initial inversions: transfer, optimum, strict restrictions",
              Fr(move, 2048*n), Fr(move, 1024*n), missed)


def oscillating():
    # Half-splits with balanced signs. The low-weight diagonal blocks
    # make the two groups exchange order as the guesses are updated.
    m = 128
    n = 4*m+2
    x = [[(127 if a//m == j//m else 129)*16*n for j in range(2*m)] for a in range(2*m)]
    b = (m*2048*n,)*(2*m)
    assert all(sum(row) == 2*v for row, v in zip(x, b))
    assert x == [list(row) for row in zip(*x)]
    _, _, strict = exercise(x, b, b, n, 1, ((), (), 0))
    assert strict > 0
    print("oscillating groups: strict restrictions", strict)


def clip_bit(v, margin):
    return max(0, min(1, (v+margin)/(2*margin)))


def masked(bit, value, bound):
    assert bit in (0, 1) and abs(value) <= bound
    return min(max(value, 0), bit*bound) - min(max(-value, 0), bit*bound)


def guards():
    n = 5
    eta = Fr(1, 1024*n)
    first, last = -2*n/eta, 3*n/eta
    assert first.denominator == last.denominator == 1
    lo, hi = int(first), int(last)

    def check(raw, theta, eps):
        # Greedy bits, plus both final interval inequalities.
        y = lo
        valid = True
        for bit in reversed(range((hi-lo).bit_length())):
            u = clip_bit(raw-(theta+(y+(1 << bit))*eta), eps)
            valid &= min(u, 1-u) == 0
            y += u*(1 << bit)
        valid &= y <= hi and theta+y*eta+eps <= raw <= theta+(y+1)*eta-eps
        if valid:
            assert y == (raw-theta)//eta
        return valid

    # Prices converge to the exactly tied center of the 2 by 2 unit matrix.
    # Small transfers on one edge change its two endpoint totals in opposite ways.
    for depth in [2, 15, 127]:
        menu = {Fr(1), Fr(0), Fr(2)}
        menu.update(1+s*eta/2**r for r in range(1, depth+1) for s in [-1, 1])
        theta = eta/2**(depth+1)
        eps = theta/3
        assert all(check(v+s*eps, theta, eps) for v in menu for s in [-1, 0, 1])
        for k in [-1, 0, 1, 1024*n]:
            for i in range(-4, 5):
                assert check(theta+k*eta+i*eps/2, theta, eps) == (abs(i) >= 2)
        print("guard: menu totals, margin", len(menu), eps)


def combine(a, b, sign=1):
    return [[x+sign*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def quadrants(m):
    r = len(m)//2
    return [[row[j:j+r] for row in m[i:i+r]] for i in (0, r) for j in (0, r)]


def seven(a, b, bound):
    """Only leaf products are needed. Encode the integer input by switches."""
    if len(a) == 1:
        u, v = a[0][0], b[0][0]
        assert -bound <= u <= bound and abs(v) <= bound*2
        w, total = 0, -bound*v
        for bit in reversed(range((2*bound).bit_length())):
            power = 1 << bit
            pick = clip_bit(u+bound-w-power+Fr(1, 2), Fr(1, 2))
            w += pick*power
            total += power*masked(pick, v, 2*bound)
        assert w == u+bound and total == u*v
        return [[total]]
    x, y, z, t = quadrants(a)
    e, f, g, h = quadrants(b)

    def mul(u, v):
        return seven(u, v, bound)

    plus = combine

    def minus(u, v):
        return combine(u, v, -1)

    p = mul(plus(x, t), plus(e, h))
    q = mul(plus(z, t), e)
    r = mul(x, minus(f, h))
    s = mul(t, minus(g, e))
    u = mul(plus(x, y), h)
    v = mul(minus(z, x), plus(e, f))
    w = mul(minus(y, t), plus(g, h))
    tl = plus(minus(plus(p, s), u), w)
    tr, bl = plus(r, u), plus(q, s)
    br = plus(plus(minus(p, q), r), v)
    return [a+b for a, b in zip(tl+bl, tr+br)]


def batch(sources, requests):
    # Unique serials distinguish duplicates. Sources precede requests.
    rows = [(address, 0, i, value) for i, (address, value) in enumerate(sources.items())]
    rows.extend((a, 1, i, 0) for i, a in enumerate(requests))
    out = []
    active = None
    for address, kind, serial, v in sorted(rows):
        if kind == 0:
            active, val = address, v
        else:
            assert address == active
            out.append((serial, val))
    return [val for _, val in sorted(out)]


def blocked(matrix, orders, lengths, width):
    p, q, t = len(matrix), len(matrix[0]), len(orders)
    n = 1 << (max(p, q, t)-1).bit_length()

    def pad(m):
        return [list(r)+[0]*(n-len(r)) for r in m]+[[0]*n for _ in range(n-len(m))]

    ranks = [[pi.index(j)+1 for j in range(q)] for pi in orders]
    bins = {}
    for h in range(0, q+1, width):
        flags = [[int(rank <= h) for rank in row] for row in ranks]
        bins[h] = seven(pad(flags), pad(list(zip(*matrix))), n)
    source = {(i, s): j for i, pi in enumerate(orders) for s, j in enumerate(pi, 1)}
    data = {(a, j): matrix[a][j] for a in range(p) for j in range(q)}
    tails, ans = [], {}
    for i, a in product(range(t), range(p)):
        target = lengths[i][a]
        base = max(b for b in bins if b <= target)
        ans[i, a] = bins[base][i][a]
        for s in range(1, width+1):
            use = base+s <= target
            tails.append((i, a, (i, base+s) if use else (0, 1), int(use)))
    labels = batch(source, [r[2] for r in tails])
    values = batch(data, [(r[1], j) for r, j in zip(tails, labels)])
    for (i, a, _, use), value in zip(tails, values):
        ans[i, a] += masked(use, value, 2)
    for (i, a), value in ans.items():
        assert value == sum(matrix[a][j] for j in orders[i][:lengths[i][a]])
    return ans


def blocks():
    rng = Random(78061)
    queries = 0
    for p, q, t in ((1, 1, 1), (3, 5, 6), (7, 3, 4), (2, 7, 2)):
        x = [[Fr(rng.randrange(127*7, 129*7+1), 128*7) for _ in range(q)] for _ in range(p)]
        orders = [rng.sample(range(q), q) for _ in range(t)]
        h = [[rng.randrange(q+1) for _ in range(p)] for _ in range(t)]
        h[0][0], h[-1][-1] = 0, q
        left = [sorted(range(p), key=row.__getitem__) for row in h]
        lengths = [[sum(r <= pi.index(j) for r in row) for j in range(q)]
                   for pi, row in zip(orders, h)]
        for m in (x, [[v-1 for v in row] for row in x]):
            for width in (1, 3, max(p, q)+1):
                queries += len(blocked(m, orders, h, width))
                reverse = blocked(list(zip(*m)), left, lengths, width)
                for (i, j), value in reverse.items():
                    assert value == sum(m[a][j] for a in range(p) if h[i][a] <= orders[i].index(j))
                queries += len(reverse)
    print("signed and unsigned blocked prefix queries", queries)


def collision():
    """An actual 3-bit word table. Use its full support for this tiny test.
    Add two signed gates whose contribution to the output cancels identically.
    """
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def add(*xs):
        return tuple(map(sum, zip(*xs)))

    def scale(c, v):
        return tuple(c*a for a in v)

    words = [(s, a, j, s*a, s*j, a*j) for s, a, j in product((0, 1), repeat=3)]
    zero = words[0]
    d = (0, 0, 0, 0, 0, 1)
    # Coefficients of the input and previous gates for each branch.
    gates = [((zero, {} if i == 0 else {i-1: 1}), (word, {}))
             for i, word in enumerate(words[1:])]
    gates += [((zero, {}), (d, {})), ((scale(2, d), {7: -1}), (scale(-1, d), {7: 1}))]
    # The final two gates give s=max(0,u), r=2*s-u. Output h6+u-2*s+r.
    e = [0]*6+[1, -2, 1]
    budget = [0]*9
    for i in reversed(range(9)):
        budget[i] = 1+abs(e[i])+sum(2*budget[j]*max(abs(b.get(i, 0)) for _, b in gates[j])
                                       for j in range(i+1, 9))

    def split(leaves):
        # Reserve one unit at gate 6 for routing to a chosen word in Q,
        # and two in the outer lift. Send all other tournament mass left.
        nu = len(leaves)-1
        flows = [None]*9
        image = scale(nu, d)
        for i in reversed(range(9)):
            total = budget[i]+nu*e[i]+sum(b.get(i, 0)*p for j in range(i+1, 9)
                                          for (_, b), p in zip(gates[j], flows[j]))
            assert 1 <= total <= 2*budget[i]
            right = leaves.count(i+1) if i < 7 else (0 if i == 7 else total)
            assert 0 <= right <= total
            flows[i] = total-right, right
            image = add(image, *(scale(p, a) for (a, _), p in zip(gates[i], flows[i])))
        return image, sum(flows, ())

    columns = {}
    for i, j in product(range(8), repeat=2):
        z, _ = split([i])
        y = add(z, words[j])
        point, flow = split([i, j])
        assert point == y
        columns.setdefault(y, flow)
    assert len(columns) == 36
    rows = [(2, 0, 0, -x*s/2, -x*(2-s)/2, x)
            for s in range(3) for x in (Fr(127, 128), Fr(1), Fr(129, 128))]
    for w in rows:
        assert max(dot(w, v) for v in words) == 2
        h, slack = [], []
        for gate in gates:
            vals = [dot(a, w)+sum(c*h[k] for k, c in b.items()) for a, b in gate]
            h.append(max(vals))
            slack.extend(h[-1]-v for v in vals)
        assert dot(d, w)+dot(h, e) == 2
        for y, flow in columns.items():
            assert min(flow) >= 0 and min(slack) >= 0
            assert dot(slack, flow) == 2+dot(budget, h)-dot(w, y)
    print("collision: decompositions, sums, row-column checks", 64, len(columns),
          len(rows)*len(columns))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    small()
    reversed_orders()
    oscillating()
    guards()
    blocks()
    collision()
