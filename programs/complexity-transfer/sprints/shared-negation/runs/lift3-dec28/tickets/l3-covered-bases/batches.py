"""Finite tests of the linked dual data, restrictions and band dimensions."""
from itertools import combinations, product
from examples import parity, span


def linked():
    # Seven nonconstant coordinates of the three-bit paired example.
    # The 4 rows are the affine constant and 3 data directions.
    D = [c for i in range(1, 8) for c in (8+i, i)]
    mark = 8
    def allowed(mask):
        return [x for x in range(16) if all(not parity(x & c) for c in mask)]
    pos = D[:2]
    assert mark in span(pos) and len(span(pos)) == 4
    pairs = []
    for y, z in combinations(range(8), 2):
        common = [c for c in D if not parity((8+y) & c) and not parity((8+z) & c)]
        # Drop one common forbidden position to extend the primal rank.
        assert len(common) == 3
        for pair in combinations(common, 2):
            assert len(span(pair)) == 4 and mark not in span(pair)
            assert [x for x in allowed(pair) if x & mark] == [8+y, 8+z]
            assert not set(pos).issubset(pair)
            pairs.append((pair, {y, z}))
    linked_tests = 0
    for (left, ys), (right, zs) in product(pairs, repeat=2):
        for first, sign in ((left, False), (pos, True)):
            columns = list(first) + [v << 4 for v in right] + [mark | (mark << 4)]
            image = span(columns)
            assert len(image) == 32 and (mark in image) == sign
            words = {(x-8, y-8) for x in allowed(first) for y in allowed(right)
                     if x & mark and not ((x ^ y) & mark)}
            assert words == (set() if sign else set(product(ys, zs)))
            linked_tests += 1
    print("dual pair masks, signed checks with a link", len(pairs), linked_tests)


def restriction():
    # Data consists of two 2-bit blocks. One extra bit z is always free.
    # A batch appends two bits and allows one of four targets.
    checked = 0
    for a, b in product(range(32), repeat=2):
        def q(v):
            return parity(a & v) + 2 * parity(b & v)
        shift = q(16)
        images = {y: min(q(y), q(y) ^ shift) for y in range(16)}
        for target in range(4):
            dest = min(target, target ^ shift)
            # One bit suffices to avoid a target or make the image constant.
            Y = set(range(16))
            if len(set(images.values())) > 1:
                bit = next(i for i in (1, 2) if any(v & i for v in images.values()))
                Y = {y for y in Y if (images[y] ^ dest) & bit}
            assert len(Y) >= 8
            base = min(Y)
            w = next(i for i in (1, 2, 3) if base ^ i in Y)
            u = next(i for i in (4, 8, 12) if base ^ i in Y)
            box = {base, base ^ w, base ^ u, base ^ w ^ u}
            assert len(box) == 4 and box <= Y
            counts = [sum(q(y ^ z) == target for z in (0, 16)) for y in box]
            assert sum(counts) == 0 or (min(counts) > 0 and sum(counts) >= 4)
            checked += 1
    print("two-bit batches with a free coordinate", checked)


def sizes():
    layouts = 0
    layers = 0
    for exponent in range(16, 65):
        P = 1 << exponent
        M = 16*P
        for g in range(16, exponent+1):
            r, d = P // 256, P // (256*g)
            for b in range(1, g+1):
                s = r // b
                a = b*s
                assert s >= 3
                K = M-16*a-g*d-2*g+1
                F = M-16*a-18*g*d+1
                assert K+32*a+19*g*d+(b-1)+(g-b)+(g-1)+F == 2*M
                assert min(K, F) >= M-P
                assert 16*a+b+g*d+3*g-1 <= M+2*g-K <= P+3*g
                layouts += 1
                for delta in range(g):
                    size = K+(15*a+b)+(a-b)+(b-1)+(g*d+g)+(g-b)+delta
                    rank = K+15*a+(a-b)+(b-1)+(g*d+g)+delta
                    free = (g-b) + (g-1-delta) + g
                    assert size == M+delta and size-rank == g
                    assert M+2*g-rank == 1+b+free
                    layers += 1
    print("dual layouts, layers", layouts, layers)


if __name__ == "__main__":
    linked()
    restriction()
    sizes()
