"""Check the ordered fibers and the need to allow earlier coordinates to change."""
from itertools import product
from math import prod


def extract(C, k):
    current = C
    options = {}
    for i in reversed(range(k)):
        bins = {}
        for word in current:
            bins.setdefault(word[i], []).append(word)
        options[i] = {c: group[0] for c, group in bins.items()}
        current = max(bins.values(), key=len)
    base, = current
    for i in range(k):
        choices = options[i]
        assert set(choices) == {z[i] for z in C if z[i+1:] == base[i+1:]}
        assert all(z[i] == c and z[i+1:] == base[i+1:] for c, z in choices.items())
    sizes = [len(options[i]) for i in range(k)]
    assert prod(sizes) >= len(C)
    return base, sizes


def test():
    count = 0
    for q, k in [(2, 4), (3, 2)]:
        cube = list(product(range(q), repeat=k))
        for mask in range(1, 1 << len(cube)):
            C = [z for j, z in enumerate(cube) if mask & (1 << j)]
            extract(C, k)
            count += 1
    print("nonempty subsets", count)
    for k in (2, 4, 7):
        C = [z for z in product(range(2), repeat=k) if sum(z) % 2 == 0]
        a, sizes = extract(C, k)
        lines = [len({z[i] for z in C if z[:i]+z[i+1:] == a[:i]+a[i+1:]})
                 for i in range(k)]
        assert prod(sizes) == len(C) and prod(lines) == 1
        print("even parity", k, "ordered", sizes, "all others fixed", lines)


def lookup(r, b):
    # Each assignment gets b copies of a good witness, modified only on the
    # extra matching. Private request i tests exactly path i. Check both orders.
    tables = list(product(range(b), repeat=r))
    successful = set()
    for rho in tables:
        selected = []
        for i in range(r):
            separate = [int(j == i) for j in range(r)]
            ok = []
            for a in range(b):
                joint = [int(key != a) for key in rho]
                response = [u * v for u, v in zip(separate, joint)]
                assert response == [v * u for u, v in zip(separate, joint)]
                assert sum(response) == int(a != rho[i])
                if not any(response):
                    ok.append(a)
            assert ok == [rho[i]]
            selected.append(ok[0])
        successful.add(tuple(selected))
    assert len(successful) == b**r
    for key in range(b):
        columns = {tuple(int(z == key) for z in rho) for rho in successful}
        assert all(tuple(int(i == j) for i in range(r)) in columns for j in range(r))
    print("requests", r, "slots", b, "distinct assignments", len(successful),
          "singleton columns per slot", r)


if __name__ == "__main__":
    test()
    for size in (2, 3, 4):
        lookup(4, size)
