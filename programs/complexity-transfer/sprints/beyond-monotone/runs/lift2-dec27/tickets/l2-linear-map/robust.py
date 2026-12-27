"""Exhaust the stricter credit test and check the local deletion witnesses."""
from itertools import combinations, product
from pathlib import Path
from subprocess import run, check_output
from tempfile import TemporaryDirectory


def audit():
    # The stronger audit uses the same intersection search with a different
    # cutoff and an explicit lower bound on the gap outside the two fibers.
    text = Path(__file__).with_name("pairs.cpp").read_text()
    for old, new in (("A = 33, B = 50", "A = 66, B = 101"),
                     ("if (gap <= 0)", "if (gap < t*(m/16))")):
        assert text.count(old) == 1
        text = text.replace(old, new)
    with TemporaryDirectory() as folder:
        src = Path(folder) / "ratio.cpp"
        src.write_text(text)
        exe = src.with_suffix("")
        run(["c++", "-O3", "-std=c++17", "-Wall", "-Wextra", src, "-o", exe], check=True)
        result = check_output([exe, "all"], text=True)
        print(result, end="")
        assert result.count("ties=2") == 2


def deletion():
    # K5 and the octahedron exercise same-vertex, adjacent and remote ports.
    # For each pair of different raw inputs, hide the deletion of the first
    # input at either a single OR or a single AND of the two.
    for n in [5, 6]:
        edges = [e for e in combinations(range(n), 2) if n == 5 or e[0]//2 != e[1]//2]
        star = [[j for j, e in enumerate(edges) if u in e] for u in range(n)]
        assignments = []
        for x in range(1 << len(edges)):
            assignments.append([sum((x >> j & 1) << k for k, j in enumerate(s)) for s in star])
        observed = {(u, t): [r for r in assignments if r[u] == t]
                    for u, t in product(range(n), range(16))}
        count = 0
        for (u,t),(v,s) in product(observed, repeat=2):
            if (u,t) == (v,s):
                continue
            x = next(r for r in observed[u,t] if r[v] != s)
            plus = [1 << z for z in x]
            for use_or in (False, True):
                minus = plus.copy()
                minus[u] = 0
                if use_or:
                    minus[v] |= 1 << s
                # Empty row or a singleton disagreement on an edge.
                assert minus[u] == 0 or (u == v and s != t and any(
                    ((s >> k) & 1) != ((t >> k) & 1) for k in range(4)))
                assert all((a & ~b) == 0 for i, (a, b) in enumerate(zip(plus, minus)) if i != u)
                def value(word):
                    a = word[u] >> t & 1
                    b = word[v] >> s & 1
                    return (a | b) if use_or else (a & b)
                assert value(plus) <= value(minus)
                count += 1
        print("vertices", n, "gate tests", count)


if __name__ == "__main__":
    deletion()
    audit()
