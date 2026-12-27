"""Check the charge condition and the removal of arbitrary common offsets.

The source is one edge charged at its first end. The unique answer equals
the read bit. The host is a four-vertex tree charged at vertex 0. Enumerate
every decoder, edge coloring and row selector at two and three addresses.
"""
from itertools import product

PATH = ((0, 1), (2, 3), (0, 2))
CLAW = ((0, 1), (0, 2), (0, 3))
STAR, UNUSED = -1, -2
ALL = 15


def parity(bits):
    return bits.bit_count() % 2


def boundary(word, edges=PATH):
    result = 0
    for i, (u, v) in enumerate(edges):
        if word >> i & 1:
            result ^= (1 << u) | (1 << v)
    return result


def parts(labels, c, edges):
    groups = {1 << v for v in range(4)}
    for (u, v), j in zip(edges, labels, strict=True):
        if j == c:
            a = next(m for m in groups if m >> u & 1)
            b = next(m for m in groups if m >> v & 1)
            groups.difference_update({a, b})
            groups.add(a | b)
    return sorted(groups)


def criterion(q, labels, pi, edges=PATH):
    star = parts(labels, STAR, edges)
    margins = []
    for x in range(q):
        blocks = parts(labels, x, edges)
        margins.append({
            tuple(parity(s & b & ~pi) for b in star)
            for s in range(16)
            if parity(s & pi) and parity(s & ~pi)
            and not any(parity(s & b) for b in blocks)
        })
    return bool(set.intersection(*margins))


def possible(pi, bit, used, edges):
    # A bitset over all 8 candidate baseline words on the three edges.
    permitted = pi if bit else ALL ^ pi
    return sum(1 << b for b in range(8) if not (1 ^ boundary(b ^ used, edges)) & ~permitted)


def offsets(q, edges):
    counts = [0, 0, 0, 0]
    for pi in range(16):
        ok = [[possible(pi, bit, used, edges) for used in range(8)] for bit in range(2)]
        for labels in product(range(-2, q), repeat=3):
            delta = [sum(1 << f for f, j in enumerate(labels)
                         if j == STAR or (j >= 0 and (y >> j) & 1))
                     for y in range(1 << q)]
            some = False
            for a in product(range(8), repeat=q):
                counts[0] += 1
                options = []
                for y, d in enumerate(delta):
                    allowed = 255
                    for x, row in enumerate(a):
                        allowed &= ok[(y >> x) & 1][row & d]
                    if not allowed:
                        break
                    options.append(allowed)
                else:
                    # Independently choosing one allowed word at each y
                    # quantifies over ALL Boolean common offsets, per edge.
                    counts[1] += 1
                    some = True
                    flips = sum(a[(j+1) % q] & (1 << f)
                                for f, j in enumerate(labels) if j >= 0)
                    assert any(all((opts >> (m ^ (flips & delta[y]))) & 1
                                   for y, opts in enumerate(options)) for m in range(8))
            assert some == criterion(q, labels, pi, edges)
            counts[2] += 1
            counts[3] += int(some)
    print("path" if edges == PATH else "claw", f"q={q} selectors={counts[0]} feasible={counts[1]} "
          f"coloring/decoder pairs={counts[2]} feasible={counts[3]}")


def bridge():
    # Names 0 and 2 decode to the charged endpoint. A row can always
    # transmit its requested cell. The star bridge is needed for charge.
    pi = 0b1010
    assert not criterion(2, (0, 1, UNUSED), pi)
    assert criterion(2, (0, 1, STAR), pi)
    for x, y in product(range(2), range(4)):
        active = ((y >> x) & 1) << x
        word = active | (x << 2)
        defect = 1 ^ boundary(word)
        assert defect == 1 << (2*x + ((y >> x) & 1))
        # Toggle the bridge by [both cells zero] in both slots. The
        # resulting map is valid but changes the defective host name.
        altered = 1 ^ boundary(word ^ ((y == 0) << 2))
        allowed = pi if (y >> x) & 1 else ALL ^ pi
        assert not altered & ~allowed
        assert (altered != defect) == (y == 0)


if __name__ == "__main__":
    bridge()
    for topology in (PATH, CLAW):
        offsets(2, topology)
        offsets(3, topology)
