"""Integer checks for the one-copy change. The input graph has no output."""
from itertools import combinations, product

K = 3
PAIRS = tuple(combinations(range(K), 2))
D = K + len(PAIRS)
# Wires 0 through D are height and base prices. Wire D+1 is zero.
OLD = []
LABELS = list(product((0, 1), repeat=K))
for x in LABELS:
    terms = x + tuple(x[i]*x[j] for i, j in PAIRS)
    u = D+1
    for j, active in enumerate(terms, 1):
        if active:
            OLD.append(('+', u, j))
            u = D+1+len(OLD)
    OLD.append(('m', 0, u))
# Discarded, repeated and entirely flat comparisons.
OLD.extend([('m', 1, 1), ('+', 0, 0), ('m', D+1, D+1)])
S = len(OLD)
Q = 1 << (2*S+2)
PIVOTS = [i for i, (op, _, _) in enumerate(OLD, 1) if op == 'm']


def row(y, a=0):
    """Signed columns, one per physical maximum after triangular changes."""
    peak = y[0]
    cols = []
    for raw in y[1:]:
        peak = max(peak, raw)
        cols.append(peak)
    p = max(peak, 0)
    t = p-peak
    u = max(0, y[3])
    w = max(0, y[3]+2*t)
    guard = max(a, 2*u-p)
    cols.extend([p, u, w, guard])
    vals = [a, *y, 0]
    changes = []
    for i, (op, j, h) in enumerate(OLD, 1):
        l, r = vals[j], vals[h]
        if op == 'm':
            l += (Q*(w-u)) << (8*i)
            r += t << (9*i)
            changes.append(l-r)
            vals.append(max(l, r))
            cols.append(vals[-1])
        else:
            vals.append(l+r)
    return cols, changes, t, w-u, a-(2*u-p)


def check(rows, pivot):
    cols = [row(y)[0] for y in rows]
    delta = [x-2*y+z for x, y, z in zip(*cols)]
    assert delta[pivot] > 0 and not any(delta[:pivot])


def independence():
    # All three-price displacements stay on the simple empty wall.
    for j in range(1, D):
        def prices(h):
            y = [-10]*D
            y[0], y[j] = -4, -4+h
            return y
        check([prices(h) for h in (-1, 0, 1)], j-1)
    check([[-10, -10, -10, -10, -10, h] for h in (-1, 0, 1)], D-1)
    check([[-10, -10, -10, h, -10, 4] for h in (-1, 0, 1)], D)
    check([[-10, -10, -10, -4+h, -10, -2] for h in (-1, 0, 1)], D+1)
    check([[-10, -10, -10, 3+h, -10, 6] for h in (-1, 0, 1)], D+2)
    for j, i in enumerate(PIVOTS):
        # Common scale 4Q for the three prices.
        rows = [[-4*Q, -12*Q, -12*Q, -8*Q+(h << i), -12*Q, -12*Q]
                for h in (3, 4, 5)]
        check(rows, D+3+j)
        for r, y in enumerate(rows):
            _, gaps, t, x, _ = row(y)
            assert t == 4*Q and x == ((3+r) << i)
            assert all(d > 0 for d in gaps[:j])
            if r != 1:
                assert gaps[j] < 0 if r == 0 else gaps[j] > 0


def walls():
    count = 0
    for shift in (5, 80):
        b = 1 << shift
        for j, x in enumerate(LABELS):
            # One weak singleton has score +1 or -1. Its incident pairs vanish.
            for pair in (-2, 2):
                y = [(2*x[0]-1), b*(2*x[1]-1), b*(2*x[2]-1), 0, 0, pair]
                a = sum(u*v for u, v in zip(x, y)) + pair*x[1]*x[2]
                _, gaps, t, change, _ = row(y, a)
                assert t == change == gaps[j] == 0
                # Old terminals use a genuine height gap, also at ties
                # of the extra guards. Check a separate strict off region.
                y[3], y[4] = -1, -1
                y[0] *= 4
                y[-1] = 2
                a = sum(u*v for u, v in zip(x, y)) + sum(
                    y[K+i]*x[l]*x[r] for i, (l, r) in enumerate(PAIRS))
                _, gaps, t, change, _ = row(y, a)
                assert t == change == gaps[j] == 0
                assert all(d > 0 for i, d in enumerate(gaps[:len(LABELS)]) if i != j)
                count += 2
        _, _, t, _, diff = row([-1, -b, -b, -b, -b, -b])
        assert t == 1 and diff == 0
        count += 1
    return count


if __name__ == '__main__':
    independence()
    print('old gates', S, 'old maxima', len(PIVOTS),
          'triangular tests', D+3+len(PIVOTS), 'wall checks', walls())
