"""Exhaust the four-vertex graph inputs and small correction supports."""
from itertools import product


def valid(s, p):
    return s[0] != 0 and p[0] == p[s[0]] == 0


def eligible(s, p):
    assert valid(s, p)
    # A loop contributes twice. Unreciprocated proposals do not count.
    degree = [0] * len(s)
    for u, v in enumerate(s):
        if p[v] == u:
            degree[u] += 1
            degree[v] += 1
    assert degree[0] == 1
    return {u for u in range(1, len(s)) if degree[u] == 1}


def old(u):
    return ((u >> 1) << 3) | (u & 1)


def augment(s, p, c):
    # Names consist of a literal colour, a type and a two-bit payload.
    out, inp = list(range(16)), list(range(16))
    for u in range(4):
        out[old(u)] = old(s[u])
        inp[old(u)] = old(p[u])
    for i, w in product(range(2), repeat=2):
        if c[i] & (1 << w):
            low = 4 | (2 * i) | w
            out[low] = low | 8
            inp[low | 8] = low
    return out, inp


def check():
    total = cases = enlarged = changed = mixed = 0
    for s in product(range(4), repeat=4):
        if s[0] == 0:
            continue
        for p in product(range(4), repeat=4):
            if not valid(s, p):
                continue
            total += 1
            ends = eligible(s, p)
            replies = {u >> 1 for u in ends}
            assert replies
            mixed += len(replies) == 2
            for v, default in product(range(2), repeat=2):
                for support in range(4):
                    if not support and replies != {v}:
                        continue
                    hit = v != default
                    c = [0, 0]
                    c[v] = support | int(hit)
                    added = eligible(*augment(s, p, c))
                    assert {u for u in added if not (u & 4)} == set(map(old, ends))
                    assert len(added) == len(ends) + 2 * c[v].bit_count()
                    new = {u >> 3 for u in added}
                    assert default in new
                    assert (len(new) == 2) == bool(c[v])
                    assert bool(c[1 - default]) == hit
                    assert all((z ^ bool(c[1 - z])) == v for z in new)
                    cases += 1
                    enlarged += default not in replies
                    changed += (not support and hit)
    print("graphs, mixed originals, joint cases", total, mixed, cases)
    print("selector initially absent, new correction on forced input",
          enlarged, changed)
    assert total == 3072 and min(mixed, changed, enlarged) > 0


if __name__ == "__main__":
    check()
