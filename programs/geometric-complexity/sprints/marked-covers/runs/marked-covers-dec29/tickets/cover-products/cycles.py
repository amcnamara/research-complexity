"""Check only the fixed actions in application.md. No search for actions."""
from collections import Counter
from functools import cache
from itertools import permutations
import json
from math import gcd, lcm
from tempfile import TemporaryFile

from filling import orientations, rows
from transport import (M, Q, append_cap, example, join, response_top,
                       score_case, tour)
from window import cutoff, factors, print_at_cutoff


# A word records, at each starting sheet, (endpoint, low bits, high bits)
# of its lifted generator-edge chain over Z/4. Products act rightmost first.
@cache
def unit(size):
    return tuple((i, 0, 0) for i in range(size))


def product(a, b):
    out = []
    for j, x, y in b:
        k, u, v = a[j]
        out.append((k, x ^ u, y ^ v ^ (x & u)))
    return tuple(out)


def inverse(a):
    out = [None] * len(a)
    for i, (j, x, y) in enumerate(a):
        out[j] = (i, x, y ^ x)
    return tuple(out)


def power(a, n):
    if n < 0:
        return power(inverse(a), -n)
    out = unit(len(a))
    while n:
        if n & 1:
            out = product(out, a)
        a = product(a, a)
        n //= 2
    return out


def partition(a):
    seen, lengths = set(), []
    for i in range(len(a)):
        if i not in seen:
            start = i
            length = 0
            while i not in seen:
                seen.add(i)
                i = a[i][0]
                length += 1
            assert i == start
            lengths.append(length)
    return tuple(sorted(lengths))


def generator(g, pos, fiber):
    return tuple((fiber.index(tuple(g[j - 1] for j in s)), 1 << (pos + i), 0)
                 for i, s in enumerate(fiber))


def slot(a, b, e):
    """Walk until the actual signed local state repeats, then skip whole periods."""
    one = unit(len(a))
    labels, at, raw = [a, b], [0, 1], [one, one]
    u, v = (0, 1) if e > 0 else (1, 0)
    left, walked = abs(e), 0
    while left:
        h = labels[v] if e > 0 else inverse(labels[v])
        raw[at[u]] = product(raw[at[u]], h)
        labels[u] = product(inverse(h), product(labels[u], h))
        labels.reverse()
        at.reverse()
        left -= 1
        walked += 1
        if at == [0, 1] and labels == [a, b] and raw == [one, one]:
            left %= walked
        assert walked <= 160  # bound on this finite test, not a general cutoff
    return labels, at, raw


def lattice(q, d, cycles, A, D):
    assert gcd(q, d) == 1
    for r in cycles:
        assert A % r == d % r == 0
        assert gcd(q, d // r) == 1
        assert (d // r) % D == 0
        assert (q - 1) % D == 0


def relations(data, top, fiber, A, D, *, compare_slots=True):
    """Walk every printer slot, not each letter of the very large output."""
    word, start = data
    b, size, period = len(top), len(fiber), A * D
    original = tour(top, word, range(len(word) + 1), 0, start)
    signs, ends = orientations(2*b, word, start + 1)
    gens = [generator(g, size*i, fiber) for i, g in enumerate(top)]
    one = unit(size)
    labels = [x for g in gens for x in (g, inverse(g))]
    at, raw = list(range(2*b)), [one] * (2*b)
    B = writhe = cost = 0
    recovered, cycles = [], Counter()
    for row in rows(b, word, period):
        for letter, count in row:
            i = abs(letter) - 1
            e2 = count if letter > 0 else -count
            e = (e2 + period // 2) % period - period // 2
            assert abs(e) <= 1
            if e:
                recovered.append(e * (i + 1))
            cost += count
            x, y = labels[i:i+2]
            partition_here = partition(product(x, y))
            cycles[partition_here] += 1
            d = -(e2 - e) // 2
            assert d % period == 0
            lattice(1, d, partition_here, A, D)
            u, v = at[i:i+2]
            B += d * (signs[u] + signs[v]) ** 2
            writhe += e2 * signs[u] * signs[v]
            after = slot(x, y, e2)
            if compare_slots:
                assert slot(x, y, e) == after
            new, perm, paths = after
            labels[i:i+2] = new
            at[i:i+2] = [(u, v)[j] for j in perm]
            for pos, path in zip((u, v), paths, strict=True):
                raw[pos] = product(raw[pos], path)
    assert recovered == list(word)
    assert [signs[j] for j in at] == ends
    assert (writhe - original.writhe) % period == 0
    assert cost == 4 * period * (2*b - 1) * (2*len(word) + b) + (
        1 - 2*period) * sum(1 if i > 0 else -1 for i in word)

    # Closing caps and oriented preferred longitude from the chosen down port.
    rels = [product(a, b) for a, b in zip(labels[::2], labels[1::2])]
    m, full, s = gens[start // 2], one, start
    if start % 2:
        m = inverse(m)
    for _ in range(b):
        back = at[at.index(s) ^ 1]
        assert signs[s] == 1 and signs[back] == -1
        full = product(full, product(raw[s], inverse(raw[back])))
        s = back ^ 1
    assert s == start
    longitude = product(power(m, -writhe), full)
    if compare_slots:
        assert longitude == product(power(m, -original.writhe), full)
    assert original.meridian == original.longitude
    assert [i for i, _, _ in longitude] == [i for i, _, _ in m]
    rels.append(product(m, power(longitude, 15)))
    kcycles = partition(longitude)
    lattice(1 + 15*B, -225*B, kcycles, A, D)
    assert (1 + 15*B)*15 - 225*B == 15
    assert B != 0 and kcycles == ((1, 2, 2) if size == 5 else (2,) * 10)
    assert any(len(set(part)) > 1 for part in cycles)

    chains = []
    for rel in rels:
        assert [i for i, _, _ in rel] == list(range(size))
        chains.extend((x, y) for _, x, y in rel)
    if compare_slots:
        print(" ", size, "K", kcycles, "B/P", B // period,
              "circles", sorted(cycles.items()), "cost", cost)
    return gens, chains


def dependencies(rows):
    """Each mod-two dependence is returned as a mask of input rows."""
    pivots = {}
    for i, x in enumerate(rows):
        z = 1 << i
        while x:
            pivot = x.bit_length()
            if pivot not in pivots:
                pivots[pivot] = x, z
                break
            y, u = pivots[pivot]
            x ^= y
            z ^= u
        if not x:
            yield z


def rank(rows):
    return len(rows) - len(list(dependencies(rows)))


def twos(chains):
    """Eliminate unit pivots mod four, then count invariant factors equal to 2."""
    pivots, even = {}, []
    for x, y in chains:
        while x:
            bit = x & -x
            if bit not in pivots:
                pivots[bit] = (x, y ^ x if y & bit else y)
                break
            u, v = pivots[bit]
            if not y & bit:  # subtract a normalized row, or add it for a 3
                v ^= u
            y ^= v ^ (x & u)
            x ^= u
        if not x:
            even.append(y)
    # Even rows may still have a 2 in a later pivot column. Clear all of them.
    for bit, (u, _) in sorted(pivots.items()):
        even = [y ^ u if y & bit else y for y in even]
    return rank(even)


def obstruction(chains, edges):
    """A separate check via integral lifts of binary cocycles and their carries."""
    cols = [sum((x >> j & 1) << i for i, (x, _) in enumerate(chains))
            for j in range(edges)]
    defects = []
    for z in dependencies(cols):
        w = 0
        for i, (x, y) in enumerate(chains):
            value = (x & z).bit_count() + 2 * (y & z).bit_count()
            assert value % 2 == 0
            w |= ((value // 2) % 2) << i
        if rank(cols + [w]) == rank(cols):
            continue
        if not defects:
            # Exhibit a mod-two dependency detecting a nonzero obstruction.
            u = next(v for v in dependencies([x for x, _ in chains])
                     if (w & v).bit_count() % 2)
            print("  cocycle and detecting relation mask", hex(z), hex(u))
        defects.append(w)
    return rank(cols + defects) - rank(cols)


def homology(gens, chains):
    size = len(gens[0])
    boundary = [(1 << i) ^ (1 << j) for g in gens for i, (j, _, _) in enumerate(g)]
    assert rank(boundary) == size - 1
    for x, y in chains:
        div = [0] * size
        for k, g in enumerate(gens):
            for i, (j, _, _) in enumerate(g):
                bit = k * size + i
                coeff = (x >> bit & 1) + 2 * (y >> bit & 1)
                div[j] += coeff
                div[i] -= coeff
        assert all(v % 4 == 0 for v in div)
    cycles = list(dependencies(boundary))
    rows2 = [x for x, _ in chains]
    defect = twos(chains)
    assert defect == obstruction(chains, len(boundary))
    return cycles, rows2, (len(cycles) - rank(rows2), defect)


def literal(data, b):
    """Check actual output one physical row at a time at the degree-five period."""
    word, start = data
    src = {"strands": 2*b, "crossings": list(word), "start_down": start + 1}
    with TemporaryFile(mode="w+") as stream:
        print_at_cutoff(src, 5, stream, primes_only=True)
        stream.seek(0)
        total = 0
        header = stream.readline().rstrip().removesuffix(',"crossings":[')
        assert json.loads(header + '}')["slope"] == [1, 15]
        for expected in rows(b, word, 1800):
            line = stream.readline().rstrip().removesuffix(",")
            actual = json.loads("[" + line + "]")
            assert actual == [e for e, size in expected for _ in range(size)]
            total += len(actual)
        assert stream.read() == "]}\n"
    print("literal crossings", total)
    return total


def check(name, data, top, *, five=False):
    print(name)
    E = lcm(*range(1, 21))
    A, D = factors(20)
    assert A == E == 232792560 and D == 2 * E
    small, large = (tuple(permutations(range(1, 6), d)) for d in (1, 2))
    f = [small.index(s[:1]) for s in large]
    g, a = relations(data, top, small, A, D)
    h, b = relations(data, top, large, A, D)
    if five:
        assert (g, a) == relations(data, top, small, *factors(5, primes_only=True))
    for u, v in zip(g, h, strict=True):
        assert all(f[j] == u[f[i]][0] for i, (j, _, _) in enumerate(v))
    c, r, invariants = homology(g, a)
    _, t, upstairs = homology(h, b)
    # Two smaller parameters on these particular actions factoring through A5.
    # Do not assume chain agreement with the input at slot boundaries here.
    for d in (1, 2):
        for fiber, original, values in ((small, a, invariants), (large, b, upstairs)):
            gens, changed = relations(data, top, fiber, 30, d, compare_slots=False)
            assert changed != original
            assert homology(gens, changed)[2] == values
    # The first-coordinate map sends four edges to each edge.
    def transfer(x):
        return sum(1 << (20 * k + i) for k in range(len(g))
                   for i, j in enumerate(f) if (x >> (5 * k + j)) & 1)

    for i, rel in enumerate(r):
        total = 0
        for j, k in enumerate(f):
            if k == i % 5:
                total ^= t[20 * (i // 5) + j]
        assert transfer(rel) == total
    tr_rank = rank(t + [transfer(x) for x in c]) - rank(t)
    print("  (b1, nonlifting)", invariants, upstairs, "transfer rank", tr_rank)
    return invariants, upstairs, tr_rank


def main():
    assert [cutoff(m, 1) for m in (1, 2, 31, 32, 33, 64, 65)] == [5]*4 + [6, 6, 7]
    assert factors(5) == (30, 120) and factors(5, primes_only=True) == (30, 60)
    for k in range(5, 129):
        A, D = factors(k)
        E = lcm(*range(1, k+1))
        _, d = factors(k, primes_only=True)
        assert (2*A) % E == E % d == d % 4 == 0 and D == 2*E
        assert all(A*d % (r*d) == 0 and A*D % (2*r*n) == 0
                   for r in range(1, k+1) if r % 2 or r <= k-2
                   for n in range(2, k+1))
    q, braid, constant, active = example()
    word, seam = append_cap(q, braid)
    pos = list(range(2 * q))
    for e in word[:seam]:
        i = abs(e) - 1
        pos[i], pos[i+1] = pos[i+1], pos[i]
    data = word, pos[2*q - 2]
    assert literal(data, q + 2) == 9702023
    both = (2, 0), (9, 0), 2
    assert check("supplied", data, join(q, braid, constant, Q), five=True) == both
    assert check("alternative", data, join(q, braid, active, M), five=True) == both
    assert check("three active", (score_case(2)[0], 0), response_top((1, 1))) == (
        (4, 0), (21, 1), 4)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()
