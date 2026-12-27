"""Early physical rows and the action of products of observed letters."""
from itertools import permutations, product


def scan(w):
    c = 1
    v = []
    for x in w:
        y = (x+c) % 4
        v.append(y)
        if y:
            c = int(y == 2)
    return tuple(v), c


def active(h):
    seen = set()
    for second in (0, 1):
        start = (0, second)+(0,)*(h-2)
        w = start
        steps = total = 0
        while w not in seen:
            seen.add(w)
            w, c = scan(w)
            total += c
            steps += 1
        assert w == start
        assert steps == 4**h//2 and 3*total == steps+1
    assert len(seen) == 4**h


def endpoints(h):
    n = 4**h//2 + 1
    queue = [0]*(n-1)+[2]
    suffixes = [set() for _ in range(h-1)]
    p = 2
    # A circular array for the physical queue. No resets at row boundaries.
    for _ in range(n-1):
        assert queue[-1] == 2 and p == 2
        for i in range(n):
            if 2 <= i <= h:
                suffixes[i-2].add(tuple(queue[i:h]+queue[2:i]))
            if i == n-1:
                assert any(queue[:-1])
            y = (queue[i]+(p == 2)) % 4
            queue[i] = y
            if y:
                p = y
    assert all(len(s) == 4**(h-2) for s in suffixes)
    print(h, n, [len(s) for s in suffixes])


def check_group(group, unit, mul, digits):
    # Generate input and output products reachable from bit zero.
    a = {unit}
    stack = [unit]
    while stack:
        x = stack.pop()
        for g in digits:
            t = mul(x, g)
            if t not in a:
                a.add(t)
                stack.append(t)
    init = (unit, unit, 0)
    records = {init}
    stack = [init]
    while stack:
        x, y, c = stack.pop()
        for i, g in enumerate(digits):
            j = (i+c) % 4
            t = (mul(x, g), mul(y, digits[j]), int(j == 2) if j else c)
            if t not in records:
                records.add(t)
                stack.append(t)
    loops = {(x, y) for x, y, c in records if not c}
    left = {x for x, y in loops if y == unit}
    right = {y for x, y in loops if x == unit}
    assert {x for x, y in loops} == {y for x, y in loops} == a
    joint = {mul(x, y) for x in left for y in right}
    assert all(any(mul(digits[0], z) == x for z in joint) for x in digits)
    assert a <= set(group)
    return len(loops), len(left), len(right), len(joint)


if __name__ == "__main__":
    for size in range(2, 9):
        active(size)
    for size in range(2, 6):
        endpoints(size)

    S = list(permutations(range(3)))
    table = {(x, y): tuple(y[i] for i in x) for x in S for y in S}
    for data in product(S, repeat=4):
        check_group(S, S[0], lambda x, y: table[x, y], data)
    print("permutation assignments", len(S)**4)

    V = list(product(range(3), repeat=2))
    def plus(x, y):
        return tuple((a+b) % 3 for a, b in zip(x, y))
    result = check_group(V, V[0], plus, ((1, 1), (0, 0), (2, 0), (1, 1)))
    assert result == (27, 3, 3, 9)
    print("paired subgroup, kernels, joint", result)
