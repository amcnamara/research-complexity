"""Hour seven. Finite checks of the single-size criterion and prefix padding."""
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
import runpy


def threshold(n):
    # Exceptional inputs are 2^(j^2), j positive. All others use the full log.
    r = n.bit_length() - 1
    j = isqrt(r)
    return j if j and j*j == r and n == 1 << r else r+1


def budget(q, k):
    return (1+8*q*k)*(2*k+1) * (1 << (2*q*k))


def isolated():
    cases = 0
    for q in range(1, 33):
        for k in range(1, 129):
            spike = (1 << k) + 1
            assert threshold(spike) > k and spike <= budget(q, k)
            cases += 1
        j = 10*q+3
        s = 1 << (j*j)
        assert threshold(s) == j and budget(q, j) < s
        assert threshold(s-1) == j*j and threshold(s+1) == j*j+1
    print("earlier spikes", cases, "isolated dips", 32)


def first(a, f):
    return next((n for n in range(1, len(a)) if a[n] >= f[n]), len(a))


def reduced(a, f, s):
    return next((n for n in range(1, len(a)) if a[min(n, s)] >= f[n]), len(a))


def profiles():
    # Toy budgets B(h)=2h. Use index 0 only for alignment.
    sizes = range(1, 8)
    profiles = []
    for v in product(*(range(n//2+1) for n in sizes)):
        a = (0,) + v
        if all(len({min(h, a[n]) for n in sizes if n > 2*h}) <= 1
               for h in range(1, 4)):
            profiles.append(a)
    tests = dips = 0
    for tail in product(range(4), repeat=7):
        f = (0,) + tail
        for s in sizes:
            if s <= 2*f[s]:
                continue
            # Equality of first hits checks all inclusive horizons simultaneously.
            for a in profiles:
                hit = first(a, f)
                assert hit == reduced(a, f, s)
                tests += 1
                dips += int(s < hit < len(a))
    assert dips
    print("profiles", len(profiles), "comparisons", tests, "later hits", dips)

    # A smaller witness alone does not give one at the selected size.
    # This abstract profile satisfies the size bound but lacks extension.
    a, f = (0, 0, 1, 0, 1), (0, 2, 2, 1, 1)
    assert first(a, f) == 4 and reduced(a, f, 3) == 5


def plateau():
    # Reuse the published graph interpreter only for the separate layout test.
    src = Path(__file__).resolve().parents[1] / "tickets/logic-synth-minority/graphs.py"
    assert sha256(src.read_bytes()).hexdigest() == (
        "583ccf68e24502eb43bb0004c8c07bf482bf719fc46e6f3ed4b54648cccd84c4")
    g = runpy.run_path(str(src))
    cases = 0
    for m in (1, 2, 3, 4):
        graph, label = g["build"](m)
        root = label["I", 1]
        sample = label["B", m, 0]
        base = len(graph)
        for extra in (0, 1, base//2, base, base+1):
            while len(graph) < base + extra:
                new = len(graph)+1
                graph[new] = graph[sample].copy()
                for x in graph[new]:
                    graph[x].add(new)
            b, passes = g["count"](graph, root, grid=False)
            assert b == g["D"]+m and passes == (extra == 0)
            optimum = (len(graph)+1).bit_length()-1
            assert optimum == b + int(extra > base)
            if extra:
                assert g["parse"](graph, new) == g["parse"](graph, root)
            cases += 1
    print("padded prefix and first out-of-range checks", cases)


if __name__ == "__main__":
    assert __debug__
    isolated()
    profiles()
    plateau()
