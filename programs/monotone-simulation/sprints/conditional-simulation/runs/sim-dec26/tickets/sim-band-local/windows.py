"""Independent finite controls for the promised stages and transcript vote."""

from itertools import product


def one_not():
    # Four no rows by four yes columns. Ones mark the high transcript.
    n = 4
    tests = 0
    for word in range(1 << (n*n)):
        rows = set(range(n))
        cols = []
        while rows:
            def hit(j):
                return {i for i in rows if not (word >> (n*i+j) & 1)}

            j = max(range(n), key=lambda col: len(hit(col)))
            if 2*len(hit(j)) < len(rows):
                break
            cols.append(j)
            rows -= hit(j)
        if not rows:
            assert len(cols) <= n.bit_length()
            assert all(any(not (word >> (n*i+j) & 1) for j in cols) for i in range(n))
        else:
            assert all(2*sum(word >> (n*i+j) & 1 for i in rows) > len(rows)
                       for j in range(n))
            assert any(all(any(word >> (n*i+j) & 1 for i in choice)
                           for j in range(n))
                       for choice in product(rows, repeat=n.bit_length()))
        tests += 1
    print("one-NOT matrices", tests)


def graph():
    # Two rows, two columns, three bits and an enable per slot. A local
    # accepting record for g=(a AND b) OR c specifies these three values.
    def g(x):
        return x & 3 == 3 or bool(x & 4)

    # Enumerate compatible choices of exactly one vertex in each *fixed*
    # part. A zero record needs no column. The last part is the enable.
    requirements = set()
    changed = set()
    for row, y in product(range(2), range(8)):
        if not g(y):
            continue
        choices = [[0, 1] if y >> j & 1 else [None] for j in range(3)]
        for cols in product(*choices, [0, 1]):
            mask = sum(1 << ((2*row+c)*4+j) for j, c in enumerate(cols)
                       if c is not None)
            changed.add(mask)  # omit column compatibility as a negative control
            if len(set(cols)-{None}) == 1:
                requirements.add(mask)
    spurious = 0
    for pattern in range(1 << 16):
        target = any(pattern >> (4*i+3) & 1 and g((pattern >> (4*i)) & 7)
                     for i in range(4))
        assert any(r & pattern == r for r in requirements) == target
        if not target and any(r & pattern == r for r in changed):
            spurious += 1
    assert spurious
    print("flag patterns", 1 << 16, "false positives without column agreement", spurious)


def stresses():
    total = hits = 0
    for k in range(1, 5):
        margins = []
        for z in product(range(k), repeat=2*k):
            if any(z[2*i+1] > z[2*i+2] for i in range(k-1)):
                continue
            margin = sum(int(2*z[2*i]+1 >= 2*j+1) - int(2*z[2*i+1] >= 2*j+1)
                         for i in range(k) for j in range(k))
            margins.append(margin)
        assert min(margins) == 1
        total += len(margins)
        for ell in range(1, 8):
            # Use start a=3. Exercise the smallest possible target band.
            for weights in product(range(3, 3+ell), repeat=k):
                for i in range(k):
                    assert 0 <= sum(weights)-3*k+i < k*ell
                    hits += 1
    print("rank paths", total, "weight checks", hits)


def weighted_votes(k):
    # A four-bit antichain. At each tuple choose just one pivotal stage
    # where the rank fails to advance. Its location depends on all blocks.
    # The rank ignores enables and extends by upward closure of its cuts.
    yes, no = [4, 8], [1, 2]
    pairs = list(product(yes, no))

    def rank(xs):
        skipped = sum(x in (2, 8) for x in xs) % k
        s = sum(x in no for x in xs)
        return s - int(s > skipped)

    # Derive the truth tables of all positive tests directly at the stages.
    tests = set()
    for i in range(k):
        for context in product(*([no]*i+[yes]*(k-i-1))):
            for j in range(k):
                def vote(x):
                    r = rank(context[:i]+(x,)+context[i:])
                    return int(2*r + int(x in yes) >= 2*j+1)

                tests.add(tuple(vote(x)-vote(y) for x, y in pairs))
    # Simulate finite deterministic boosting with exact integer weights,
    # clearing the denominator in each multiplicative update.
    counts = [0]*len(pairs)
    weights = [1]*len(pairs)
    q = 2*k*k
    for step in range(1, 40*k**4+1):
        def margin(t):
            return sum(w*v for w, v in zip(weights, t))

        best = max(tests, key=margin)
        assert k*k*margin(best) >= sum(weights)
        for j, value in enumerate(best):
            counts[j] += value
            weights[j] *= {0: q*(q-1), 1: (q-1)**2, -1: q*q}[value]
        if min(counts) > 0:
            assert k == 1 or step > 1
            print("stages", k, "distinct pair tests", len(tests), "votes", step)
            return
    raise AssertionError("No strict separation")


if __name__ == "__main__":
    one_not()
    graph()
    stresses()
    for size in (1, 2, 4, 8):
        weighted_votes(size)
