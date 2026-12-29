"""Finite controls for simultaneous restrictions with ordered side inputs."""
from itertools import combinations, product
from math import isqrt


def le(x, y):
    return all(a <= b for a, b in zip(x, y))


def runs(values):
    pieces = []
    for v in sorted(set(values), key=lambda t: (sum(t), t)):
        for chain in pieces:
            if le(chain[-1], v):
                chain.append(v)
                break
        else:
            pieces.append([v])
    return pieces


def gates(x, t):
    c = ()
    for i in range(4):
        z = t[i](x, c)
        c += (z,)
    return c


def example(swaps):
    def op(i, a, b):
        return a & b if swaps[i] else a | b
    fs = (
        lambda x, c: op(0, x[0], op(1, x[1], x[2])),
        lambda x, c: op(2, op(3, x[3], c[0]), op(4, x[4], 1-c[0])),
        lambda x, c: op(5, op(6, c[0], x[1]), op(7, 1-c[1], x[3])),
        lambda x, c: op(8, x[2], op(9, x[2], op(0, 1-c[2], 1-c[0]))),
    )
    # Each root feeds a NOT. Root zero is tapped before inversion.
    # Each data contact is priced in its own tree.
    controls = (lambda c: (), lambda c: (c[0], 1-c[0]),
                lambda c: (c[0], 1-c[1]), lambda c: (1-c[2], 1-c[0]))
    return fs, controls, ((0, 1, 2), (3, 4), (1, 3), (2, 2))


def fix(face, f, leaves):
    # A check of the elementary two-sided certificate inequality.
    for d in range(1 + isqrt(leaves)):
        for coordinates in combinations(range(5), d):
            for b in (0, 1):
                small = [x for x in face if all(x[i] == b for i in coordinates)]
                if small and all(f(x) == b for x in small):
                    return small, b
    raise AssertionError("no certificate")


def test():
    words = list(product((0, 1), repeat=5))
    cases = settings = searches = 0
    for swaps in product((0, 1), repeat=10):
        fs, controls, contacts = example(swaps)
        truth = {x: gates(x, fs) for x in words}
        for erase in range(1, 16):
            face = words
            cost = 0
            for i in range(4):
                if not (erase >> i & 1) and i != 0:
                    continue
                possible = {controls[i](truth[x]): truth[x] for x in face}
                chains = runs(possible)
                budget = isqrt(len(contacts[i])) * sum(len(a).bit_length() for a in chains)
                if len(set(contacts[i])) < budget:
                    pins = set(contacts[i])
                    face = [x for x in face if all(x[j] == face[0][j] for j in pins)]
                    cost += len(pins)
                else:
                    cost += budget
                    for chain in chains:
                        low, high = 0, len(chain)
                        while low < high:
                            mid = (low + high)//2
                            c = possible[chain[mid]]
                            face, b = fix(face, lambda x: fs[i](x, c), len(contacts[i]))
                            searches += 1
                            if b:
                                high = mid
                            else:
                                low = mid + 1
                for c in possible.values():
                    assert len({fs[i](x, c) for x in face}) == 1
                settings += len(possible)
            assert len(face) >= 2 ** max(0, 5-cost)
            full = {truth[x] for x in face}
            remaining = {tuple(t[i] for i in range(4) if not (erase >> i & 1)) for t in full}
            assert len(full) == len(remaining) <= 2 ** (4-erase.bit_count())
            cases += 1
    return cases, settings, searches


if __name__ == "__main__":
    print("layouts and subsets, settings, queries", test())
