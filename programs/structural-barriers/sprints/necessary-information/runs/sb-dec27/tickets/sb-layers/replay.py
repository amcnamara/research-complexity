"""Finite checks for layers.md, with exact integer and rational counts.

Run with assertions enabled. Coordinates and steps start at zero.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, lcm

H = 7
V = range(2**H)
Z = list(product(range(H), repeat=2))
UNIT = lcm(*range(1, H+2))


def bit(v, i):
    return (v >> i) & 1


def runs(c):
    """Start and length of each maximal run of changes."""
    i = 0
    while i + 1 < len(c):
        start = i
        while i + 1 < len(c) and c[i] != c[i+1]:
            i += 1
        if i > start:
            yield start, i-start
        i += 1


def deviation(c):
    w = {k for j in range(H) if c[j] != c[j+1] for k in (j, j+1)}
    return max((abs(F(2*k, H)-1) for k in w), default=F(0))


def construction():
    # The reader sends just the requested address. Check both request
    # positions, both correct positions and both fair bits on every input.
    for v, z, request, actual in product(V, Z, range(2), range(2)):
        address = z[request]
        assert address < 2**3
        outputs = [bit(v, address) if request == actual else coin for coin in (0, 1)]
        assert outputs.count(bit(v, z[actual])) == 1 + int(request == actual)

    for c in product(range(2), repeat=H+1):
        bands = list(runs(c))
        assert {j for a, m in bands for j in range(a, a+m)} == {
            j for j in range(H) if c[j] != c[j+1]}
        longest = max((m for a, m in bands), default=0)
        upper = [0]*H
        risk = [F(0)]*(H+1)
        for start, m in bands:
            for i in range(m):
                upper[start+i] = UNIT * (m-i) // (m+1)
            for i in range(m+1):
                w = start+i
                risk[w] = F((H-w)*(m-i)+w*i, 2*H*(m+1))
        # Sum exactly over omitted locations and request coins, using
        # the preceding per-pair identity to eliminate the last fair bit.
        for v in V:
            w = v.bit_count()
            bad = 0
            for j in range(H):
                t = w-bit(v, j)
                bad += upper[t] * (c[t+1] != c[w])
                bad += (UNIT-upper[t]) * (c[t] != c[w])
            assert F(bad, 2*H*UNIT) == risk[w]
        assert max(risk) <= (1+deviation(c))*F(longest, 4*(longest+1))
        if c[0] == 0 and bands in ([(3, 1)], [(2, 2)], [(2, 3)]):
            print("run", bands, "worst success", 1-max(risk))
    print("All 256 selectors and 128 tables passed the request split.")


def large():
    count = 0
    for h in (7, 15, 31, 63, 127):
        for start in range(h//4+1, 3*h//4):
            for size in range(1, 3*h//4-start+1):
                d = max(abs(F(2*j, h)-1) for j in (start, start+size))
                assert d <= F(1, 2)
                p = [F(size-i, size+1) for i in range(size)]
                risks = [F(h-start-i, 2*h)*(p[i] if i < size else 0) +
                         F(start+i, 2*h)*(1-p[i-1] if i else 0) for i in range(size+1)]
                assert max(risks) <= (1+d)*F(size, 4*(size+1))
                assert sum(risks) >= (1-d)*F(size, 4)
                for j in range(start, start+size):
                    assert comb(h-1, j) == F(h-j, h)*comb(h, j)
                    assert comb(h-1, j) == F(j+1, h)*comb(h, j+1)
                count += 1
    print(count, "central runs through 127 entries passed.")


def tree(v, z):
    """A stress test with up to three visible bits in either direction."""
    seen = {}
    path = []

    def read(i):
        seen[i] = bit(v, i)
        return seen[i]

    def send(who, t, width=1):
        assert 0 <= t < (1 << width)
        if who == "R":
            assert len(seen) < H
        path.extend((who, bit(t, i)) for i in reversed(range(width)))

    first = read(0)
    flag = first ^ read(1+first)
    send("O", flag)
    r = (z[0] >> 2) if flag else (z[0] ^ z[1]) % 2
    send("R", r)
    free = [j for j in range(H) if j not in seen]
    while len(free) > 1:
        b = read(free.pop((sum(seen.values()) + r) % len(free)))
    send("O", b)
    early = flag and r and b
    if not early:
        if flag:
            send("R", z[b] % 4, 2)
        elif r:
            send("R", z[0] // 2, 2)
        else:
            send("R", int(z[1] >= 3))
        send("O", read(free[0]) ^ read(0))
    else:
        # Append the only missed location for analysis only.
        assert len(seen) == H-1
    return tuple(path), tuple(seen) + tuple(j for j in range(H) if j not in seen), early


def groups():
    tables, pairs = defaultdict(set), defaultdict(set)
    plays, speaker, actions = {}, {}, {}
    for v, z in product(V, Z):
        path, seq, early = tree(v, z)
        plays[v, z] = (path, seq, early)
        tables[path].add(v)
        pairs[path].add(z)
        counts = Counter(who for who, b in path)
        assert counts["R"] <= 3 and counts["O"] <= 3
        for i, (who, b) in enumerate(path + (("end", None),)):
            prefix = path[:i]
            assert speaker.setdefault(prefix, who) == who
            private = v if who == "O" else z
            assert actions.setdefault((prefix, private), b) == b

    leaves = defaultdict(list)
    for path, y in pairs.items():
        for v in tables[path]:
            # Within a full transcript, even the private probe order is
            # common to all reader pairs at a fixed table.
            cells = {plays[v, z] for z in y}
            assert len(cells) == 1 and cells.pop()[0] == path
        leaves[frozenset(y)].append(path)

    different = event_changes = skipped = changed_leaf = 0
    for v in V:
        different += len({plays[v, z][1][-1] for z in Z}) > 1
        event_changes += len({bit(v, plays[v, z][1][-1]) for z in Z}) > 1
    for z in Z:
        assert {tuple(bit(v, i) for i in plays[v, z][1]) for v in V} == set(
            product((0, 1), repeat=H))
        for v in V:
            path, seq, early = plays[v, z]
            other, alt, _ = plays[v ^ (1 << seq[-1]), z]
            assert alt == seq and pairs[path] == pairs[other]
            skipped += early
            changed_leaf += path != other
    assert different >= event_changes > 0 and skipped > 0 and changed_leaf > 0
    print("tree:", len(tables), "leaves,", len(leaves), "reader sets,",
          different, "tables change final position across pairs,",
          event_changes, "change the step,", skipped, "runs omit it,", changed_leaf, "flips change leaf")
    return plays, tables, leaves


def log_lower(t):
    """Rational lower bound by ln(t) >= 2(t-1)/(t+1) for t >= 1."""
    assert t >= 1
    k = 0
    while t >= 2:
        t /= 2
        k += 1
    return F(2*k, 3) + 2*(t-1)/(t+1)


def adjacent(plays, tables, leaves):
    # Verify (3), (4), (6) and the product step for both column orders.
    joint = {}
    active = 0
    for j in range(H):
        D = comb(H-1, j)
        inc = [F(D, comb(H, j+s)) for s in range(2)]
        assert inc == [F(H-j, H), F(j+1, H)]
        d = max(abs(F(2*(j+s), H)-1) for s in range(2))
        for label in (0, 1):
            joint[j, label] = F(0)
        mass = table_cost = word_cost = leaf_cost = 0
        for y, group in leaves.items():
            a, n = len(y), len(group)
            z = next(iter(y))
            xs = [[[] for _ in group] for _ in range(2)]
            for i, path in enumerate(group):
                for v in tables[path]:
                    s = bit(v, plays[v, z][1][-1])
                    if v.bit_count()-s == j:
                        xs[s][i].append(v)
            count = sum(map(len, xs[0]))
            assert sum(map(len, xs[1])) == count
            if count == 0:
                continue
            active += 1
            x = F(count, D)
            assert x <= 1
            mass += x*a
            table_cost += x
            word_cost += n*a
            leaf_cost += n

            u = []
            for s, cells in enumerate(xs):
                # Best prediction bias after granting both step and side.
                g = [F(sum(abs(sum(2*bit(v, k)-1 for v in cell))
                           for cell in cells), count) for k in range(H)]
                us = [max(0, t-d) for t in g]
                energy = sum(t*t for t in us)
                assert inc[s]*x == F(count, comb(H, j+s))
                assert energy <= 4*log_lower(n/(inc[s]*x))
                u.append(us)
            for label in (0, 1):
                prod = sum(u[0][z[label]]*u[1][z[1-label]] for z in y)
                assert prod**2 <= a * sum(t*t for t in u[0]) * sum(t*t for t in u[1])
                joint[j, label] += x*prod
        assert mass == H**2 and table_cost <= 2*(H+1)
        assert word_cost <= 8*H**2 and leaf_cost <= 8*(H+1)
    print(active, "nonempty restrictions of reader sets to steps")
    return joint


def decoder(plays, tables, joint):
    # The decoder is fixed for each public selector and optimized for the
    # unrestricted uniform input law. It cannot see the step or its side.
    tested = 0
    for c in product(range(2), repeat=H+1):
        d = deviation(c)
        if d > F(1, 2):
            continue
        tested += 1
        def answer(v, z):
            return bit(v, z[c[v.bit_count()]])

        decode = {}
        wrong = Counter()
        counts = Counter()
        for (v, z), (path, seq, _) in plays.items():
            if (path, z) not in decode:
                ones = sum(answer(t, z) for t in tables[path])
                decode[path, z] = int(2*ones > len(tables[path]))
            s = bit(v, seq[-1])
            key = v.bit_count()-s, s
            counts[key] += 1
            wrong[key] += answer(v, z) != decode[path, z]
        for (j, s), value in counts.items():
            assert value == comb(H-1, j)*H**2
        assert len(counts) == 2*H

        for start, m in runs(c):
            total = sum(F(wrong[w, 0]+wrong[w-1, 1], H**2*comb(H, w))
                        for w in range(start, start+m+1))
            edge_total = paired = F(0)
            for j in range(start, start+m):
                failures = [F(wrong[j, s], counts[j, s]) for s in (0, 1)]
                incidence = [F(H-j, H), F(j+1, H)]
                edge_total += sum(s*t for s, t in zip(incidence, failures))
                error = sum(failures)/2
                paired += error
                assert H**2 * (1-4*error-2*d) <= joint[j, c[j]]
            assert total >= edge_total >= (1-d)*paired
    print(tested, "central selector profiles checked with a common decoder")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    construction()
    large()
    plays, tables, leaves = groups()
    joint = adjacent(plays, tables, leaves)
    decoder(plays, tables, joint)
