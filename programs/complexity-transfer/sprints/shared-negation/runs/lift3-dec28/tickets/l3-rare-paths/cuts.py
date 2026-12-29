"""Finite checks of the cut search, list operations and tail witnesses."""
from itertools import combinations, product
from functools import cache


def sets(n):
    return range(1 << n)


def indices(mask):
    return (i for i in range(mask.bit_length()) if mask >> i & 1)


def span(basis):
    words = {0}
    for b in basis:
        words |= {x ^ b for x in words}
    return frozenset(words)


def systematic(n):
    # All systematic matrices, including repeated presentations of a space.
    for rank in range(n + 1):
        for entries in product(sets(n - rank), repeat=rank):
            rows = tuple((x << rank) + (1 << i) for i, x in enumerate(entries))
            edges = [0] * n
            for i, x in enumerate(entries):
                edges[i] = x << rank
                for j in indices(x):
                    edges[rank + j] |= 1 << i
            yield span(rows), edges


def reach(arcs, start):
    found = start
    while True:
        old = found
        for i in indices(found):
            found |= arcs[i]
        if found == old:
            return found


def candidates(edges):
    n = len(edges)
    for u, adj in enumerate(edges):
        yield reach(edges, 1 << u)
        for v in indices(adj):
            arcs = [a ^ (adj if a >> v & 1 else 0) for a in edges]
            for w in range(n):
                if u != w:
                    mask = reach(arcs, (1 << u) | (1 << w))
                    if not (mask >> v & 1):
                        yield mask


def cut(K, W):
    A = {k & W for k in K}
    J = {k for k in K if k & ~W == 0}
    return A, J


def search():
    cases = no_cuts = 0
    for n in range(2, 8):
        for K, edges in systematic(n):
            if 0 in edges:  # a singleton rule
                continue
            seen = set(candidates(edges))
            possible = set()
            for W in sets(n):
                if W.bit_count() < 2:
                    continue
                A, J = cut(K, W)
                if len(A) <= 2 * len(J):
                    possible.add(W)
                    assert any(V & ~W == 0 for V in seen)
            assert seen <= possible
            no_cuts += len(possible) == 1
            cases += 1
    print("systematic graphs without isolated positions", cases, "only whole cut", no_cuts)


def list_trials():
    count = 0
    n = 4
    spaces = {K for K, _ in systematic(n)}
    for K in spaces:
        for W in sets(n):
            if W.bit_count() < 2:
                continue
            A, J = cut(K, W)
            if len(A) > 2 * len(J):
                continue
            image = {(v & ~W, int(v & W not in J)) for v in K}
            if len(A) > len(J):
                # Discover an actual shortening and projection for this quotient.
                minor = False
                for F in sets(n):
                    if F & ~W or {v & F for v in J} != {
                            i for i in sets(n) if i & ~F == 0}:
                        continue
                    if len(J) != 2 ** F.bit_count():
                        continue
                    for j in indices(W & ~F):
                        actual = {(v & ~W, (v >> j) & 1) for v in K if not v & F}
                        minor |= actual == image
                assert minor
            for lists in product(range(4), repeat=n):
                zero = sum(1 << i for i, t in enumerate(lists) if t & 1)
                one = sum(1 << i for i, t in enumerate(lists) if t & 2)

                def ok(x, region):
                    return (x & ~one | ~x & ~zero) & region == 0

                full = (1 << n) - 1
                allowed = {int(v not in J) for v in A if ok(v, W)}
                before = any(ok(v, full) for v in K)
                after = any(ok(v, full ^ W) and b in allowed for v, b in image)
                assert before == after
                amb = one & zero
                if not any(v and v & ~amb == 0 for v in K) and allowed:
                    assert not any((v or b) and v & ~amb == 0 and
                                   (not b or len(allowed) == 2) for v, b in image)
                count += 1
    print("spaces", len(spaces), "binary-list and image comparisons", count)


@cache
def terminal(K, coords, lists, guard):
    # Nonempty terminal sets are compared up to permuting the final live indices.
    n = len(coords)
    same = lambda i, j: all(((v >> i) ^ (v >> j)) & 1 == 0 for v in K)
    next_states = []
    for i in coords:
        if all(v & (1 << i) == 0 for v in K):
            next_states.append((i, -1, False, bool(lists[i] & 1)))
        if 1 << i in K:
            next_states.append((i, -1, False, bool(lists[i])))
    for i, j in combinations(coords, 2):
        if same(i, j):
            next_states.append((i, j, False, True))
        if (1 << i) + (1 << j) in K:
            next_states.append((i, j, True, True))
    if not next_states:
        assert n == 0  # exhaustive through length four only
        return {guard}
    answers = set()
    for i, j, add, step in next_states:
        new = list(lists)
        if j >= 0:
            if add:
                new[j] = sum(1 << t for t in {a ^ b for a in indices(lists[i])
                                              for b in indices(lists[j])})
            else:
                new[j] &= lists[i]
        new[i] = 0
        rest = tuple(x for x in coords if x != i)
        space = frozenset((v & ~(1 << i)) ^ ((v >> i & 1) << j if add else 0) for v in K)
        answers |= terminal(space, rest, tuple(new), guard and step)
    return answers


def pair_trials():
    count = 0
    n = 4
    for K in {K for K, _ in systematic(n)}:
        for lists in product(range(4), repeat=n):
            direct = any(all(t >> (v >> i & 1) & 1 for i, t in enumerate(lists)) for v in K)
            assert terminal(K, tuple(range(n)), lists, True) == {direct}
            count += 1
    print("all pair orders", count)


def six(z, w, b):
    return (z, w, z ^ w, z ^ b, w ^ b, z ^ w ^ b)


def tail():
    masks = tests = 0
    for alpha, beta in product(range(2), repeat=2):
        fixed = [3 * alpha, 1 + 3 * beta, 2 + 3 * (alpha ^ beta)]
        offered = set(range(6)) - set(fixed)
        for u in range(2):
            row = six(alpha * u, beta * u, u)
            assert all(row[j] == (u if j in offered else 0) for j in range(6))
        for extra in [None] + fixed:
            active = offered | ({extra} if extra is not None else set())
            for z, w in product(range(2), repeat=2):
                if z or w:
                    assert any(b and j not in active for j, b in enumerate(six(z, w, 0)))
            assert all(not b or j in active or j in fixed[:2]
                       for j, b in enumerate(six(1, 1, 0)))
            masks += 1

    # Three blocks per family. In every pair projection the shifted defect
    # and the global carrier bit can be set by missing controls.
    n = 3
    for defect in range(2):
        for a, b in combinations(range(24 * n), 2):
            touched = {a // 6, b // 6}
            for u in range(2):
                ys = [0] * (3 * n)
                ys[min(set(range(n)) - touched)] = defect
                ys[min(set(range(2 * n, 3 * n)) - touched)] = u
                assert sum(ys[:2*n]) % 2 == defect
                assert sum(ys[n:]) % 2 == u
                assert not any(ys[i] for i in touched if i < 3*n)
                tests += 1
    print("carrier patterns", masks, "projection witnesses", tests)


if __name__ == "__main__":
    search()
    list_trials()
    pair_trials()
    tail()
