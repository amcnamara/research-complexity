"""Exact checks for the compressed prefix and weighted search arguments."""
from collections import Counter, defaultdict
from itertools import combinations, product


def search(size, test, attempt):
    # 'mass' represents weights times an arbitrary common power of two.
    mass = {i: 1 for i in range(size)}
    seen = {}
    while mass:
        total = sum(mass.values())
        scale = 1
        j = max(mass, key=mass.get)
        if 4*mass[j] >= total:
            ans = attempt(j)
            if ans is not None:
                return ans
            del mass[j]
        else:
            # Query an unused internal cut with both parts at least a quarter.
            def balanced(k):
                left = sum(w for i, w in mass.items() if i < k)
                return total <= 4*left <= 3*total

            k = next(k for k in range(1, size) if k not in seen and balanced(k))
            seen[k] = test(k)
            if seen[k]:
                mass = {i: w if i < k else 2*w for i, w in mass.items()}
                scale = 2
            else:
                mass = {i: w for i, w in mass.items() if i < k}
        assert 8*sum(mass.values()) <= 7*scale*total
    raise AssertionError("true candidate cannot be removed")


def verify_weights(max_size):
    worst = count = 0
    for size in range(1, max_size+1):
        for j in range(size):
            for bits in product((0, 1), repeat=size-1-j):
                count += 1
                seen, tried = set(), set()

                def test(k):
                    assert k not in seen
                    seen.add(k)
                    return k <= j or bits[k-1-j]

                def attempt(i):
                    assert i not in tried
                    tried.add(i)
                    return i if i == j else None

                assert search(size, test, attempt) == j
                yes = sum(k > j and bits[k-1-j] for k in seen)
                work = len(seen) + len(tried)
                worst = max(work, worst)
                assert 8**(work-1) <= size * 2**yes * 7**(work-1)
    return count, worst


def checkpoints(x, counts, b):
    # x contains only genuine symbols, no sentinel.
    keep = [0]
    for i in range(1, len(x)+1):
        if counts[x[:i]] * (2**b) <= counts[x[:keep[-1]]]:
            keep.append(i)
    keep.append(len(x)+1)
    return keep


def dictionary(counts, b, prefix, end):
    return sorted(word for word, c in counts.items() if len(word) == end
                  and word[:len(prefix)] == prefix and c * (2**b) > counts[prefix])


def prepare(S_list, b):
    paths, counts = {}, Counter()
    for S in S_list:
        path = [0]
        for _ in S:
            path.append(S[path[-1]])
        x = tuple(path[1:])
        paths[S] = x
        for i in range(len(x)+1):
            counts[x[:i]] += 1
    layouts = {}
    for S, x in paths.items():
        keep = checkpoints(x, counts, b)
        assert len(keep)-2 <= (len(S_list).bit_length()-1)//b
        codes = []
        for lo, hi in zip(keep, keep[1:]):
            words = dictionary(counts, b, x[:lo], hi-1)
            assert len(words) < 2**b
            codes.append(words.index(x[:hi-1]))
        layouts[S] = x, keep, codes
    return counts, layouts


def back(P, a, steps):
    rev = []
    for _ in range(steps):
        if not a:
            return None
        rev.append(a)
        a = P[a]
    return None if a else tuple(reversed(rev))


def endpoint(S, P, v):
    return bool(v) and ((P[S[v]] == v) != (S[P[v]] == v))


def protocol(S, P, counts, layout, b):
    x, keep, codes = layout
    trials, asked = [], []
    hist = (0,) + x
    t = next(i for i in range(len(S)) if P[hist[i+1]] != hist[i])
    true = max(i for i in range(len(keep)) if keep[i] <= t)
    returns = [back(P, hist[j], j) for j in keep[:-1]]
    assert all(returns[i] == x[:keep[i]] for i in range(true+1))

    def test(i):
        asked.append(i)
        return returns[i] is not None

    def attempt(i):
        trials.append(i)
        head = returns[i]
        lo, hi = keep[i:i+2]
        if head is None:
            return None
        words = dictionary(counts, b, head, hi-1)
        if codes[i] >= len(words):
            return None
        proposed = (0,) + words[codes[i]] + hist[hi:hi+1]
        bad = next((a for a in range(lo, len(proposed)-1)
                    if P[proposed[a+1]] != proposed[a]), None)
        if i == true:
            assert bad == t and proposed[t] == hist[t]
        if bad is None or not endpoint(S, P, proposed[bad]):
            return None
        return proposed[bad]

    v = search(len(codes), test, attempt)
    errors = sum(i > true and returns[i] is not None for i in asked)
    assert endpoint(S, P, v)
    steps = len(trials)+len(asked)
    assert 8**(steps-1) <= len(codes) * 2**errors * 7**(steps-1)
    return steps, sum(h is not None for h in returns[true+1:]), v


def tiny():
    maps = list(product(range(4), repeat=4))
    s_list = [S for S in maps if S[0]]
    summary = defaultdict(Counter)
    for b in (1, 2, 3):
        counts, layouts = prepare(s_list, b)
        for S in s_list:
            for P in maps:
                if P[0] or P[S[0]]:
                    continue
                colours = {v >> 1 for v in range(4) if endpoint(S, P, v)}
                steps, h, v = protocol(S, P, counts, layouts[S], b)
                assert v >> 1 in colours
                summary[b]["mixed" if len(colours) > 1 else "common"] += 1
                summary[b]["false return"] += (h > 0)
                summary[b]["max steps"] = max(steps, summary[b]["max steps"])
    for b in summary:
        print("b", b, dict(summary[b]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("search patterns and maximum steps", verify_weights(14))
    tiny()


def swapped(m):
    """Count actual compatible successor records, never full map products."""
    def shift(v, order, succ):
        def at(i):
            return (v >> i) & 1
        if succ:
            return (1 << order[0]) + sum(at(i) << j for i, j in zip(order, order[1:]))
        return sum(at(j) << i for i, j in zip(order, order[1:]))

    def back_time(v):
        for h in range(m):
            if not v:
                return h
            v = shift(v, rev, False)
        raise AssertionError

    seq = list(range(1, m))
    rev = seq.copy()
    rev[1], rev[2] = rev[2], rev[1]
    path = [0]
    for j in range(1, m):
        path.append(shift(path[-1], seq, True))
        assert path[j] == (1 << (j+1))-2
        assert (back_time(path[j]) == j) == (j != 2)
        assert (shift(path[j], rev, False) == path[j-1]) == (j not in (2, 3))
    # Count matching tables by choosing essential or dummy inputs.
    # Each distinct constrained entry leaves all other entries arbitrary.
    widths = [()] + [(i,) for i in range(m)]
    widths += [(i, j) for i in range(m) for j in range(m) if i != j]
    counts = [0]*m
    from math import prod
    rows = [[0]*m for _ in range(m)]
    for slots in widths:
        seen = {}
        free = 1 << len(slots)
        consistent = (1 << m)-1
        for j in range(m):
            if j:
                key = tuple(path[j-1] >> i & 1 for i in slots)
                if key not in seen:
                    seen[key] = path[j]
                    free -= 1
                else:
                    consistent &= ~(seen[key] ^ path[j])
            for i in range(m):
                if consistent >> i & 1:
                    rows[j][i] += 1 << free
    for j in range(m):
        counts[j] = prod(rows[j])
    from math import factorial
    assert counts[-1]*factorial(m-1) <= counts[0]
    keep = [0]
    for j in range(1, m):
        if counts[j]*(2**m) <= counts[keep[-1]]:
            keep.append(j)
    return keep


if __name__ == "__main__":
    for width in (8, 16, 32, 64):
        print("clock", width, "checkpoints before repetition", swapped(width))
