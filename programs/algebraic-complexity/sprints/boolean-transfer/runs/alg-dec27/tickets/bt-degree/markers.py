"""Exact small instances over F2 for the two transfers in transfer.md."""
from collections import defaultdict
from itertools import chain, product
from math import comb, prod
from random import Random


# A polynomial is the set of its odd monomials. In squarefree products the
# monomials are frozensets. Ordered words below are tuples instead.
unit = {frozenset()}


def parity(items):
    out = set()
    for item in items:
        out.symmetric_difference_update((item,))
    return out


def multiply(*factors):
    out = unit
    for f in factors:
        out = parity(a | b for a in out for b in f)
    return out


def var(i):
    return {frozenset([i])}


def extract(rows, terms, degree):
    # ML first, then minimum marker degree. Negative integers denote x.
    return parity(frozenset(i for i in u if i < 0)
                  for u in multiply(rows, terms)
                  if sum(i >= 0 for i in u) == degree)


def flags(groups):
    out = unit
    for x, names in groups.items():
        miss = multiply(*(unit ^ var(j) for j in names))
        out = multiply(out, unit ^ multiply(unit ^ var(x), unit ^ miss))
    return out


def cube(dag, n):
    # Truth table followed by subset inversion. No degree bound.
    vals = []
    for mask in range(1 << n):
        values = []
        for op, a, b in dag:
            if op == 'x':
                v = (mask >> a) & 1
            elif op == 'c':
                v = a
            elif op == '+':
                v = values[a] ^ values[b]
            else:
                v = values[a] & values[b]
            values.append(v)
        vals.append(values[-1])
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                vals[mask] ^= vals[mask ^ (1 << i)]
    return {frozenset(-1-i for i in range(n) if mask & (1 << i))
            for mask, v in enumerate(vals) if v}


def words(dag, d):
    # Entries (0,t) of the shift substitution, without explicit matrices.
    values = []
    for op, a, b in dag:
        if op == 'x':
            f = {(a,)}
        elif op == 'c':
            f = {()} if a else set()
        elif op == '+':
            f = values[a] ^ values[b]
        else:
            f = parity(v + w for v in values[a] for w in values[b]
                       if len(v) + len(w) <= d)
        values.append(f)
    return values[-1]


def shift(dag, n, d, expanded):
    w = words(dag, d)
    rows = {frozenset(j * (n+1) + i for j, i in enumerate(v + (n,) * (d-len(v))))
            for v in w}
    assert len(rows) == len(w)
    if expanded:
        terms = flags({-1-i: [j * (n+1) + i for j in range(d)] for i in range(n)})
        low = {u for u in terms if sum(m >= 0 for m in u) <= d}
        assert all(len(u) <= 2*d for u in low)
        ans = extract(rows, terms, d)
        assert ans == extract(rows, low, d)
        return ans
    return parity(frozenset(-1-i for i in range(n) if any(m % (n+1) == i for m in row))
                  for row in rows)


def paths(dag):
    # State h labels either a variable or a positive binary split. A pair
    # of equal child pointers still gives two unary contributions.
    constants, ends = [], []
    for h, (op, a, b) in enumerate(dag):
        if op == 'x':
            c, choices = 0, {h}
        elif op == 'c':
            c, choices = a, set()
        elif op == '+':
            c, choices = constants[a] ^ constants[b], ends[a] ^ ends[b]
        else:
            c, choices = constants[a] & constants[b], {h}
            if constants[a]:
                choices ^= ends[b]
            if constants[b]:
                choices ^= ends[a]
        constants.append(c)
        ends.append(choices)
    return ends


def options(d, dag=None):
    # Slots are positive for branches and negative for leaves. Unlabelled
    # mode counts all shape assignments, including malformed pointers.
    root = 1 if d > 1 else -1
    out = len(dag)-1 if dag else 0
    ends = paths(dag) if dag else [{0}]
    slots = [*range(1, d), *range(-1, -d-1, -1)]
    choices = {j: [] for j in slots}
    for j in slots:
        for p in (range(1, d+1) if j > 0 else [-j]):
            for length in (range(2, min(d-p+1, d-j+1)+1) if j > 0 else [1]):
                for g, states in enumerate(ends):
                    demand = p, length, g
                    if j == root and demand != (1, d, out):
                        continue
                    for h in states:
                        op, l, r = dag[h] if dag else ('*' if j > 0 else 'x', 0, 0)
                        if op == 'x' and j < 0:
                            choices[j].append((demand, (), -1-l))
                        elif op == '*' and j > 0:
                            for a in range(1, length):
                                calls = ((-p if a == 1 else j+1, (p, a, l)),
                                         (-(p+a) if length-a == 1 else j+a,
                                          (p+a, length-a, r)))
                                choices[j].append((demand, calls, None))
    return choices


def shape_test(d):
    choices = options(d)
    passed = 0
    for row in product(*choices.values()):
        needs = dict(zip(choices, (v[0] for v in row)))
        calls = list(chain.from_iterable(v[1] for v in row))
        assert len(calls) == 2*d-2
        del needs[next(iter(choices))]
        if all((slot, label) in calls for slot, label in needs.items()):
            assert len(dict(calls)) == len(calls)
            passed += 1
    assert passed == comb(2*d-2, d-1) // d
    return prod(map(len, choices.values())), passed


def read_once(dag, n, d):
    # Homogenize by multiplying by 1+p+...+p^d and selecting length d.
    aug = dag + [('x', n, 0), ('c', 1, 0)]
    for _ in range(d):
        aug.extend([('*', len(dag), len(aug)-1), ('+', len(dag)+1, len(aug))])
    aug.append(('*', len(dag)-1, len(aug)-1))
    choices = options(d, aug)
    if any(not opts for opts in choices.values()):
        return set(), 0
    root = next(iter(choices))
    receivers, senders, groups = defaultdict(list), defaultdict(list), defaultdict(list)
    leaves_a, leaves_b = [], []
    factors = []
    for slot, opts in choices.items():
        local = set()
        for label, calls, x in opts:
            start = len(leaves_a)

            def mark(block):
                block.append(len(leaves_a))
                leaves_a.append(len(leaves_a))

            if slot != root:
                mark(receivers[slot, label])
            for dest in calls:
                mark(senders[dest])
            if x is not None:
                mark(groups[x])
            local.add(frozenset(leaves_a[start:]))
        assert len(local) == len(opts)
        factors.append(local)
    incidence = []
    for slot in list(choices)[1:]:
        pairs = set()
        for key in receivers.keys() | senders.keys():
            if key[0] == slot:
                left, right = receivers.get(key, []), senders.get(key, [])
                leaves_b.extend(left + right)
                pairs.update(frozenset([a, b]) for a in left for b in right)
        incidence.append(pairs)
    for x, block in groups.items():
        leaves_b.extend([x, *block])
    assert sorted(m for m in leaves_b if m >= 0) == leaves_a
    assert len(set(leaves_b)) == len(leaves_b)
    rows = multiply(*factors)
    assert all(len(t) == 5*d-4 for t in rows)
    # Expand each receiving sum, restrict each product to the current T.
    def term(t):
        score = all(sum(pair <= t for pair in col) % 2 for col in incidence)
        if score:
            return frozenset(x for x, names in groups.items() if any(j in t for j in names))
        return None
    ans = parity(u for t in rows if (u := term(t)) is not None)
    if max(map(len, groups.values()), default=0) <= 5 and len(rows) <= 120:
        assert ans == extract(rows, multiply(*incidence, flags(groups)), 5*d-4)
    # Substituting the neutral variable can make formerly different terms cancel.
    return parity(u - {-1-n} for u in ans), len(rows)


def test():
    print("shape selections, accepted", [shape_test(d) for d in range(1, 6)])
    x, y, one = ('x', 0, 0), ('x', 1, 0), ('c', 1, 0)
    tests = [([x], 1, 1), ([one], 1, 1), ([x, ('+', 0, 0)], 1, 1),
             ([x, y, ('*', 0, 1)], 2, 2), ([x, ('*', 0, 0)], 2, 2),
             ([x, one, ('+', 0, 1), ('*', 2, 2)], 2, 2),
             ([x, y, ('+', 1, 0), ('*', 2, 2), ('+', 2, 3)], 2, 2),
             ([x, y, ('*', 0, 1), ('*', 1, 0), ('+', 2, 3), ('+', 4, 0)], 2, 2),
             ([x, ('*', 0, 0), ('*', 1, 0)], 3, 3)]
    counts = []
    for dag, n, d in tests:
        ans, rows = read_once(dag, n, d)
        assert ans == cube(dag, n) == shift(dag, n, d, True)
        counts.append(rows)
    print("labelled row counts", counts)
    rng = Random(310)
    checked = 0
    for _ in range(120):
        dag = [x, y, ('x', 2, 0), one, ('c', 0, 0)]
        for h in range(5, 12):
            dag.append((rng.choice('+*'), rng.randrange(h), rng.randrange(h)))
        full = words(dag, 128)  # 7 binary gates give length at most 128.
        if max(map(len, full), default=0) <= 3:
            assert shift(dag, 3, 3, True) == cube(dag, 3)
            checked += 1
    print("additional bounded-degree DAGs", checked)
    # Huge degree on two *different* paths. (1+x)^(2^120)+x^(2^120)=1.
    huge = [x, one, ('+', 0, 1)]
    a, b = 0, 2
    for _ in range(120):
        huge.extend([('*', a, a), ('*', b, b)])
        a, b = len(huge)-2, len(huge)-1
    huge += [('+', a, b), ('+', b+1, 0)]
    assert shift(huge, 2, 2, True) == cube(huge, 2) == unit | var(-1)
    # Outside the formal-degree premise even a one-bit residue can disappear.
    assert shift(huge[:a+1], 2, 2, True) == set() != cube(huge[:a+1], 2)
    power = [x] + [('*', j, j) for j in range(6)]
    assert shift(power, 64, 64, False) == var(-1)
    # Replacing all flags too early loses the x in x(1+(X-1)x).
    assert extract(var(0), flags({-1: [0]}), 1) == var(-1) != unit
    assert parity(u for u in flags({-1: [0]}) if 0 not in u) == unit
    print("power 64, cancellation at 2^120, degree and order controls passed")


if __name__ == "__main__":
    test()
