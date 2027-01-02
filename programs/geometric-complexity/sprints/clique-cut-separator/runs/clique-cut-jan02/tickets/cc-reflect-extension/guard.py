"""Compact paired-switch tests of the signed, all-required-rows guard."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from paths import assembled, build, double, key, pool, scaffold
from switches import PIN, colors, loss


def chunk(pair, offset, depth):
    mask = (1 << depth)-1
    a, b = pair
    return (((a >> offset) & mask)-((b >> offset) & mask)) & mask


def header(names, r, pin, shift, slots, width):
    # Only the indicated key bits are read, including three per pin slot.
    L = r*(r-1)
    q = 2*r-1
    sample = lambda i, j, t: chunk(names[key(i, j)], shift+width*t, width)
    variables = [i for i in range(3*r) if i != pin and sample(i, pin, slots+2) in (L, L+1)]
    assert len(variables) == q
    fixed = set()
    triple = set()
    for i, j in combinations(variables, 2):
        if sample(i, j, 0) >= 4*L*(q-3):
            fixed.add((i, j))
        if sample(i, j, slots+1) in (L, L+1):
            triple.update([i, j])
    degree = Counter(i for e in fixed for i in e)
    assert len(triple) == 3 and all(not degree[i] for i in triple)
    twins = {}
    for i, j in fixed:
        if degree[i] == degree[j]:
            assert i not in twins and j not in twins
            twins[i] = j
            twins[j] = i
    assert set(twins) == set(degree)
    groups = {}
    used = set()
    for t in range(1, slots+1):
        start = shift+width*t+(2*L).bit_length()-2
        nodes = {i for i in variables if chunk(names[key(pin, i)], start, 3) in (2, 3, 4)}
        if nodes:
            assert len(nodes) == 4 and not nodes & used
            assert nodes == {twins[i] for i in nodes}
            groups[t] = nodes
            used.update(nodes)
    return variables, fixed, triple, twins, groups


def extract_routes(twins, fixed, groups, max_height):
    rep = {i: min(i, j) for i, j in twins.items()}
    twin_links = defaultdict(set)
    links = {}
    for i, j in fixed:
        a, b = rep[i], rep[j]
        if a != b:
            twin_links[key(a, b)].add(key(i, j))
    for (a, b), pairs in twin_links.items():
        assert len(pairs) == 2 and len({i for e in pairs for i in e}) == 4
        links[a, b] = (0, int((a, b) in pairs))
    for t, nodes in groups.items():
        a, b = sorted({rep[i] for i in nodes})
        assert (a, b) not in links
        links[a, b] = (t, None)
    adj = defaultdict(list)
    for i, j in links:
        adj[i].append(j)
        adj[j].append(i)
    assert set(adj) == set(rep.values())
    terminals = {i for i in adj if len(adj[i]) >= 3}
    assert len(terminals) >= 3
    remaining = set(links)
    routes = defaultdict(list)
    for start in sorted(terminals):
        for node in adj[start]:
            if key(start, node) not in remaining:
                continue
            path = []
            last = start
            while True:
                pair = key(last, node)
                remaining.remove(pair)
                path.append(links[pair])
                if node in terminals:
                    break
                a, b = adj[node]
                last, node = node, b if last == a else a
            assert node != start
            routes[key(start, node)].append(path)
    assert not remaining
    ring = defaultdict(set)
    for (i, j), family in routes.items():
        ring[i].add(j)
        ring[j].add(i)
        assert sum(t > 0 for path in family for t, _ in path) <= 2*max_height
    assert all(len(ring[i]) == 2 for i in terminals)
    reached = set()
    todo = [min(terminals)]
    while todo:
        i = todo.pop()
        if i not in reached:
            reached.add(i)
            todo.extend(ring[i])
    return list(routes.values()) if reached == terminals else None


def parity(families, active):
    count = 0
    bad = 0
    for family in families:
        results = set()
        for path in family:
            b = 0
            for t, fixed in path:
                step = active[t] if t else fixed
                if step is None:
                    break
                b ^= step
            else:
                results.add(b)
        bad += len(results) == 2
        count += 1 in results
    return count, bad


def observe(names, r, pin, shift, slots, height):
    width = (128*r**4).bit_length()
    base = 1 << width
    L = r*(r-1)
    variables, fixed, triple, twins, groups = header(names, r, pin, shift, slots, width)
    routes = extract_routes(twins, fixed, groups, height)
    if routes is None:
        return None
    active = {}
    w = Counter({e: 2 for e in fixed})
    for t, nodes in groups.items():
        selected = []
        for i, j in combinations(sorted(nodes), 2):
            x, y = names[i, j]
            digit = ((x-y) >> (shift+width*t)) % base
            if digit == 2*L*(len(variables)-1):
                selected.append((i, j))
        assert len(selected) == 2 and set(sum(selected, ())) == nodes
        a, b = sorted(i for i in nodes if i < twins[i])
        active[t] = None if key(a, twins[a]) in selected else int((a, b) in selected)
        for e in selected:
            w[e] += base**t
    count, bad = parity(routes, active)
    # Batch evaluation of the reconstructed entries, with no hidden ordering.
    fillers = sorted(set(range(3*r)) - set(variables) - {pin})
    sigma = dict(zip([pin]+variables+fillers, pool(r)))
    weights = Counter({key(sigma[i], sigma[j]): v for (i, j), v in w.items()})
    deg = Counter()
    for (i, j), v in weights.items():
        deg[i] += v
        deg[j] += v
    chosen = colors(range(2*r-1), weights)
    assert bool(bad or count % 2) == (chosen is None)
    D = base**(slots+1)
    layout = (r, set(), [], {sigma[i] for i in triple})
    predicted = assembled(layout, (weights, deg, None, D, D*base))
    truth = {key(sigma[i], sigma[j]): a-b for (i, j), (a, b) in names.items()}
    discrepancy = sum(abs(z-(predicted[e] << shift)) for e, z in truth.items())
    gap = (L << shift)
    if chosen is not None:
        selected = (set(chosen)-layout[3]) | {PIN, min(layout[3])}
        assert loss(predicted, r, selected) == -L*L
        assert loss(truth, r, selected) <= L*(discrepancy-gap)
    readings = [gap*((count-2*j)**2-1+bad)+discrepancy for j in range(3*r+1)]
    assert (min(readings) < 0) == (chosen is not None and discrepancy < gap)
    return count, discrepancy, min(readings)


def trial(scaf, bits, height, rng, shift, restore=False, twist=False):
    r, fixed, switches, dummy = scaf
    shuffled = switches.copy()
    rng.shuffle(shuffled)
    data = build((r, fixed, shuffled, dummy), bits)
    if twist:
        # Cross the first live switch, preserving all four weighted degrees.
        for l, (a, b, owner, on) in enumerate(shuffled, start=1):
            if bits[owner] == on:
                for s in (0, 1):
                    old = (2*a+s, 2*b+s)
                    data[0][2*a+s, 2*b+1-s] = data[0].pop(old)
                break
        data = data[0], data[1], colors(range(2*r-1), data[0]), *data[3:]
    y = assembled(scaf, data)
    labels = list(range(3*r))
    rng.shuffle(labels)
    sigma = dict(zip(pool(r), labels))
    limit = (data[-1] << (128*r**4).bit_length()) << shift
    names = {}
    for i, j in combinations(pool(r), 2):
        v = y[key(i, j)]
        if restore and min(i, j) >= 2*r:
            v += r*(r-1)
        actual = (v << shift)+int(bool(shift))
        neg = rng.randrange(limit-actual)
        names[key(sigma[i], sigma[j])] = actual+neg, neg
    got = observe(names, r, sigma[PIN], shift, len(shuffled), height)
    if got is not None:
        _, error, reading = got
        assert (reading < 0) == (data[2] is not None and not restore)
        if not restore:
            assert error == len(names)*int(bool(shift))
    return got


if __name__ == "__main__":
    rng = Random(1271)
    for h in (2, 3):
        shape = scaffold(3, h)
        counts = Counter()
        for i, bits in enumerate(product(range(2), repeat=3*h)):
            _, _, reading = trial(shape, bits, h, rng, 23*(i % 2))
            counts[reading < 0] += 1
        block = (1,)*h+(0,)*(2*h)
        assert trial(double(shape), block*2, h, rng, 23) is None
        assert trial(shape, (0,)*(3*h), h, rng, 0, restore=True)[2] >= 0
        for bits in (block, (0,)*(3*h), (1,)*(3*h)):
            trial(shape, bits, h, rng, 23, twist=True)
        print("height, accepted, rejected, extra twists, guards", h, counts[False],
              counts[True], 3, 2, flush=True)
