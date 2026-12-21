"""Independent rational checks for the duration menu review."""

from fractions import Fraction as F


def perturb(d, sign):
    # Uniform base law on [0,1]. Use the centered monomial scaled to sup one.
    # Solve for each quantile on an integer grid by bracketing its cdf.
    n = 64*d*d
    grid = 1 << 28
    den = 2*d*grid**(d+1)
    total = 0
    for i in range(n):
        lo, hi = 0, grid
        while lo+1 < hi:
            j = (lo+hi)//2
            num = (2*d-sign)*j*grid**d + sign*j**(d+1)
            if num*(2*n) < den*(2*i+1):
                lo = j
            else:
                hi = j
        total += (lo if sign > 0 else hi)**d
    lower = sign*((d+1)*F(total, n*grid**d)-1)/d
    integral = F(1, 2*(2*d+1))
    assert lower > 0 and lower >= integral-F(2*d, n)-F(d+1, grid)


def law(seed, band, cap, alt):
    # Complete count transcripts. Random first setting, repeated uses,
    # history-dependent second setting, early stopping and a revealing band.
    def rec(path, seen, weight):
        if len(path) == 7 or (len(path) >= 2 and path[-1][1] == path[-2][1] == 0):
            yield (seed, path), weight
            return
        if not seen:
            t = seed
        elif len(seen) == cap or len(path) % 3 != 2:
            t = seen[sum(y for _, y in path) % len(seen)]
        else:
            t = (seed+1+sum(y for _, y in path)) % (6*cap)
        seen = seen if t in seen else seen+(t,)
        p = F(1+(t % 3), 5)
        if alt:
            p = F(1) if t == band else p + (-1)**(band+t)*F(1, 997)
        for y, v in enumerate([1-p, p]):
            if v:
                yield from rec(path+((t, y),), seen, weight*v)
    yield from rec((), (), F(1, 6*cap))


def adaptive(cap):
    m = 6*cap
    def mixture(band, alt):
        out = dict(item for seed in range(m) for item in law(seed, band, cap, alt))
        assert sum(out.values()) == 1
        return out
    p = mixture(0, False)
    visits = []
    for j in range(m):
        q = mixture(j, True)
        hit = sum(w for (_, path), w in p.items() if any(t == j for t, _ in path))
        visits.append(hit)
        tv = sum(max(0, w-p.get(key, 0)) for key, w in q.items())
        assert tv <= hit + F(7, 997)
    assert sum(visits) <= cap and min(visits) <= F(1, 6)
    return len(p), min(visits)


if __name__ == "__main__":
    for d in range(1, 10):
        for sign in [-1, 1]:
            perturb(d, sign)
    print("18 directed quantile checks")
    for k in (1, 2, 3):
        print("path cap, reference leaves, minimum hit", k, *adaptive(k))
