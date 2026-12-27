"""Directed gates and concatenated histories in the unchanged triangle."""
from itertools import product


def check_gates(h):
    total = 0
    for p, q in product(range(2), repeat=2):
        for x, y in product(product(range(2), repeat=h), repeat=2):
            word_fails = []
            for t in product(range(2), repeat=h):
                a, b = (x == t), (y == t)
                source = p and a and not (q and b)
                guard = a and not b
                bits = [(u == e and v != e) for u, v, e in zip(x, y, t)]
                assert not guard or any(bits)
                assert (source and not guard) == (p and not q and x == y == t)
                if source and not guard:
                    word_fails.append(t)
                total += 1
            assert bool(word_fails) == (p and not q and x == y)
    return total


def chain(h):
    words = list(product(range(2), repeat=h))
    positions = [(0, *[sum(w[:i]) for i in range(1, h+1)]) for w in words]
    masks = [sum(1 << (t*(t+1)//2+i) for t, i in enumerate(path)) for path in positions]
    for start in [0, (1 << ((h+1)*(h+2)//2))-1]:
        states = [start]
        for mask in masks:
            states.append(states[-1] ^ mask)
        for j in range(len(words)-1):
            p, q = positions[j:j+2]
            a, b, c = states[j:j+3]
            assert a ^ b == masks[j] and b ^ c == masks[j+1]
            assert not b ^ b
            k = next(i for i, (x, y) in enumerate(zip(p, q)) if x != y)
            assert p[k] < q[k]
    return len(words), sum(p[-1] > q[-1] for p, q in zip(positions, positions[1:]))


def cross(h):
    # All unit-step pairs at initial distance one in row coordinates.
    total = 0
    for p, q in product(product(range(2), repeat=h), repeat=2):
        r, s = 0, 1
        hit = False
        for i, j in zip(p, q):
            r += i
            s += j
            hit |= r == s
        assert r < s or hit
        total += 1
    return total


def sign_exchange():
    # On (a,b), the second bit differs. On (b,c), the first does.
    # On (b,b), neither does. Both input lanes can be oriented either way.
    for b in product(range(2), repeat=2):
        a = (b[0], 1-b[1])
        c = (1-b[0], b[1])
        assert [i for i in range(2) if a[i] != b[i]] == [1]
        assert [i for i in range(2) if b[i] != c[i]] == [0]
        # Even on the mixed pair (a,c) the two mismatches coexist.
        assert sum(u != v for u, v in zip(a, c)) == 2
    return 4


if __name__ == "__main__":
    print("guard cases", sum(check_gates(h) for h in range(1, 6)))
    print("sign pairs", sign_exchange(), "unit path pairs", sum(cross(h) for h in range(1, 9)))
    for h in range(1, 13):
        print("height", h, "histories and strict final reversals", chain(h))
