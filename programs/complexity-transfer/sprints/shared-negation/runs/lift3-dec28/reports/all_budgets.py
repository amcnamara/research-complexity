"""Arithmetic tests for the one-selector extension. No matrices are needed."""


def route(lo, steps, k, g, x):
    count = 1 + steps // g
    h = (count - 1).bit_length()
    assert h <= k
    i = 0
    for j in reversed(range(h)):
        threshold = lo + g * ((2*i + 1) << j)
        i = 2*i + (x >= threshold)
        assert i == ((x - lo) // g) >> j
    assert i < count and lo + i*g <= x < lo + (i+1)*g
    return i


def run():
    decisions = padded = boundary = extra = 0
    for n in [16, 32, 64, 128]:
        for steps in range(n + 1):
            for k in range(n.bit_length()+2):
                g = max(16, (steps >> k) + 1)
                big = max(n, 1 << g)
                assert (1 + steps // g) <= (1 << k)
                extra += (1 + big // g) > (1 << k)
                for lo in sorted({0, (n-steps)//2, n-steps}):
                    labels = set()
                    for x in range(lo, lo+steps+1):
                        w = route(lo, steps, k, g, x)
                        labels.add(w)
                        pad = big - (lo + w*g)
                        y = x + pad
                        assert 0 <= pad <= big
                        assert big <= y < big+g
                        assert big-g+1 <= 2*big-y <= big
                        decisions += 1
                        padded += big > n
                    assert labels == set(range(1 + steps // g))
    # Check all boundaries without allocating the virtual auxiliary arrays.
    for log_order in [16, 31, 64, 97, 128, 511, 1024, 2048]:
        n = 1 << log_order
        for low in [0, n//5]:
            steps = n - low
            for k in [0, 1, 2, log_order//2, log_order-10, log_order-1, log_order+40]:
                g = max(16, (steps >> k) + 1)
                exponent = max(log_order, g)
                assert exponent + g <= 2 * (log_order + (steps >> k))
                d = steps // g + 1
                for i in {0, d//2, d-1}:
                    for x in {low+i*g, min(n, low+(i+1)*g-1)}:
                        assert route(low, steps, k, g, x) == i
                        boundary += 1
    for log_order in [2048, 4096, 8192, 16384, 65536]:
        n = 1 << log_order
        for denom, degree in [(128, 7), (16, 5)]:
            g = log_order // denom
            assert g >= 16 and 37*g < (8-degree)*log_order
            k = (n // g).bit_length()
            for x in [0, g-1, g, n//2, n-1, n]:
                assert route(0, n, k, g, x) == x//g
    print("counts, padded counts, oversized selectors, large boundaries",
          decisions, padded, extra, boundary)


if __name__ == "__main__":
    run()
