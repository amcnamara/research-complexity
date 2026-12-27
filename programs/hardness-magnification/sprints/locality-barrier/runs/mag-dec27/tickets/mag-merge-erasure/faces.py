"""Small exact tests of the every-face bound and its sharpness examples.

These examples use simple finite relations and sufficient messages. They
do not minimize circuits or decide MCSP.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def adaptive_replay():
    # One bit in each of four blocks. Recover it with two exterior
    # probes, the address of the second depending on the first answer.
    length = 4
    circuits = checks = outcomes = 0
    for style in product(range(3), repeat=length):
        cells = defaultdict(list)
        for x in range(1 << length):
            sent = 0
            paths = []
            for i in range(length):
                others = [(i + j) % length for j in range(1, length)]
                j = others.pop(style[i])
                k = others[(x >> j) & 1]
                paths.append((1 << j) | (1 << k))
                sent |= (((x >> i) ^ (x >> k)) & 1) << i
            cells[sent].append((x, paths))
        assert len(cells)**3 >= 1 << length
        for group in cells.values():
            assert len(group)**3 <= 1 << (2*length)
            for x, paths in group:
                for i, used in enumerate(paths):
                    assert not used & (1 << i)
                    for y, other in group:
                        if not (x ^ y) & used:
                            assert other[i] == used and not (x ^ y) & (1 << i)
                            checks += 1
        circuits += 1
        outcomes += len(cells)
    print("adaptive maps, transcript fibers, replays", circuits, outcomes, checks)


def parities():
    tested = words = 0
    for length in range(2, 8):
        for q in range(1, length):
            groups = [range(i, min(i + q + 1, length)) for i in range(0, length, q + 1)]
            masks = [sum(1 << (2*i) for i in group) for group in groups]
            rest = sum(2 << (2*i) for i in range(length))
            out = Counter()
            for x in range(1 << (2*length)):
                code = (x & rest, tuple((x & m).bit_count() % 2 for m in masks))
                out[code] += 1
                words += 1
            assert len(out) == 1 << (length + len(groups))
            assert set(out.values()) == {1 << (length - len(groups))}
            tested += 1
    print("parity partitions, words", tested, words)


def rare():
    # Five blocks of three bits, two free per block. The control takes
    # four labels and the four other blocks receive the four cyclic shifts.
    # The relation permits one nonzero block, so every local row occurs.
    length = 5
    size = 4
    yes_count = 1 + 7*length
    face = list(product(range(size), repeat=length))
    tested = words = sharp = 0
    for width in range(1, 5):
        for fixing in product((0, 4), repeat=length):
            seen = set()
            exceptional = 0
            plain = set()
            for edits in face:
                x = tuple(a | b for a, b in zip(fixing, edits))
                hits = sum(bool(z) for z in x)
                vector = [x[0]]
                active = 0
                any_live = False
                for i in range(1, length):
                    triggered = (edits[0] - (i-1)) % size < width
                    active += triggered
                    live = hits - bool(x[i]) <= 1
                    any_live |= triggered and live
                    if triggered and not live:
                        assert hits > 1
                        vector.append(None)
                    else:
                        vector.append(x[i])
                assert active == width
                seen.add(tuple(vector))
                if any_live:
                    exceptional += 1
                else:
                    plain.add(tuple(vector))
                words += 1
            bound = size**(length - width)
            assert len(plain) <= bound
            assert exceptional <= length * yes_count * size
            assert len(seen) <= bound + exceptional
            if sum(map(bool, fixing)) >= 3:
                assert len(seen) == bound
                sharp += 1
            tested += 1
    print("rare faces, words, exact no-exception counts", tested, words, sharp)


def reroot():
    # Codes represented by the projection itself on success. Each join
    # has only its own children's projection labels and failure flags.
    cases = leaves = 0
    for n in (4, 6, 8):
        yes = {x for x in range(1 << n)
               if x.bit_count() <= 2 or x % 7 == 3}
        full = (1 << n) - 1
        projected = {mask: {x & mask for x in yes} for mask in range(1 << n)}

        def lookup(mask, label):
            return label if label in projected[mask] else None

        def join(mask, labels):
            return None if None in labels else lookup(mask, sum(labels))

        for arity in (2, 3, 4):
            bottom = [1 << i for i in range(n)]
            levels = [bottom]
            children = {}
            while len(levels[-1]) > 1:
                nodes = levels[-1]
                groups = [nodes[i:i+arity] for i in range(0, len(nodes), arity)]
                higher = []
                for group in groups:
                    root = sum(group)
                    higher.append(root)
                    if len(group) > 1:
                        children[root] = group
                levels.append(higher)
            for x in range(1 << n):
                inside = {u: lookup(u, u & x) for u in bottom}
                for node, group in children.items():
                    inside[node] = join(node, [inside[u] for u in group])
                assert (inside[full] is not None) == (x in yes)
                exterior = {full: 0}
                for node, group in reversed(list(children.items())):
                    for u in group:
                        labels = [exterior[node]] + [inside[v] for v in group if u != v]
                        assert len(labels) <= arity
                        mask = full ^ u
                        exterior[u] = join(mask, labels)
                        assert exterior[u] == lookup(mask, x & mask)
                leaves += sum(u in exterior for u in bottom)
                cases += 1
    print("rerooted evaluations, exterior leaf codes", cases, leaves)


def conflicts():
    # Two distinct codes certify that some corresponding bit differs.
    # Sample small code tables exhaustively, including collisions.
    tests = distinct = 0
    for h, bits in ((3, 2), (4, 3)):
        for codes in product(range(1 << bits), repeat=h+1):
            tests += 1
            if len(set(codes)) != h+1:
                continue
            distinct += 1
            for i, j in combinations(range(1, h+1), 2):
                assert any((codes[i] ^ codes[j]) >> b & 1 for b in range(bits))
            assert all(codes[0] ^ value for value in codes[1:])
            assert len(set((codes[0], *reversed(codes[1:])))) == h+1
    # At 8h trials, check the exact binomial failure sum against a
    # coarse exponential upper bound on the three sample dimensions.
    for h in (8, 16, 32):
        count = 8*h
        fail = sum(comb(count, i) for i in range(2*h))
        assert fail * (1 << (h//2)) < 1 << count
    print("code labelings, distinct cases, tail checks", tests, distinct, 3)


if __name__ == "__main__":
    adaptive_replay()
    parities()
    rare()
    reroot()
    conflicts()
