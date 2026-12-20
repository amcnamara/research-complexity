"""One-sibling learning under approximate rank and exact pair ambiguity."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
from pathlib import Path
from random import Random
from runpy import run_path

parent = run_path(str(Path(__file__).with_name("i20-rank-access.py")))
compress, group_rows = parent["compress"], parent["group_rows"]
tv, normalize, log_upper = parent["tv"], parent["normalize"], parent["log_upper"]


def cluster(table, cap, eta):
    # Column = original compressed letter. Row = sibling compressed letter.
    rows = defaultdict(Counter)
    for (c, d), mass in table.items():
        if mass:
            rows[d][c] += mass
    return group_rows(list(rows.values()), cap, eta)


def budgets(n, q, r, eps, failure):
    eps, failure = F(eps), F(failure)
    L = ceil(8*r*n/eps)
    cap = (1+2*L**2)**(r-1)
    B = q*cap
    m = (B**4*L**4*log_upper(4*n*B**2/failure)+7)//8
    m0 = (B**2*L**2*log_upper(4*n*B/failure)+7)//8
    return L, cap, m, m0


def learn(original, n, q, r, eps, failure, diagnostic=None):
    """Each original() returns a path and a sampler sibling(t).
    The sampler may be used once on that path, solely at the designated cut.
    Diagnostic overrides (L,cap,m,m0) with no statistical guarantee.
    """
    eps, failure = F(eps), F(failure)
    assert 0 < eps <= 1 and 0 < failure < 1 and min(n, q, r) >= 1
    L, cap, m, m0 = diagnostic or budgets(n, q, r, eps, failure)
    eta = F(1, L**2)
    maps, kernels = [], []
    for t in reversed(range(1, n)):
        table = Counter()
        for _ in range(m):
            path, sibling = original()
            x, y = path[t:], sibling(t)
            table[compress(x, maps), compress(y, maps)] += 1
        h, decoder = cluster(table, cap, eta)
        assert 1 <= len(decoder) <= cap
        maps.append(h)
        kernels.append(decoder)
    initial = normalize(Counter(compress(original()[0], maps) for _ in range(m0)))
    return [[initial]]+kernels[::-1]


def family(k, delta, plus):
    """Common +/- rows and uniform-index exceptional rows."""
    h = 2*delta**2/(1+2*delta**2)
    minus = sorted(set(range(1, k+1))-set(plus))
    assert len(plus) == len(minus) == k//2
    mu, laws = {}, {}
    for i, symbols in enumerate([plus, minus]):
        mu[i] = (1-h)/2
        laws[i] = {0: 1-delta, **{c: 2*delta/k for c in symbols}}
    for i, (a, b) in enumerate(product(plus, minus), 2):
        mu[i] = 4*h/k**2
        laws[i] = {a: F(1, 2), b: F(1, 2)}
    assert sum(mu.values()) == 1 and all(sum(p.values()) == 1 for p in laws.values())
    return mu, laws


def joint(mu, laws):
    return {(i, c): mu[i]*v for i, p in laws.items() for c, v in p.items()}


def moment(mu, laws):
    result = Counter()
    for i, row in laws.items():
        for c, p in row.items():
            for d, q in row.items():
                result[c, d] += mu[i]*p*q
    return result


def audit(k, delta):
    target = None
    h = 2*delta**2/(1+2*delta**2)
    worst = F(0)
    count = 0
    for plus in combinations(range(1, k+1), k//2):
        mu, laws = family(k, delta, plus)
        M = moment(mu, laws)
        if target is None:
            target = mu, M
            for a, b in product(range(1, k+1), repeat=2):
                assert M[a, b] == h/k**2 + (a == b)*h/(2*k)
            groups, dec = cluster(M, 2, F(1, 100))
        assert target == (mu, M)
        fit = {i: laws[min(i, 1)] for i in laws}
        assert tv(joint(mu, laws), joint(mu, fit)) <= h
        out = {}
        for i, row in laws.items():
            q = Counter()
            for c, v in row.items():
                for d, a in dec[groups[c]].items():
                    q[d] += v*a
            out[i] = q
        worst = max(worst, tv(joint(mu, laws), joint(mu, out)))
        count += 1
        # Verify E[(v f)^2] <= 4 TV(pair, decoded pair) by a signed test.
        f = {c: (1 if c in plus else -1) for c in range(1, k+1)}
        second = sum(mu[i]*sum((p.get(c, 0)-out[i].get(c, 0))*f[c]
                               for c in f)**2 for i, p in laws.items())
        restored = Counter()
        for (c, d), v in M.items():
            for a, weight in dec[groups[c]].items():
                restored[a, d] += v*weight
        assert second <= 4*tv(M, restored)
    print("balanced splits", count, "delta", delta, "exceptional", h, "worst", worst)
    assert worst >= delta/4


def check():
    # Both counts exceed binary64's integer precision.
    assert budgets(3, 2, 3, 1, F(1, 20)) == (
        72, 107516161, 459658135588575252148670380562387147685888,
        1078661047645914164352)
    assert budgets(3, 2, 100, 1, F(1, 20))[-1] > 10**308
    for j in [2, 5, 10]:
        audit(8, F(1, 2**j))
    # Approximate-rank law with an independent block repeated twice.
    rng = Random(715)
    mu, laws = family(4, F(1, 8), [1, 3])
    base = joint(mu, laws)
    target = {x+y: p*q for x, p in base.items() for y, q in base.items()}
    def sample(law):
        # Common denominators in this example divide the largest denominator.
        den = max(p.denominator for p in law.values())
        choice = rng.randrange(den)
        for x, p in law.items():
            assert (p*den).denominator == 1
            choice -= int(p*den)
            if choice < 0:
                return x
        raise AssertionError
    def block():
        i = sample(mu)
        return (i, sample(laws[i]))
    paths = calls = 0
    m, m0 = 6000, 4000
    def original():
        nonlocal paths
        paths += 1
        word = block()+block()
        used = False
        assigned = 3-(paths-1)//m
        def sibling(t):
            nonlocal used, calls
            assert not used and t == assigned and 1 <= t <= 3
            used = True
            calls += 1
            if t == 2:
                return block()
            return (sample(laws[word[t-1]]),)+(block() if t == 1 else ())
        return word, sibling
    model = learn(original, 4, 6, 2, F(1, 5), F(1, 20), (16, 3, m, m0))
    assert calls == 3*m and paths == 3*m + m0
    live = {((), 0): F(1)}
    for layer in model:
        nxt = Counter()
        for (u, i), mass in live.items():
            assert min(layer[i].values()) >= 0 and sum(layer[i].values()) == 1
            for (a, j), v in layer[i].items():
                nxt[u+(a,), j] += mass*v
        live = nxt
    err = tv(target, {w: p for (w, j), p in live.items()})
    print("two blocks", paths, calls, "widths", list(map(len, model)), "TV", float(err))
    assert err < F(1, 3)


if __name__ == "__main__":
    check()
