"""Adverse finite checks for check-span. All rows and labels are zero-based.

Generate full records, then read their displayed coordinates. Score the
records directly with a single aggregate coefficient. No parent imports.
"""

from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def pair(a, b):
    assert a != b
    return ("e", min(a, b), max(a, b))


def dot(u, pt):
    return sum(u[key]*x for key, x in pt.items())


def trial(n, m, k, case):
    s = 9*m//2
    edges = list(combinations(range(n+1), 2))
    q = len(edges)
    needed = 2*(n+1)*(n-1)
    assert k >= needed + 2*q
    rng = Random(100*m+case)
    rows = rng.sample(range(s), s)
    ports = dict(zip(product(range(m), range(3)), rows[:3*m], strict=True))
    loc = {a: key for key, a in ports.items()}
    labels = rng.sample(range(m), m)
    pool = set(labels[:k])
    # Every outside endpoint in cases 0 and 1 is an aggregate port of
    # a distinct label in T. Case 2 also uses visible ports and plain rows.
    outside = [ports[i, 2] for i in labels[:2*q]]
    if case == 2:
        outside = rows[3*m:3*m+q] + [ports[i, 0] for i in labels[:q]]
    if case == 0:
        fallback = {a: loc[a][0] for a in outside}
    elif case == 1:
        fallback = {a: labels[k] for a in outside}
    else:
        fallback = {a: rng.randrange(m) for a in outside}
    excluded = {loc[a][0] for a in outside if a in loc}
    active = rng.sample(sorted(pool - excluded), needed)
    inactive = set(range(m)) - set(active)
    if case in (0, 1):
        assert len(pool - excluded) == needed

    owner, arms, path = {}, {}, []
    length = 2*n-2
    for i in range(n+1):
        copies = active[length*i:length*(i+1)]
        owner.update(dict.fromkeys(copies, i))
        for a, b in zip(copies, copies[1:]):
            path.append((ports[a, 2], ports[b, 1], i))
        slots = [(ports[copies[0], 0], ports[copies[0], 1])]
        for j in range(1, length-1, 2):
            p = [ports[copies[j], 0], ports[copies[j+1], 0]]
            rng.shuffle(p)
            slots.append(tuple(p))
        slots.append((ports[copies[-1], 0], ports[copies[-1], 2]))
        rng.shuffle(slots)
        for j in range(n+1):
            if i != j:
                arms[i, j] = slots.pop()
        assert not slots
    descriptors, used, readers, allowed = [], [], set(), set()
    for a, b, _ in path:
        used.extend((a, b))
        allowed.add(pair(a, b))
    for h, (i, j) in enumerate(edges):
        r, g = arms[i, j]
        f, l = arms[j, i]
        a, b = outside[2*h:2*h+2]
        used.extend((r, g, f, l))
        assert loc[r][1] == 0
        readers.add(r)
        allowed.update([pair(r, f), pair(g, a), pair(l, b), pair(a, b)])
        descriptors.append((r, f, g, l, a, b))
    assert len(used) == len(set(used)) == 3*needed
    assert not set(used).intersection(outside)
    # Inactive ports also receive their own exit by default.
    default = {a: loc[a][0] if a in loc else labels[-1] for a in range(s)}
    default.update(fallback)
    allowed.update(("y", a, i) for a, i in default.items())

    def normal(w, mask, scale=2):
        u = Counter({k: scale*(2 if k[0] == "e" else 1) for k in allowed})
        for a in set(used)-readers:
            i, t = loc[a]
            u["x", i] -= scale
            u["y", a, i] -= scale
            if t < w:
                u["z", a] += 2*scale
        u["x", active[0]] += scale
        u["U"] = 2*scale
        for i in inactive:
            u["x", i] -= scale*(1+2*(3-w)*int(i in pool))
        for h, (r, _, _, _, a, b) in enumerate(descriptors):
            if mask >> h & 1:
                u[pair(a, b)] += 1
                u["z", r] -= 1
            else:
                u[pair(a, b)] -= 1
        return u

    def raw(x, taken):
        bits = {a for a, i in owner.items() if x[i]}
        matched = [pair(a, b) for a, b, i in path if not x[i]]
        for h, ((i, j), (r, f, g, l, a, b)) in enumerate(zip(edges, descriptors)):
            if not x[j]:
                matched.append(pair(r, f))
            if not x[i]:
                matched.append(pair(g, a))
            if not x[j]:
                matched.append(pair(l, b))
            if taken >> h & 1:
                assert x[i] and x[j]
                matched.append(pair(a, b))
        return bits, matched

    def display(w, bits, matched):
        exits = dict(default)
        result = Counter(("x", a) for a in bits)
        result.update(matched)
        for _, a, b in matched:
            del exits[a], exits[b]  # rejects overlapping pairs
        for a, i in exits.items():
            result["y", a, i] += 1
            if i in bits and a in loc and loc[a][0] == i:
                if loc[a][1] < w:
                    result["z", a] += 1
                elif i in pool:
                    result["U"] += 1
        return result

    full = 2**q-1
    total, scored = 0, 0
    for w in (1, 2):
        masks = range(full+1) if n == 3 else (0, full, full//3)
        prices = {t: normal(w, t) for t in masks}
        cap = 2*(s+1)
        for u in prices.values():
            assert u["U"] == 4 and max(map(abs, u.values())) == (10 if w == 1 else 6)
        for word in product(range(2), repeat=n):
            x = (1,)+word
            possible = sum((x[i]*x[j]) << h for h, (i, j) in enumerate(edges))
            ref = display(w, *raw(x, 0))
            for t in range(full+1):
                if t & ~possible:
                    continue
                pt = display(w, *raw(x, t))
                total += 1
                assert pt["U"] == (3-w)*length*sum(x)
                diff = Counter(pt)
                diff.subtract(ref)
                for h, (r, _, _, _, a, b) in enumerate(descriptors):
                    assert pt["z", r] == (possible >> h & 1)
                    if t >> h & 1:
                        diff[pair(a, b)] -= 1
                        diff["y", a, fallback[a]] += 1
                        diff["y", b, fallback[b]] += 1
                assert not any(diff.values())
                for mask, u in prices.items():
                    assert dot(u, pt) == cap - (t ^ (mask & possible)).bit_count()
                    scored += 1

        # One failed binding and no forbidden pairs. Then join two readers
        # by a single forbidden pair, creating two erroneous switch rewards.
        ones = (1,)*(n+1)
        bits, edges_on = raw(ones, full)
        r, f = descriptors[0][:2]
        r2 = descriptors[1][0]
        for extra, gap in [(pair(r, f), 1), (pair(r, r2), 2)]:
            pt = display(w, bits, edges_on+[extra])
            assert dot(prices[full], pt) == cap-gap
            assert dot(normal(w, full, 1), pt) == s+1
        if case == 0:
            # The switched-off external fallback and every other grouped
            # port of this retired label use that label. U rises by 3-w.
            bits, off = raw(ones, 0)
            x = loc[outside[0]][0]
            a, b = display(w, bits, off), display(w, bits | {x}, off)
            assert b["U"] - a["U"] == 3-w
            assert dot(prices[0], b) == cap-2

    h = s-2*(q-1)
    lower = comb(h, 2)+h*(m-1)-(q-1)
    print(f"n={n} m={m} k={k} case={case}: {total} completions, "
          f"{scored} price tests, dimension threshold {lower}")
    return total, scored


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    logs = [trial(3, 28, 28, 0), trial(3, 32, 28, 1),
            trial(3, 32, 29, 2), trial(4, 52, 50, 0)]
    print("Totals", sum(a for a, _ in logs), sum(b for _, b in logs))
