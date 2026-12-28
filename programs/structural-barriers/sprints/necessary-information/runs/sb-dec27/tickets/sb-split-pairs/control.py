"""Run with assertions enabled. All range, score and price tests are exact."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, prod
from pathlib import Path
from subprocess import check_output


def records(vertices, steps):
    if not steps:
        yield ()
        return
    u, *tail = vertices
    for j, v in enumerate(tail):
        for rest in records(tail[:j] + tail[j+1:], steps-1):
            yield ((u, v),) + rest


def endpoints(record):
    return frozenset(x for pair in record for x in pair)


def run_size(n, subset):
    return next(x for x in range(n) if x not in subset)


def count(k, r):
    return factorial(r) // (2**(r-k)*factorial(r-k))


def groups(n):
    h, k = n//8, n//4
    cap = 1 << ((n**h).bit_length()-1)
    a = prod(n-1-2*i for i in range(h))
    b = prod(n-1-2*i for i in range(h, k))
    sizes = [(comb(n-r-1, 2*k-r), count(k, r)) for r in range(k, 2*k+1)]
    g = comb(3*k, k)
    p = sum(w*((f+cap-1)//cap) for w, f in sizes)
    assert sum(w for w, f in sizes) == g
    assert sum(w*f for w, f in sizes) == a*b
    assert (p-g)*cap <= a*b <= p*cap
    assert (b <= a <= cap) == (n != 24)
    assert (p <= cap) == (n >= 32)
    if n <= 56:
        print(n, cap, a, b, g, p)
    if n >= 32:
        assert g*cap+a*b <= cap**2
    if n <= 16:
        # Generate the actual prefixes. No use of the run formula to encode.
        early, freq, encoding = Counter(), Counter(), {}
        first = {}
        for d in records(range(n), k):
            early[d[:h]] += 1
            s = endpoints(d)
            assert set(range(k)) <= s
            block, pos = divmod(freq[s], cap)
            label = first.setdefault((s, block), len(first))
            assert (label, pos) not in encoding
            encoding[label, pos] = d
            freq[s] += 1
        assert len(early) == a and set(early.values()) == {b}
        assert len(freq) == g and len(encoding) == a*b and len(first) == p
        for s, f in freq.items():
            assert count(k, run_size(n, s)) == f
        for (s, block), label in first.items():
            start = block*cap
            for pos in range(min(freq[s]-start, cap)):
                assert endpoints(encoding[label, pos]) == s
        print("checked every direct record and class", n, len(encoding))
    if n == 32:
        # The class with the longest run needs two early values.
        f = count(k, 2*k)
        assert cap < f < 2*cap
        for rank in (0, cap-1, cap, f-1):
            block, late = divmod(rank, cap)
            assert block < 2 and late < cap and block*cap+late == rank
        print("longest run class and cap", f, cap)


def conditional(m):
    # After direct first disclosure the residual has m=3n/4 vertices.
    # Every fixed subset is equivalent to a prefix for the best marking bound.
    pairs = list(records(range(m), m//2))
    h = m//6
    counts = Counter(d[:h] for d in pairs)
    assert len(counts) == prod(m-1-2*i for i in range(h))
    assert set(counts.values()) == {prod(range(1, m-2*h, 2))}
    best, direct = [], []
    for r in range(m+1):
        w = u = hits = 0
        for d in pairs:
            weights = [(i < r)+(j < r) for i, j in d]
            w += r-sum(sorted(weights, reverse=True)[:h])
            u += r-sum(weights[:h])
            hits += sum(x > 0 for x in weights)
            assert (sum(x > 0 for x in weights) <= h) == (sum(weights[:h]) == r)
        s = Q(r, m)
        assert Q(hits, len(pairs)) == r-Q(r*(r-1), 2*(m-1))
        assert w <= u
        missed = Q(w, m*len(pairs))
        assert missed >= max(0, s-s*s/2-Q(1, 6), s-Q(1, 3))
        best.append(s-2*missed)
        direct.append(s-2*Q(u, m*len(pairs)))
    assert (1-max(best))**2 >= Q(2, 3)
    print("residual size, matchings, best and direct scores", m, len(pairs),
          max(best), max(direct))


def prices():
    root = next(p for p in Path(__file__).resolve().parents if (p/"research/board.py").is_file())
    path = Path(__file__).resolve().parent.parent.relative_to(root) / "sb-shared-flip/control.py"
    pin = "15b4630b3f43ce363f7a0a2f74e4962d93e08242"
    source = check_output(["git", "show", f"{pin}:{path}"], cwd=root)
    env = {"__name__": "pinned"}
    exec(compile(source, str(path), "exec"), env)
    sign = env["sign"]
    v, i, e = Q("4.0996537743368"), Q("4.1724557697703"), Q(1, 10**13)
    y = Q("0.149549612556387")
    for inc, wanted in [(0, -1), (e, 1)]:
        assert sign(2*(v+inc), Q("1.5")-y, "0.5") == wanted
        assert sign(2*(v+inc), y, 1) == wanted
        assert sign(2*(i+inc), "1.4", "0.5") == wanted
    lo, hi = "4.1360547720535", "4.1360547720537"
    ld, hd = "4.1442357096038", "4.1442357096041"
    assert Q(lo) < (v+i)/2 < (v+i)/2+e < Q(hi)
    assert 0 < Q(ld)-v and 8*(Q(ld)-v)**2 < 3*(i-v)**2
    assert 0 < Q(hd)-v-e and 8*(Q(hd)-v-e)**2 > 3*(i-v)**2
    assert Q(".0081809375501") <= Q(ld)-Q(hi) < Q(hd)-Q(lo) <= Q(".0081809375506")
    assert Q("4.13605") < Q(lo) < Q(hi) < Q("4.13606")
    assert Q("4.14423") < Q(ld) < Q(hd) < Q("4.14424")
    print("price intervals", lo, hi, ld, hd)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print("n C A B* G P")
    for n in range(8, 513, 8):
        groups(n)
    for m in (6, 12):
        conditional(m)
    prices()
