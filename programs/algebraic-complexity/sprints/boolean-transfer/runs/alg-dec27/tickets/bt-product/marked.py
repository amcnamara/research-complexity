"""Small formal checks of (1), unary-path sums, grouping and sorted lists."""
from functools import cache
from itertools import combinations, product
from random import Random

ZERO, ONE = frozenset(), frozenset([()])


def var(i):
    return frozenset([(i,)])


def times(*polys):
    p = ONE
    for q in polys:
        out = set()
        for a in p:
            for b in q:
                out.symmetric_difference_update([tuple(sorted(a + b))])
        p = frozenset(out)
    return p


def multilinearize(p):
    result = set()
    for m in p:
        result.symmetric_difference_update([tuple(sorted(set(m)))])
    return frozenset(result)


def derivative(p, marks):
    # Only used on a formally multilinear output.
    return frozenset(tuple(x for x in m if x not in marks)
                     for m in p if marks.issubset(m))


def parse(nodes):
    """A DAG in topological order. Repeat edges are distinct input positions."""
    values = []
    for item in nodes:
        if isinstance(item, int):
            p = var(item)
        elif isinstance(item, str):
            p = {"0": ZERO, "1": ONE}[item]
        else:
            op, a, b = item
            p = values[a] ^ values[b] if op == "+" else times(values[a], values[b])
        values.append(p)

    @cache
    def path(i, j):
        if i == j:
            return ONE
        if not isinstance(nodes[i], tuple) or j > i:
            return ZERO
        op, a, b = nodes[i]
        return ((times(path(a, j), values[b]) ^ times(path(b, j), values[a]))
                if op == "*" else path(a, j) ^ path(b, j))

    @cache
    def expand(i, t):
        # Each record is the preorder list of gate states, branch positions
        # represented by None, leaf positions by their variable identifiers.
        out = []
        for j in range(i + 1):
            top = path(i, j)
            if not top:
                continue
            if isinstance(nodes[j], int) and t == 1:
                out.append(((nodes[j],), top))
            if not isinstance(nodes[j], tuple) or nodes[j][0] != "*":
                continue
            _, a, b = nodes[j]
            for u in range(1, t):
                for left, w in expand(a, u):
                    for right, z in expand(b, t - u):
                        out.append(((None,) + left + right, times(top, w, z)))
        return out

    p = values[-1]
    assert multilinearize(p) == p
    return p, lambda t: expand(len(nodes) - 1, t)


def keys(seq):
    return tuple(i for i in seq if i is not None)


def grouped(seq, r):
    return [sorted(keys(seq[j::r])) for j in range(r)]


@cache
def read_once_matches(left, right, r):
    # Exhaust the second leaf group choices of upper.md first.
    aa, bb = grouped(left, r), grouped(right, r)
    a, b = keys(left), keys(right)
    assert len(set(a)) == len(a) == len(b) == len(set(b))
    count = sum([sorted(x for x, c in zip(b, color) if c == j) for j in range(r)] == aa
                for color in product(range(r), repeat=len(b)))
    # Enumerate all possible sorted messages in rate.md by assigning
    # each element of the source lists a destination.
    encoded = set()
    for dest in product(range(r), repeat=len(a)):
        msg = [[[] for _ in range(r)] for _ in range(r)]
        it = iter(dest)
        for i, row in enumerate(aa):
            for x in row:
                msg[i][next(it)].append(x)
        if all(sorted(x for row in msg for x in row[j]) == bb[j] for j in range(r)):
            encoded.add(tuple(tuple(col) for row in msg for col in row))
    assert len(encoded) == count == int(set(a) == set(b))
    return count


@cache
def interval_matches(left, right, r, n):
    size = len(keys(left))
    m = min(size, r)
    counts = [size // m + (j < size % m) for j in range(m)]
    accepted = 0
    for end in combinations(range(n), m):
        def check(seq):
            if max(keys(seq)) > end[-1]:
                return None
            groups = grouped(seq, r)
            lists = []
            for j, (lo, hi) in enumerate(zip((-1,) + end, end)):
                packets = [[x for x in row if lo < x <= hi] for row in groups]
                items = sorted(x for part in packets for x in part)
                if len(items) != counts[j] or len(set(items)) != counts[j] or items[-1] != hi:
                    return None
                lists.append(items)
            return lists
        a = check(left)
        if a is not None and a == check(right):
            accepted += 1
    assert accepted == int(len(set(keys(left))) == size and set(keys(left)) == set(keys(right)))
    return accepted


def exercise(left, right, n, r, native):
    a, ea = parse(left)
    b, eb = parse(right)
    formal = times(a, b)
    answer = formal
    k = min(max(map(len, p), default=0) for p in (a, b))
    pairs = repeats = 0
    for t in range(1, k + 1):
        for p, expand in ((a, ea), (b, eb)):
            sums = {}
            for seq, w in expand(t):
                support = frozenset(keys(seq))
                if len(support) == t:
                    sums[support] = sums.get(support, ZERO) ^ w
            for subset in combinations(range(n), t):
                ss = frozenset(subset)
                assert sums.get(ss, ZERO) == derivative(p, ss)
        for (u, w), (v, z) in product(ea(t), eb(t)):
            pairs += 1
            repeats += len(set(keys(u))) < t or len(set(keys(v))) < t
            count = interval_matches(u, v, r, n)
            if native:
                assert read_once_matches(u, v, r) == count
            if count:
                factors = [var(i) ^ times(var(i), var(i)) for i in keys(u)]
                answer ^= times(w, z, *factors)
    assert answer == multilinearize(formal)
    return pairs, repeats


def source(n, rng, only_product=False):
    nodes = list(range(n))
    active = list(range(n))
    while len(active) > 1:
        rng.shuffle(active)
        i, j = active.pop(), active.pop()
        nodes.append(("*" if only_product else rng.choice(["*", "+"]), i, j))
        x = len(nodes) - 1
        if not only_product and rng.randrange(4) == 0:
            nodes.append(rng.choice(["1", "0"]))
            nodes.append((rng.choice(["+", "*"]), x, x + 1))
            x += 2
        active.append(x)
    return nodes


if __name__ == "__main__":
    rng = Random(317)
    trials = []
    for n in range(2, 6):
        for j in range(24):
            trials.append(exercise(source(n, rng, j == 0), source(n, rng, j == 0),
                                   n, 2 + j % 2, True))
    # Add x*y + x*z via a shared x, and a duplicate pair of squares with
    # the same formal value but different input positions and leaf nodes.
    dag = [0, 1, 2, ("*", 0, 1), ("*", 0, 2), ("+", 3, 4),
           ("*", 0, 0), 0, ("*", 0, 7), ("+", 6, 8), ("+", 5, 9)]
    for r in (2, 3):
        trials.append(exercise(dag, dag, 3, r, False))
        trials.append(exercise(dag, source(3, rng, True), 3, r, False))
    pairs, repeats = map(sum, zip(*trials))
    assert repeats
    print(len(trials), "pairs of circuits,", pairs, "decorated pairs,",
          repeats, "with repeated marks")
    print("distinct grouped cases", read_once_matches.cache_info().currsize,
          "distinct interval cases", interval_matches.cache_info().currsize)
