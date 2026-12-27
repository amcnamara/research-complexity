"""Check the bounded excursions by constructing the replacement walks."""
from collections import Counter
from itertools import accumulate, product

if not __debug__:
    raise RuntimeError("enable assertions")

# Each edge is (from vertex, to vertex, signed displacement). Erase
# loops in the graph keeping the cumulative residue as part of a vertex.
def shorten(path, modulus=1):
    if not path:
        return [], []
    stack = []
    at = {(path[0][0], 0): 0}
    residue = 0
    cycles = []
    for a, b, w in path:
        residue = (residue + w) % modulus
        key = b, residue
        stack.append((key, (a, b, w)))
        if key not in at:
            at[key] = len(stack)
            continue
        pos = at[key]
        cycles.append([e for _, e in stack[pos:]])
        for item, _ in stack[pos:-1]:
            del at[item]
        del stack[pos:]
    return [e for _, e in stack], cycles


def weight(path):
    return sum(e[2] for e in path)


def bounds(path):
    partial = list(accumulate((e[2] for e in path), initial=0))
    return min(partial), max(partial)


def progression(path, Q, V, A):
    sign = 1 if weight(path) > 0 else -1
    assert sign*weight(path) >= A
    short, cycles = shorten(path)
    assert len(short) < V
    cycle = next(c for c in cycles if sign*weight(c) > 0)
    p = sign*weight(cycle)
    assert 1 <= p <= len(cycle) <= Q
    i = next(j for j, edge in enumerate(path) if edge[0] == cycle[0][0])
    first = shorten(path[:i], p)[0]
    last = shorten(path[i:], p)[0]
    a = weight(first) + weight(last)
    assert max(len(first), len(last)) < p*V
    assert (a-weight(path)) % p == 0

    def expand(d):
        assert sign*d >= A and (d-a) % p == 0
        out = first + cycle*(sign*(d-a)//p) + last
        lo, hi = bounds(out)
        assert lo >= min(0, d)-A and hi <= max(0, d)+A
        assert weight(out) == d
        return out
    return p, expand


def small(path, Q, V, A, stats):
    d = weight(path)
    assert abs(d) < A
    k = 3*A
    y = 0
    for i, (_, _, step) in enumerate(path, 1):
        y += step
        if y < min(0, d)-k or y > max(0, d)+k:
            sign = 1 if y > 0 else -1
            p, one = progression(path[:i], Q, V, A)
            q, two = progression(path[i:], Q, V, A)
            lower = max(0, sign*d) + A
            z = sign*(lower + (sign*y-lower) % (p*q))
            stats["up" if sign > 0 else "down"] += 1
            stats["unequal periods"] += p != q
            return one(z) + two(d-z)
    stats["already in range"] += 1
    return path


def scans(Q, p, q, letters, turns, extra):
    # Blank transition relation. On a pause the machine can stay put or
    # advance its cyclic state. The first p states on zero move right,
    # the first q on one move left. Advancing input resets the state.
    # Self loops interrupt cycles so some cycles appear only after erasure.
    legal = set()
    path = []
    for j, bit in enumerate(letters):
        start = j*Q
        circle = []
        for i in range(Q):
            at = start+i
            w = -int(i < q) if bit else int(i < p)
            circle.extend(((at, at, 0), (at, start+(i+1) % Q, w)))
            for move in (-1, 0, 1):
                legal.add((at, start+Q, move))
        legal.update(circle)
        path.extend(circle*turns[j])
        path.append((start, start+Q, extra if j == 0 else 0))
    return path, legal


def run():
    stats = Counter()
    for Q in range(1, 5):
        for p, q in product(range(1, Q+1), repeat=2):
            for L in (2, 5):
                V = (L+1)*Q
                A = 2*Q*V + 2*Q**2 + 1
                h = 3*A//(p*q)+4
                for start, extra in product((0, 1), (-1, 0, 1)):
                    letters = [start, 1-start]+[start]*(L-2)
                    high = [h*(p if u else q) for u in letters[:2]]
                    for first, second in [(0, 0), high, (high[0], 1), (1, high[1])]:
                        path, legal = scans(Q, p, q, letters,
                                            [first, second]+[0]*(L-2), extra)
                        d = weight(path)
                        if abs(d) < A:
                            targets = [(d, small(path, Q, V, A, stats))]
                        else:
                            m, expand = progression(path, Q, V, A)
                            sign = 1 if d > 0 else -1
                            least = sign*(A+(abs(d)-A) % m)
                            targets = [(t, expand(t)) for t in (least, d, d+5*m*sign)]
                            stats["long"] += 1
                        for target, out in targets:
                            assert out[0][0] == 0 and out[-1][1] == L*Q
                            assert all(e in legal for e in out)
                            assert all(a[1] == b[0] for a, b in zip(out, out[1:]))
                            assert weight(out) == target
                            lo, hi = bounds(out)
                            assert min(0, target)-3*A <= lo and hi <= max(0, target)+3*A
                            stats["legal walks"] += 1
    return dict(stats)


if __name__ == "__main__":
    print(run())
