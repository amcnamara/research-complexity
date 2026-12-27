"""Small controls of the decision to withhold shortcuts for a whole description."""
from itertools import product, permutations, combinations

from pages import L


def process(order):
    # In each of six toy rows the first bit is an independent data bit.
    # Initially no row has its second bit (the property being hidden).
    # 'early' and 'conflict' require incompatible values of data bit zero.
    # 'word' reads just the occurrence of the hidden property at that word.
    m = 6
    def err(e, x, data, marks):
        if e == 'early':
            return x == 0 and not data[0]
        if e == 'conflict':
            return x == 1 and data[0]
        if e == 'word':
            return x in marks
        if e == 'guarded':
            return x < 0  # no such admitted word
        raise AssertionError(e)
    allowed = list(product((0, 1), repeat=m))
    enabled, paid = {}, {}
    for e in order:
        candidates = [(x, a) for x in range(m) for a in allowed if err(e, x, a, ())]
        enabled[e] = not candidates
        if candidates:
            x, a = candidates[0]
            paid[e] = x
            allowed = [b for b in allowed if b[0] == a[0]]
    assert len(paid) == 1
    # Later choices of data can vary, and the path need not be deterministic.
    tested = 0
    for a in allowed:
        def cert(e, x, marks):
            return enabled[e] and not err(e, x, a, marks)
        assert all(not err(e, x, a, ()) for e in order if enabled[e] for x in range(m))
        for seen in combinations(range(m), 3):
            pos = next(x for x in range(1, m) if x not in seen)
            live = {pos}
            for e in order:
                if not enabled[e]:
                    assert err(e, paid[e], a, live)
                for x in seen:
                    assert cert(e, x, ()) == cert(e, x, live)
                for x in range(m):
                    quick = cert(e, x, live)
                    actual = not err(e, x, a, live)
                    assert not quick or actual
                    if quick != actual:
                        assert e in paid  # exhaustive decision required
                clean = all(not err(e, x, a, live) for x in range(m))
                assert clean == all(cert(e, x, live) for x in range(m))
            assert cert('word', pos, ()) and not cert('word', pos, live)
            # A bit saying the whole batch stayed good would leak the change.
            assert all(cert('word', x, ()) for x in range(m))
            assert not all(cert('word', x, live) for x in range(m))
            tested += 1
    return tested


def nesting():
    count = 0
    for D in (3, 4, 7, 16, 32, 128):
        for a in (2**j for j in range(12, 22)):
            r = D*a
            H = 3*(a*a//8)
            small = r*r
            assert L(small)**2 < H
            assert 1+3*r < H
            assert small.bit_length() <= r
            count += 1
    print(f"nesting scales {count}")


if __name__ == '__main__':
    print("full reservations and paths", sum(process(q) for q in permutations(
          ('early', 'conflict', 'word', 'guarded'))))
    nesting()
