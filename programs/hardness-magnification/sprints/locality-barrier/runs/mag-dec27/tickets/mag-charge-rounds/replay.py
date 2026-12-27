"""Finite replay controls for upper.md. Only synthetic word catalogs are used."""

from collections import Counter
from itertools import product
from math import ceil, log2, prod
from random import Random


def retain(cell, known):
    return [w for w in cell if all(w[i] == bit for i, bit in known.items())]


def high_set(cell, y, unseen, u):
    return {i for i in unseen if u * sum(w[i] != y[i] for w in cell) >= len(cell)}


def schedule(order, b, u):
    pairs = list(zip(order[::2], order[1::2]))
    ends = pairs[:b] + pairs[-b:]
    main = pairs[b:-b]
    m = ceil(len(main) / (u - 1))
    batches = [main[i:i+m] for i in range(0, len(main), m)]
    phases = [batches[k-1:2*k-1] for k in (2**j for j in range(len(batches).bit_length()))]
    assert sum(map(len, phases)) == len(batches)
    return ends, phases, m


def mask_code(x, words, ends, mask):
    outside = set(range(len(x))).difference(*ends)
    y = retain(words, {i: x[i] for i in outside})[0]
    code = []
    for pair, side in zip(ends, mask):
        a, b = pair[side], pair[1-side]
        if x[a] != y[a]:
            code.append(int(x[b] != y[b]))
        elif x[b] != y[b]:
            return None
    return tuple(code)


def record(x, words, ends, mask, phases, m, u, stat):
    """Offline encoder using the true prefix, including both bits of prior pairs."""
    pilot = {p[d]: x[p[d]] for p, d in zip(ends[:len(ends)//2], mask)}
    cell = retain(words, pilot)
    unseen = set(range(len(x))).difference(*ends[:len(ends)//2])
    constraints, doubles = [], []
    visible = low = rare = collisions = regular = 0
    alpha = 1 / log2(u)**2
    chance = 1.0
    for phase in phases:
        y = cell[0]
        active = {i for i in range(len(x)) if x[i] != y[i]}
        counter, residence = Counter(), Counter()
        for batch in phase:
            marked = {i for i in unseen if counter[i] >= m}
            for pair in batch:
                high = high_set(cell, y, unseen, u)
                exposed = active & high - marked
                residence.update(exposed)
                if set(pair) & exposed:
                    stat['high_unmarked'] += 1
                if set(pair) & (active - high):
                    low += 1
                stat['deferred_marks'] += len({a for a in pair if counter[a] >= m} - marked)
                counter.update(high)
                unseen.difference_update(pair)
                updated = retain(cell, {i: x[i] for i in pair})
                if set(pair) & (active - high):
                    assert len(updated) * u < len(cell)
                cell = updated
                pattern = sum((1 << side) for side, i in enumerate(pair) if i in marked)
                required = tuple(side for side, i in enumerate(pair) if i in active)
                constraints.append((pattern, required))
                if required:
                    visible += 1
                    if len(required) == 2:
                        doubles.append(visible)
                    if len(required) == 2 or pair[1-required[0]] in marked:
                        collisions += 1
                    elif pair[required[0]] not in marked:
                        rare += 1
                    else:
                        regular += 1
                    if len(required) == 1:
                        if pattern in (0, 3):
                            chance *= 0.5
                        elif pattern == 1 << required[0]:
                            chance *= 1-alpha
                        else:
                            stat['wrong_bias'] += 1
                            chance *= alpha
        assert max(residence.values(), default=0) < 2*m
        assert sum(residence.values()) <= 2*m*len(active)
    assert u**low <= len(words)
    assert chance + 1e-15 >= alpha**collisions * 0.5**rare * (1-alpha)**regular
    stat.update(low=low, doubles=len(doubles), collisions=collisions, favored=regular)
    return tuple(constraints), tuple(doubles)


def covers(policy, constraints):
    return all(not sides or row[pattern] in sides
               for row, (pattern, sides) in zip(policy, constraints, strict=True))


def decode(words, ends, mask, first_doubles, phases, m, u, policy, doubles, read_batch):
    """No access to x except one sealed vector read per scheduled batch."""
    initial = [(p[d], p[1-d]) for p, d in zip(ends, mask)]
    bits = read_batch([a for a, _ in initial])
    cell = retain(words, {a: v for (a, _), v in zip(initial[:len(ends)//2], bits)})
    unseen = set(range(len(words[0]))).difference(*ends[:len(ends)//2])
    known = {}
    step = visible = 0
    for phase in phases:
        ref = cell[0]
        counter = Counter()
        for batch in phase:
            choices = []
            for a, b in batch:
                pattern = int(counter[a] >= m) + 2 * int(counter[b] >= m)
                side = policy[step][pattern]
                step += 1
                choices.append((a, b) if side == 0 else (b, a))
            readings = read_batch([a for a, _ in choices])
            for (a, b), v in zip(choices, readings, strict=True):
                changed = v != ref[a]
                visible += changed
                known[a] = v
                known[b] = ref[b] ^ int(changed and visible in doubles)
            # Only the decoded pairs, never a fresh read of the raw data.
            for a, b in batch:
                counter.update(high_set(cell, ref, unseen, u))
                cell = retain(cell, {a: known[a], b: known[b]})
                unseen.difference_update([a, b])
    ref = retain(words, known)[0]
    k = 0
    for (a, b), v in zip(initial, bits, strict=True):
        known[a] = v
        known[b] = ref[b]
        if v != ref[a]:
            known[b] ^= first_doubles[k]
            k += 1
    assert k == len(first_doubles)
    return tuple(known[i] for i in range(len(known)))


def run_case(words, order, b, u, rng, stat):
    ends, phases, m = schedule(order, b, u)
    batches = [ends] + [batch for phase in phases for batch in phase]
    length = sum(map(len, batches[1:]))
    records = []
    for x in words:
        for mask in product(range(2), repeat=len(ends)):
            req, doubles = record(x, words, ends, mask, phases, m, u, stat)
            stat['prefix_tests'] += 1
            first = mask_code(x, words, ends, mask)
            if first is not None:
                records.append((x, mask, first, doubles, req))
            else:
                stat['invalid_mask'] += 1
    assert {r[0] for r in records} == set(words)
    alpha = 1 / log2(u)**2

    def random_policy():
        return tuple((rng.randrange(2), int(rng.random() < alpha),
                      int(rng.random() >= alpha), rng.randrange(2)) for _ in range(length))

    policies = [random_policy() for _ in range(12)]
    # Complete a fixed list for the finite instance. No size claim here.
    for *_, req in records:
        if not any(covers(p, req) for p in policies):
            p = [list(row) for row in random_policy()]
            for row, (a, sides) in zip(p, req, strict=True):
                if sides:
                    row[a] = sides[0]
            policies.append(tuple(map(tuple, p)))
    for x, mask, first, doubles, req in records:
        stat['pilot_doubles'] += sum(first)
        index = next(i for i, p in enumerate(policies) if covers(p, req))
        expected = iter(batches)
        seen = set()

        def read_batch(sites):
            batch = next(expected)
            assert not seen.intersection(sites)
            assert all(site in pair for site, pair in zip(sites, batch, strict=True))
            seen.update(sites)
            return tuple(x[i] for i in sites)

        actual = decode(words, ends, mask, first, phases, m, u, policies[index], doubles, read_batch)
        assert actual == x and next(expected, None) is None and 2*len(seen) == len(order)
        stat['decoded'] += 1


def main():
    rng, stat = Random(27122026), Counter()
    # Correlated errors. There are eight words, each of seven disjoint
    # nonzero supports has 12 ones. Freezing all marginals overcharges.
    d, a = 12, 7
    catalog = [set()] + [set(range(j*d, j*d+d)) for j in range(a)]
    errors = catalog[1]
    marginal = prod(sum(i in word for word in catalog) / len(catalog) for i in errors)
    joint = sum(errors <= word for word in catalog) / len(catalog)
    assert marginal == 2**-36 and joint == 2**-3
    print('frozen surprise bits', -log2(marginal), 'joint bits', -log2(joint))
    for run in range(24):
        u, b = (5, 8, 11)[run % 3], 2
        size = (22, 42, 70)[run % 3]
        order = list(range(size))
        rng.shuffle(order)
        supports = [set(), set(order[:2]), set(order[-2:]), set(order[1:6]),
                    {order[1]}, {order[-3]}, {order[3], order[-1], order[4]}]
        # Some low errors, other errors in shared groups. Two groups enter
        # late so that the preferred side can reverse inside a frozen batch.
        for j in range(12):
            cluster = set(order[-12:-9]) if j < 4 else set()
            cluster |= set(order[-8:-5]) if j % 4 == 2 else set()
            pool = order[4:-4] if j > 5 else order[-14:-4]
            supports.append(cluster | set(rng.sample(pool, 1+j % 5)))
        words = list(dict.fromkeys(tuple(int(i in s) for i in range(size)) for s in supports))
        run_case(words, order, b, u, rng, stat)
    assert all(stat[k] > 0 for k in ['deferred_marks', 'wrong_bias', 'pilot_doubles',
                                     'favored', 'high_unmarked', 'low', 'doubles', 'invalid_mask'])
    print(dict(sorted(stat.items())))


if __name__ == '__main__':
    main()
