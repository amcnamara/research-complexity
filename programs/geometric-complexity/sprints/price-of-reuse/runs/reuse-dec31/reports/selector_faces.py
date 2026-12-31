"""Finite controls for the selector restriction and the exposed payload gap."""
from itertools import product


def check_restrictions(d=3, t=3, payloads=2):
    labels = tuple(product((0, 1), repeat=d))
    controls = tuple(product((0, 1), repeat=t))
    zero = (0,) * payloads
    atoms = list(product(range(d), controls, product((0, 1), repeat=payloads)))
    count = tuples = 0
    for h in range(t):
        for path in product(labels, repeat=h + 1):
            parent = [w for w in atoms if all(w[1][j] == path[j][w[0]] for j in range(h))]
            current = path[h]
            child = [w for w in parent if w[1][h] == current[w[0]]]
            # A nonuniform linearized objective with this complete winning set.
            def price(w):
                i, u, _ = w
                return (i + 1) * (u[h] - current[i]) ** 2 - 7

            assert {w for w in parent if price(w) == -7} == set(child)
            per_selector = []
            for i in range(d):
                allowed = [w for w in parent if w[0] == i and w[2] == zero]
                low = min(map(price, allowed))
                survivors = [w for w in allowed if price(w) == low]
                assert low == -7
                assert survivors == [w for w in child if w[0] == i and w[2] == zero]
                assert len(survivors) == 2 ** (t - h - 1)
                assert {w[1][h] for w in allowed} == {0, 1}
                per_selector.append(survivors)
                count += 1
            for chosen in product(*per_selector):
                assert tuple(w[1][h] for w in chosen) == current
                tuples += 1
    return count, tuples


def check_exposure(d=6):
    # Sentinel is payload zero. All negative atoms have every payload bit zero.
    count = 0
    for mask in product((0, 1), repeat=d-1):
        if not any(mask):
            continue
        c = (1,) + tuple(-x for x in mask)
        for y in product((0, 1), repeat=d):
            value = sum(c[i]**2*y[i] for i in range(d))
            value += 2 * sum(c[i]*c[j]*y[i]*y[j] for i in range(d) for j in range(i))
            assert value == (y[0]-sum(x*z for x, z in zip(y[1:], mask)))**2
            if not any(y):
                assert value == 0
            count += 1
    return count


if __name__ == "__main__":
    count, tuples = check_restrictions()
    assert (count, tuples) == (1752, 1536)
    print(count, "intersections,", tuples, "tuples,", check_exposure(), "payload gaps")
