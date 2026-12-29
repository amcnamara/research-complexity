"""Arithmetic and Boolean checks for the two nested budgets and the selector."""


def search(n, g, x):
    count = n // g + 1
    depth = (count - 1).bit_length()
    live = [1]
    for i in range(depth):
        step = 1 << (depth - 1 - i)
        tests = [(2*j + 1) * g * step <= x for j in range(len(live))]
        shared = any(f and gate for f, gate in zip(live, tests))
        complement = not shared
        live = [f and bit for f in live for bit in (complement, shared)]
        assert sum(live) == 1
    assert live[x // g] == 1 and not any(live[count:])
    padding = sum(n - j*g for j, bit in enumerate(live) if bit)
    assert padding + x == n + x % g
    return padding


def outer():
    selections = guesses = gray = unsafe = 0
    for n in (16, 23, 32, 35, 64, 127, 255):
        for g in {2, 3, 5, 16, min(17, n)}:
            for x in range(n + 1):
                pad = search(n, g, x)
                selections += 1
                y = x + pad
                assert 2*n - y in range(n - g + 1, n + 1)
                for base in {0, min(1, x), x//2, max(0, x-1), x}:
                    for R in {base, min(n - x + base, base + g), n - x + base}:
                        rho = base + pad
                        hom, dual = y - rho, R + n - rho
                        fit = g * (max(0, n - rho) // g)
                        assert fit <= n and fit <= hom < fit + 2*g
                        witness = False
                        forced = []
                        for q in range(0, n+1, g):
                            guesses += 1
                            l = max(0, q - g)
                            t = R + q + 2*g
                            passed, blocked = dual <= t - g, dual >= t + g
                            if blocked:
                                j = t + g * ((dual - t - g) // g)
                                assert t <= j <= 2*n and g <= dual - j < 2*g
                                assert (j - R) % g == 0
                                unsafe += hom > l + 6*g
                            if not blocked:
                                assert hom < l + 5*g
                                assert (2**l + 2**hom - 1) * 2**g <= 2**(1 + l + 6*g)
                                gray += not passed
                            if q == fit:
                                assert passed and (not l or hom >= l+g)
                                assert hom < l + 3*g
                                witness = True
                            # Worst allowed behavior on a negative.
                            forced.append(not blocked and hom >= l + 5*g)
                        assert witness and not any(forced)
    assert unsafe > 0 and gray > 0
    return selections, guesses, gray, unsafe


def budgets():
    sizes = 0
    for log in (16, 17, 21, 31, 48, 100, 101, 128, 256, 512, 1024, 4096):
        for n in (2**log, 2**log + 16):
            for g in {16, max(16, log // 2), log}:
                D = 1 + n // g
                N = ((16*n + g-1) // g) | 1
                assert 16*n <= N*g and N <= 16*D + 1 and N % 2 == 1
                assert 16 * 9**2 <= 2**g
                assert (D - 1).bit_length() <= log + 1
                M, m = 16*n, 16*n + 2*g
                for a in (n, n-g+1):
                    K = M - a - g
                    F = 2*M - 2*n - g - K
                    assert K + a + g == M and 2*n+g+K+F == 2*M
                    assert m-K-F == -M+2*n+3*g
                    assert max(M//4-K, m-K-F+M//4) < -g-2
                    sizes += 1
    return sizes


def dual():
    # Guard with threshold on three trials, suffix OR and one constant.
    count = 0
    for word in range(512):
        z = [(word >> i) & 1 for i in range(9)]
        for bit in (0, 1):
            rows = [z[0:3], z[3:6], z[6:8] + [bit], z[7:9] + [bit]]
            for j in range(5):
                forward = any(sum(1-x for x in row) >= 2 for row in rows[j:])
                opposite = all(sum(row) >= 2 for row in rows[j:])
                assert opposite == (not forward)
                count += 1
    return count


if __name__ == "__main__":
    print("selector words, guesses, gray, blocked out of range", outer())
    print("padded sizes", budgets())
    print("dual guards", dual())
