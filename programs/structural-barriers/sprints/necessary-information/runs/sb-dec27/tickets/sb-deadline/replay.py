"""Exhaust small interactive trees and the public randomness of the upper bounds.

Run with assertions enabled. Words and table bits are indexed from zero.
The adaptive tree is a stress test of the converse, not an optimal code.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import log, sqrt


def bit(v, i):
    return (v >> i) & 1


def parity(v):
    return v.bit_count() % 2


H, N = 8, 3
TABLES = range(1 << H)
PAIRS = tuple(product(range(H), repeat=2))


def run(v, z, late):
    """A public tree. Each probe order uses only previous values and decisions."""
    seen, path = {}, []
    violation = False

    def probe(i):
        seen[i] = bit(v, i)
        return seen[i]

    def send(who, value, width=1):
        nonlocal violation
        assert 0 <= value < 2**width
        if who == "R" and len(seen) == H:
            violation = True
        path.extend((who, bit(value, j)) for j in reversed(range(width)))

    if late:
        for i in range(H):
            probe(i)
        c = sum(seen.values()) % 2
        send("O", c)
        send("R", z[c], N)
        send("O", probe(z[c]))
    else:
        # An early flag can give away six bits locally. Which of two
        # remaining positions is probed seventh depends on the reader.
        free = list(range(H))
        for _ in range(6):
            probe(free.pop(sum(seen.values()) % len(free)))
        rare = int(not any(seen.values()))
        send("O", rare)
        first = z[0] >> 2 if rare else (z[0] ^ z[1]) % 2
        send("R", first)
        seventh = probe(free.pop(first))
        send("O", seventh)
        if rare and not seventh:
            # Seven known zeros. Terminate after the reader, without
            # examining the final bit. A parity label would reveal it.
            send("R", z[0] % 4, 2)
        else:
            if rare:
                block = z[1] >> 2
                send("R", block)
            elif not first:
                # Both values of the seventh bit yield the same reader
                # cells here, but lead to different public paths.
                block = z[0] >> 1
                send("R", block, 2)
            else:
                block = z[seventh] >> 1
                send("R", block, 2)
            probe(free[0])
            c = sum(seen.values()) % 2
            send("O", probe(2 * block + c))
    assert violation == late
    return tuple(path), tuple(seen)


def rounded_log_lower(t):
    """Exact lower bound for ln(t), t >= 1, via ln(x) >= 2(x-1)/(x+1)."""
    assert t >= 1
    power = 0
    while t >= 2:
        power += 1
        t /= 2
    return F(2 * power, 3) + 2 * (t - 1) / (t + 1)


def audit(late=False):
    reached, sides, order = defaultdict(set), defaultdict(set), {}
    speakers, moves, plays = {}, {}, {}
    q, unread = 0, 0
    for v, z in product(TABLES, PAIRS):
        path, seq = run(v, z, late)
        unread += len(seq) < H
        for j, (who, b) in enumerate(path + (("end", None),)):
            prefix = path[:j]
            assert speakers.setdefault(prefix, who) == who
            local = v if who == "O" else z
            assert moves.setdefault((prefix, local), b) == b
        sent = sum(who == "R" for who, _ in path)
        assert sent <= N
        q = max(q, len(path) - sent)
        reached[path].add(v)
        sides[path].add(z)
        plays[v, z] = path
        order[v, z] = seq + tuple(i for i in range(H) if i not in seq)

    groups = defaultdict(list)
    for w, y in sides.items():
        assert all(plays[v, z] == w for v, z in product(reached[w], y))
        groups[frozenset(y)].append(w)
    changed, identical = 0, 0
    for (v, z), w in plays.items():
        seq = order[v, z]
        u = v ^ (1 << seq[-1])
        other = plays[u, z]
        assert order[u, z] == seq and parity(u) != parity(v)
        changed += sides[w] != sides[other]
        identical += other == w

    total, mass, leaf_mass, leaves = 0, 0, 0, 0
    area, words, logs, bias_sum = 0., 0., 0., F(0)
    best, unbalanced = 0, 0
    rare_sides = [0, 0]
    for y, group in groups.items():
        a, count = len(y), len(group)
        tables = set().union(*(reached[w] for w in group))
        assert len(tables) == sum(len(reached[w]) for w in group)
        x = F(len(tables), 2**H)
        total += x * a
        mass += x
        leaf_mass += count * a
        leaves += count
        # Optimize one decoder per public transcript and exact reader pair.
        correct = 0
        for w, z in product(group, y):
            ones = sum(bit(v, z[parity(v)]) for v in reached[w])
            correct += max(ones, len(reached[w]) - ones)
        best += correct
        if sum(parity(v) for v in tables) * 2 != len(tables):
            unbalanced += 1
            continue
        g = []
        for c in (0, 1):
            # Absolute signed counts give the optimum correlation after
            # granting the selector. No pair is disclosed to the observer.
            rows = [[v for v in reached[w] if parity(v) == c] for w in group]
            assert sum(map(len, rows)) == len(tables) // 2
            gc = [F(sum(abs(sum(1 - 2 * bit(v, j) for v in r)) for r in rows),
                    len(tables) // 2) for j in range(H)]
            g.append(gc)
            energy = sum(u*u for u in gc)
            assert energy <= 2 * rounded_log_lower(2 * count / x)
            if energy == H and count == 1 and x == F(1, 128):
                # Count parity sides separately. Both rare branches are
                # single-leaf groups. In the second the extra reply is
                # constant because the first four bits are known zeros.
                transcript = group[0]
                assert transcript[0] == ("O", 1) and transcript[2][0] == "O"
                seventh = transcript[2][1]
                assert len(y) == (16 if seventh else 8)
                if seventh:
                    assert transcript[-1] == ("O", 0)
                    assert all(t % 16 == 0 for t in tables)
                else:
                    assert transcript[-1][0] == "R"
                rare_sides[seventh] += 1
        over = sum(g[0][i] + g[1][j] - 1 for i, j in y)
        joint = sum(g[0][i] * g[1][j] for i, j in y)
        assert 4 * F(correct, len(tables)) - 3*a <= over <= joint
        assert joint**2 <= a * (2 * rounded_log_lower(2 * count / x))**2
        bias_sum += x * joint
        area += x * sqrt(a)
        words += count * sqrt(a)
        logs += x * sqrt(a) * log(2 * count / x)
    B = 2**q
    assert total == H**2 and mass <= H
    assert leaf_mass <= B*H**2 and leaves <= B*H
    success = F(best, len(TABLES) * len(PAIRS))
    if late:
        assert q == 2 and success == 1 and changed == len(plays)
        assert unbalanced == len(groups)
    else:
        assert q == 3 and 0 < unread < identical < len(plays)
        assert changed == unbalanced == 0
        assert rare_sides == [16, 8] and max(map(len, groups.values())) > 1
        assert len({order[0, z][-1] for z in PAIRS}) > 1
        assert H**2 * (4*success-3) <= bias_sum
        # Only these aggregate radical / logarithm checks use floating point.
        assert area <= H*sqrt(H) + 1e-10 and words <= B*H*sqrt(H) + 1e-10
        assert float(bias_sum) <= 2*logs + 1e-10
        assert logs <= (log(2*B)-1)*area + words/B + 1e-10
        assert logs <= (q+1)*log(2)*H*sqrt(H) + 1e-10
    print(f"late={late}: q={q}, leaves={leaves}, groups={len(groups)}, "
          f"unbalanced={unbalanced}, reader set changes={changed}, "
          f"unread={unread}, identical paths after flip={identical}, "
          f"rare side tests={rare_sides}, "
          f"optimal uniform decoder success={success}")


@cache
def masked_success(word, length, offset):
    # Enumerate all signs in the queried group. The signs in all other
    # groups give the same decoder result and sum out exactly.
    correct = 0
    for mask in range(1 << length):
        message = int(2 * (word ^ mask).bit_count() > length)
        guess = message ^ bit(mask, offset)
        correct += guess == bit(word, offset)
    return F(correct, 1 << length)


def construction(n):
    h = 1 << n
    results = {1 << t: set() for t in range((n+1)//2 + 1)}
    for v in range(1 << h):
        c = parity(v)
        for z in product(range(h), repeat=2):
            truth = bit(v, z[c])
            copies = [bit(v, z[p]) if c == p else fair
                      for p, fair in product(range(2), repeat=2)]
            assert copies.count(truth) == 3
            for a, values in results.items():
                b = h // a
                avg = F(0)
                for p in range(2):
                    # The two prefix alphabet sizes are b and a.
                    hint = (z[p] // a) * a + z[1-p] // b
                    assert 0 <= hint < h
                    first, second = divmod(hint, a)
                    start, length = (first * a, a) if p == c else (second * b, b)
                    if length <= a:
                        payload = (v >> start) % (1 << length)
                        assert payload < 1 << a and bit(payload, z[c] % length) == truth
                        avg += F(1, 2)
                    else:
                        size = length // a
                        index, offset = divmod(z[c] % length, size)
                        word = (v >> (start + index * size)) % (1 << size)
                        assert bit(word, offset) == truth and size*a == length
                        rate = masked_success(word, size, offset)
                        assert rate >= F(1, 2) and 3*size*(2*rate-1)**2 >= 1
                        avg += rate / 2
                values.add(avg)
    assert all(len(s) == 1 for s in results.values())
    print("h =", h, "pointwise success by observer bits:",
          {1: "3/4", **{1+a: str(next(iter(s))) for a, s in results.items()}})


def sizes():
    for n in range(2, 33):
        h = 1 << n
        for j in range(1, 513):
            # delta = j/512. Compare M squared to avoid a rounding test
            # using floating point at a boundary.
            squared = max(1, min(h, F(3*h*j*j, 512**2)))
            a = 1
            while a*a < squared:
                a *= 2
            assert a <= h and a*a <= 4*squared
            if a*a < h:
                assert h % (a*a) == 0 and 3*h*j*j <= a*a*512**2
    print("15,872 exact rounding checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this replay.")
    audit()
    audit(late=True)
    construction(2)
    construction(3)
    sizes()
