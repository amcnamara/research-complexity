"""Finite check of backward flags on the diamond with four degree-two lists."""
from functools import lru_cache
from itertools import product


def dot(a, x):
    return (a & x).bit_count() & 1


def rows(mask):
    return tuple(i for i in range(4) if mask >> i & 1)


def hull(mask):
    if mask.bit_count() >= 3:
        return range(4)  # Three distinct binary pairs span the entire plane.
    return rows(mask)


def bits(z):
    return z & 1, z >> 1


@lru_cache(None)
def constants(mask, linear):
    return frozenset(dot(linear, x) for x in rows(mask))


@lru_cache(None)
def authorized(mask, incoming, demand):
    # Refuted means two present tuples give different constant terms.
    choices = range(1 << incoming)
    invalid = {u for u in choices
               if len(constants(mask, (demand << incoming) | u)) == 2}
    return frozenset(u for u in choices if all(v == u or v in invalid for v in choices))


@lru_cache(None)
def sink_flags(mask, guess):
    labels = authorized(mask, 2, 0) | {guess}
    values = frozenset(t for u in labels for t in constants(mask, u))
    refuted = any(len(constants(mask, u)) == 2 for u in labels)
    return (refuted, values,
            frozenset(u & 1 for u in labels), frozenset(u >> 1 for u in labels))


@lru_cache(None)
def middle_flags(l, r, dl, dr, guess):
    a = {u for h in dl for u in authorized(l, 1, h)}
    b = {u for h in dr for u in authorized(r, 1, h)}
    left = frozenset(a | {guess ^ v for v in b})
    right = frozenset(b | {guess ^ u for u in a})
    out = []
    for mask, available, demands in ((l, left, dl), (r, right, dr)):
        options = [constants(mask, 2*h + u) for u, h in product(available, demands)]
        if any(len(xs) == 2 for xs in options):
            return None
        out.append(frozenset(t for xs in options for t in xs))
    return left, right, out[0], out[1]


@lru_cache(None)
def source_flags(mask, left, right):
    options = [constants(mask, h + 2*k) for h, k in product(left, right)]
    if any(len(xs) == 2 for xs in options):
        return None
    return frozenset(t for xs in options for t in xs)


def check(lists, prescribed):
    # Guess XOR of the middle incoming words and the two-bit sink word.
    src, l, r, sink = lists
    for g, h in product(range(2), range(4)):
        bad, cs, dl, dr = sink_flags(sink, h)
        if bad:
            continue
        mid = middle_flags(l, r, dl, dr, g)
        if mid is None:
            continue
        left, right, cl, cr = mid
        if 1-prescribed in left:
            continue
        c0 = source_flags(src, left, right)
        if c0 is None:
            continue
        if not any((u ^ v ^ w ^ z) == 0 for u, v, w, z in product(c0, cl, cr, cs)):
            return False
    return True


def run():
    solutions = exact = outside_pass = singles = 0
    cases = 0
    assignments = [(a+2*b, a+2*c, b+2*d, c+2*d)
                   for a, b, c, d in product(range(2), repeat=4)]
    for lists in product(range(1, 16), repeat=4):
        cases += 1
        allowed = [hull(mask) for mask in lists]
        feasible = any(all(x in s for x, s in zip(row, allowed)) for row in assignments)
        # Only the middle layer has a bucket with more than one site.
        promise = any(len({x & 1 for x in s}) == 2 for s in allowed[1:3])
        c0, c1 = (check(lists, i) for i in range(2))
        result = c0 and c1
        assert not result or feasible
        if promise:
            assert result == feasible
        solutions += feasible
        exact += promise
        outside_pass += result and not promise
        singles += not feasible and (c0 != c1)
    print("lists", cases, "feasible", solutions, "covered", exact,
          "accepted outside", outside_pass, "failures split", singles)


if __name__ == "__main__":
    run()
