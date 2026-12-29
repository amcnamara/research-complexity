"""Replay the joint selector on small lists. Every integer lane is a trial."""
from collections import Counter, defaultdict
from functools import reduce
from itertools import product
from operator import and_, or_


def level(r, K):
    levels = defaultdict(list)
    for w in product((0, 1), repeat=r):
        levels[sum(i*b for i, b in enumerate(w, 1))].append(w)
    score = max(levels, key=lambda s: (len(levels[s]), -abs(4*s-r*(r+1))))
    pool = [w+y for w in levels[score] for y in product((0, 1), repeat=K-r)]
    assert all({0, 1} == set(col) for col in zip(*pool))
    return pool


def choose(pool, count):
    # Mark witnesses before taking other words.
    used = {next(w for w in pool if w[j] == b)
            for j in range(len(pool[0])) for b in (0, 1)}
    assert len(used) <= count <= len(pool)
    return sorted(list(used) + [w for w in pool if w not in used][:count-len(used)])


def lanes(trials, bits):
    one = (1 << len(trials))-1
    masks = []
    for j in range(bits):
        masks.append(tuple(sum(1 << i for i, row in enumerate(trials) if row[j] == b)
                           for b in (None, 1)))
    return one, masks


def compare(out, word, initial):
    # Compare with the complement of the listed word.
    cur = initial
    for b, a in zip(reversed(out), reversed(word)):
        cur = b | cur if a else b & cur
    return cur


def run(P, g, r, K, perm):
    h = min(r, g//2)
    B = g-h
    D = 1+P//B
    u, v = D//4, D//2
    pool = level(r, K)
    lists = {}
    for lo, hi in ((0, u), (u+2, v), (v, D)):
        lists[lo] = dict(enumerate(choose(pool, hi-lo), lo))
    pairs = dict(enumerate(perm, K-r))
    stats = Counter()

    def dag(q, one, changes, clamps):
        top = lambda b: one if b else 0
        a, b, c, d = [top(q >= j) for j in (u, u+1, u+2, v)]
        flags = {0: one ^ a, u+2: c & (one ^ d), v: d}
        f, f1 = a & (one ^ b), b & (one ^ c)
        pos, out = [], []
        for j in range(K):
            val = f1 if j < r else 0
            for lo, group in lists.items():
                expr = 0
                for t, word in group.items():
                    if t > q or not word[j]:
                        continue
                    term = one
                    for i in range(j):
                        if word[i] == 0 and i != pairs.get(j):
                            term &= out[i]
                    expr |= term
                val |= flags[lo] & expr
            if j in pairs:
                i = pairs[j]
                keep, high = changes[i]
                val |= (f | f1) & ((out[i] & keep) | high)
            pos.append(val)
            keep, high = clamps[j]
            out.append(((one ^ val) & keep) | high)
        live = {u: f, u+1: f1}
        gt, ge = 0, f | f1
        for lo, group in lists.items():
            for t, word in group.items():
                live[t] = reduce(and_, (pos[j] if bit else out[j]
                                       for j, bit in enumerate(word)), flags[lo])
                valid = top(q >= t) & flags[lo]
                gt |= valid & compare(out, word, 0)
                ge |= valid & compare(out, word, one)
        # Outputs with the span gate equal to zero and one, respectively.
        return pos, out, live, gt, gt | ge

    tests = list(product((None, 0, 1), repeat=r))
    one, changes = lanes(tests, r)
    words = []
    for q in range(D):
        pos, out, live, neg, pos_ans = dag(q, one, changes, [(one, 0)]*K)
        assert neg == 0 and pos_ans == one
        assert sorted(live) == list(range(D))
        prefix = 0
        for j in range(D):
            prefix |= live[j]
            assert prefix == one*(q <= j)
            assert live[j] == one*(q == j)
        basic = P - B*q
        extras = []
        for j in range(h):
            group = [out[k] for k, i in pairs.items() if i % h == j]
            extras.append(reduce(or_, group) if q == u else
                          reduce(and_, group) if q == u+1 else 0)
        words.append((int(q >= u), int(q >= u+1), int(q >= u+2), int(q >= v))
                     + tuple(bit & 1 for bit in pos))
        masks = set()
        for lane, rules in enumerate(tests):
            mask = sum(((val >> lane) & 1) << j for j, val in enumerate(extras))
            masks.add(mask)
            num = sum(c is not None for c in rules)
            if q in (u, u+1):
                for k, i in pairs.items():
                    c = rules[i]
                    assert ((pos[k] >> lane) & 1) == (int(q == u) if c is None else c)
                    if c == q-u and num == 1:
                        assert mask == (((1 << h)-1 if c else 0) ^ (1 << (i % h)))
                        stats["one-site mask effects"] += 1
                assert basic+h <= P
            if q == u:
                count = sum((out[k] >> lane) & 1 for k in pairs)
                assert count == rules.count(0) <= num
                for t in range(r):
                    if num <= t:
                        assert count < t+1
                    if count == num == t+1:
                        stats["deliberate failures at t+1"] += 1
            for x in range(B*q, min(P+1, B*(q+1))):
                assert P <= x+basic+mask.bit_count() < P+g
                stats["weight and intervention pairs"] += 1
        assert len(masks) == (2**h if q in (u, u+1) else 1)
    assert all(a < b for a, b in zip(words, words[1:]))
    assert stats["one-site mask effects"] == 2*r
    assert stats["deliberate failures at t+1"] == 2**r-1
    assert stats["weight and intervention pairs"] == (P+1)*3**r

    # Group whole-output clamps by earliest affected gate and value.
    # The proof allows arbitrary suffixes. Exhaust them on the small list.
    for j, c in product(range(K), (0, 1)):
        q = next(t for t, w in lists[u+2].items() if w[j] == c)
        suffix = K-j-1
        tail = (list(product((None, 0, 1), repeat=suffix)) if K <= 10 else
                sorted(set(product((0, 1), repeat=suffix))) + [(None,)*suffix])
        all_on, clamps = lanes([(None,)*j+(c,)+y for y in tail], K)
        _, _, _, no, yes = dag(q, all_on, [(all_on, 0)]*r, clamps)
        assert no == yes == all_on*c
        stats["wrong whole-output trials"] += len(tail)
    if K <= 10:
        assert stats["wrong whole-output trials"] == 3**K-1
    print("P,g,r,K,D,h", P, g, r, K, D, h, dict(stats))


if __name__ == "__main__":
    run(224, 8, 4, 8, [1, 3, 2, 0])
    run(512, 9, 5, 10, [4, 3, 2, 1, 0])
    run(352, 7, 6, 13, [0, 1, 2, 3, 4, 5])
