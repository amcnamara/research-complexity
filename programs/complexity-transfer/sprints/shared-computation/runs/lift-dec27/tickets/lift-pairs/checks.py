"""Finite controls on Cartesian and promise-only rectangle obligations."""

from collections import defaultdict
from itertools import combinations, permutations, product


def subsets(items):
    items = tuple(items)
    return [frozenset(a) for k in range(len(items)+1)
            for a in combinations(items, k)]


def extensions():
    # Test masks when either the row or column side is frozen.
    digits = range(3)
    rows = list(product(digits, repeat=2))
    # Balanced ternary-address tables coded by their unique one.
    mask_count = 0
    for mask in product(subsets([0, 1]), repeat=2):
        for frozen in subsets(rows):
            def valid(x, y):
                return all(int(x[i] == y[i]) in mask[i] for i in range(2))
            allowed = [{a for a in digits if all(int(a == y[i]) in mask[i] for y in frozen)}
                       for i in range(2)]
            used = [{x[i] for x in frozen} for i in range(2)]
            for z in rows:
                assert all(valid(z, y) for y in frozen) == all(
                    z[i] in allowed[i] for i in range(2))
                assert all(valid(x, z) for x in frozen) == all(
                    int(z[i] == a) in mask[i] for i in range(2) for a in used[i])
                mask_count += 2
    flags = 0
    for surrounding, left, right in product(subsets(digits), repeat=3):
        table = {(u, v): surrounding <= ((left if u else set()) | (right if v else set()))
                 for u, v in product(range(2), repeat=2)}
        for u, v in table:
            assert table[u, v] == all((u and y in left) or (v and y in right)
                                      for y in surrounding)
            assert not table[u, v] or (table[1, v] and table[u, 1])
            flags += 1
    return mask_count, flags


def balance():
    moved, padded = 0, 0
    for m in range(2, 7):
        r = m//2
        for bits in product(range(2), repeat=r):
            k = r-sum(bits)
            out = bits + (1,)*k + (0,)*(m-r-k)
            assert len(out) == m and sum(out) == r and out[:r] == bits
            padded += 1
        for pi in permutations(range(m)):
            for ones in combinations(range(m), r):
                image = {pi[i] for i in ones}
                for i in range(m):
                    assert (i in ones) == (pi[i] in image)
                    moved += 1
    return moved, padded


def majority():
    cases = 0
    for q in (1, 3, 5, 7):
        inputs = list(product(range(2), repeat=q))
        wires = list(range(q))
        gates = []
        for end in range(1, q):
            for j in range(end, 0, -1):
                a, b = wires[j-1], wires[j]
                wires[j-1:j+1] = [q+len(gates), q+len(gates)+1]
                gates.extend([(a, b, max), (a, b, min)])
        assert len(gates) == q*(q-1)
        def evaluate(x):
            v = list(x)
            for i, j, gate in gates:
                v.append(gate(v[i], v[j]))
            assert v[wires[q//2]] == int(sum(x) > q//2)
            return v
        ones = [evaluate(x) for x in inputs if sum(x) > q//2]
        zeros = [evaluate(x) for x in inputs if sum(x) <= q//2]
        for a, b in product(ones, zeros):
            assert any(a[i] and not b[i] for i in range(q))
            for i, (j, k, _) in enumerate(gates, q):
                if a[i] and not b[i]:
                    assert (a[j] and not b[j]) or (a[k] and not b[k])
            cases += 1
    return cases


def protocol():
    # On a balanced one-hot column y the fixed answer for row x is [x=y].
    # Test a small map menu with genuine collisions and an injective fallback.
    rows = range(3)
    menu = [(0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 1, 2)]
    bad_full, split, witnesses = 0, 0, 0
    for promise in subsets(product(rows, rows)):
        prefix, leaves = defaultdict(set), defaultdict(set)
        answers = {}
        for y in rows:
            near = [x for x in rows if (x, y) in promise]
            j = next(i for i, h in enumerate(menu) if len({h[x] for x in near}) == len(near))
            lookup = {menu[j][x]: x for x in near}
            for x in rows:
                c = menu[j][x]
                answer = int(lookup.get(c) == y)
                if (x, y) in promise:
                    prefix[j, c].add(answer)
                leaves[j, c, answer].add((x, y))
                answers[x, y] = answer
        assert len(leaves) <= len(menu)*3*2
        for (_, _, label), pairs in leaves.items():
            left, right = map(set, zip(*pairs))
            assert pairs == set(product(left, right))
            assert all((x == y) == label for x, y in pairs & promise)
            witnesses += len(pairs & promise)
        bad_full += int(any(a != (x == y) for (x, y), a in answers.items()))
        split += int(any(len(v) == 2 for v in prefix.values()))
    assert bad_full > 0 and split > 0
    return witnesses, bad_full, split


def residuals():
    # Verify the list recurrence as an inclusion on sets of bit words.
    words = list(product(range(2), repeat=2))
    terms = [frozenset((i, b) for i, b in enumerate(w) if b != -1)
             for w in product((-1, 0, 1), repeat=2)]
    def contains(term, word):
        return all(word[i] == b for i, b in term)

    def select(family):
        if not family:
            return set(), set()
        if frozenset() in family:
            return {family[frozenset()]}, set()
        taken, used = [], set()
        for term in family:
            coords = {i for i, _ in term}
            if coords.isdisjoint(used):
                taken.append(term)
                used.update(coords)
                if len(taken) == 2:
                    return {family[t] for t in taken}, {
                        w for w in words if not any(contains(t, w) for t in taken)}
        keep, exceptions = set(), set()
        for literal in product(sorted(used), range(2)):
            part = {t-{literal}: v for t, v in family.items() if literal in t}
            found, rare = select(part)
            keep.update(found)
            exceptions.update(rare)
        return keep, exceptions

    count = 0
    for family in subsets(terms):
        chosen, rare = select({t: t for t in family})
        assert chosen <= family
        for w in words:
            if w not in rare:
                assert any(contains(t, w) for t in family) == any(contains(t, w) for t in chosen)
            count += 1
    return count


if __name__ == "__main__":
    print("mask and fork extensions", *extensions())
    print("permuted and padded inputs", *balance())
    print("majority pairs", majority())
    print("promised answers, off-promise failures, final splits", *protocol())
    print("residual tests", residuals())
