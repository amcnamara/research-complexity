"""Finite identity checks on known clock edges and separately on signed walks."""
from collections import Counter
from itertools import product
from random import Random
from clock import fixture, model


def reduce_row(row, free, initial):
    names, table = row
    active = [j for j in names if j in free]
    vals = []
    for word in product(range(2), repeat=len(active)):
        assign = dict(zip(active, word, strict=True))
        vals.append(int(model.value(row, lambda i: assign.get(i, int(i in initial)))))
    if len(set(vals)) == 1:
        return (), (vals[0],)
    assert vals in ([0, 1], [0, 0, 0, 1])
    return tuple(active), tuple(vals)


def grouped(unary, letters, final):
    # A parallel mask at the destination, propagated one arrow at a time.
    known = final.copy()
    for h in reversed(letters):
        known = {i: known[j] for i, j in unary[h].items() if j in known}
    return known


def clock_walks(cut, b, seed):
    rng = Random(seed)
    m, levels, rows = fixture(8)
    if cut:
        rows[0, levels[cut+1][1]] = model.copy(levels[cut][1] ^ 1)
    length = cut or len(levels)
    path = [set()]
    for i in range(1, length+1):
        path.append(path[-1].union(levels[i]))
    d = 2
    w = set(range(1, m+1))
    for e in range(d+1):
        assert all((v ^ path[e]) <= w for v in path[e:length+1-e])
        trim = {key: reduce_row(row, w, path[e]) for key, row in rows.items()}
        new = {i for i in w if all(trim.get((h, i), model.ZERO)[0] for h in (0, 1))}
        if e != d:
            w = new
    unary = [{i: args[0] for (h, i), (args, _) in trim.items()
              if h == side and len(args) == 1 and i in w} for side in range(2)]
    drop = len(w)-len(new)
    exc = [key for key, (args, _) in trim.items() if
           (key[1] in w and len(args) != 1) or (key[1] not in w and args)]
    assert len(exc) <= 6*drop
    degree = Counter(j for side in unary for j in side.values())
    assert max(degree.values()) <= 2
    # These fixtures have only unsigned copy rows after restriction.
    H = {i for i in sorted(w) if rng.randrange(5) == 0}
    flag = {i: int(i in H) for i in w}
    chosen = {}
    options = {}
    for h in range(1, b+1):
        for count in range(b*b if h == 1 else b):
            letters = (0,)*h+(0, 1)*count
            hit = grouped(unary, letters, flag)
            options[letters] = hit
            for i, good in hit.items():
                if not good or i in chosen:
                    continue
                if (i in H and count >= b) or (i not in H and h != 1):
                    continue
                j = i
                for side in letters:
                    j = unary[side][j]
                assert j in H
                chosen[i] = (h, j, letters)
                for t in range(d+h+1, length-d+1):
                    assert (i in path[t]) == (j in path[t-h])
    # All references in this fixture are checked against the known trajectory.
    # Keep the exact destinations above as an independent reference for parity.
    horizon = length+4
    vectors = path[:d+b+1]
    for t in range(d+b+1, horizon+1):
        current = path[d]-w
        for i in w:
            if i in chosen:
                h, j, _ = chosen[i]
                val = j in vectors[t-h]
            else:
                val = model.value(trim[0, i], vectors[t-1].__contains__)
            if val:
                current.add(i)
        vectors.append(current)
    assert vectors[:length-d+1] == path[:length-d+1]

    def discrepancy(key, t):
        h, a = key
        arg = vectors[t+h]
        return int(bool(model.value(rows[key], arg.__contains__)) != (a in vectors[t+1-h]))

    times = {key: next((t for t in range(d, horizon) if discrepancy(key, t)), horizon)
             for key in rows}
    first = min(times.values())
    assert length-d <= first <= length and vectors[first] == path[first]
    for _ in range(6):
        selected = [t for t in range(d, horizon) if rng.randrange(2)]
        parities = []
        for h in (0, 1):
            out = set()
            for t in selected:
                out ^= vectors[t+h]
            parities.append(out)
            later = {j: sum(j in vectors[t+h-1] for t in selected if t+h > d+b) % 2
                     for j in H}
            for letters in options:
                if sum(1 if side == 0 else -1 for side in letters) != 1:
                    continue
                result = grouped(unary, letters, later)
                for i in result:
                    if i not in H and i in chosen and letters == chosen[i][2]:
                        pre = sum(i in vectors[t+h] for t in selected if t+h <= d+b) % 2
                        assert (pre ^ result[i]) == (i in out)
        for h in (0, 1):
            for i, j in unary[h].items():
                actual = sum(discrepancy((h, i), t) for t in selected) % 2
                assert actual == ((i in parities[1-h]) ^ (j in parities[h]))
    print("cut, B, free, walks, first failure, length",
          cut, b, len(w), len(chosen), first, length)


def signed():
    # An abstract signed trajectory checks collisions of unequal delays.
    count = 0
    for period in range(1, 7):
        for sign in range(2):
            for initial in product(range(2), repeat=period):
                words = list(initial)
                for t in range(period, 70):
                    words.append(words[t-period] ^ sign)
                for small in range(1, 5):
                    big = small+period
                    for mark in range(2):
                        end = [words[t+small] ^ mark for t in range(50)]
                        for t in range(big+1, 50):
                            assert words[t] == (end[t-big] ^ sign ^ mark)
                            assert words[t] == (end[t-small] ^ mark)
                            assert words[t] == (words[t-(big-small)] ^ sign)
                            count += 1
    print("signed equalities with unequal delays", count)


def masks():
    count = 0
    for n in range(1, 10):
        for diff in range(1, 1 << n):
            hits = sum((mask & diff).bit_count() % 2 for mask in range(1 << n))
            assert hits == 1 << (n-1)
            count += 1
    print("nonzero discrepancy patterns", count)


if __name__ == "__main__":
    for cut in [None, 8]:
        for b in [2, 3]:
            clock_walks(cut, b, 151+b)
    signed()
    masks()
