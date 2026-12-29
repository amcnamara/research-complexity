"""Check aligned digits, reciprocal edges, projection changes and adaptive sites."""
from functools import cache
from itertools import permutations, product
from random import Random

from blocks import bits
from check_layout import row, value
from layout import description


def clock(names, pi):
    p = len(names)
    k = p.bit_length() - 1
    assert p == 1 << k and sorted(pi) == list(range(p))
    # At p=4 move clock bit four past the banks for exhaustive enumeration.
    m = 4*p + (p == 4)
    t = (1, 2, 3, 4 if p > 4 else 4*p)
    zero, one = row((), lambda: 0), row((), lambda: 1)
    copy = lambda j: row((j,), lambda x: x)
    both = lambda i, j: row((i, j), lambda x, y: x & y)
    s, back = [zero]*m, [zero]*m
    s[t[0]], s[t[1]] = one, copy(t[0])
    s[t[2]], s[t[3]] = both(t[1], t[0]), both(t[2], t[1])
    for j in range(3):
        back[t[j]] = copy(t[j+1])
    for i, a in enumerate(names):
        s[p+i] = one if i.bit_count() % 2 else zero
        s[2*p+i] = copy(p+a)
        s[3*p+pi[i]] = copy(2*p+i)
        for j in range(3):
            loc = p*(j+1)+i
            back[loc] = both(loc, t[j+1])
    data = description(m, 2, s+back)
    w = (m-1).bit_length()
    assert [data[(2*p+i)*(2*w+4):(2*p+i)*(2*w+4)+k]
            for i in range(p)] == [bits(a, k) for a in names]
    path = [0]
    assert value(back, m, 0) == 0
    for _ in range(4):
        dest = value(s, m, path[-1])
        assert value(back, m, dest) == path[-1]
        path.append(dest)
    assert len(set(path)) == 5 and value(back, m, value(s, m, dest)) != dest
    assert dest < (1 << (m-1))
    for i, a in enumerate(names):
        assert ((dest >> (m-1-3*p-pi[i])) & 1) == a.bit_count() % 2
    return m, s, back, data, path


@cache
def inputs(m):
    mask = (1 << (1 << m)) - 1
    return mask, [mask // ((1 << (1 << j))+1) << (1 << j) for j in reversed(range(m))]


def full(m, s, back, data, path):
    # Bit-plane census following bit-bad-seeds/check_cube.py with the first
    # pin here the LOW table digit and physical position zero the MSB.
    mask, x = inputs(m)

    def apply(rows, v):
        out = []
        for (a, b), table in rows:
            val = 0
            for j, t in enumerate(table):
                if t:
                    val |= (v[a] if j & 1 else ~v[a]) & (v[b] if j & 2 else ~v[b])
            out.append(val & mask)
        return out

    tails = mask
    for a, b in zip(x, apply(back, apply(s, x))):
        tails &= ~(a ^ b)
    assert tails == sum(1 << v for v in path[:-1])
    assert data == description(m, 2, s + back)


def controls():
    total = collisions = 0
    for pi in permutations(range(4)):
        for names in product(range(4), repeat=4):
            item = clock(names, pi)
            full(*item)
            total += 1
            collisions += int(len(set(names)) < len(names))
    print("small clocks", total, "with repeats", collisions, "vertices", total << 17)

    rng = Random(608)
    flips = 0
    for p in (8, 16, 32):
        for pi in (list(range(p)), rng.sample(range(p), p)):
            for names in ([0]*p, [rng.randrange(p) for _ in range(p)]):
                m, _, _, data, path = clock(names, pi)
                for i in range(p):
                    for j in range(p.bit_length()-1):
                        new = names.copy()
                        new[i] ^= 1 << j
                        _, _, _, printed, alt = clock(new, pi)
                        at = (2*p+i)*(2*(m-1).bit_length()+4)+j
                        assert [d for d, (a, b) in enumerate(zip(data, printed)) if a != b] == [at]
                        expected = (1 << (m-1-2*p-i)) | (1 << (m-1-3*p-pi[i]))
                        assert (path[-1] ^ alt[-1]) == expected
                        flips += 1
    print("single printed flips and projected differences", flips)


def adaptive():
    # Each function uses all selector and data pins over the cube but reads
    # just one addressed data bit at any input.
    for w in (1, 2, 3):
        size = 1 << w
        n = w + size

        def lookup(x):
            return (x >> (w + (x % size))) & 1

        relevant, sensitivity = set(), 0
        for x in range(1 << n):
            changed = {j for j in range(n) if lookup(x) != lookup(x ^ (1 << j))}
            sensitivity = max(sensitivity, len(changed))
            relevant.update(changed)
        assert len(relevant) == n and sensitivity == w+1
        print("addressed bit support", n, "sensitivity", sensitivity)


if __name__ == "__main__":
    controls()
    adaptive()
