"""Small exhaustive integer checks, including the common bound over parent pins."""
from collections import Counter
from functools import cache
from itertools import product


def parts(v):
    a = v[::2]
    b = v[1::2]
    return a, b, tuple(y-x for x, y in zip(a, b))


@cache
def measures(v):
    # Unnormalized V, W, and cost of reconstructing by two smallest children.
    if len(v) == 1:
        return int(v[0] != 0), abs(v[0]), abs(v[0])
    children = sorted(map(measures, parts(v)), key=lambda t: t[1])
    count = sum(t[0] for t in children)
    total = sum(t[1] for t in children)
    cost = children[0][2]+children[1][2]
    assert count <= total and total <= len(v)*cost and cost*len(v)**2 <= total**2
    return count, total, cost


def cube(n, pat):
    fixed = sum(1 << j for j, b in enumerate(pat) if b != 2)
    pins = sum(1 << j for j, b in enumerate(pat) if b == 1)
    inside = sum(1 << y for y in range(1 << n) if y & fixed == pins)
    return fixed, pins, inside


def slice_mask(f, size, free):
    return [x for x in range(size) if not x & free and
            sum((-1)**a.bit_count() * ((f >> (x | a)) & 1)
                for a in range(size) if not a & ~free)]


def zero_width(f, top, cubes):
    remaining = top ^ f
    if not remaining:
        return 0
    for fixed, _, inside in cubes:
        if not f & inside:
            remaining &= ~inside
            if not remaining:
                return fixed.bit_count()
    raise AssertionError


def check(n):
    size = 1 << n
    top = (1 << size)-1
    cubes = sorted((cube(n, pat) for pat in product(range(3), repeat=n)),
                   key=lambda c: c[0].bit_count())
    counts = Counter()
    for f in range(top+1):
        v = tuple(f >> i & 1 for i in range(size))
        active, _, _ = measures(v)
        counts['functions'] += 1
        if n > 3:
            continue
        h = zero_width(f, top, cubes)
        tests = [slice_mask(f, size, free) for free in range(size)]
        counts['active'] += active
        assert active == sum(map(len, tests))
        # Expand in every single orientation. Below, try arbitrary parities too.
        for a in range(size):
            left = f
            terms = []
            for fixed, pins, inside in cubes:
                if (pins ^ a) & fixed:
                    continue
                bottom = a ^ (size-1) ^ fixed
                if left >> bottom & 1:
                    terms.append((fixed, pins))
                    left ^= inside
            assert not left
            counts['oriented'] += 1
            cover(n, h, terms, tests, active, counts)

    if n <= 3:
        from itertools import combinations
        for length in range(1, 5):
            for subset in combinations(cubes, length):
                f = 0
                terms = []
                for fixed, pins, inside in subset:
                    f ^= inside
                    terms.append((fixed, pins))
                h = zero_width(f, top, cubes)
                tests = [slice_mask(f, size, free) for free in range(size)]
                cover(n, h, terms, tests, sum(map(len, tests)), counts)
                counts['mixed'] += 1
    return counts


def cover(n, h, terms, tests, active, counts):
    # A solid witness for each active test must be compatible with all pins.
    assert active <= (1 << n)*(1+len(terms))**h
    for free, assignments in enumerate(tests):
        for x in assignments:
            available = [mask & free for mask, b in terms if not (b ^ x) & mask & ~free]
            seen = {0}
            for _ in range(h):
                seen |= {y | z for y in seen for z in available}
            assert free in seen
            counts['covered'] += 1
    # For every parent set Y, count the possible values on X over ALL earlier
    # pins together. Average over all X inside Y must meet the same bound.
    for parent in range(1 << n):
        total = 0
        for free, assignments in enumerate(tests):
            if not free & ~parent:
                total += len({x & parent for x in assignments})
        assert total <= (1 << parent.bit_count())*(len(terms)+1)**h
        counts['parents'] += 1


def nested(n):
    # Full truth tables as conjunctions of clauses of minimum width.
    size = 1 << n
    top = (1 << size)-1
    cubes = sorted((cube(n, pat) for pat in product(range(3), repeat=n)),
                   key=lambda c: c[0].bit_count())
    width = [zero_width(f, top, cubes) for f in range(top+1)]
    cnfs = [f for f, h in enumerate(width) if h <= 2]
    count = 0
    for c, d in product(cnfs, repeat=2):
        f = c & ~d
        h = max(width[c], width[d])
        if f != 0 and f != top:
            # Work from the uncomplemented binary expansion.
            left = f
            supports = set()
            for mask, value, inside in cubes:
                if mask == value and left >> mask & 1:
                    supports.add(mask)
                    left ^= inside
            assert not left
            for t in supports:
                if not any(t != u and t & u == t for u in supports):
                    for x in range(size):
                        if not x & t:
                            assert sum(f >> (x | a) & 1 for a in range(size) if not a & ~t) % 2
                    assert all(t & m for m, _, cube_mask in cubes if not cube_mask & c)
            if slice_mask(f, size, size-1):
                seen = {0}
                for _ in range(2*h):
                    seen |= {y | z for y in seen for z in supports}
                assert size-1 in seen
        count += 1
    return count


if __name__ == '__main__':
    print(dict(sum((check(n) for n in range(5)), Counter())), flush=True)
    print('pairs', sum(nested(n) for n in range(4)))
