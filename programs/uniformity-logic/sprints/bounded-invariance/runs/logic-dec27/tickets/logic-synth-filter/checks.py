"""Finite tests of the new packing, order of the links and integer cuts.

All parameters are reduced. No construction of the huge mask table or
enumeration of all graphs is attempted.
"""
from itertools import combinations
from random import Random


def price(v, block, j=None):
    if j is None:
        j = v.bit_length()
    width = 1 << j
    assert v < width
    return block + (4 * width * width - 1) // 3 + (v + 1) * width


def cut(v, c, R):
    """Evaluate the exact arithmetic, including both height constraints."""
    C = 1 << c
    t0 = R
    while (1 << t0) < c:
        t0 += R
    B = (R << t0)**2
    t = t0
    j = v.bit_length()
    while 1 << t < j + 1:
        t += R
    s = 1 << t
    H = R * s
    h = s - (c + t) // R
    r = 1 << (R * h)
    M = r * s
    S = price(v, B)
    Y = M // S
    assert h > 0 and H - c == R * h + t
    assert H**2 <= S <= (1 << (3 * s))
    assert M >= 2*S*S and S <= Y <= r
    assert Y*S <= M < Y*(S+1)
    assert price(v+1, B) > S
    N = C*M - H*Y
    n = (M - s*Y)*C + (s*Y)*(C-R)
    assert n == N and n.bit_length() == H
    # Ordinary terminals, ordinary interior, short terminals, short interior.
    b = ((r-Y)*(C//2 - C//R) + (r-Y)*(s-1)*(C//2) +
         Y*((C-R)//2 - C//R + 1) + Y*(s-1)*((C-R)//2))
    threshold = max(1, (n+1)//2 - n//H)
    assert b == threshold <= n-b and n % H == 0
    assert n//H == C*r//R - Y
    if t > t0:
        assert j >= 1 << (t-R)
        assert H <= R * (1 << R) * j
    return N, H, Y


def sizes():
    tests = 0
    for c in (16, 32, 64, 128):
        times = set(range(2049))
        for j in range(12, 256):
            times.update(((1 << j)-2, (1 << j)-1, 1 << j))
        prev, denominators = 0, set()
        for v in sorted(times):
            N, H, _ = cut(v, c, 8)
            assert prev < N
            prev = N
            denominators.add(H)
            tests += 1
        assert denominators == {2048, 524288}
    # A failed attempted repair. Having room for one history does not
    # suffice for a strict change of the floor at every price.
    floors = 0
    for S in range(2, 258):
        near = S*S - 1
        assert near//S == near//(S+1) == S-1
        for M in range(S*S, S*S + 4*S):
            assert M//S > M//(S+1)
            floors += 1
    # All answer patterns on eight times. The first graph in each model
    # here is the minimal honest cost among the indicated accepting times.
    costs = [cut(v, 32, 8)[0] for v in range(8)]
    replies = 0
    for mask in range(1 << len(costs)):
        good = [i for i in range(len(costs)) if mask >> i & 1]
        for V, N in enumerate(costs):
            assert any(v <= V for v in good) == any(costs[v] <= N for v in good)
            replies += 1
    print("cuts", tests, "floor changes", floors, "answer patterns by bound", replies)


def binary(t, rng):
    """Label permutation walks for the dummy, levels and cycle starts."""
    size = 1 << t
    names = list(range(size))
    rng.shuffle(names)
    dummy = names[0]
    first = {dummy: names[1]}
    successor, marked = {}, set()
    for level in range(t):
        row = names[1 << level:2 << level]
        marked.add(row[0])
        successor.update(zip(row, row[1:] + row[:1]))
        if level + 1 < t:
            first[row[0]] = names[2 << level]

    def step(x):
        if x == dummy:
            return first.get(x)
        y = successor.get(x)
        return first.get(y) if y in marked else y

    return names, step


def links():
    rng = Random(239)
    valid = edits = 0
    for u in range(1, 8):
        order, step = binary(u, rng)
        size = len(order)

        def accepts(images):
            return (images[0] == order[0] and
                    all(step(x) == y for x, y in zip(images, images[1:])))

        assert step(order[-1]) is None
        assert not accepts(order + [order[0]])
        for k in range(1, size+1):
            good = order[:k]
            assert accepts(good)
            valid += 1
            # Redirect an image to any wrong position, or out of the tree.
            for i in range(k):
                for other in order + [-1]:
                    if other != good[i]:
                        # It suffices to test the condition at its predecessor.
                        required = order[0] if i == 0 else step(good[i-1])
                        assert other != required
                        edits += 1
        for i in range(size):
            # The last image of the first tree cannot be extended into a second.
            assert step(order[-1]) != i+size
    print("valid prefixes", valid, "wrong images excluded", edits)


def failures():
    """Exercise first failures on overlapping computation and binary fields.

    A valid layout with separate occupied slots in each field is assumed.
    Failures may be shared between them. Membership uses the entire support
    of a rooted history and of its forest. Count the actual surviving roots.
    """
    rng = Random(8317)
    ntests = tight = 0
    for nroots in (2, 3, 4):
        block = 3
        histories = list(range(nroots))
        occupied = [price(v, block) for v in histories]
        heights = [max(1, v.bit_length().bit_length()) for v in histories]
        count = sum(occupied)
        roots = set(range(nroots))
        cells = list(range(nroots, count))
        fields = []
        for sizes in (occupied, [1 << t for t in heights]):
            rng.shuffle(cells)
            available = iter(cells)
            members = [{i} | {next(available) for _ in range(sz-1)}
                       for i, sz in enumerate(sizes)]
            assert sum(map(len, members)) == len(set.union(*members))
            fields.append(members)
        supports = [a | b for a, b in zip(*fields)]
        for d in (0, 1, 2):
            for broken in combinations(range(count), d):
                bad = set(broken)
                good_roots = roots - bad
                clean = {i for i, part in enumerate(supports) if not part & bad}
                assert clean <= good_roots
                assert len(good_roots - clean) <= 2*d
                tight += int(d > 0 and len(good_roots-clean) == 2*d)
                assert sum(occupied[i] for i in clean) <= count-d
                assert sum(1 << heights[i] for i in clean) <= count-d
                ntests += 1
    assert tight
    print("failure placements", ntests, "tight double charges", tight)


def envelope():
    # Compare to exact powers. Removing the sharpened line leaves a positive
    # error window in the scalar comparisons at L=H-1.
    for t in range(2, 200):
        for u in range(1, 200):
            left = (u+2) * (1 << t)
            right = t * (1 << t) + 2 * (1 << u)
            assert left <= right
            assert (left == right) == (u in (t-1, t))
    # For a small mismatch with p-L=0 and x=L, the ordinary upper
    # comparison holds at equality. The sharpened bound fails, checked
    # by exponentiating 2*(w-1) < log2(w) for w=(H-k)/H.
    for H in (512, 1024, 2048):
        for k in range(1, 5):
            assert (H-k)**H * (1 << (2*k)) > H**H
    print("dyadic line comparisons", 198 * 199, "near misses", 12)


if __name__ == "__main__":
    sizes()
    links()
    failures()
    envelope()
