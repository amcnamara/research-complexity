"""Two consecutive colour constructions and both one-sided guards."""
from functools import cache
from itertools import combinations


def increasing(m):
    for bits in range(1 << (1 << m)):
        if all((bits >> x & 1) <= (bits >> (x | 1 << i) & 1)
               for x in range(1 << m) for i in range(m)):
            yield bits


def dual(fun, full):
    return lambda p, q: 1-fun(p ^ full, q ^ full)


def color(fun, live, limit):
    """Representative colour partitions. Every possible small set is rainbow somewhere."""
    parts = [1 << i for i in range(live.bit_length()) if live >> i & 1]
    limit = min(limit, len(parts))
    palettes = []
    for reps in combinations(parts, limit):
        colors = list(reps)
        if limit:
            colors[0] |= live ^ sum(reps)
        palettes.append(tuple(colors))

    @cache
    def go(p, q):
        data = p & live
        if data.bit_count() > limit:
            return 1

        @cache
        def sub(colors, erased, depth):
            z = data & ~erased
            if z.bit_count() > depth:
                return 1
            rails = (q & ~live) | erased
            for bit in parts:
                if erased & bit:
                    continue
                if depth == 0:
                    rails |= bit
                    continue
                group = next(c for c in colors if bit & c)
                if z & group & ~bit or sub(colors, erased | group, depth-1):
                    rails |= bit
            return fun(p & ~erased, rails)
        return min(sub(cols, 0, limit) for cols in palettes)
    return go


def replay(m):
    full = (1 << m)-1
    weight = int.bit_count
    functions = checks = guard = out = 0
    for truth in increasing(m):
        functions += 1
        def target(x):
            return truth >> x & 1

        for signed in (lambda p, q: int(target(p) or (p & q) != 0),
                       lambda p, q: int(target(p) and (p | q) == full)):
            for a in range(full+1):
                b = full ^ a
                for lim in range(m+1):
                    first = color(signed, b, lim)
                    second = dual(color(dual(first, full), a, lim), full)
                    results = []
                    for x in range(full+1):
                        holes, extra = weight(a & ~x), weight(b & x)
                        want = int(holes <= lim and (extra > lim or target(x)))
                        # All original negative rails have been eliminated.
                        val = second(x, 0)
                        assert val == want == second(x, full)
                        checks += 1
                        results.append(val)
                    for e in range(lim+1):
                        g = lim-e
                        for x, val in enumerate(results):
                            holes, extra = weight(a & ~x), weight(b & x)
                            if weight(x) == weight(a) and holes+extra <= e:
                                assert ((holes <= e and val) == target(x))
                                assert ((extra > e or val) == target(x))
                                guard += 2
                            if weight(x) == weight(a)+g and not target(x):
                                assert not (holes <= e and val)
                                out += 1
                            if weight(x)+g == weight(a) and target(x):
                                assert extra > e or val
                                out += 1
    return functions, checks, guard, out


if __name__ == "__main__":
    rows = [replay(m) for m in range(1, 5)]
    print("increasing functions, two-sided clips, near guards, opposite rows",
          *(sum(col) for col in zip(*rows)))
