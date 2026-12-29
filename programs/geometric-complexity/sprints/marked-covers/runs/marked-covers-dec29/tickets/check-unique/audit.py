"""Adverse tests of the published printer. Run with python3 -B from repo root."""
from collections import Counter
from functools import cache
from itertools import chain, combinations, groupby, permutations, product
import json
import subprocess
import sys

PIN = "87cdf97ffa221975a47c2365dc4e59f8e198ebf2"
TICKET = ("programs/geometric-complexity/sprints/marked-covers/runs/"
          "marked-covers-dec29/tickets/single-fibers")
PRINTER = subprocess.check_output(["git", "show", f"{PIN}:{TICKET}/family.py"])
S = list(permutations(range(5)))
ids = {p: i for i, p in enumerate(S)}
I = 0
M = [[ids[tuple(p[k] for k in q)] for q in S] for p in S]
V = [row.index(I) for row in M]
C = [[M[M[V[g]][u]][g] for u in ids.values()] for g in ids.values()]
moved = [sum(k != a for k, a in enumerate(p)) for p in S]


def power(a, k):
    p = I
    for _ in range(abs(k)):
        p = M[p][a]
    return p if k >= 0 else V[p]


def order(a):
    return next(k for k in range(1, 7) if power(a, k) == I)


def classes(k):
    return tuple(a for a in ids.values() if order(a) == k and
                 (k != 2 or moved[a] == 4))


D, X, Y, Z = (ids[tuple(int(c)-1 for c in name)]
              for name in ("21435", "35142", "21354", "54321"))
# (15)(24) has row 54321. Relabel by all of S5, including odd permutations.
seed = D, X, Y


def orbit(t):
    return {tuple(row[a] for a in t) for row in C}


def local():
    """Only the last port is required to close. Multiply by physical path."""
    doubles = classes(2)
    assert len(doubles) == 15
    block = [-2]*4 + [1]*6 + [2]*5 + [-1]*6
    counts = Counter()
    for x, y in product(doubles, repeat=2):
        choices = set()
        for z in doubles:
            labels = [x, y, z]
            paths = [I]*3
            pos = [0, 1, 2]
            for step in block:
                i = abs(step)-1
                under, over = (pos[i:i+2] if step > 0 else pos[i:i+2][::-1])
                inc = power(labels[over], 1 if step > 0 else -1)
                labels[under] = C[inc][labels[under]]
                paths[under] = M[paths[under]][inc]
                pos[i], pos[i+1] = pos[i+1], pos[i]
            assert pos == [0, 2, 1]
            if labels[pos[2]] == z:
                assert [labels[j] for j in pos] == [x, y, z]
                assert paths[0] == I and M[paths[1]][paths[2]] == y
                choices.add(z)
        options = {y}
        if order(M[x][y]) == 5:
            options |= {z for z in doubles if M[z][y] == M[y][z]
                        and order(M[x][z]) == 5}
            assert len(options) == 2
        assert choices == options
        if (x, y) == (X, Y):
            assert choices == {Y, Z}
        counts[len(choices)] += 1
    assert counts == {1: 105, 2: 120}
    print("closing choices per ordered pair", sorted(counts.items()))


def seed_test():
    """Classify the unmodified ten-crossing closure, including framing."""
    doubles = classes(2)
    kept = set()
    rejected = set()
    for t in product(doubles, repeat=3):
        state = list(t)
        order_at_bottom = [0, 1, 2]
        p = [I]*3
        for i in (0, 1)*5:
            left, right = state[i:i+2]
            j, k = order_at_bottom[i:i+2]
            p[j] = M[p[j]][right]
            state[i:i+2] = right, C[right][left]
            order_at_bottom[i:i+2] = k, j
        assert order_at_bottom == [2, 0, 1]
        if list(t) != state:
            continue
        raw = M[M[p[0]][p[1]]][p[2]]
        lam = M[power(t[0], -10)][raw]
        if M[t[0]][power(lam, 15)] == I:
            assert lam == t[0]
            kept.add(t)
        else:
            assert lam == I
            rejected.add(t)
    assert rejected == {(a,)*3 for a in doubles}
    assert kept == orbit(seed) and len(kept) == 120
    print("unmodified seed rejected, kept", len(rejected), len(kept))


def read(n):
    data = json.loads(subprocess.check_output(
        [sys.executable, "-B", "-", str(n)], input=PRINTER))
    b = n + 3
    w = data["crossings"]
    assert data["n"] == n and data["strands"] == 2*b
    assert data["start_down"] == 1 and data["right_over_positive"]
    assert data["slope"] == [1, 15]
    assert data["top_down_slots"] == list(range(1, 2*b, 2))
    assert data["top_caps"] == data["bottom_caps"] == [[i, i+1] for i in range(1, 2*b, 2)]
    assert len(w) == 2401*n+970
    assert all(0 < abs(a) < 2*b and (a > 0) == (a % 2 == 0) for a in w)
    cuts = data["slot_cuts"]
    assert cuts[0] == 0 and cuts[-1] == len(w)
    assert len(cuts) == 1 + 3*(b-1) + 75*n+30
    assert data["source_start"] == 2*(b-1) and data["source_count"] == 75*n+30
    r = Counter()
    for i, j in zip(cuts, cuts[1:]):
        assert i < j and w[i:j] == [w[i]]*(j-i)
        r[j-i] += 1
    assert r == {1: 38*n+20, 59: 37*n+10, 60: 3*(b-1)}
    return data


def shadow(w, m):
    """Pair and rotate half-edges, no braid region assumptions."""
    # NW, NE, SE, SW in clockwise order. Temporary top/bottom terminals
    # also handle a column that never meets a crossing.
    N = len(w)
    terminals = 4*N
    mate = [-1]*(4*N + 2*m)

    def join(a, b):
        assert a != b and mate[a] == mate[b] == -1
        mate[a], mate[b] = b, a

    last = list(range(terminals, terminals+m))
    for i, a in enumerate(w):
        j = abs(a)-1
        join(last[j], 4*i)
        join(last[j+1], 4*i+1)
        last[j:j+2] = [4*i+3, 4*i+2]
    for j in range(m):
        join(last[j], terminals+m+j)
    for k in range(terminals, len(mate), 2):
        a, b = mate[k:k+2]
        assert a != k+1
        mate[a], mate[b] = b, a
    mate = mate[:terminals]
    assert all(mate[a] == i for i, a in enumerate(mate))
    face = [-1]*terminals
    nf = 0
    for i in range(terminals):
        if face[i] != -1:
            continue
        a = i
        while face[a] == -1:
            face[a] = nf
            h = mate[a]
            a = h//4*4 + (h+1) % 4
        assert a == i
        nf += 1
    assert nf == N+2
    dual = Counter()
    primal = [set() for _ in w]
    for a, b in enumerate(mate):
        if a < b:
            assert a//4 != b//4 and face[a] != face[b]
            primal[a//4].add(b//4)
            primal[b//4].add(a//4)
            dual[tuple(sorted((face[a], face[b])))] += 1
    return max(dual.values()), len(primal[w.index(-1)])


def knot(data):
    """Obtain orientations, writhe and travel order without printed directions."""
    m = data["strands"]
    w = data["crossings"]
    pos = list(range(m))
    events = [[] for _ in pos]
    for a in w:
        i = abs(a)-1
        events[pos[i]].append(a < 0)
        events[pos[i+1]].append(a > 0)
        pos[i], pos[i+1] = pos[i+1], pos[i]
    travel, direction, seq = [], [0]*m, []
    p, down = 0, True
    while not direction[p]:
        direction[p] = 1 if down else -1
        travel.append(p)
        seq.extend(events[p] if down else reversed(events[p]))
        p = pos[pos.index(p) ^ 1] if down else p ^ 1
        down = not down
    assert p == 0 and down and len(travel) == m
    assert len(seq) == 2*len(w) and all(a != b for a, b in zip(seq, seq[1:]+seq[:1]))
    assert direction == data["top_directions"] == [1, -1]*(m//2)
    assert [direction[j] for j in pos] == data["bottom_directions"] == direction
    wr = 0
    current = direction[:]
    for a in w:
        i = abs(a)-1
        wr += current[i]*current[i+1]*(1 if a > 0 else -1)
        current[i], current[i+1] = current[i+1], current[i]
    return travel, direction, wr


def signed(a, e):
    return a if e == 1 else V[a]


@cache
def lookup(alphabet, sign, length, left, right):
    """Cache literal consecutive half-twists. Never reduce the exponent."""
    table = [None]*len(S)
    for a in alphabet:
        row = [None]*len(S)
        for b in alphabet:
            x, y, l, r = a, b, left, right
            for _ in range(length):
                if sign > 0:
                    x, y = y, C[signed(y, r)][x]
                else:
                    x, y = C[signed(x, -l)][y], x
                l, r = r, l
            row[b] = x, y
        table[a] = row
    return table


def close(data, direction, alphabet, first):
    ops = []
    eps = direction[:]
    for a, run in groupby(data["crossings"]):
        k = sum(1 for _ in run)
        i = abs(a)-1
        ops.append((i, lookup(alphabet, 1 if a > 0 else -1, k, eps[i], eps[i+1])))
        if k % 2:
            eps[i], eps[i+1] = eps[i+1], eps[i]
    for tail in product(alphabet, repeat=data["n"]+2):
        top = (first,) + tail
        t = list(chain.from_iterable(zip(top, top)))
        for i, table in ops:
            t[i], t[i+1] = table[t[i]][t[i+1]]
        if t[::2] == t[1::2]:
            yield top


def longitude(data, circuit, top):
    """Trace oriented events on each physical arc, with a local framing
    correction. Cross-check transport against one global writhe correction.
    """
    travel, direction, writhe = circuit
    pos = list(range(len(travel)))
    labels = list(chain.from_iterable(zip(top, top)))
    history = [[] for _ in pos]
    for a in data["crossings"]:
        i = abs(a)-1
        u, v = pos[i:i+2]
        if a < 0:
            u, v = v, u
        r = (1 if a > 0 else -1)*direction[v]*direction[u]
        over = signed(labels[v], r)
        before = labels[u]
        after = C[signed(over, direction[u])][before]
        labels[u] = after
        if direction[u] < 0:
            before, after = after, before
        history[u].append((before, after, over, r))
        pos[i], pos[i+1] = pos[i+1], pos[i]
    assert [labels[j] for j in pos[::2]] == [labels[j] for j in pos[1::2]]
    raw = preferred = I
    start = current = top[0]
    for j in travel:
        for u, v, over, r in history[j][::direction[j]]:
            assert u == current
            raw = M[raw][over]
            preferred = M[M[preferred][signed(u, -r)]][over]
            current = C[preferred][start]
            assert current == v == C[raw][start]
    assert current == start and preferred == M[power(start, -writhe)][raw]
    return raw, preferred


def words(data, top):
    n = data["n"]
    bits = tuple(int(a != top[2]) for a in top[3:])
    indices = range(1, n+1)
    expect = set(chain(combinations(indices, 1), combinations(indices, 2)))
    for item in data["probes"]:
        ix, w = tuple(item["indices"]), item["word"]
        expect.remove(ix)
        assert len(w) == 2
        value = I
        for j in w:
            assert 0 < abs(j) <= len(top)
            value = M[value][signed(top[abs(j)-1], 1 if j > 0 else -1)]
        assert moved[value] == 4*(sum(bits[j-1] for j in ix) % 2)
    assert not expect
    return bits


def forward(bits):
    return seed + tuple((Y, Z)[i] for i in bits)


def exhaustive(data, circuit):
    n = data["n"]
    survivors = set()
    for k, size in zip((1, 2, 3, 5), (1, 15, 20, 24)):
        alphabet = classes(k)
        first = D if k == 2 else alphabet[0]
        assert len(alphabet) == size and orbit((first,)) == {(a,) for a in alphabet}
        closed = filled = raw_pass = 0
        for top in close(data, circuit[1], alphabet, first):
            closed += 1
            raw, lam = longitude(data, circuit, top)
            raw_pass += M[first][power(raw, 15)] == I
            passes = M[first][power(lam, 15)] == I
            filled += passes
            if len(set(top)) == 1:
                assert lam == I and passes == (k == 1)
            if k == 2 and len(set(top)) > 1:
                assert passes and lam == D
                survivors.update(orbit(top))
            if k in (3, 5):
                assert not passes
        assert filled == {1: 1, 2: 8*2**n, 3: 0, 5: 0}[k]
        if k == 2:
            assert closed == 1+filled and raw_pass == (1 if n % 2 else filled)
        print(" n, order, tried, exterior, filled, raw test", n, k,
              size**(n+2), closed, filled, raw_pass)
    assert len(survivors) == 120*2**n
    for bits in product(range(2), repeat=n):
        block = orbit(forward(bits))
        assert len(block) == 120 and block <= survivors
        for t in block:
            assert words(data, t) == bits
            p = M[M[t[0]][t[1]]][t[2]]
            assert order(p) == 5
        survivors -= block
    assert not survivors


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    local()
    seed_test()
    for n in (0, 1, 2, 3, 8, 19):
        data = read(n)
        circuit = knot(data)
        w = data["crossings"]
        assert shadow(w, data["strands"]) == (1, 3)
        assert shadow([a for a in w if a != -3], data["strands"])[0] > 1
        print("n, length, writhe", n, len(w), circuit[2])
        if n <= 2:
            exhaustive(data, circuit)
        else:
            cases = product(range(2), repeat=n) if n == 3 else (
                (0,)*n, (1,)*n, tuple(i % 2 for i in range(n)),
                tuple((i*i+3*i+1) % 7 < 3 for i in range(n)))
            for bits in cases:
                top = forward(bits)
                assert longitude(data, circuit, top)[1] == D
                assert words(data, top) == bits
    print("all checks passed")
