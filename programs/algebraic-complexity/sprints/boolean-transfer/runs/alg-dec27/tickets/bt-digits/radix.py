"""Exact finite tests for radix.md, over F2. No external packages."""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def toggle(dst, key):
    if key in dst:
        dst.remove(key)
    else:
        dst.add(key)


def mul(A, B):
    C = set()
    for a in A:
        for b in B:
            toggle(C, tuple(x+y for x, y in zip(a, b, strict=True)))
    return C


def cube(A):
    C = set()
    for a in A:
        toggle(C, tuple(int(x > 0) for x in a))
    return C


def rows(F, q):
    result = defaultdict(set)
    for e in F:
        result[tuple(x % y for x, y in zip(e, q))].add(tuple(x//y for x, y in zip(e, q)))
    return dict(result)


def bits(value):
    while value:
        k = (value & -value).bit_length()-1
        yield k
        value ^= 1 << k


def basis(table):
    """Eliminate sparse binary rows, keeping actual rows as generators."""
    pivots, actual, coords = {}, [], {}
    for key, source in table.items():
        row, prior = source.copy(), 0
        while row:
            k = max(row)
            if k not in pivots:
                m = 1 << len(actual)
                actual.append(key)
                pivots[k] = row, prior ^ m
                coords[key] = m
                break
            previous, mask = pivots[k]
            row ^= previous
            prior ^= mask
        else:
            coords[key] = prior
        check = set()
        for j in bits(coords[key]):
            check ^= table[actual[j]]
        assert check == source
    return actual, coords


def chain(F, n):
    """Factor the letter table by taking successive actual suffix bases."""
    residuals, layers = [F], []
    for _ in range(n):
        blocks = defaultdict(set)
        for i, support in enumerate(residuals):
            for key in support:
                blocks[i, key[0]].add(key[1:])
        chosen, transition = basis(blocks)
        layers.append((transition, len(chosen)))
        residuals = [blocks[a] for a in chosen]
    assert residuals == [{()}]
    return layers


def contract(A, B, q, r):
    """Evaluate (7) with sparse transition tables. B=None implements (5)."""
    n = len(q)
    left = chain(A, n)
    right = chain(B, n) if B is not None else None
    out = {(0, 0): {()}}
    for i, (step, _) in enumerate(left):
        get = defaultdict(list)
        for (source, letter), mask in step.items():
            get[source].append((letter, mask))
        dest = defaultdict(set)
        for (u, v), prefix in out.items():
            for a, destinations in get[u]:
                if right:
                    second = right[i][0].get((v, (r[i]-a) % q[i]), 0)
                    c = int(a > r[i])
                else:
                    second, c = 1, int(a != 0)
                for j in bits(destinations):
                    for k in bits(second):
                        for head in prefix:
                            toggle(dest[j, k], head+(c,))
        out = dest
    return out.get((0, 0), set())


def decompose(table):
    keys, values = basis(table)
    functions = [set() for _ in keys]
    for a, flags in values.items():
        for j in bits(flags):
            functions[j].add(a)
    return keys, functions


def check(A, B, q):
    left, right, result = rows(A, q), rows(B, q), rows(mul(A, B), q)
    akeys, U = decompose(left)
    bkeys, V = decompose(right)
    selected, W = decompose(result)
    recombined = set()
    for m, r in enumerate(selected):
        value = set()
        for a, u in zip(akeys, U):
            for b, v in zip(bkeys, V):
                K = contract(u, v, q, r)
                value ^= mul(K, mul(left[a], right[b]))
        assert value == result[r]
        recombined ^= mul(value, contract(W[m], None, q, None))
    target = set()
    for exp in mul(A, B):
        toggle(target, tuple(x//y+int(x % y != 0) for x, y in zip(exp, q)))
    assert recombined == target and cube(target) == cube(mul(A, B))
    return len(selected)


def adversarial():
    for j in (1, 2, 7, 73):
        for n in range(2, 10):
            k = int(n**0.5)
            G = {tuple(int(i in S) for i in range(n))
                 for m in range(k+1) for S in combinations(range(n), m)}
            A = {tuple(x << (j-1) for x in a) for a in G}
            zero, q = (0,)*n, (2**j,)*n
            B = A ^ {zero}
            assert check(A, B, q) == 2
            assert rows(mul(A, B) ^ A, q) == {zero: G}
            assert contract(A, B, q, zero) == G ^ {zero}
            assert max(width for _, width in chain(A, n)) <= k+1
    for n in range(1, 10):
        unpaired = {e+e for e in product(range(2), repeat=n)}
        paired = {tuple(b for x in v[:n] for b in (x, x)) for v in unpaired}
        assert max(w for _, w in chain(unpaired, 2*n)) == 2**n
        assert max(w for _, w in chain(paired, 2*n)) <= 2
    # Dense common carry of arbitrary length at unequal radices.
    q = (1, 2, 8, 32, 2**201)
    a = tuple(x-1 for x in q)
    b = tuple(int(x > 1) for x in q)
    assert check({a}, {b}, q) == 1
    assert rows(mul({a}, {b}), q) == {(0,)*len(q): {b}}
    # Independent powers in an arbitrary shared product.
    F = {(0, 1, 2), (0, 0, 1), (1, 2, 0)}
    q = (8, 2**41, 2)
    shifted = {tuple(x*y for x, y in zip(e, q)) for e in F}
    assert check(shifted, shifted, q) == 1
    assert rows(shifted, q)[(0, 0, 0)] == F and cube(shifted) == cube(F)
    print("32 hidden squares, 9 rank order tests, long carry and independent shifts passed")


if __name__ == "__main__":
    rng = Random(7239)
    count = 0
    for _ in range(200):
        q = tuple(1 << rng.randrange(4) for _ in range(rng.randrange(1, 5)))
        def random_poly():
            return {tuple(rng.randrange(2*d+1) for d in q)
                    for _ in range(rng.randrange(7))}
        A = random_poly()
        B = A if rng.randrange(5) == 0 else random_poly()
        count += check(A, B, q)
    print("200 binary products with", count, "selected output rows")
    adversarial()
