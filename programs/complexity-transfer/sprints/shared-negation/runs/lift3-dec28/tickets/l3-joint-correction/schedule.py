"""Fixed response schedules and clipped signals for the batch control."""
from itertools import product
from records import action

# Sets of possible bits in a positive circuit. Value 0 denotes absence.
def flags(a):
    return (a & 1, (a >> 1) & 1)


def singleton(v):
    return 1 << v


def add(x, y):
    a, b = flags(x)
    c, d = flags(y)
    return (a*c | b*d) + 2*(a*d | b*c)


def mul(x, y):
    a, b = flags(x)
    c, d = flags(y)
    return (a | c) + 2*b*d


def word(x, width=2):
    return tuple(singleton(x >> j & 1) for j in range(width))


def plus(x, y):
    return tuple(map(add, x, y))


def act(c, v):
    return tuple(mul(c, a) for a in v)


def project(v, diff, image):
    c = 0
    for a, b in zip(v, diff):
        c |= (a >> 1) * b
    return act(c, image)


def check_steps():
    # All subrecords at every input of a step. Zero directions have
    # zero images, even if all selector witnesses are missing.
    count = empty = 0
    for v, c, f in product(range(4), range(2), range(16)):
        w = action(f, v)
        expected = word(w*c)
        entries = word(v)+word(v*c)+word(w)
        for mask in range(64):
            sub = [x * (mask >> i & 1) for i, x in enumerate(entries)]
            got = project(sub[:2], sub[2:4], sub[4:])
            assert all(a in (0, b) for a, b in zip(got, expected))
            if mask == 63:
                assert got == expected
            empty += got == (0, 0)
            count += 1
    print("local subrecords", count, "silent pairs", empty)


def recover(x, other, drop):
    # Coarse [3,2] code. Omit the receiving coordinate x. Recover it
    # from the other column and the parity, with possible further holes.
    second = list(word(other))
    parity = list(word(x ^ other))
    if drop:
        parity[drop % 2] = 0
    return plus(second, parity)


def batch():
    exact = partial = outputs = 0
    for y, h, pi, f in product(range(4), range(4), range(4), range(16)):
        # Three stages of chains in dependency order. Each pair specifies an
        # unknown switch and its true target direction in the U block.
        pi_terms = [(pi >> i & 1, 1 << i) for i in (0, 1)]
        h_terms = [(h >> i & 1, pi) for i in (0, 1)]
        y_terms = [(y >> i & 1, (1 << i) ^ (pi if h >> i & 1 else 0))
                   for i in (0, 1)]
        for drop in range(3):
            names = []
            heads = []
            h_heads = {}
            for stage, terms in enumerate((pi_terms, h_terms, y_terms)):
                tail = 0
                observed = word(0)
                out = word(0)
                for i in (1, 0):
                    c, target = terms[i]
                    unit = word(1 << i)
                    mapped = word(action(f, 1 << i))
                    if stage == 0:
                        v, image = unit, mapped
                    elif stage == 1:
                        # H is one row and two columns, so its two
                        # input chains each have a single slot.
                        tail, observed, out = 0, word(0), word(0)
                        v, image = heads[0]
                    else:
                        v = plus(unit, h_heads[i][0])
                        image = plus(mapped, h_heads[i][1])
                    # Only observed flags, previous images and the fixed
                    # dependency pattern enter the response calculation.
                    tail ^= c*target
                    cur = recover(tail, (i+stage) % 4, drop if i == stage % 2 else 0)
                    out = plus(out, project(v, plus(cur, observed), image))
                    observed = cur
                    names.append((tail, out))
                    if stage == 1:
                        h_heads[i] = (observed, out)
                heads.append((observed, out))
            assert tail == y ^ (pi * ((h & y).bit_count() & 1))
            for column in (0, 0b101011, 0b110101):
                for j in range(6):
                    u, ans = 0, word(0)
                    for k, (source, contribution) in enumerate(names):
                        if (column >> k & 1) ^ (j == k):
                            u ^= source
                            ans = plus(ans, contribution)
                    # An arbitrary fixed baseline plus the high extra term.
                    for extra in (0, 1):
                        go = plus(ans, word((j % 4) ^ extra))
                        truth = word(action(f, u) ^ (j % 4) ^ extra)
                        assert all(a in (0, b) for a, b in zip(go, truth))
                        if not drop:
                            assert go == truth
                            exact += 1
                        else:
                            partial += 1
                        outputs += sum(bool(sign) for sign in go)
    print("exact pairs", exact, "partially observed pairs", partial,
          "delivered correct signs", outputs)


if __name__ == "__main__":
    check_steps()
    batch()
