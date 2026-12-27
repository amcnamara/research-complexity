"""Checks for the negative cover, local paths and polynomial writer."""
from itertools import combinations, product
from math import isqrt


def subsets(n):
    return [frozenset(i for i in range(n) if flags >> i & 1) for flags in range(1 << n)]


def joins():
    messages = subsets(3)
    families = [[messages[i] for i in s] for s in subsets(len(messages))]
    count = 0
    for left, right in product(families, repeat=2):
        good = any(a.isdisjoint(b) for a in left for b in right)
        cover = any(any(a <= u for a in left) and any(u.isdisjoint(b) for b in right)
                    for u in messages)
        assert good == cover
        count += 1
    # A good pair of paths disappears if we first union the paths on each side.
    a, b = [{0}, {1}], [{1}]
    assert any(l.isdisjoint(r) for l in a for r in b)
    assert not set.union(*a).isdisjoint(set.union(*b))
    print("pairs of local path families", count)


def prime_above(t):
    return next(n for n in range(t+1, 2*t+1)
                if all(n % j for j in range(2, isqrt(n)+1)))


def evaluate(x, a, p):
    v = 0
    for b in x:
        v = (a*v+b) % p
    return v


def parity(mask, v):
    return (mask & v).bit_count() % 2


def writer(x, y, k):
    r = len(x)
    p = prime_above(r*k)
    b = (p-1).bit_length()
    for a in range(p):
        pairs = [(evaluate(s, a, p), evaluate(t, a, p)) for s, t in zip(x, y)]
        if all(u != v for u, v in pairs):
            break
    else:
        assert any(s == t for s, t in zip(x, y))
        return None
    js = [0]*r
    masks = []
    left = set(range(r))
    while left:
        for mask in range(1 << b):
            hit = {i for i in left if parity(mask, pairs[i][0] ^ pairs[i][1])}
            if 2*len(hit) >= len(left):
                break
        else:
            raise AssertionError
        masks.append(mask)
        for i in hit:
            js[i] = len(masks)
        left -= hit
    assert sum(js) < 2*r
    masks += [0]*(r.bit_length() - len(masks))
    return a, masks, js


def code(side, entries, k, seed):
    a, masks, js = seed
    r = len(entries)
    p = prime_above(r*k)
    b = (p-1).bit_length()
    assert a < p and len(masks) == r.bit_length()
    header = "".join(format(t, f"0{b}b") for t in [a] + masks)
    raw = ""
    for v, j in zip(entries, js):
        assert 1 <= j <= len(masks)
        bit = side ^ parity(masks[j-1], evaluate(v, a, p))
        raw += "0"*(j-1)+"1"+str(bit)
    assert len(raw) <= 3*r
    body = header + raw.ljust(3*r, "0")
    return body + format(body.count("0"), f"0{len(body).bit_length()}b")


def witness(a, b):
    return any(x == "1" and y == "0" for x, y in zip(a, b))


def small():
    r, k = 2, 2
    words = list(product(range(2), repeat=k))
    cases = 0
    for x, y in product(product(words, repeat=r), repeat=2):
        path = writer(x, y, k)
        if path is not None:
            assert not witness(code(0, x, k, path), code(1, y, k, path))
        assert (path is None) == any(s == t for s, t in zip(x, y))
        cases += 1
    # Independent local trials and mismatched headers on positive pairs.
    choices = list(product(range(1, 3), repeat=2))
    seeds = [(a, masks, js) for a, masks in ((0, [0, 1]), (1, [2, 5])) for js in choices]
    bad = 0
    for x, y in product(product(words, repeat=r), repeat=2):
        if all(s != t for s, t in zip(x, y)):
            continue
        for u, v in product(seeds, repeat=2):
            assert witness(code(0, x, k, u), code(1, y, k, v))
            bad += 1
    print("table pairs and adverse positive joins", cases, bad)


def antichain():
    tests = 0
    for x, y in combinations(map("".join, product("01", repeat=7)), 2):
        a = x+format(x.count("0"), "03b")
        b = y+format(y.count("0"), "03b")
        assert witness(a, b) and witness(b, a)
        tests += 1
    print("incomparable code pairs", tests)


def large():
    # Reduced width for enumeration, then charge every bit at full scales.
    r, k = 512, 16
    x = [tuple(map(int, format(j, f"0{k}b"))) for j in range(r)]
    y = [tuple(map(int, format(r-1-j, f"0{k}b"))) for j in range(r)]
    s = writer(x, y, k)
    a, b = code(0, x, k, s), code(1, y, k, s)
    assert a == b and len(a) <= 4*r
    # At the full scales use the analytic prime bound to charge header lengths.
    for d in range(18, 121):
        r, k = 2**d, (2*d+1)**3
        assert 2*r*k <= r*r
        body = 3*r + (d+2)*(2*r*k).bit_length()
        assert body + body.bit_length() <= 4*r
    print("explicit code length and full layout tests", len(a), 103)


if __name__ == "__main__":
    joins()
    small()
    antichain()
    large()
