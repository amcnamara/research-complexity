"""Raw-proposal checks of the low-address endpoint characterization."""

from collections import Counter
from itertools import product


def ends(s, p):
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    return {v: int(s[p[v]] == v)-int(p[s[v]] == v)
            for v in range(1, len(s)) if (s[p[v]] == v) != (p[s[v]] == v)}


def check(s, p, tags, colors):
    a, m = (len(s)-1).bit_length(), (len(tags)-1).bit_length()
    D = 1 << max(a, m+2)
    A = 1 << (m+2)

    def name(v):
        return v+D if v else 0

    sx = list(range(2*D))
    px = sx[:]
    lab = [0]*(2*D)
    for v, (u, w) in enumerate(zip(s, p)):
        z = name(v)
        sx[z], px[z], lab[z] = name(u), name(w), colors[v]
    for j, b in enumerate(tags):
        if b is not None:
            v, w = 2*j+1, 2*j+2
            sx[v], px[w] = w, v
            lab[v] = lab[w] = b

    old, new = ends(s, p), ends(sx, px)
    active = {j for j, b in enumerate(tags) if b is not None}
    assert {v: sign for v, sign in new.items() if v >= D} == {
        name(v): sign for v, sign in old.items()}
    assert {v for v in new if v < A} == {2*j+l for j in active for l in (1, 2)}
    assert len(new) == len(old) + 2*len(active)
    for j in active:
        assert new[2*j+1] == -1 and new[2*j+2] == 1
    seen = Counter(lab[v] for v in new)
    want = Counter(colors[v] for v in old)
    want.update(tags[j] for j in active for _ in range(2))
    assert seen == want
    if not active:
        return "no word"
    if len(want) == 2:
        return "mixed"
    return "one" if want[1] else "zero"


if __name__ == "__main__":
    stats = Counter()
    raw = 0
    masks = list(product((None, 0, 1), repeat=4))
    for s in product(range(4), repeat=4):
        if s[0] == 0:
            continue
        for tail in product(range(4), repeat=3):
            p = (0,)+tail
            if p[s[0]] != 0:
                continue
            raw += 1
            # Test both promises on each raw pair and include a nonconstant label.
            for c in (0, 1):
                for mask in range(16):
                    tags = [c if mask >> j & 1 else None for j in range(4)]
                    stats[check(s, p, tags, (0, c, c, c))] += 1
            for tags in masks:
                stats[check(s, p, tags, (0, 0, 1, 1))] += 1
    assert raw == 3072 and stats.total() == raw*(32+81)
    print(raw, "raw graphs,", stats.total(), "prefix cases", dict(stats))
