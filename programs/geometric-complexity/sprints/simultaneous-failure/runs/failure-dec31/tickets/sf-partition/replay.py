"""Exact finite tests of the label split, message bound and graph readings.

No optimization search. Profiles are arbitrary abstract zero patterns. They
need only be deterministic given a message, as in the information lemma.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def loss(support, word, t):
    # 0 for empty, t+1 for indefinite survival.
    return max((t + 1 - (word ^ x).bit_length() for x in support), default=0)


def loss_direct(support, word, t):
    for h in range(t + 1):
        if all((word >> (t-h)) != (x >> (t-h)) for x in support):
            return h
    return t + 1


def groups(tree):
    """Every permitted pruning of this binary tree."""
    if isinstance(tree, int):
        return [[(tree,)]]
    left, right = map(groups, tree)
    split = [a+b for a in left for b in right]
    return [[tuple(i for group in split[0] for i in group)]] + split


def records(profile, words, t):
    times = [loss(xs, w, t) for xs, w in zip(profile, words)]
    last = max(times)
    if 1 <= last <= t:
        return last, sum(1 << i for i, h in enumerate(times) if last == h)
    return 0, 0


def predict(profile, words, t, train, flag):
    # This function only accesses words of training labels and strict
    # prefixes of the individual held-out labels. It predicts in parallel.
    if not flag:
        return 0
    last = max((loss(xs, words[i], t) for i, xs in enumerate(profile)
                if train >> i & 1), default=0)
    assert 1 <= last <= t
    guesses = 0
    for i, xs in enumerate(profile):
        if train >> i & 1:
            continue
        prefix = words[i] >> (t-last+1)
        bits = {(x >> (t-last)) & 1 for x in xs if x >> (t-last+1) == prefix}
        if bits:
            assert len(bits) == 1
            expected = 1 - next(iter(bits))
            assert (words[i] >> (t-last)) & 1 == expected
            guesses |= 1 << (i*t+last-1)
    return guesses


def exhaustive(p=5, t=2):
    rng = Random(31)
    alphabet = range(2**t)
    subsets = [tuple(x for x in alphabet if mask >> x & 1)
               for mask in range(2**len(alphabet))]
    for xs, w in product(subsets, alphabet):
        assert loss(xs, w, t) == loss_direct(xs, w, t)
    # Three positive and two negative coordinates. Each node is allowed
    # all messages on its own negative coordinates, even inconsistent ones.
    cuts = groups(((0, 3), (1, (2, 4))))
    nodes = sorted(set(node for cut in cuts for node in cut))
    excess = predictions = total = simultaneous = 0
    max_cells = Counter()
    histograms = defaultdict(Counter)
    cases = {}
    for node in nodes:
        positive = sum(i < 3 for i in node)
        bank = []
        for message in range(1 << (len(node)-positive)):
            profiles = []
            for j in range(positive):
                if j == 0:
                    profiles.append(((message % 4,),)*p)
                else:
                    profiles.append(tuple(rng.choice(subsets) for _ in range(p)))
            bank.append(profiles)
        cases[node] = bank
    for words in product(alphabet, repeat=p):
        maxima = {}
        for node in nodes:
            positive = sum(i < 3 for i in node)
            best = 0
            for profiles in cases[node]:
                data = [records(profile, words, t) for profile in profiles]
                cells = 0
                for h, labels in data:
                    for i in range(p):
                        if labels >> i & 1:
                            cells |= 1 << (i*t+h-1)
                count = cells.bit_count()
                best = max(best, count)
                total += 1
                sum_hits = 0
                for train in range(1 << p):
                    hits = 0
                    for profile, (h, labels) in zip(profiles, data):
                        # All the encoder sends is whether a training label
                        # attained this row's finite positive maximum.
                        hits |= predict(profile, words, t, train, bool(labels & train))
                    assert hits & ~cells == 0
                    predictions += hits.bit_count()
                    sum_hits += hits.bit_count()
                    train_words = tuple(w for i, w in enumerate(words) if train >> i & 1)
                    key = node, train, train_words
                    # Union over messages counts a word once.
                    max_cells[key, words] = max(max_cells[key, words], hits.bit_count())
                assert (1 << p)*(count-positive) <= 4*sum_hits
                simultaneous += count > positive
            maxima[node] = best
            excess += max(0, best-positive-4*len(node))
        over = sum(max(0, maxima[v]-sum(i < 3 for i in v)-4*len(v)) for v in nodes)
        assert all(sum(maxima[v] for v in cut) <= 3+4*5+over for cut in cuts)
    assert excess <= 4*len(nodes)*(2**(p*t))
    for (key, _), k in max_cells.items():
        histograms[key][k] += 1
    for (node, train, _), hist in histograms.items():
        n = (p-train.bit_count())*t
        assert sum(hist.values()) == 1 << n
        for k in range(1, n+1):
            assert (sum(v for hits, v in hist.items() if hits >= k) << k
                    <= 1 << (n+len(node)))
    print(f"{total} node-message inputs, {predictions} correct held-out bits, "
          f"{simultaneous} multi-label cases, {len(histograms)} conditional laws, "
          f"{len(cuts)} prunings on {2**(p*t)} masks")


def rare():
    # One positive coordinate. All labels die together on one rare input.
    # Positive excess matters even though its expectation is small.
    profile = ((0,),)*8
    values = Counter()
    for words in product((0, 1), repeat=8):
        _, labels = records(profile, words, 1)
        values[max(0, labels.bit_count()-5)] += 1
    assert values == {0: 255, 3: 1}
    print("One-row positive excess 3 on exactly 1/256 inputs")


def graph_test(p=3, t=2, m=3):
    n = wrong = 0
    for mask in product((0, 1), repeat=p*t):
        for i in range(p):
            for x in product((0, 1), repeat=t):
                for h in range(t):
                    # Compare y=e_j to y=0 on the same translated column.
                    selector = tuple(int(i == l) for l in range(p))
                    coefficient = x[h]-sum(mask[l*t+h]*selector[l] for l in range(p))
                    for j in range(m):
                        for r in range(m):
                            shift = (j+1)**3-2*r
                            diff = (shift+coefficient*int(r == j))-shift
                            assert diff == (x[h]-mask[i*t+h])*int(r == j)
                            n += 1
                    if coefficient:
                        wrong += 1
                        assert coefficient in {-1, 1}
                        break
    print(f"{n} translated coordinates, {wrong} first-mismatch matrices")


if __name__ == "__main__":
    graph_test()
    rare()
    exhaustive()
