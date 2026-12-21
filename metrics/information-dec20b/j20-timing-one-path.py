"""Exact controls for the one-path frequency transfer. No fitted model is required."""
from fractions import Fraction as F
from itertools import product

BITS = (0, 1)
WORDS = list(product(BITS, repeat=3))


def evolve(v, kernel):
    return tuple(sum(v[i] * kernel[i][j] for i in BITS) for j in BITS)


def step(v, kernel, observed):
    # Emit from the current state, then transition.
    return evolve(tuple(w * (F(199, 200) if i == observed else F(1, 200))
                        for i, w in enumerate(v)), kernel)


def emit(v, kernel, word):
    for y in word:
        v = step(v, kernel, y)
    return v


def matrix(p, lam):
    return tuple(tuple(lam * (i == j) + (1 - lam) * w
                       for j, w in enumerate((1-p, p))) for i in BITS)


def block_test(p, lam):
    pi = (1-p, p)
    kernel = matrix(p, lam)
    assert evolve(pi, kernel) == pi
    for word in WORDS:
        joint = emit(pi, kernel, word)
        mu = sum(joint)
        centered = tuple(a - mu * b for a, b in zip(joint, pi))
        # Law of (block count, current hidden state), independent update route.
        dist = [pi]
        cov_sum = var = F(0)
        for m in range(1, 8):
            nxt = [[F(0), F(0)] for _ in range(m+1)]
            for k, v in enumerate(dist):
                for out in WORDS:
                    for j, prob in enumerate(emit(v, kernel, out)):
                        nxt[k + (out == word)][j] += prob
            dist = nxt
            assert sum(map(sum, dist)) == 1
            assert sum(k*sum(v) for k, v in enumerate(dist)) == m*mu
            var += mu*(1-mu) + 2*cov_sum
            assert var == sum((k-m*mu)**2 * sum(v) for k, v in enumerate(dist))
            assert var <= m*(F(1, 4) + 8*18)
            cov = sum(emit(centered, kernel, word))
            assert abs(cov) <= 18*F(3, 4)**(3*(m-1))
            cov_sum += cov
            for _ in word:
                centered = evolve(centered, kernel)


def law(p, refresh, length):
    kernel = matrix(p, 1-refresh)
    return [sum(emit((1-p, p), kernel, out))
            for out in product(BITS, repeat=length)]


def test():
    params = [(F(1, 2), F(-1, 2)), (F(1, 3), F(1, 2)),
              (F(1, 2**90), F(1, 2)), (F(1, 4), F(0))]
    for p, lam in params:
        block_test(p, lam)
    for length in range(1, 9):
        for refresh in (F(0), F(1, 24*length)):
            a, b = (law(p, refresh, length) for p in [F(3, 8), F(5, 8)])
            assert sum(a) == sum(b) == 1
            tv = sum(abs(x-y) for x, y in zip(a, b))/2
            assert tv <= F(1, 4) + (length-1)*refresh < F(1, 3)
    print(f"{len(params)*len(WORDS)*7} exact count variances, 16 path TV checks")


if __name__ == "__main__":
    test()
