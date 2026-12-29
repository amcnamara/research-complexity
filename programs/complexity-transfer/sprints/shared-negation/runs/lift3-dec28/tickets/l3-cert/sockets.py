"""Check the socket charge in result.md on a small upward feasibility domain."""

from itertools import product


def touched(bits):
    return sum(1 << i for i in range(4) if bits & (3 << (2 * i)))


def cost(s, threshold):
    return sum((s & group).bit_count() >= threshold for group in (3, 12))


def check():
    # Two factors, two sockets each. A feasible factor has a common cell.
    words = [x for x in range(256)
             if x & (x >> 2) & 3 and x & (x >> 2) & 48]
    faces = []
    for pins in product((-1, 0, 1), repeat=8):
        fixed = sum(1 << i for i, v in enumerate(pins) if v >= 0)
        value = sum(1 << i for i, v in enumerate(pins) if v == 1)
        ys = [y for y in words if y & fixed == value]
        if ys:
            assert value | (255 ^ fixed) in ys
            faces.append((touched(fixed), ys))
    matches = certs = 0
    for measure in [lambda x: x.bit_count(),
                    lambda x: max((x & 15).bit_count(), (x >> 4).bit_count()),
                    lambda x: sum(1 + (i % 3) for i in range(8) if x >> i & 1)]:
        for q in (2, 4, 8):
            p = {x: q * measure(x) // (measure(255) + 1) for x in words}
            for width in range(1, q + 1):
                for threshold in (1, 2):
                    direct = min(cost(s, threshold) for s, ys in faces
                                 if max(map(p.get, ys)) - min(map(p.get, ys)) < width)
                    optimum = 3
                    for x in words:
                        non_top = touched(255 ^ x)
                        edges = {touched(x ^ y) for y in words
                                 if not non_top & touched(x ^ y) and p[y] + width <= p[x]}
                        for t in range(16):
                            if not t & non_top and all(t & e for e in edges):
                                optimum = min(optimum, cost(t | non_top, threshold))
                                certs += 1
                        # Every maximal matching supplies a transversal by its union.
                        minimal = {e for e in edges if not any(d != e and d & e == d for d in edges)}
                        unions = {0}
                        for e in minimal:
                            unions |= {u | e for u in unions if not u & e}
                        for u in unions:
                            if all(u & e for e in minimal):
                                assert cost(non_top | u, threshold) >= direct
                                assert (non_top | u).bit_count() >= threshold * direct
                                matches += 1
                    assert optimum == direct
    print("feasible words, compatible faces, certificates, maximal unions",
          len(words), len(faces), certs, matches)


if __name__ == "__main__":
    check()
