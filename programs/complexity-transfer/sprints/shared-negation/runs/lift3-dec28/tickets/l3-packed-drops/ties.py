"""Check the fixed-product tie mechanism of ties.md."""

from itertools import product

from links import incidence


def paired_endpoints():
    # Rows ordered as left 0,1 then right 0,1. Each has two symbol incidences.
    _, pairs = incidence(4, 2)
    swap_preserve = (1 << 1) | (1 << 2) | (1 << 4) | (1 << 7)
    counts = {}
    for x, y in product(range(2), repeat=2):
        # Repair 00 at a swap end. At the other end add an unequal pair.
        word = swap_preserve | (x << 0) | (y << 5)
        counts[x, y] = len(pairs[word])
        assert counts[x, y] == 2 + 4*(x or y)
        restore = {(a, b) for a, b in product(range(2), repeat=2)
                   if word >> (2*a+b) & 1 and word >> (4+2*a+b) & 1}
        assert bool(restore) == bool(x or y)
    return counts


def experiment():
    pair = paired_endpoints()
    cases = second_options = missed = tied_paths = charged = validations = 0
    for u, m, B, n in product(range(2, 7), range(1, 8), range(2, 9), range(4, 10)):
        cases += 1
        delta = (n+1)//2
        d = (u*(1+(B-1)*m)+delta-1)//delta
        assert n*d <= 2*u*(1+(B-1)*m)+n
        w = 4*u
        # Test the common top with a spare remainder of four.
        p0 = 4*m*B + 30
        top = w*p0 + 4
        charged_here = set()
        reached = set()
        for choices in product((0, 1), repeat=B-1):
            # Every primed bit stays high, so every validation still passes.
            b = choices.count(0)
            assert all(pair[x, 1] == 6 for x in choices)
            after_first = top-w
            assert (top-4)//w == p0 and after_first//w == p0-1
            assert sum((6-pair[x, y]) for x in choices for y in (1, 1)) == 0
            scores = []
            for y0, y1 in ((0, 1), (1, 0), (1, 1)):
                extras = sum((6-pair[x, y]) for x in choices for y in (y0, y1))*m*u
                for missing in (0, *range(delta, n+1)):
                    # Zero other change is the best possible for the trial.
                    loss = w*(2-y0-y1) + extras + 4*d*missing
                    score = (after_first-loss)//w
                    if missing == 0 and y0 + y1 == 1:
                        assert score == p0-2-b*m
                    if score < p0-1:
                        scores.append(score)
                    second_options += 1
            assert (after_first-4)//w == p0-1
            assert max(scores) == p0-2-b*m
            if b and (after_first-4*delta)//w > max(scores):
                missed += 1
            # Exhaust every pattern of ties, then take just one per offset.
            tied_paths += 1
            if b in reached:
                continue
            reached.add(b)
            for i in range(m):
                old = top - w*(2 + b*m + i)
                assert (old-4)//w == old//w == (old-w)//w+1
                assert old//w not in charged_here
                charged_here.add(old//w)
            # With zero broadcast, a one-level loss of an independent trial
            # permits a shortcut for all positive offsets.
            if b > 0:
                assert (after_first-w)//w > max(scores)
                validations += 1
        assert reached == set(range(B))
        assert charged_here == set(range(p0-1-B*m, p0-1))
        charged += len(charged_here)
    print("instances, tie patterns, second options, broadcast controls,"
          " shortcuts with one copy, charged singleton intervals:",
          cases, tied_paths, second_options, validations, missed, charged)


if __name__ == "__main__":
    experiment()
