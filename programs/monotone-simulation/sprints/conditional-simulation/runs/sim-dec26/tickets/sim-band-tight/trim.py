"""Check exact gluing with arbitrary off-band wires, plus the trim boundary."""
from itertools import product

BITS = (0, 1)


def cuts():
    comparisons = 0
    for m in range(6):
        for a, f, b in product(BITS, repeat=3):
            if not a <= f <= b:
                continue
            for c, r in product(range(m+1), repeat=2):
                bottom = c if a else 0
                old = m if a else r if b else 0
                top = m if b else c
                assert 0 <= bottom <= old <= top <= m
                for t in range(1, 2*m+2):
                    mid = a or (b and 2*r+f >= t)
                    for stage in (0, 1, 2):
                        actual = (bottom, old, top)[stage]
                        # Both band circuits can say anything elsewhere.
                        for low in ((f,) if stage == 0 else BITS):
                            for high in ((f,) if stage == 2 else BITS):
                                lo = (t == 1 and low) or (a and 2*c+1 >= t)
                                hi = high if t == 2*m+1 else (b or 2*c >= t)
                                got = (mid and (stage > 0 or lo)) or (stage == 2 and hi)
                                assert got == (2*actual+f >= t)
                                comparisons += 1
    return comparisons


def trimming():
    checks = boundary = 0
    for d in range(2, 24):
        for h in range(1, d//2+1):
            for length in range(1, d+1):
                for shift in range(1+d-length):
                    seen = set()
                    # A = f = B, with both colors per label at every layer.
                    for i in range(shift, shift+length):
                        for f, c in product(BITS, repeat=2):
                            if i < h:
                                rank = c if f else 0
                            elif i >= d-h:
                                rank = 1 if f else c
                            else:
                                rank = f
                            seen.add((rank, f))
                    labels = [y for _, y in sorted(seen)]
                    count = 1+sum(a > b for a, b in zip(labels, labels[1:]))
                    assert (count == 2) == (shift < h and shift+length > d-h)
                    if d-length < h:
                        assert count == 2
                        checks += 1
                    if d-length == h and shift in (0, h):
                        assert count == 1
                        boundary += 1
    return checks, boundary


if __name__ == '__main__':
    print('thresholds', cuts())
    print('covered, tight failures', *trimming())
