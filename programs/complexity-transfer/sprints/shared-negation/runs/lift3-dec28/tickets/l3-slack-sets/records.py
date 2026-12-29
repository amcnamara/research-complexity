"""Check the fixed-replacement test for small signed gate networks."""
from itertools import product
from random import Random


def fold(produced, target):
    result = 1
    for v, y in reversed(list(zip(produced, target))):
        result = (v & result) | ((v | result) & (1-y))
    return result


def passes(raw, gates, z=None):
    value = list(raw)
    b = []
    for op, x, y in gates:
        if op == "!":
            value.append(1-value[x] if z is None else z[len(b)])
            b.append(value[x])
        else:
            value.append(value[x] & value[y] if op == "&" else value[x] | value[y])
    return tuple(b), value[-1]


def complement(word):
    return tuple(1-x for x in word)


def compare(x, gates, target):
    v, _ = passes(x, gates, complement(target))
    return fold(v, target)


def sample(rng, n, m):
    # Include shared binary dependencies and allow consecutive NOTs.
    ops = ["!"]*m + ["&", "|"]*5
    rng.shuffle(ops)
    gates = [(op, rng.randrange(n+i), rng.randrange(n+i)) for i, op in enumerate(ops)]
    gates.append((rng.choice(["&", "|"]), n+len(ops)-1, rng.randrange(n+len(ops))))
    return gates


def trial(gates, n, m):
    examples = {x: passes(x, gates) for x in product((0, 1), repeat=n)}
    bits = sorted({b for b, _ in examples.values()})
    words = list(product((0, 1), repeat=m))
    masks = {x: {z for z in words if passes(x, gates, z)[1] == sign}
             for x, (_, sign) in examples.items()}
    for x, (b, _) in examples.items():
        for target in words:
            assert compare(x, gates, target) == (b >= target)

    def members(i, j):
        return [x for x, (b, _) in examples.items() if bits[i] <= b <= bits[j]]

    def fixed(i, j):
        return set.intersection(*(masks[x] for x in members(i, j)))

    # Optimal partition by exhaustive minimization over all earlier ends.
    best = [[]]
    for j in range(len(bits)):
        best.append(min((best[i]+[(i, j, min(ok))] for i in range(j+1)
                         if (ok := fixed(i, j))), key=len))
    parts = best[-1]
    D = len(parts)
    for (i, _, _), (_, j, _) in zip(parts, parts[1:]):
        assert not fixed(i, j)
        selected = members(i, j)
        upper = tuple(max(1-examples[x][0][p] for x in selected) for p in range(m))
        lower = tuple(min(1-examples[x][0][p] for x in selected) for p in range(m))
        assert any(upper not in masks[x] and not examples[x][1] for x in selected)
        assert any(lower not in masks[x] and examples[x][1] for x in selected)

    count = 0
    for mode in (0, 1):
        # Try a wide certificate and a second, input-dependent one at each point.
        # The latter deliberately creates non-nested overlap.
        relevant = [x for x, (_, sign) in examples.items() if sign == mode]
        assert D <= 2*len({examples[x][0] for x in relevant}) + 1
        certified = {x: [] for x in relevant}
        for i in range(len(bits)):
            for j in range(i, len(bits)):
                selected = members(i, j)
                op = min if mode else max
                z = tuple(op(1-examples[x][0][p] for x in selected) for p in range(m))
                for x in selected:
                    if x in certified and z in masks[x]:
                        certified[x].append((j-i, i, j))
        cert = {max(options)[1:] for options in certified.values()}
        for x, options in certified.items():
            index = sum((1 << j)*bit for j, bit in enumerate(x)) % len(options)
            cert.add(options[index][1:])
        count += sum(1 for a, b in cert for c, d in cert if a < c <= b < d)
        cuts = sorted({0, len(bits)} | {p for a, b in cert for p in (a, b+1)})
        assert D <= len(cuts)-1 <= 2*len(cert)+1
        for a, b in zip(cuts, cuts[1:]):
            selected = members(a, b-1)
            z = tuple(op(1-examples[x][0][p] for x in selected) for p in range(m))
            assert all(z in masks[x] for x in selected)

    # The selector sees raw inputs only. The stored b and sign are the oracle.
    for x, (b, sign) in examples.items():
        lo, hi = 0, 1 << (D-1).bit_length()
        while hi-lo > 1:
            mid = (lo+hi)//2
            if mid < D and compare(x, gates, bits[parts[mid][0]]):
                lo = mid
            else:
                hi = mid
        i, j, z = parts[lo]
        assert bits[i] <= b <= bits[j]
        assert passes(x, gates, z)[1] == sign
    return D, count


if __name__ == "__main__":
    rng = Random(291)
    observed = []
    for number in range(1, 5):
        for _ in range(125):
            observed.append(trial(sample(rng, 5, number), 5, number))
    assert sum(t for _, t in observed) > 0
    # All 32 input answers of each sample are required.
    print("networks, maximum parts, strictly interleaved certificates",
          len(observed), max(d for d, _ in observed), sum(t for _, t in observed))
