"""Finite stress test of the stationary bound in range.md. Python standard library."""
import math


def roots(b, x):
    """Return sine and cosine of the angle. Sum each tail from its own end."""
    w = math.exp(-x)
    q = w
    for i in range(1, b):
        w *= x / i
        q += w
    # Above half probability it is safe to get p from q.
    if q <= 0.5:
        return math.sqrt(1.0 - q), math.sqrt(q)
    w *= x / b
    p = w
    i = b
    while w > p * 1e-17:
        i += 1
        w *= x / i
        p += w
    return math.sqrt(p), math.sqrt(q)


def increment(b, a, x):
    p, q = roots(b, x)
    s, t = roots(b, x + a)
    angle = math.atan2(q * s - p * t, p * s + q * t)
    assert angle > 0.0
    return angle


def costs(A, b):
    D = math.lgamma(b + 1) + b * math.log(A / 2)
    B = A + math.lgamma(b) + (3 - b) * math.log(A)
    return D, B


def check(A):
    a = 2 / A
    starts = [i * (A - a) / 2048 for i in range(2049)]
    starts.extend(a * i / 32 for i in range(1, 32))
    starts.extend(A - a - a * i / 32 for i in range(1, 32))
    logs = {}
    ratios = []
    for b in range(1, A // 5 + 1):
        dark, bright = costs(A, b)
        assert math.isclose(bright - dark, A + 3 * math.log(A)
                            + b * math.log(2 / A**2) - math.log(b), abs_tol=1e-11)
        ends = min(increment(b, a, x) for x in (0, A - a))
        delta = min(increment(b, a, x) for x in starts)
        assert delta >= ends * (1 - 1e-9)
        logs[b] = -2 * math.log(delta)
        ratios.append(math.exp(logs[b] - max(dark, bright)))
    crossing = next(b for b in logs if costs(A, b)[0] >= costs(A, b)[1])
    assert min(logs, key=logs.get) in (crossing - 1, crossing)
    assert min(ratios) > 0.5 and max(ratios) < 2
    print(A, crossing - 1, crossing, min(logs, key=logs.get),
          f"{min(ratios):.5f}", f"{max(ratios):.5f}")


if __name__ == "__main__":
    print("A left right grid_best min_ratio max_ratio")
    for cap in (40, 80, 120, 200, 400):
        check(cap)
