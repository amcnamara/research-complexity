"""Truth-pattern controls for total languages, independent of graph size."""
from itertools import product

BITS = (0, 1)


def decoders():
    count = mixed = conflicting_defaults = wrong = 0
    # Each decoder row is (answer on no, answer on yes, query value).
    rows = list(product(BITS, repeat=3))
    for x, y in product(rows, repeat=2):
        for allowed in ((0,), (1,), (0, 1)):
            used = [(x, y)[i] for i in allowed]
            values = {row[row[2]] for row in used}
            if len(values) != 1:
                wrong += 1
                continue
            v, = values
            defaults = {row[0] for row in used}
            changes = {b for a, b, q in used if q and a != b}
            forced = {b for b in BITS if not changes and 1-b not in defaults}
            assert forced.isdisjoint(changes) and forced | changes == values
            for z in defaults:
                assert z ^ int(1-z in changes) == v
            count += 1
            mixed += len(allowed) == 2
            conflicting_defaults += len(defaults) == 2
    print("valid, mixed, different defaults, rejected", count, mixed,
          conflicting_defaults, wrong)


def expansions():
    checks = 0
    for m0, m1, n0, n1 in product(BITS, repeat=4):
        M, N = (m0, m1), (n0, n1)
        values = {i for i in BITS if M[i] and not N[i]}
        if len(values) != 1:
            continue
        v, = values
        F = {i for i in BITS if not M[1-i]}
        C = {i for i in BITS if M[0] and M[1] and N[1-i]}
        assert F | C == values and F.isdisjoint(C)
        for d in BITS:
            query = v != d
            X = {1-d} if query else set()
            assert F-X <= {d} and all(1-b not in C for b in X)
            for trial in (set(), {0}, {1}, {0, 1}):
                if F-trial <= {d} and all(1-b not in C for b in trial):
                    hit = (1-d in C or (1-d in trial and d not in F))
                    assert hit == query
                    checks += 1
    print("safe extensions and defaults on complementary differences", checks)


if __name__ == "__main__":
    decoders()
    expansions()
