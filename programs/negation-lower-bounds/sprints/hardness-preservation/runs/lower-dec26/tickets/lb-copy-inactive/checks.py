"""Finite controls for the inactive-site argument. No asymptotic parameters."""

from itertools import combinations, permutations, product
from random import Random


def cubes():
    """All choices of two disjoint pairs in six labelled positions."""
    cases = previous_failure = nulled = 0
    for matching in combinations(combinations(range(6), 2), 2):
        used = set().union(*matching)
        if len(used) != 4:
            continue
        inactive = set(range(6)) - used
        for z in product(range(2), repeat=6):
            a, b = (z[i] or z[j] for i, j in matching)
            correct = a and b
            # A low start, followed by zero or more low continuations.
            checked = []
            for k, (i, j) in enumerate(matching):
                term = z[j]
                for _ in range(k + 1):
                    term = 0 or term
                checked.append(z[i] or term)
            assert all(checked) == correct
            # Replacing the first start by null preserves the logical pins.
            nulled += int(not correct and checked[1])
            old = (a or any(z[i] for i in inactive)) and b
            previous_failure += int(old != correct)
            cases += 1
    assert (cases, previous_failure, nulled) == (2880, 405, 540)
    print("site assignments, old failures, null-start failures", cases, previous_failure, nulled)


def low_records():
    """R, first A, second A, two P labels, unrelated sixth label."""
    cases = 0
    for length in range(1, 6):
        for walk in product((3, 4), repeat=length):
            for a in (1, 2):
                # Allow the walk to repeat, even ending at the start site.
                for sigma in permutations(range(6)):
                    start = sigma[0] in (1, walk[0]) and sigma[1] == 1
                    onward = all(sigma[i] in (i, j) for i, j in zip(walk, walk[1:]))
                    end = sigma[walk[-1]] in (walk[-1], a) and sigma[a] == a
                    assert not (start and onward and end)
                    cases += 1
    print("low record and permutation combinations", cases)


def repair():
    """Two original labels, roots 2 and 3 and two private site pairs.
    Exhaust the fixed eight-label wiring via its 8! permutation terms.
    """
    optional = [(0, 0), (0, 1), (1, 0), (1, 1), (4, 5), (6, 7)]
    fixed = {(i, i) for i in range(2, 8)}
    fixed.update(((0, 2), (1, 2), (3, 0), (3, 1), (2, 4), (2, 6), (5, 3), (7, 3)))
    terms = set()
    for sigma in permutations(range(8)):
        required = set(enumerate(sigma)) - fixed
        if required.issubset(optional):
            terms.add(sum(1 << optional.index(e) for e in required))
    base = [bool((x & 9) == 9 or (x & 6) == 6) for x in range(16)]
    maximal = {x for x in range(16) if not base[x] and
               all(base[x | bit] for bit in (1, 2, 4, 8) if not x & bit)}
    assert maximal == {3, 5, 10, 12}
    for x, sites in product(range(16), range(4)):
        mask = x + 16 * sites
        covered = any(mask & t == t for t in terms)
        assert covered == (base[x] or bool(sites and x))
        if x in maximal:
            assert covered == bool(sites)
    # Two varying blocks and two dummy paths, one exchangeable.
    # Each logical word is (edge mask, two sites, unused site).
    # Componentwise comparisons use bits in disjoint positions.
    def yes(word):
        matrix = word & 15
        return base[matrix] or (matrix != 0 and bool(word & 48))

    def below(left, right):
        return all((l & r) == l for l, r in zip(left, right, strict=True))

    accept = reject = 0
    for x, y in product(range(16), repeat=2):
        pin = [3 | 112, 3 | 112, x | 64, y | 64]
        if base[x] and base[y]:
            low = [3 | 16, 3 | 32, x | 64, y | 64]
            assert below(low, pin) and all(map(yes, low))
            accept += 1
        else:
            for j in (2, 3):
                if base[pin[j] & 15]:
                    continue
                z = next(m for m in sorted(maximal) if pin[j] & 15 & m == pin[j] & 15)
                high = [pin[0], pin[1], 127, 127]
                high[j] = z | 64
                assert below(pin, high)
                assert [i for i, w in enumerate(high) if not yes(w)] == [j]
                assert all(yes(high[j] | v) for v in (16, 32))
            reject += 1
    print("bridge words, maximal negatives, product yes/no", 64, len(maximal), accept, reject)


def packet_checks():
    """Eight possible donors, select two. A symbol represents one payload bit."""
    subsets = list(combinations(range(8), 2))
    count = 0
    for chosen in subsets:
        rest = [i for i in range(8) if i not in chosen]
        for state in product(range(3), repeat=6):
            retained = set(chosen)
            low = set(chosen)
            for v, kind in zip(rest, state, strict=True):
                if kind == 0:
                    retained.add(v)
                if kind == 1:
                    low.add(v)
            if len(low - retained) > 1:
                continue
            # Worst case for stray zeros, discarded extra flags all low.
            surviving = [p for p in subsets if all(
                i in low and (p == chosen or i not in retained) for i in p)]
            assert surviving == [chosen]
            count += 1

    depth = 4

    def send(packet, port):
        mask = packet[port]
        tail = packet[2:-2] + (1, 1) + packet[-2:]
        return tuple(mask or bit for bit in tail)

    def meet(p, q):
        return tuple(x and y for x, y in zip(p, q, strict=True))

    neutral = (1,) * (2 * depth + 2)
    for route, payload in product(product(range(2), repeat=depth), product(range(2), repeat=2)):
        line = tuple(int(j != edge) for edge in route for j in range(2)) + payload
        flood = (0,) * len(line)
        quiet = neutral
        for port in route:
            assert send(line, 1 - port) == neutral
            line = send(meet(line, quiet), port)
            quiet = send(quiet, port)
            assert quiet == neutral and line[-2:] == payload
            # One discarded source with every flag low reaches both ports.
            assert send(flood, 1 - port)[-2:] == (0, 0)
            flood = send(meet(line, flood), port)
            assert flood[-2:] == (0, 0)
    print("selected donor cases, header words with payloads", count, 64)


def digit_checks():
    """Check the two digit errors and then every short right action on actual errors."""
    cases = runs = 0
    for r, q in ((23, 6), (31, 7), (64, 8)):
        digits = [(q * x // r, (q * q * x // r) % q) for x in range(r)]
        assert len(set(digits)) == r
        # Symmetry between rows. Here the first row changes.
        errors = set()
        for x, y, sign, shift in product(range(r), range(r), (1, -1), range(2)):
            new = digits[(x + sign * (y + shift)) % r]
            err = tuple((b - a - sign * c + q // 2) % q - q // 2
                        for a, c, b in zip(digits[x], digits[y], new, strict=True))
            assert max(map(abs, err)) <= 6
            errors.add((err, sign))
            cases += 1
        # The difference A' - HA is updated directly. Right shears and
        # translations in the second row affect it. Other translations do not.
        for (u, v), sign in errors:
            for word in product(range(9), repeat=3):
                a, b = u, v
                for step, move in enumerate(word, 1):
                    if move in (1, 2):
                        a += b if move == 1 else -b
                    elif move in (3, 4):
                        b += a if move == 3 else -a
                    elif move in (5, 6):
                        a += sign if move == 5 else -sign
                    elif move in (7, 8):
                        b += sign if move == 7 else -sign
                    assert max(abs(a), abs(b)) <= 7 * 2**step
                runs += 1
    print("digit moves, error words", cases, runs)


def traces():
    """Compare all intermediate gates and the final upward closure of observed vectors."""
    rng = Random(20261226)
    rows = list(product(range(2), repeat=4))
    tests = max_rounds = collisions = 0
    # A fixed AND of two disjunctions is the outer increasing function.
    def accept(v):
        return (v[0] or v[1]) and (v[2] or v[3])

    for _ in range(128):
        ops = [(rng.randrange(2), *rng.sample(range(i), 2)) for i in range(4, 28)]
        slots = rng.sample(range(4, 28), 4)
        values = []
        for x in rows:
            z = list(x)
            for union, j, k in ops:
                z.append(max(z[j], z[k]) if union else min(z[j], z[k]))
            values.append(z)
        outs = [tuple(v[j] for j in slots) for v in values]
        yes = {i for i, v in enumerate(outs) if accept(v)}
        minimal = {i for i in yes if not any(
            i != j and all(x <= y for x, y in zip(rows[j], rows[i], strict=True)) for j in yes)}
        for Y in (yes, minimal):
            trace = [frozenset(i for i in Y if values[i][j]) for j in range(28)]
            proper = [trace[i] for i, (is_or, l, r) in enumerate(ops, 4)
                      if is_or and trace[i] != Y and trace[l] - trace[r] and trace[r] - trace[l]]
            unions = list(dict.fromkeys(proper))
            collisions += len(proper) - len(unions)
            sets = trace[:4] + [frozenset(), frozenset(Y)] + unions
            ix = range(len(sets))
            rules = [(i, j, k) for i, j, k in product(ix, repeat=3) if sets[i] <= sets[j] | sets[k]]
            observed = {outs[i] for i in Y}
            minima = [v for v in observed if not any(
                w != v and all(a <= b for a, b in zip(w, v, strict=True)) for w in observed)]
            for row, x in enumerate(rows):
                z = list(x) + [0, 1] + [1] * len(unions)
                for step in range(len(sets) + 1):
                    old = z.copy()
                    for i, j, k in rules:
                        z[i] &= old[j] | old[k]
                    if z == old:
                        max_rounds = max(max_rounds, step)
                        break
                else:
                    raise AssertionError("closure failed to stabilize")
                simulated = [all(z[i] for i in ix if A <= sets[i]) for A in trace]
                assert all(a <= b for a, b in zip(simulated, values[row], strict=True))
                if row in Y:
                    assert simulated == values[row]
                actual = any(all(simulated[j] for j, bit in zip(slots, word, strict=True) if bit)
                             for word in minima)
                assert actual == (row in yes)
                tests += 1
    assert max_rounds >= 2 and collisions > 0
    print("trace words, longest strict iteration, repeated unions", tests, max_rounds, collisions)


if __name__ == "__main__":
    cubes()
    low_records()
    repair()
    packet_checks()
    digit_checks()
    traces()
