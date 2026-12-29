"""Exact redesign on the four rows of a synthetic printed family."""

from itertools import combinations

from blocks import WORDS, evaluate, parse, rows, serialize


def image(x, condition):
    # Keep both equations w_i = x_i and conjoin a stated condition on x.
    s, p = rows(x, "1001", "1", 0)
    s[11:] = [((6, 7), condition), ((10, 11), "0001"), ((12, 13), "1000")]
    p.extend([((1, 12), "0001"), ((1, 13), "0001")])
    return serialize((s, p), 2)


def red(bits):
    s, p = parse(bits, 2)
    m = len(s)
    heads, tails = set(), set()
    for i in range(1 << m):
        u = format(i, f"0{m}b")
        v = evaluate(s, u)
        if evaluate(p, v) == u:
            heads.add(v)
            tails.add(u)
    assert "0" * m in tails and not heads & tails
    ends = heads ^ tails ^ {"0" * m}
    assert all(v[0] == "1" for v in ends)
    return ends


def redesign(free, full):
    # A pool stores every available column, with no restriction on use.
    # One nonredundant paid gate increases its cardinality by exactly one.
    level = {free}
    states = []
    while level:
        nxt = set()
        for p in level:
            states.append(p)
            gates = {full ^ a for a in p}
            for a, b in combinations(p, 2):
                gates.update((a & b, a | b))
            nxt.update(p | {z} for z in gates - p)
        level = nxt

    def price(cols):
        need = frozenset(cols)
        return next(len(p) - len(free) for p in states if need <= p)

    def costs(cols):
        total = price(cols)
        return (total,) + tuple(total - price(cols[:i] + cols[i+1:])
                                for i in range(len(cols)))

    return costs, len(states)


def audit(condition, keep, selected, expected, maximum=None):
    data = [image(x, condition) for x in keep]
    sets = [red(d) for d in data]
    full = (1 << len(keep)) - 1
    free = frozenset({0, full} | {int("".join(c), 2) for c in zip(*data)})
    assert free == {0, full, 3, 5}
    levels = {}
    columns = {}
    for row, ends in enumerate(sets):
        for word in ends:
            for i in range(1, len(word)+1):
                u = word[:i]
                columns[u] = columns.get(u, 0) | (1 << (len(sets)-1-row))
    for u, col in columns.items():
        levels.setdefault(len(u), set()).add(col)
    costs, count = redesign(free, full)
    got = costs(tuple(columns[u] for u in selected))
    assert got == expected, (got, expected)
    print(condition, keep, "pools", count, "total and losses", got)
    if maximum is None:
        return
    # Upper bound by all choices of distinct nonfree columns, including
    # comparable nodes. The named antichain attains it for both tests.
    for same in (False, True):
        upper = 0
        for d, layer in levels.items():
            candidates = layer if same else layer | levels.get(d + 1, set())
            for size in ((3, 4) if same else (3,)):
                for group in combinations(candidates - free, size):
                    upper = max(upper, min(costs(group)[1:]))
        assert upper == min(got[1:]) == maximum


def main():
    assert __debug__
    trio = ("11001", "11010", "11011")
    audit("0111", WORDS[1:], trio, (3, 1, 1, 1), 1)
    audit("0111", WORDS, trio, (4, 1, 1, 0), 0)
    audit("0110", WORDS, ("110", "111"), (4, 0, 0))
    audit("0110", WORDS, ("1100", "1101"), (4, 2, 2))


if __name__ == "__main__":
    main()
