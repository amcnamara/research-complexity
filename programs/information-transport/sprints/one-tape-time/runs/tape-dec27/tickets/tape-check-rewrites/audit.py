"""Finite falsification tests for the fixed-control proof, Python 3."""
from collections import Counter, defaultdict, deque
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def lump(d, q):
    """Tag small displacements exactly, larger ones by direction and residue."""
    if abs(d) <= q:
        return 0, d
    return (1 if d > 0 else -1), d % factorial(q)


def samples(edges, src, dst, advance, bound):
    """Finite collection of pause walks followed by one advancing step.
    The last transition advances in dst, does not change state and moves
    by advance. This test explores only the indicated finite window.
    """
    todo = deque([((src, 0),)])
    seen, result = set(), {}
    while todo:
        path = todo.popleft()
        v, x = path[-1]
        if (v, x) in seen:
            continue
        seen.add((v, x))
        if v == dst:
            result[x + advance] = path + ((dst, x + advance),)
        for u, w in edges[v]:
            if abs(x+w) <= bound:
                todo.append(path + ((u, x+w),))
    return result


def representatives(walks, q):
    reps = {}
    for d, path in sorted(walks.items(), key=lambda item: abs(item[0])):
        reps.setdefault(lump(d, q), path)
    return reps


def pump(path, q, e):
    """Duplicate the actual subpath between two first hits, before the advance."""
    if e == 0:
        return path
    step = 1 if e > 0 else -1
    assert e % factorial(q) == 0 and step * path[-1][1] > q
    hits = {}
    level = 0
    for j, (state, x) in enumerate(path[:-1]):
        if x != level:
            continue
        if state in hits:
            i, old = hits[state]
            delta = level - old
            assert 1 <= step*delta <= q and e % delta == 0
            copies = tuple((s, y + k*delta) for k in range(1, e//delta + 1)
                           for s, y in path[i+1:j+1])
            return path[:j+1] + copies + tuple((s, y+e) for s, y in path[j+1:])
        hits[state] = j, x
        level += step
    raise AssertionError("missing repeated state before advance")


def validate(path, edges, src, dst, advance, d):
    assert path[0] == (src, 0)
    assert path[-2:] == ((dst, d-advance), (dst, d))
    for (v, x), (u, y) in zip(path, path[1:-1]):
        assert (u, y-x) in edges[v]


def check_pauses():
    q, tests, directions = 2, 0, set()
    for weights in product((None, -1, 0, 1), repeat=q*q):
        edges = [[(j, weights[q*i+j]) for j in range(q) if weights[q*i+j] is not None]
                 for i in range(q)]
        for src, dst, move in product(range(q), range(q), (-1, 0, 1)):
            walks = samples(edges, src, dst, move, 10)
            reps = representatives(walks, q)
            for d in walks:
                tag = lump(d, q)
                rep = reps[tag]
                b = rep[-1][1]
                for extra in {0, d-b, 13*factorial(q)*tag[0]}:
                    new = pump(rep, q, extra)
                    validate(new, edges, src, dst, move, b+extra)
                    C = len(rep)-1
                    assert all(min(0, extra)-C <= y <= max(0, extra)+C for _, y in new)
                    directions.add(tag[0])
                    tests += 1
    assert directions == {-1, 0, 1}
    print("one-bit replacements", tests, "over", 4**4, "pause graphs")


def check_units():
    # A two-step positive cycle on zero and a three-step negative one
    # on one. Only state zero advances, remaining in zero.
    q, L = 3, 4
    P = factorial(q)
    graph = {0: [[(1, 1)], [(0, 1)], []], 1: [[(1, -1)], [(2, -1)], [(0, -1)]]}
    types = []
    for bit in graph:
        reps = representatives(samples(graph[bit], 0, 0, 0, 12), q)
        for (sign, _), rep in reps.items():
            types.append((bit, rep[-1][1], sign, rep))
    C = max(len(a[3])-1 for a in types)
    groups = defaultdict(list)
    for unit in product(types, repeat=L):
        B = sum(a[1] for a in unit)
        signs = frozenset(a[2] for a in unit if a[2])
        groups[B, signs].append(unit)

    def realize(unit, extras, confined):
        x = 0
        d = sum(a[1]+e for a, e in zip(unit, extras))
        for (bit, b, _, rep), e in zip(unit, extras):
            path = pump(rep, q, e)
            validate(path, graph[bit], 0, 0, 0, b+e)
            if confined:
                assert all(min(0, d)-2*C*L <= x+y <= max(0, d)+2*C*L for _, y in path)
            x += b+e
        assert x == d
        return d

    tests = Counter()
    for (B, signs), group in groups.items():
        for i, donor in enumerate(group):
            receiver = group[-i-1]
            for drift in (-2, 0, 3):
                extras = [0]*L
                for sign in signs:
                    j = next(j for j, a in enumerate(receiver) if a[2] == sign)
                    extras[j] = sign * P * (33 + (drift if sign == 1 else 0))
                d = realize(receiver, extras, False)
                new = [0]*L
                if d != B:
                    j = next(j for j, a in enumerate(donor) if a[2]*(d-B) > 0)
                    new[j] = d-B
                assert realize(donor, new, True) == d
                tests["all"] += 1
                tests["changed word"] += [a[0] for a in donor] != [a[0] for a in receiver]
                tests["complete cancellation of extras"] += min(extras) < 0 < max(extras) and d == B
    assert min(tests.values()) > 0
    print("unit transfers", dict(tests))

    # Ignoring directions would allow a donor 00 to receive displacement
    # +5 from 10. One state, one right pause loop on 1, left loop on 0.
    # Both words have base sum zero. No path reading only 0 can move right.
    right, left = [[(0, 1)]], [[(0, -1)]]
    pos = representatives(samples(right, 0, 0, 0, 7), 1)
    neg = representatives(samples(left, 0, 0, 0, 7), 1)
    r, l = pos[(1, 0)], neg[(-1, 0)]
    assert r[-1][1] + l[-1][1] == 2 * neg[(0, 0)][-1][1] == 0
    assert pump(r, 1, 5)[-1][1] + l[-1][1] == 5
    assert all(w <= 0 for _, w in left[0])


def padded(n):
    b = 1 << (n-1).bit_length()
    r = n - (b.bit_length()-1)
    return "".join(format(i, f"0{r}b").ljust(b, "0") for i in range(2**r)), 3*b


def visit_test(n):
    # Fixed relation: choose the predicted input and work letters and
    # one of the legal (advance, move, toggle) triples. Test both letters.
    # Control stays fixed and accepts at the marker. This tests pasting,
    # not recognition of the sparse language.
    word, L = padded(n)
    steps, ports, cursor = [], [], []
    tape = defaultdict(int)
    pos = i = 0

    def step(take=0, move=0, flip=0):
        nonlocal pos, i
        ports.append((pos, word[i]))
        cursor.append(i)
        steps.append((word[i], tape[pos], take, move, flip))
        tape[pos] ^= flip
        i += take
        pos += move

    def consume(k):
        for _ in range(k):
            step(1)

    # The tested interval is [0,1]. Touch its pivot 0 at variable phases.
    step(1, 1, 1)
    consume(L-1)
    arcs = []
    visit = epoch = 0
    while True:
        count = 1 + (3*visit) % 7
        if i + (count+1)*L >= len(word):
            break
        if visit % 13 == 12:
            step(flip=1)                 # change inside, splitting epochs
            epoch += 1
        start = len(steps)
        assert pos == 1 and i % L == 0
        cuts = [start]
        for j in range(1, count+1):
            offset = (17*visit + 7*j) % L
            consume(offset)
            step(move=-1)
            if j % 2 == 0:
                cuts.append(len(steps))
            step(1, 1)
            consume(L-offset-1)
        step()                          # trailing pause before crossing
        if count % 2:
            cuts.append(len(steps))
        assert len(cuts)-1 == (count+1)//2
        arcs += [(a, b, epoch, visit) for a, b in zip(cuts, cuts[1:])]
        step(move=1)
        step(1, 0, 1)                   # change and restore outside
        consume(L-2)
        step(1, -1, 1)
        visit += 1
    consume(len(word)-i)
    assert i == len(word)
    for (a,b,_,_), (c,_,_,_) in zip(arcs, arcs[1:]):
        assert a < b <= c
    assert len({word[cursor[a]:cursor[a]+L] for a,_,_,_ in arcs}) == len(arcs)
    for a, b, _, _ in arcs:
        assert cursor[b]-cursor[a] >= L
        assert all(not op[-1] for op in steps[a:b])

    def pairings(keep_exit):
        # Give preference to pairs separated by edits at site 2.
        groups = defaultdict(list)
        pairs = []
        for j, (a, b, ep, _) in enumerate(arcs):
            end = ports[b] if keep_exit else ports[b][0]
            groups[ep, ports[a], end].append(j)
        for ids in groups.values():
            pairs += list(zip(ids[:len(ids)//2], reversed(ids)))
        assert len(arcs) <= len(groups) + 2*len(pairs)
        return pairs

    def replay(pairs):
        perm = list(range(len(arcs)))
        for j, k in pairs:
            perm[j], perm[k] = k, j
        trace, end = [], 0
        for idx, (a, b, _, _) in enumerate(arcs):
            lo, hi, _, _ = arcs[perm[idx]]
            trace.extend(steps[end:a])
            trace.extend(steps[lo:hi])
            end = b
        trace.extend(steps[end:])
        target = "".join(ch for ch, _, take, _, _ in trace if take)
        assert len(target) == len(word)
        x = y = 0
        memory = defaultdict(int)
        for bit, old, take, delta, flip in trace:
            assert old == memory[x]
            if y == len(target) or target[y] != bit:
                return None
            memory[x] ^= flip
            y += take
            x += delta
        assert x == pos and y == len(target) and memory == tape
        return target

    pairs = pairings(True)
    short = pairs[:min(6, len(pairs))]
    outputs = {replay([pair for j, pair in enumerate(short) if mask >> j & 1])
               for mask in range(1 << len(short))}
    assert None not in outputs and len(outputs) == 1 << len(short)
    assert replay(pairs) not in (word, None)
    weak = sum(replay([pair]) is None for pair in pairings(False))
    def length(j):
        a, b, _, _ = arcs[j]
        return cursor[b]-cursor[a]
    unequal = sum(length(j) != length(k) for j, k in pairs)
    outside = sum(arcs[j][3] != arcs[k][3] for j, k in pairs)
    assert min(weak, unequal, outside) > 0
    print(n, "arcs", len(arcs), "pairs", len(pairs), "unequal", unequal,
          "across edits", outside, "distinct outputs", len(outputs),
          "weakened joins failing", weak)


if __name__ == "__main__":
    check_pauses()
    check_units()
    for n in (12, 13, 14, 17):
        visit_test(n)
