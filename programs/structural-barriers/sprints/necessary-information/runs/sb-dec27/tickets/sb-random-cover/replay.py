"""Exact finite checks for pointwise chain composition. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def groups(masks, k):
    """One alpha class. Each group name indexes a fixed list of suppliers."""
    supplier = {mask: x for x, mask in enumerate(masks)}
    remaining = set(masks)
    assignment, lists = {}, []
    while remaining:
        witnesses = {}
        freq = Counter()
        for row in product(sorted(remaining), repeat=k):
            union = frozenset().union(*row)
            freq[union] += 1
            witnesses[union] = row
        u = max(freq, key=freq.get)
        take = {m for m in remaining if m <= u}
        assert len(take)**k >= freq[u]
        for x, m in enumerate(masks):
            if m in take:
                assignment[x] = len(lists)
        lists.append(tuple(supplier[m] for m in witnesses[u]))
        remaining -= take
    return assignment, lists


def encode(x, v):
    # Complete to even parity by changing only the excluded coordinate.
    full = list(v)
    full[x] ^= sum(v) % 2
    return tuple(full[:3])


def decode(word, z, seed):
    full = word + (sum(word) % 2,)
    return full[z] ^ (seed == 0)


def crown():
    # P(x,z) iff x != z. Each pair lies on two directed cuts of weight 1/2.
    letters = range(4)
    cuts = [frozenset(c) for c in combinations(letters, 2)]
    pairs = [(x, z) for x in letters for z in letters if x != z]
    assert all(sum(x in c and z not in c for c in cuts) == 2 for x, z in pairs)
    r = 18
    dist = Counter({frozenset(): 1})
    for _ in range(r):
        nxt = Counter()
        for support, count in dist.items():
            for j in range(6):
                nxt[support | {j}] += count
        dist = nxt
    assert sum(dist.values()) == 6**r
    # Duplicated draws repeat incidence coordinates, preserving unions and inclusion.
    for repeats in (1, 3):
        B = repeats * 3
        k = isqrt((r-1)//B) + 1
        tapes = [(1,)] if repeats == 1 else list(product(range(3), repeat=3))
        hits = Counter()
        group_max = 0
        for support, count in dist.items():
            masks = [frozenset(j for j in support if x in cuts[j]) for x in letters]
            header, lists = groups(masks, k)
            group_max = max(group_max, len(lists))
            for x, z in pairs:
                h = header[x]
                # The reader gets only the sampled header, the query and the list of reports.
                index = next((i for i, a in enumerate(lists[h])
                              if any(z not in cuts[j] for j in masks[a])), None)
                if not any(z not in cuts[j] for j in masks[x]):
                    continue  # charge every uncovered input as a miss
                assert index is not None
                for v in product(range(2), repeat=4):
                    reports = tuple(encode(a, v) for a in lists[h])
                    right = sum((sum(decode(reports[index], z, s) for s in tape)
                                 > repeats//2) == v[z] for tape in tapes)
                    assert right == (1 if repeats == 1 else 20)
                    hits[x, z, v] += right * count
        rates = {F(c, 6**r * len(tapes)) for c in hits.values()}
        assert len(hits) == 192
        assert rates == {(1-F(2, 3)**r) * (1 if repeats == 1 else F(20, 27))}
        assert min(rates) >= F(2, 3)
        print("crown", repeats, "reports per representative,", len(dist),
              "supports,", group_max, "max groups,", len(hits), "inputs,", min(rates))


def colors(h):
    # Add a null label for the second cut. Both cuts can use this same alphabet.
    alphabet = range(h+1)
    c = F(1, 2**h)
    low, high = F(2, 3)/(1-c), min(1, F(1, 3)/(F(1, 2)-c))
    den = 1
    while F(int(low*den)+1, den) >= high:
        den *= 2
    gate = F(int(low*den)+1, den)
    matches = Counter()
    for bits in product(range(2), repeat=h+1):
        if len(set(bits)) > 1:
            for a, i in product(alphabet, range(h)):
                matches[a, i] += bits[a] == bits[i]
    yes = {k: gate * m / 2**(h+1) for k, m in matches.items()}
    worst = [F(1), F(1)]
    for x, i in product(range(h), repeat=2):
        for v in product(range(2), repeat=h):
            answer = (x == i) and v[i]
            prob = [yes[x, i] * v[i], yes[x if v[x] else h, i]]
            for j, p in enumerate(prob):
                worst[j] = min(worst[j], p if answer else 1-p)
    assert min(worst) > F(2, 3)
    # Two-bit coloring with the least matching supplier, i=x=h-1 and all ones.
    ok = sum(t.index(t[-1]) == h-1 for t in product(range(4), repeat=h))
    assert F(ok, 4**h) == F(3, 4)**(h-1)
    print("colors", h, "gate", gate, "minimum cut successes", *worst,
          "least replacement", F(ok, 4**h))


def reader(packet, i, query_color, coin):
    color, live, block = packet
    if color != query_color:
        return 0
    return block[i % len(block)] if live else coin


def blocks(n, t):
    # Project to the queried row. Every row value and shift occurs, other rows unused.
    h, j = 2**n, t//3+1
    triples, worst = 0, F(1)
    for p in range(2*t, 2*t+n*j+1):
        d = min(n, (p-2*t)//j)
        assert 2*t+j*d <= p and d >= min(n, F(3*p, t))-10
        size = 2**(n-d)
        for x, u, i in product(range(h), range(t), range(h)):
            active = [(u-s) % t < j for s in range(t)]
            assert sum(active) == j
            # Condition on the transmitted color being zero by relabeling.
            colors_i = (0,) if x == i else range(4)
            lo = (x//size)*size
            for v in product(range(2), repeat=h):
                truth = (x == i) and v[i]
                hits = 0
                for live in active:
                    packet = (0, live, v[lo:lo+size] if live else (0,)*size)
                    hits += sum(reader(packet, i, color, coin) == truth
                                for color in colors_i for coin in (0, 1))
                total = 2*t*len(colors_i)
                assert 3*hits >= 2*total
                worst = min(worst, F(hits, total))
                triples += 1
    print("blocks", n, t, "projected cases", triples, "minimum success", worst)


def diagonal(h):
    # Exact optimum with p=q=1. A cell of s indices sees two prediction strings.
    # At d disagreements their best signed sum has mean E|sum of d fair signs|.
    signs = [F(sum(comb(d, k)*abs(d-2*k) for k in range(d+1)), 2**d)
             for d in range(h+1)]
    best = [max(signs[:s+1]) for s in range(h+1)]
    assert best == signs  # complementary strings attain this simultaneously
    rate, left = max(((1+(best[s]+best[h-s])/h)/2, s) for s in range(h+1))
    assert rate < F(2, 3)
    print("one-bit chain", h, "diagonal optimum", rate, "cell sizes", left, h-left)


def prefix_label(prefix, n, h):
    k = len(prefix)
    if k < n:
        return prefix
    x = int(prefix[:n], 2)
    if k <= n+h:
        return None if x < k-n and prefix[n+x] == "0" else prefix[:n]
    m = k-n-h
    if prefix[n+x] == "0" or prefix[:m] != prefix[n+h:]:
        return None
    return prefix[m:n]


def suffix_test(suffix, n, h):
    k = 2*n+h-len(suffix)
    if k < n:
        i = suffix[-n:]
        return (i[:k], suffix[:n-k] == i[k:] and suffix[n-k+int(i, 2)] == "1")
    if k <= n+h:
        i = suffix[-n:]
        ix = int(i, 2)
        return (i, ix < k-n or suffix[ix-(k-n)] == "1")
    return (suffix, True)


def prefixes(n):
    # Compare labels locally here. The real sender transmits just the label color.
    h = 2**n
    length = 2*n+h
    for value in range(2**length):
        word = format(value, f"0{length}b")
        truth = word[:n] == word[-n:] and word[n+int(word[:n], 2)] == "1"
        for k in range(length+1):
            label = prefix_label(word[:k], n, h)
            target, gate = suffix_test(word[k:], n, h)
            assert (gate and label == target) == truth
    print("prefixes", n, "all bit inputs and splits", (length+1)*2**length)


def stream_step(n, pos, bit, salt, state):
    """Only the triple returned by this function carries across bit boundaries."""
    h, m = 2**n, n.bit_length()-2
    d, size = n-m, 2**m
    cells, color, mode = state
    if pos < n:
        if pos < d:
            cells = 2*cells + bit
        if bit:
            color ^= salt[pos]
    elif pos < n+h:
        j = pos-n
        if mode == 0 and j == cells*size:
            cells, mode = 0, 1
        if mode == 1:
            cells |= bit << (j % size)
            if j % size == size-1:
                mode = 2
    else:
        j = pos-n-h
        assert mode == 2
        if bit:
            color ^= salt[j]
        if j >= d:
            half = 2**(n-1-j)
            cells = (cells >> (half*bit)) % (2**half)
    assert size <= d and 0 <= cells < 2**d and 0 <= color < 4 and 0 <= mode < 3
    return cells, color, mode


def stream(n, exhaustive):
    h, size = 2**n, 2**(n.bit_length()-2)
    probes = range(h) if exhaustive else sorted({0, 1, size-1, size, h//2, h-2, h-1})
    cases = 0
    for x, i in product(probes, repeat=2):
        left, right = tuple(map(int, f"{x:0{n}b}")), tuple(map(int, f"{i:0{n}b}"))
        if exhaustive:
            tables = product(range(2), repeat=h)
            salts = list(product(range(4), repeat=n))
        else:
            # Vary all entries in x's block, with alternating distractors outside.
            lo = (x//size)*size
            tables = (tuple(v[j-lo] if lo <= j < lo+size else (j+flip) % 2
                            for j in range(h))
                      for v in product(range(2), repeat=size) for flip in (0, 1))
            # At a differing position, one salt supplies all four outcomes.
            at = next((j for j in range(n) if left[j] != right[j]), 0)
            salts = [tuple(a if j == at else j % 4 for j in range(n)) for a in range(4)]
        for v in tables:
            correct = 0
            for salt in salts:
                state = (0, 0, 0)
                for pos, bit in enumerate(left + v + right):
                    state = stream_step(n, pos, bit, salt, state)
                cell, residual, _ = state
                assert cell == v[(x//size)*size + i % size]
                correct += ((not residual and cell) == (x == i and v[i]))
                cases += 1
            assert 4*correct >= 3*len(salts)
    print("stream", n, "block size", size, "runs", cases, "exhaustive", exhaustive)


if __name__ == "__main__":
    crown()
    for size in (2, 4, 8):
        colors(size)
    for bits, rows in ((2, 1), (2, 2), (3, 3)):
        blocks(bits, rows)
    diagonal(16)
    for bits in (1, 2, 3):
        prefixes(bits)
    for bits in (2, 3, 4, 8):
        stream(bits, bits <= 3)
