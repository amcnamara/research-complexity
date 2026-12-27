"""Check the additional return rule on one common finite set of letters."""
from dataclasses import dataclass

from replay import catalogue, graph, union, change, connected, voters
from integration import Letter
from switches import distances, remove


@dataclass(frozen=True)
class Ends(Letter):
    last: bool


def test():
    source, check = catalogue((1, 2, 3))
    letters = {w: [Ends(**vars(x), last=(i+1) % w == 0) for i, x in enumerate(xs)]
               for w, xs in source.items()}
    alphabet = list(dict.fromkeys(x for xs in letters.values() for x in xs))
    arm = 10 + len(alphabet)
    parts, ends, expected = {}, {}, {}
    starts = 0
    for w, xs in letters.items():
        g, cells, true = graph(xs, w, alphabet, w+99)
        gaps = []
        for i, (_, _, tips) in enumerate(cells):
            for d, offset, other in ((4, 1, 7), (5, w, 8)):
                if len(g[tips[d]]) == 2:
                    a, b = tips[d], cells[i+offset][2][other]
                    gaps.append(1 + distances(remove(g, a, b), a)[b])
        if w > 1:
            assert min(gaps) == 8*(2*arm+1)
        else:
            assert not gaps
        parts[w], expected[w] = g, true
        x, y = cells[-1][2][4], cells[0][2][7]
        length = 1 + distances(g, x)[y]
        assert length > 2*(w-1)
        ends[w] = x, y
        print("side, girth before return, cycle through return", w, min(gaps, default=None),
              length, flush=True)
        if w == 1:
            assert not voters(g, alphabet, check, returns=True)
            starts += len(g)
        if w == 2:
            # A horizontal join from the wrong last column and row.
            broken = union([g])
            change(broken, cells[1][2][4], y, True)
            assert connected(broken)
            assert 2*len(voters(broken, alphabet, check, returns=True)) < len(g)
            starts += len(g)
    for widths in ((1,), (2,), (3,), (1, 2), (2, 2)):
        out, target, edges = [], set(), []
        for w in widths:
            n = len(out)
            target.update(i+n for i in expected[w])
            edges.append(tuple(i+n for i in ends[w]))
            out = union([out, parts[w]])
        for i, (x, _) in enumerate(edges):
            change(out, x, edges[(i+1) % len(edges)][1], True)
        assert connected(out)
        assert voters(out, alphabet, check, returns=True) == target
        assert len(target)*2 == len(out)
        starts += len(out)
    print("first choices with returns enabled", starts)


if __name__ == "__main__":
    test()
