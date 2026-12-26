"""Finite adverse tests for the native conditional claim. No seed hardness test."""
from itertools import combinations, permutations, product
from math import comb, isqrt


def bit(i, j):
    # Rotate the slots so an unused slot can precede an occupied one.
    return 1 << (3 * i + (i + j) % 3)


def selector_supports(h, host, parity, fault=None):
    """Two groups by two selectors. Invalid slots and trailing bits are ignored."""
    m = 3 * h + host % 3
    slots = {bit(i, j): (i, j) for i in range(h) for j in range(h)
             if host >> (i * h + j) & 1}
    # A slot vertex is (group, local bit mask), a selector is (index, 0).
    core = list(product(range(2), [1 << i for i in range(3 * h)])) + [(0, 0), (1, 0)]
    v = 2 * (len(core) - h) + parity
    k = (v + 1) // 2
    fill = k - h - 1
    assert fill >= 0 and v - fill - len(core) == 1 and k > 1

    def label(x, y):
        # A negative label forbids the edge, zero is free, others are flags.
        (a, u), (b, w) = x, y
        if not u:
            assert not w
            return 0 if fault == "selectors" else -1
        if u not in slots:
            return -1
        if not w:
            return u << (m * (2 * a + b))
        if w not in slots or (a != b and fault != "groups"):
            return -1
        i, j = slots[u]
        i2, j2 = slots[w]
        return 0 if i != i2 and j != j2 else -1

    labels = {e: label(*e) for e in combinations(core, 2)}
    used = [flag for flag in labels.values() if flag > 0]
    assert len(used) == len(set(used)) == 4 * len(slots)
    # Every filler joins every core vertex. One isolate touches nothing.
    assert len(labels) + fill * len(core) + comb(fill, 2) + v - 1 == comb(v, 2)
    # Intersect each k-clique with the core and take any h+1 vertices.
    # Conversely each permitted such subset can be padded using all fillers.
    supports = set()
    for subset in combinations(core, k - fill):
        needs = 0
        for pair in combinations(subset, 2):
            needs |= labels[pair]
            if needs < 0:
                break
        if needs >= 0:
            supports.add(needs)
    return m, supports


def check_hosts():
    hosts = maximal = 0
    for h in (1, 2, 3):
        for host in range(1 << (h * h)):
            hosts += 1
            # The reference certificates come directly from permutations.
            good = {sum(bit(i, j) for i, j in enumerate(p)) for p in permutations(range(h))
                    if all(host >> (i * h + j) & 1 for i, j in enumerate(p))}
            for parity in (0, 1):
                m, supports = selector_supports(h, host, parity)
                assert supports == {s << (p * m) for p in range(4) for s in good}

            # Maximal false inputs set every unused and trailing bit to one.
            # Enumerate all deletions only on actual edges.
            universe = (1 << m) - 1
            edges = [bit(i, j) for i in range(h) for j in range(h)
                     if host >> (i * h + j) & 1]
            losing = set()
            for mask in range(1 << len(edges)):
                x = universe ^ sum(b for i, b in enumerate(edges) if mask >> i & 1)
                if not any(x & s == s for s in good):
                    losing.add(x)
            boundary = [x for x in losing if all((x | b) not in losing for b in edges if not x & b)]
            for blocks in product(boundary, repeat=4):
                flags = sum(x << (p * m) for p, x in enumerate(blocks))
                assert all(flags & s != s for s in supports)
                maximal += 1
    print(hosts, "hosts at both parities,", maximal, "maximal losing tuples")


def faults():
    # Diagonal two-edge host. Each actual copy has at most one active edge.
    for parity in (0, 1):
        m, intact = selector_supports(2, 0b1001, parity)
        for error, flags in (
            ("groups", bit(0, 0) | (bit(1, 1) << (2 * m))),
            ("selectors", bit(0, 0) | (bit(0, 0) << m)),
        ):
            _, broken = selector_supports(2, 0b1001, parity, error)
            assert all(flags & s != s for s in intact)
            assert flags in broken

    # On a pair of single bits let p=x, z=NOT p, W=NOT z OR y.
    # Replacing z by one alone breaks the x=1 row when y=0.
    def continuation(z, y):
        return not z or y

    for x, y in product((False, True), repeat=2):
        assert continuation(not x, y) == (x or y)
        replaced = continuation(True, False)
        assert (x or replaced) == x
        if x:
            assert replaced != x
    print("Both dropped edge constraints and the omitted output repair detected")


def budgets():
    cases = panels = selectors = 0
    exponents = set(range(5, 132)) | {2**j + i for j in range(8, 13) for i in (-1, 0, 1)}
    for e in sorted(exponents):
        # Find the first triangular length at or above 2^e by integer inversion.
        start = (1 + isqrt(1 + 8 * (2**e - 1))) // 2 + 1
        assert comb(start - 1, 2) < 2**e <= comb(start, 2)
        for v, c, A in product(range(start - 2, start + 2), (1, 2, 3, 7, 31),
                               (1, 2, 3, 4, 6, 7, 8, 15, 16, 31, 32)):
            n, k = comb(v, 2), (v + 1) // 2
            L = n.bit_length() - 1
            r = L.bit_length() - 1
            C = c * (A + 1)
            loss = (2048 * C - 1).bit_length()
            q = L - r - loss
            if q < 0:
                continue
            cases += 1
            assert 2**(loss - 1) < 2048 * C <= 2**loss
            m = C * (L + 1)
            assert 512 * m * (1 << q) <= n and n**A < 1 << (m // c)
            # The pin's panel count is asymptotic. Test it when the explicit
            # sufficient vertex inequalities in the review hold.
            d, h = (m - 1).bit_length(), m // 3
            D, J = (2 * d)**d, comb(2 * d, 2)**d
            t = 2 * D + 1
            u = k - (2 * m + h + t)
            reserved = J * (3 * h + t)
            assert 4 * m * J >= D * D
            if u >= 0 and 4 * (reserved + 3 * D + 1) <= v:
                a = (v - u - reserved) // (3 * D)
                assert 12 * a * D >= v
                assert 512 * m * J * a * a >= n and J * a * a >= 1 << q
                panels += 1

            for size in (m, C * L):
                if L < A or 4 * (size + 2) > v:
                    continue
                rows = (v + 8 * size - 1) // (8 * size)
                columns = (v + 7) // 8
                fill = k - size // 3 - 1
                assert fill >= 0 and fill + rows * size + columns <= v
                assert rows * columns >= 1 << q and n**A < 1 << (size // c)
                selectors += 1
    assert panels and selectors
    print(cases, "budget cases,", panels, "panel fits,", selectors, "selector fits")


if __name__ == "__main__":
    check_hosts()
    faults()
    budgets()
