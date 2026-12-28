"""Check the split charge for every available degree-two choice in the fixtures."""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tickets' / 'l2-local-all'))
from packing import thirds, fourths
from pieces import controls
from profiles import profile, layers, valid
from regions import pad


def check(g):
    assert valid(g)
    marks = {q for q in range(len(g)) if profile(g,q) == 'Q-GS'}
    deficient = {x for x in range(len(g)) if x not in marks and len(marks & g[x]) <= 1}
    loads = {}
    cases = Counter()
    for q in marks:
        a,b,c,d = layers(g,q)
        for y in d:
            if len(g[y]) != 2 or not g[y] <= c:
                continue
            second = [next(iter(g[x] & b)) for x in g[y]]
            assert len(set(second)) == 2
            unmarked = set(second) - marks
            if unmarked:
                targets = unmarked  # allow any one
                distance = 2
            elif y not in marks:
                targets = {y}
                distance = 4
            else:
                targets = {t for x in g[y] for t in g[x] & c}
                assert len(targets) == 2
                distance = 3
            cases[distance] += 1
            assert targets <= deficient
            for z in targets:
                assert z in layers(g,q)[distance-1]
                assert (len(g[z]) == 3 or distance != 3)
                assert (len(g[z]) == 2 or distance != 4)
                loads.setdefault(z, set()).add((q,distance))
    for z, src in loads.items():
        cnt = Counter(level for q,level in src)
        assert sum(1 if level == 3 else 2 for q,level in src) <= 23
        if len(g[z]) == 2:
            assert cnt[2] <= 4 and cnt[4] <= (6 if cnt[2] else 8)
        else:
            assert cnt[2] <= 6 and cnt[3] <= 11
    return cases


if __name__ == '__main__':
    tested = 1
    trials = check(controls()[-1])
    for g in thirds():
        if max(len(g[x]) for x in range(10,22)) != 2:
            continue
        for h in fourths(g):
            filled = pad(h, [x for x in range(22,len(h)) for _ in range(3-len(h[x]))])
            trials.update(check(filled))
            # Leave every degree-two contact saturated on the second pass.
            live = pad(h, [x for x in range(22,len(h)) if len(h[x]) == 1])
            trials.update(check(live))
            tested += 2
    assert tested == 3697
    print("hosts", tested, "target choices by distance", sorted(trials.items()))
