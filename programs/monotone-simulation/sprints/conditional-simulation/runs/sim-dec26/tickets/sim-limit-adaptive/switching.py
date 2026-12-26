"""Test the adaptive switching code, including negative literals and early stops."""
from itertools import product

# Literal i represents variable abs(i)-1 with required sign i>0.
def pos(i):
    return abs(i)-1


def sat(term, x):
    return all(x[pos(i)] == int(i > 0) for i in term)


def possible(term, x):
    return all(x[pos(i)] in (-1, int(i > 0)) for i in term)


def encode(tree, rho, path, t):
    x, image = list(rho), list(rho)
    ans, record = [], []
    prefix = 1
    used = 0
    while prefix < len(tree):
        dnf, flip = tree[prefix]
        blocks = []
        while True:
            if any(sat(term, x) for term in dnf):
                a = 1
                break
            term = next((u for u in dnf if possible(u, x)), None)
            if term is None:
                a = 0
                break
            code = []
            for j, i in enumerate(term):
                v = pos(i)
                if x[v] == -1:
                    image[v] = int(i > 0)
                    x[v] = path[v]
                    code.append((j, path[v]))
                    used += 1
            assert code
            blocks.append(tuple(code))
            if used >= t:
                record.append(tuple(blocks))
                return tuple(image), tuple(ans), tuple(record)
        record.append(tuple(blocks))
        ans.append(a ^ flip)
        prefix = 2*prefix+ans[-1]
    return None


def decode(tree, key):
    image, ans, record = key
    x, marked = list(image), set()
    prefix = 1
    for d, blocks in enumerate(record):
        dnf, _ = tree[prefix]
        for block in blocks:
            term = next(u for u in dnf if sat(u, x))
            for j, bit in block:
                v = pos(term[j])
                assert v not in marked
                x[v] = bit
                marked.add(v)
        if d < len(ans):
            prefix = 2*prefix+ans[d]
    for v in marked:
        x[v] = -1
    return tuple(x)


def test():
    options = [(((1, 2), (3, -1), (-4,)), 0),
               (((-2, 3), (4, -3), (2, -4)), 1),
               (((-1,), (2, 4)), 0), ((), 1)]
    counts = [0]*5
    for tree0 in product(options, repeat=3):
        tree = (None,)+tree0
        for t in range(1, 5):
            seen = {}
            for rho in product((-1, 0, 1), repeat=4):
                for path in product((0, 1), repeat=4):
                    key = encode(tree, rho, path, t)
                    if key is None:
                        continue
                    assert decode(tree, key) == rho
                    assert seen.setdefault(key, rho) == rho
                    r = key[0].count(-1)
                    assert t <= rho.count(-1)-r <= t+1
                    counts[0] += 1
                    counts[t] += 1
    return counts


if __name__ == "__main__":
    print("successful decodes and counts by stop", *test())
