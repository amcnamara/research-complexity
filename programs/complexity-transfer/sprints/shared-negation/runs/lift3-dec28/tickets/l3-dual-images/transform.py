"""Boolean parity queries and digit-by-digit changes of basis on tiny images."""
from itertools import product
from functools import lru_cache


def dot(x, y):
    return (x & y).bit_count() % 2


def span(lst):
    out = {0}
    for x in lst:
        out |= {t ^ x for t in out}
    return out


def hull(lst):
    if not lst:
        return frozenset()
    x = min(lst)
    return frozenset(x ^ y for y in span(t ^ x for t in lst))


@lru_cache(None)
def read(x, q):
    # At each u record the two possible values of u dot v.
    if not q:
        return ((bool(x), False),)
    m = 1 << (q-1)
    a = read(x & ((1 << m)-1), q-1)
    b = read(x >> m, q-1)
    return tuple(tuple(a[j][s] or b[j][s ^ bit] for s in range(2))
                 for bit in (0, 1) for j in range(m))


@lru_cache(None)
def emit(flags):
    if len(flags) == 1:
        return {0} if flags[0][0] else set()
    m = len(flags)//2
    ans = set()
    for bit in (0, 1):
        child = tuple(tuple(flags[j][s] and flags[j+m][s ^ bit] for s in range(2))
                      for j in range(m))
        ans.update(x + m*bit for x in emit(child))
    return ans


def all_pairs():
    sets = [[i for i in range(8) if (x >> i) & 1] for x in range(256)]
    expanded = exact = 0
    for x, y in product(range(256), repeat=2):
        out = emit(tuple((a and c or b and d, a and d or b and c)
                         for (a, b), (c, d) in zip(read(x, 3), read(y, 3))))
        real = {i ^ j for i in sets[x] for j in sets[y]}
        assert out == hull(real)
        expanded += out != real
        if hull(sets[x]) == set(sets[x]) and hull(sets[y]) == set(sets[y]):
            assert out == real
            exact += 1
    print("pairs", len(sets)**2, "both affine", exact, "strict enlargement", expanded)
    assert expanded > 0


def meters():
    gl = [tuple(sum(dot(w, x) << i for i, w in enumerate(rows)) for x in range(8))
          for rows in product(range(1, 8), repeat=3) if len(span(rows)) == 8]
    assert len(gl) == 168
    for rank in (1, 2, 3):
        # Reverse the bits on the way to the new key. The pair of basis
        # changes can absorb any fixed linear isomorphism between the domains.
        xs = range(1 << rank)
        flip = [int(f"{x:03b}"[::-1], 2) for x in xs]
        collisions = final_errors = passed = 0
        for old, new in product(gl, repeat=2):
            rows = {old[x]: {x} for x in xs}
            collision = False
            for i in range(3):
                keys = [old[x] & ~((2 << i)-1) | new[flip[x]] & ((2 << i)-1)
                        for x in xs]
                collision |= len(set(keys)) < len(xs)
                copy = {}
                for key, possible in rows.items():
                    for v in {new[flip[x]] & (1 << i) for x in possible}:
                        copy.setdefault((key & ~(1 << i)) | v, set()).update(possible)
                rows = copy
            exact = {new[flip[x]]: {x} for x in xs}
            assert all(x <= rows[k] for k, x in exact.items())
            assert collision or rows == exact
            collisions += collision
            final_errors += rows != exact
            passed += 1
        print("rank", rank, "routes", passed, "collisions", collisions,
              "final wrong tables", final_errors)
        assert collisions and final_errors


if __name__ == "__main__":
    all_pairs()
    meters()
