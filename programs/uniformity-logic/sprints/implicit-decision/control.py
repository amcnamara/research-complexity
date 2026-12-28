"""Exact-integer controls for CONTROL.md. No files or external dependencies."""
from itertools import accumulate, product


def check_interpolation():
    checked = 0
    for bits in product((0, 1), repeat=7):
        f = [0, *accumulate(bits)]
        for q in (1, 2, 4):
            width = len(f) // q
            for estimates in product((-2, 0, 3, 9), repeat=q):
                clipped = [max(0, min(len(f), a)) for a in estimates]
                error = sum(abs(clipped[i // width] - x) for i, x in enumerate(f))
                first = sum(abs(a - f[i * width]) for i, a in enumerate(estimates))
                drift = sum(f[i + width - 1] - f[i] for i in range(0, len(f), width))
                assert error <= width * first + (width - 1) * drift
                assert drift <= f[-1]
                checked += 1
    return checked


def check_errors():
    for q in range(2, 64, 2):
        for a in range(1, 10):
            same = sum(accumulate([a] * (q-1)))
            alternating = sum(map(abs, accumulate([a * (-1)**i for i in range(q-1)])))
            assert 2 * same == a * q * (q-1)
            assert 2 * alternating == a * q


def check_hidden_blocks():
    checked = 0
    for q in range(1, 5):
        for a in range(1, 5):
            lengths = [2*a + (i % 2) + 2 for i in range(2*q)]
            for touched in product((False, True), repeat=2*q):
                if sum(touched) > q:
                    continue
                early, other = [0], [0]
                for seen, length in zip(touched, lengths):
                    block = [1]*a + [0]*(length-a)
                    early.extend(block)
                    other.extend(block if seen else reversed(block))
                left, right = list(accumulate(early)), list(accumulate(other))
                start = 1
                for seen, length in zip(touched, lengths):
                    end = start + length
                    if seen:
                        assert left[start:end] == right[start:end]
                    assert left[end-1] == right[end-1]
                    start = end
                gap = sum(abs(x-y) for x, y in zip(left, right))
                assert gap == sum(a*(l-a) for seen, l in zip(touched, lengths) if not seen)
                assert gap >= q*a*(min(lengths)-a)
                checked += 1
    return checked


if __name__ == "__main__":
    check_errors()
    print(check_interpolation(), "interpolation cases and", check_hidden_blocks(),
          "block placements passed. Signed error sums agree.")
