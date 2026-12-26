"""Small deterministic audits. Run with python3 -B controls.py."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import comb


def sets(n, k):
    return [sum(1 << i for i in row) for row in combinations(range(n), k)]


def sub(x, y):
    return x & y == x


def discoveries():
    # Three initially unknown destinations. Each query can hit 3 of 6 secrets.
    letters = sets(4, 2)
    trials = sets(4, 3)
    length = 7

    def run(world, guesses=None):
        state = 0
        known = set()
        first = []
        for step in range(length):
            address = (state + step // 2) % 3
            test = trials[(state + step) % 4]
            actual = sub(world[address], test)
            if address in known:
                result = actual
            elif guesses is None or step in guesses:
                if guesses is not None and not actual:
                    return None
                result = actual
                if actual:
                    known.add(address)
                    first.append(step)
            else:
                # Deliberately do not condition on a true miss.
                result = False
            state = (state * 5 + 2 * int(result) + step) % 19
        return tuple(first)

    worlds = list(product(letters, repeat=3))
    strict = attained = 0
    for u in (1, 2, 3):
        for guesses in combinations(range(length), u):
            real = {w for w in worlds if run(w)[:u] == guesses}
            relaxed = {w for w in worlds if run(w, guesses) == guesses}
            cap = 3**u * 6**(3-u)
            assert real <= relaxed and len(relaxed) <= cap
            strict += bool(real) and len(real) < len(relaxed)
            attained += len(relaxed) == cap
    assert strict and attained
    print("fresh discoveries:", len(worlds), "worlds,", strict, "strict relaxations,",
          attained, "tight caps")


def reading():
    # Observe individual bits, interleaving exact probes at weights a and a+1.
    n, a, m, cutoff = 10, 5, 5, 2
    secrets = sets(n, a)
    probes = sets(n, a) + sets(n, a + 1)

    def read(x, baseline):
        unseen = list(range(n))
        state = 0
        steps = []
        for i in range(n - m):
            j = unseen.pop((state + 3*i) % len(unseen))
            bit = (x >> j) & 1
            z = probes[(state + 79*i + 11*bit) % len(probes)]
            answer = z.bit_count() > a + cutoff or (not baseline and sub(x, z))
            steps.append((j, bit, z, answer))
            state = 17 * state + 71 * j + bit + 3 * answer
        return tuple(steps), tuple(unseen)

    fibers = defaultdict(set)
    changes = 0
    for x in secrets:
        path, unread = read(x, True)
        fibers[path, unread].add(x)
        actual, _ = read(x, False)
        change = actual != path
        assert change == any(sub(x, z) for _, _, z, _ in path)
        changes += change
    histogram = Counter()
    for (path, unread), xs in fibers.items():
        t = a - sum(bit for _, bit, _, _ in path)
        remaining = sum(1 << i for i in unread)
        assert len({x & remaining for x in xs}) == len(xs) == comb(m, t)
        histogram[t] += len(xs)
        for _, _, z, _ in path:
            assert sum(sub(x, z) for x in xs) <= comb(t + cutoff, t)
    assert histogram == {t: comb(m, t) * comb(n-m, a-t) for t in range(m+1)}
    assert 0 < changes < len(secrets)
    print("adaptive reads:", len(secrets), "sets,", len(fibers), "padded transcripts,",
          changes, "changed by an offline probe")


# Four cube-edge partitions plus a fifth with four cells of size four.
# Group size two and residue c_1 mod 4 separate equal-total vectors of
# one-sided discrepancy <= 2. A group with four spare bits can collide.
n, a, d = 16, 8, 6
vertices = range(n)
even = sum(1 << i for i in vertices if i.bit_count() % 2 == 0)
odd = ((1 << n) - 1) ^ even
neighbors = sum(1 << i for i in (1, 2, 4, 8))
first = sum(1 << i for i in (0, 3, 5, 6))
rows = [[(1 << i) | (1 << (i ^ bit)) for i in vertices if not i & bit]
        for bit in (1, 2, 4, 8)]
rows.append([first, neighbors, even ^ first, odd ^ neighbors])
groups = [tuple(row[j:j+2]) for row in rows for j in range(0, len(row), 2)]


def counts(y, group):
    return tuple((y & g).bit_count() for g in group)


def info(c):
    return sum(c), c[1] % 4, tuple(x % 2 for x in c)


def message(x):
    return tuple(info(counts(x, g)) for g in groups)


@cache
def feasible(v, report):
    target, residue, parities = report
    states = {(0, 0)}
    for j, cap in enumerate(v):
        states = {(s+k, (r+j*k) % 4) for s, r in states
                  for k in range(parities[j], cap+1, 2) if s+k <= target}
    return (target, residue) in states


def run_decoder(y, advice):
    if not all(feasible(counts(y, g), report) for g, report in zip(groups, advice)):
        return None, []
    can_delete = (1 << n) - 1
    for group, report in zip(groups, advice):
        for cell in group:
            low = cell & y
            if low and not feasible(counts(y ^ (low & -low), group), report):
                can_delete &= ~low
    # A zero bit stays deletable even in a saturated cell. Compare with literal deletion.
    for i in vertices:
        deleted = y & ~(1 << i)
        assert bool(can_delete >> i & 1) == all(
            feasible(counts(deleted, group), report) for group, report in zip(groups, advice)
        )
    rails = [{b for b, word in enumerate((can_delete, y)) if word >> i & 1}
             for i in vertices]
    trace = []
    for _ in range(2*d):
        clash = sum(1 << i for i, pair in enumerate(rails) if len(pair) == 2)
        ct = clash.bit_count()
        trace.append(ct)
        assert ct < 2*d and all(sum(bool(c & clash) for c in row) <= d for row in rows)
        if len(trace) > 1 and ct:
            assert ct < trace[-2]
        if not ct:
            # No new clash can appear. Continue rounds to check possible gaps.
            if all(rails) and len(trace) > 1 and trace[-2] == 0:
                break
        new = [p.copy() for p in rails]
        for group, (_, _, parities) in zip(groups, advice):
            for cell, parity in zip(group, parities):
                idx = [i for i in vertices if cell >> i & 1]
                for i in idx:
                    pred = {parity}
                    for j in idx:
                        if j != i:
                            pred = {u ^ v for u in pred for v in rails[j]}
                    new[i] &= pred
        rails = new
    if not all(rails):
        return None, trace
    assert all(len(pair) == 1 for pair in rails)
    z = sum(1 << i for i in vertices if 1 in rails[i])
    assert sub(z, y)
    return z, trace


def decoding():
    assert message(even) == message(odd)
    stress = even | neighbors | (1 << 7) | (1 << 11)
    group = groups[-2]
    assert counts(stress, group) == (4, 4)
    assert info((0, 4)) == info((4, 0)) == message(even)[-2]
    assert run_decoder(even | neighbors, message(even))[0] == even
    candidate, trace = run_decoder(stress, message(even))
    assert candidate == even and trace[:3] == [8, 2, 0], (candidate, trace)
    hidden = (even, odd, (even ^ 1) | 2)
    advice = set(map(message, hidden))
    ys = [y for y in range(1 << n) if y.bit_count() <= a + d]
    for y in ys:
        possible = {msg: run_decoder(y, msg)[0] for msg in advice}
        for x in hidden:
            correct = possible[message(x)]
            if sub(x, y):
                assert correct == x
            accepted = any(z is not None and sub(x, z) for z in possible.values())
            assert accepted == sub(x, y)
    print("cell decoder:", len(ys), "inputs,", len(advice), "messages, clashes", trace)


if __name__ == "__main__":
    discoveries()
    reading()
    decoding()
