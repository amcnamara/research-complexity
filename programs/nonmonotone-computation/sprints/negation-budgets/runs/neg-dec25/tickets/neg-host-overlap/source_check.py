"""Count gates of the weight inverter on complete truth tables and check sizes."""


def inverter(q):
    m = (1 << q) - 1
    # One table bit for each assignment of the m input bits.
    full = (1 << (1 << m)) - 1
    inputs = []
    for i in range(m):
        s = 1 << i
        inputs.append(((1 << s) - 1) * (1 << s) * (full // ((1 << (2 * s)) - 1)))
    gates = 2
    nots = 0

    def conjunction(x, y):
        nonlocal gates
        gates += 1
        return x & y

    def either(x, y):
        nonlocal gates
        gates += 1
        return x | y

    def invert(x):
        nonlocal gates, nots
        gates += 1
        nots += 1
        return x ^ full

    thresholds = [[full, 0]]
    for x in inputs:
        old = thresholds[-1]
        thresholds.append([full] + [either(old[k], conjunction(old[k - 1], x))
                                    for k in range(1, len(old))] + [0])

    active = [full]
    word = []
    for t in range(q):
        b = 0
        for j, flag in enumerate(active):
            cut = (2 * j + 1) << (q - t - 1)
            b = either(b, conjunction(flag, thresholds[m][cut]))
        opposite = invert(b)
        word.append(b)
        active = [conjunction(flag, test) for flag in active for test in (opposite, b)]
    for x in range(1 << m):
        assert (active[x.bit_count()] >> x) & 1
        assert sum(((v >> x) & 1) << (q - t - 1) for t, v in enumerate(word)) == x.bit_count()
    for i in range(m, 0, -1):
        missing = 0
        for k in range(i):
            missing = either(missing, conjunction(active[k], thresholds[i - 1][k]))
        assert missing == inputs[i - 1] ^ full
        active = [either(conjunction(active[k], missing),
                         conjunction(active[k + 1], inputs[i - 1])) for k in range(i)]
    assert active == [full]
    assert nots == q and gates == 2 + 7 * m * (m + 1) // 2 + 4 * m + q
    return 1 << m, gates


def budgets(n, c):
    ell = n.bit_length() - 1
    d = ell.bit_length() - 1
    p = ell - d - c
    m = (1 << (ell - c)) - 1
    total = 0
    cubic = 0
    ranks = 0
    i, e = 0, ell + 1
    while e ** 3 <= n:
        k = m // ((4 << i) * e)
        if i >= 3:
            width = (ell + 1) // (i + 1)
            ranks += k * (e // width)
            assert 0 < width <= e // 2
            assert e <= (1 << (i + 1)) * (i + 1) * width
            assert (2 * i + 3) * width <= 3 * (ell + 1)
        total += k * e
        cubic += k * 58 * e ** 3
        e *= 2
        i += 1
    assert 2 * total <= m and 8 * (ell + 1) * ranks <= 5 * m
    assert ranks < (1 << p)
    largest = e // 2
    reserve = m // (2 * largest)
    total += reserve * largest
    cubic += reserve * 58 * largest ** 3
    assert 0 < total <= m and 2 * (m + 1) <= n
    assert 512 * ((e // 2) ** 2) <= n
    assert 2 + 7 * m * (m + 1) // 2 + 4 * m + p + d + cubic + n <= n * n
    w = (1 << (c + 3)) * (ell + 1)
    assert p >= 2 and 2 * (n // w + 1) <= 1 << p


def clipped_cycle(x, start, width):
    # Signed four-cycle EVEN, evaluated by listing its exact accepting words.
    # A word is accepted exactly when it contains one of two opposite pairs.
    def evaluate(x1, x0):
        for a in range(16):
            if a & 5 == 5 or a & 10 == 10:
                if a & x1 == a and (15 ^ a) & x0 == 15 ^ a:
                    return True
        return False

    cache = {}

    def value(depth, cleared):
        key = depth, cleared
        if key not in cache:
            v = x & ~cleared
            w = v.bit_count()
            if depth == 0:
                ans = w >= start
            else:
                second = sum(value(depth - 1, cleared | (1 << i)) << i for i in range(4))
                ans = w >= start + depth or (w >= start and evaluate(v, second))
            cache[key] = ans
        return cache[key]

    return value(width, 0)


def check_sum():
    local = []
    for x in range(16):
        truth = x & 5 == 5 or x & 10 == 10
        for width in range(1, 6):
            rank = x.bit_count() // width
            odd = sum(clipped_cycle(x, start, width) for start in range(0, 5, width))
            assert odd == rank + truth
            local.append((rank, odd, truth))
    for a, u, f in local:
        for b, v, g in local:
            h = a + b
            assert (u + b >= h + 1 and v + a >= h + 1) == (f and g)
    return len(local) ** 2


if __name__ == "__main__":
    print("two-copy checks", check_sum())
    print("assignments and inverter gates", [inverter(q) for q in range(1, 5)])
    cases = 0
    for ell in range(27, 257):
        for c in range(1, (ell - 4) // 2 + 1):
            for n in (1 << ell, (2 << ell) - 1):
                budgets(n, c)
                cases += 1
    print("length and margin checks", cases)
