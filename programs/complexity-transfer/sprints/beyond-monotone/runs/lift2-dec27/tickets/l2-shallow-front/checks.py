"""Small exact regression checks, independent of asymptotic constants."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

rng = Random(81)
star = -1


def transform():
    # Binary cubics modulo X^3 + X + 1, with addition by XOR.
    def times(u, v):
        answer = 0
        while v:
            if v & 1:
                answer ^= u
            u = u << 1 ^ (11 if u & 4 else 0)
            v >>= 1
        return answer

    def evaluate(points, coefficients):
        if len(points) == 1:
            return {points[0]: coefficients[0]}
        a = points[1]
        pairs = {x: times(x, x ^ a) for x in points}
        image = sorted(set(pairs.values()))
        assert len(image) * 2 == len(points)
        left = evaluate(image, coefficients[::2])
        right = evaluate(image, coefficients[1::2])
        return {x: left[y] ^ times(x, right[y]) for x, y in pairs.items()}

    field = range(8)
    assert all(len({times(i, j) for j in field}) == 8 for i in range(1, 8))
    assert set(evaluate(field, [0] * 8).values()) == {0}
    for width in (1, 3, 5, 7):
        degree = width // 2
        supports = set()
        for low in product(field, repeat=degree):
            out = evaluate(field, list(low) + [1] + [0] * (7 - degree))
            support = sum((out[i] != 0) << i for i in range(width))
            supports.add(support)
        for allowed in range(1 << width):
            feasible = any(mask & ~allowed == 0 for mask in supports)
            assert feasible == (allowed.bit_count() > degree)
    print("affine permission masks", sum(2 ** w for w in (1, 3, 5, 7)))


def physical():
    # Join two K5 copies by a switch. At 0 and 5 impose r=s and r+b=1.
    # r,s are ordinary permissions and b is a bypass.
    edges = [(i + k, j + k) for k in (0, 5)
             for i, j in combinations(range(5), 2) if (i, j) != (3, 4)]
    edges += [(3, 8), (4, 9)]
    incident = [[e for e in edges if v in e] for v in range(10)]
    assert all(len(row) == 4 for row in incident)
    guest = [(k, k + i) for k in (0, 5) for i in (1, 2, 3)]
    charge = 4
    checked = Counter()
    for enabled in product(range(2), repeat=6):
        permissions = dict(zip(guest, enabled))
        expected = all((enabled[k] and enabled[k + 1]) or enabled[k + 2]
                       for k in (0, 3))
        ports = []
        for v, row in enumerate(incident):
            ports.append([])
            for address in product(range(2), repeat=4):
                bits = dict(zip(row, address))
                if any(z and e not in permissions for e, z in bits.items()):
                    continue
                if v in (0, 5):
                    r, s, b = (bits[v, v + i] for i in (1, 2, 3))
                    if r != s or r == b:
                        continue
                elif any(z and not permissions[e] for e, z in bits.items()):
                    continue
                ports[v].append(address)
        # Every other address bit is forced to zero on unused edges.
        def coherent(guess):
            return all(tuple(guess.get(e, 0) for e in row) in ports[v]
                       for v, row in enumerate(incident))

        yes = any(coherent(dict(zip(guest, values)))
                  for values in product(range(2), repeat=6))
        assert yes == bool(expected)
        checked[yes] += 1
        if yes:
            continue
        k = next(k for k in (0, 3) if not enabled[k + 2]
                 and not (enabled[k] and enabled[k + 1]))
        center = 5 * (k // 3)
        slopes = {guest[k + 2], guest[k + enabled[k]]}
        # Offsets route the singleton to the failed equation.
        offsets = {(0, 4)} if center == 0 else {(4, 9), (5, 9)}
        for v, row in enumerate(incident):
            for x in ports[v]:
                parity = sum((e in offsets) ^ ((e in slopes) and bit)
                             for e, bit in zip(row, x)) % 2
                assert parity == (v == charge)
    print("two-block physical signs", dict(checked))


def weights(rho):
    imbalance = sum(abs(part.count(1) - part.count(0))
                    for part in [rho[:2], rho[2:]])
    return Fraction(1, 128 ** rho.count(star) * 2 ** imbalance)


def status(term, rho):
    if any(rho[i] == 1 - v for i, v in term):
        return 0
    if any(rho[i] == star for i, _ in term):
        return star
    return 1


def witnesses(dnf, rho, need, history=()):
    if need <= 0:
        yield history
        return
    states = [status(term, rho) for term in dnf]
    if 1 in states or star not in states:
        return
    term = dnf[states.index(star)]
    free = [k for k, (i, _) in enumerate(term) if rho[i] == star]
    for answers in product(range(2), repeat=len(free)):
        child = list(rho)
        for k, bit in zip(free, answers):
            child[term[k][0]] = bit
        yield from witnesses(dnf, child, need - len(free),
                             history + ((term, free, answers),))


def encode_and_decode(dnf, rho, path):
    image = list(rho)
    record = []
    for term, free, answers in path:
        record.append((free, answers))
        for k in free:
            i, bit = term[k]
            assert image[i] == star
            image[i] = bit
    r = sum(len(indices) for indices, _ in record)
    assert weights(rho) <= weights(image) * Fraction(2, 128) ** r
    changed = []
    for positions, answers in record:
        term = next(term for term in dnf if status(term, image) == 1)
        for k, answer in zip(positions, answers):
            i = term[k][0]
            changed.append(i)
            image[i] = answer
    for i in changed:
        image[i] = star
    assert tuple(image) == rho


def switching():
    all_assignments = list(product((star, 0, 1), repeat=5))
    weight = {rho: weights(rho) for rho in all_assignments}
    denominator = sum(weight.values())
    checks = 0
    multiblock = 0
    for width, trial in product(range(1, 4), range(12)):
        dnf = []
        for _ in range(5):
            variables = rng.sample(range(5), rng.randint(1, width))
            dnf.append([(i, rng.randrange(2)) for i in variables])
        for w in range(1, 5):
            bad = 0
            for rho in all_assignments:
                seen = False
                for path in witnesses(dnf, rho, w):
                    encode_and_decode(dnf, rho, path)
                    seen = True
                    checks += 1
                    multiblock += len(path) > 1
                if seen:
                    bad += weight[rho]
            bound = sum(Fraction(8 * width, 128) ** r for r in range(w, w + width))
            assert bad / denominator <= bound
    assert multiblock
    print("decoded paths and paths with repeated steps", checks, multiblock)


def counter():
    checks = 0
    for b in range(1, 10):
        for length in range(b):
            for previous in range(1 << length):
                # Eligible thresholds require complements only at zero bits.
                scale = 1 << (b - length - 1)
                midpoints = [(2 * y + 1) * scale for y in range(1 << length)
                             if (previous & y) == previous]
                assert min(midpoints) == (2 * previous + 1) * scale
                checks += 1
    print("register prefixes, including arbitrary frozen values", checks)


if __name__ == "__main__":
    transform()
    physical()
    switching()
    counter()
