"""Control using the previous public-slot staircase at revision
82977308086033bade40cf4e9937a5fe95a21fd7. No sampling of paths.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path


source = Path(__file__).resolve().parents[1] / "bit-boolean-range" / "test_signed.py"
if sha256(source.read_bytes()).hexdigest() != "a9b6f5b47a5695ea0feda5c98abb083cc0285d52b4b49e3c7b913427826a0f58":
    raise RuntimeError("Check the pinned staircase code")
edges = run_path(str(source))["edges"]


def actual(L, arcs):
    H, W = 9*L, 9*L//2
    route, switches = edges(arcs)
    path, nearest = set(), {}
    for (i, j), (dx, dy) in route.items():
        if abs(3*i+3-W) > 4:
            continue
        for k in range(3):
            x, y = 3*i+3+k*dx, 3*j+3+k*dy
            for a, b in ((x, y), (x+dx, y+dy)):
                if abs(a-W) > 1:
                    continue
                if a == W:
                    path.add(b)
                for t in range(-1, 2):
                    score = ((W-a)**2+t*t, dy*(W-a)-dx*t)
                    nearest[b+t] = min(nearest.get(b+t, (9, 0)), score)
    # The two colours swap after applying the published palette.
    return tuple(1 if j in path else 0 if nearest.get(j, (9, 0))[1] < 0 else 2
                 for j in range(H+1)), switches


def check(n):
    half = 16
    L = 8*half
    ranks = lambda i: 3*L//8+i if i else 0
    m = 2*n-1
    totals = 0
    outputs = {}
    for votes in product((0, 1), repeat=m):
        side = [v if i < n else 1-v for i, v in enumerate(votes)]
        names = [i+1+(half+3)*d for i, d in enumerate(side)]
        assert all(abs(ranks(i)-L//2) >= 3 for i in names)
        prediction = [2]*(9*L+1)
        arcs = []
        for i, j in zip([0]+names[n:], names[:n], strict=True):
            high, low = 3*L//4+i, 1+j
            arcs.extend(((ranks(i), high), (high, low), (low, ranks(j))))
            for row, dx, active in ((ranks(i), 1, ranks(i) < L//2),
                                     (high, -1, True),
                                     (low, 1, ranks(j) > L//2)):
                if active:
                    center = 9*row+3
                    assert prediction[center] == prediction[center+dx] == 2
                    prediction[center], prediction[center+dx] = 1, 0
        word, count = actual(L, arcs)
        assert word == tuple(prediction)
        totals += count
        outputs[votes] = word
    seen = set()
    for y in range(9*L+1):
        table = [word[y] for word in outputs.values()]
        if len(set(table)) == 1:
            continue
        deps = {i for i in range(m)
                if any(word[y] != outputs[v[:i]+(1-v[i],)+v[i+1:]][y]
                       for v, word in outputs.items())}
        assert len(deps) == 1
        seen.update(deps)
    assert seen == set(range(m))
    return len(outputs), totals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    tests, crossings = zip(*(check(n) for n in range(1, 5)))
    print(sum(tests), "public-slot settings,", sum(crossings), "switches")
