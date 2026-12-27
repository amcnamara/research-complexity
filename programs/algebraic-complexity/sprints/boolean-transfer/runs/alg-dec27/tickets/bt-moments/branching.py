"""Direct controls for (10)-(16). A setting is a bitset on the joint table."""
from itertools import combinations, product
from math import comb
from random import Random


def subsets(items, cap):
    for u in range(min(len(items), cap)+1):
        yield from combinations(items, u)


def toggle(family, value):
    if value in family:
        family.remove(value)
    else:
        family.add(value)


def masks(words, n, m, b, h):
    """Generate (12)-(13) without first specifying any tested monomial."""
    q, t = len(words), len(words[0])
    assert len(set(words)) == q and all(len(w) == t for w in words)
    prefixes = sorted({w[:i] for w in words for i in range(t)})
    full = (1 << (m*q))-1
    local = {}
    for i, v in product(range(m), prefixes):
        # The dense term and all the intervals in (13).
        result = {full}
        for B in subsets(range(n), b):
            for E in subsets(B, b):
                disabled = sum(1 << (i*q+j) for j, w in enumerate(words)
                               if w[:len(v)] == v and w[len(v)] not in E)
                toggle(result, full ^ disabled)
        if result:
            local[i, v] = result
    answers = set()
    nested = distant = 0
    for active in subsets(list(local), h//b):
        for (i, u), (j, v) in combinations(active, 2):
            nested += i == j and u == v[:len(u)]
            distant += i != j
        for factors in product(*(local[node] for node in active)):
            setting = full
            for mask in factors:
                setting &= mask
            toggle(answers, setting)
    factor = 1+sum(comb(n, u)*(1 << u) for u in range(min(b, n)+1))
    assert len(answers) <= sum(comb(m*t*q, j)*factor**j for j in range(h//b+1))
    return answers, nested, distant


def occupied(words, subset, b):
    """Recompute counts by distinct truncated words at successive depths."""
    active = [w for j, w in enumerate(words) if subset >> j & 1]
    excess = bad = 0
    for level in range(len(words[0])):
        nodes = {w[:level] for w in active}
        children = {w[:level+1] for w in active}
        for v in nodes:
            arity = sum(c[:-1] == v for c in children)
            bad += arity > b
            excess += arity-1
    assert excess == max(len(active)-1, 0)
    assert bad*b <= excess
    if not bad:
        assert len(active) <= b**len(words[0])
    return excess, bad


def response(settings, support):
    return sum(x & support == support for x in settings) % 2


def check(n, t, q, m, b, h, exhaustive, rng):
    words = list(product(range(n), repeat=t))
    rng.shuffle(words)
    words = words[:q]
    ans, nested, distant = masks(words, n, m, b, h)
    if exhaustive:
        # Upper subset transform of the actual XOR support, including blanks.
        F = bytearray(1 << (m*q))
        for x in ans:
            F[x] = 1
        for i in range(m*q):
            step = 1 << i
            for start in range(0, len(F), step*2):
                for j in range(start, start+step):
                    F[j] ^= F[j+step]
        cases = range(len(F))
        local = [occupied(words, s, b) for s in range(1 << q)]
    else:
        cases = []
        for _ in range(320):
            w = [1]*m
            for _ in range(rng.randrange(0, h+1)):
                w[rng.randrange(m)] += 1
            cases.append(sum(1 << (i*q+j) for i in range(m)
                             for j in rng.sample(range(q), min(q, w[i]))))
        # Three leaves in one child subtree and at least two more
        # children at the root force two nested bad prefixes.
        if (n, t, q, b) == (3, 3, 27, 2):
            labels = [(0, 0, i) for i in range(3)] + [(1, 1, 1), (2, 2, 2)]
            s = sum(1 << words.index(w) for w in labels)
            assert occupied(words, s, b) == (4, 2)
            cases.append(s | sum(1 << (i*q) for i in range(1, m)))
    tested = killed = interior = 0
    for S in cases:
        seams = [(S >> (i*q)) & ((1 << q)-1) for i in range(m)]
        if not all(seams) or S.bit_count() > m+h:
            continue
        counts = [local[s] if exhaustive else occupied(words, s, b) for s in seams]
        expect = not any(high for _, high in counts)
        got = F[S] if exhaustive else response(ans, S)
        assert got == expect
        if S.bit_count() == m:
            assert got
        if max(map(int.bit_count, seams)) > b**t:
            assert not got
            killed += 1
        elif not got:
            interior += 1
        tested += 1
    print("q,m,b,t,h; T,tested,overweight,free zeros; nested,separate:",
          (q, m, b, t, h), (len(ans), tested, killed, interior), (nested, distant))
    return tested, killed, interior, nested, distant


def controls():
    words = list(product(range(3), repeat=2))
    rule, _, _ = masks(words, 3, 1, 2, 4)
    assert response(rule, 0b111) == 0
    assert response(rule, 0b1011) == 1
    # At budget four, retaining only one bad prefix breaks the rule.
    short, _, _ = masks(words, 3, 1, 2, 3)
    both = sum(1 << j for j in [0, 1, 2, 3, 6])
    assert response(short, both) == 1 and response(rule, both) == 0
    # A concrete bit cost using the simple bound following (14).
    b = 16
    k = b**b
    m, h = k*k, 3*k*k
    logq = m**3
    loss = (h//b)*(2*logq+3*b+(2*m*b).bit_length())
    assert loss < m*logq//2
    print("asymmetry and omitted intersection detected",
          "and log_Q(T) < m/2 for b=t=16, m=k^2, h=3m")


if __name__ == "__main__":
    rng = Random(271226)
    records = []
    for case in [(3, 2, 9, 2, 2, 4), (3, 2, 8, 2, 2, 5), (2, 3, 8, 2, 1, 3),
                 (4, 2, 16, 1, 2, 7), (3, 2, 6, 3, 2, 4), (5, 1, 5, 3, 2, 6)]:
        records.append(check(*case, True, rng))
    for case in [(3, 3, 27, 2, 2, 4), (3, 3, 23, 3, 2, 6), (4, 2, 15, 2, 2, 6)]:
        records.append(check(*case, False, rng))
    assert all(map(sum, zip(*records)))
    controls()
