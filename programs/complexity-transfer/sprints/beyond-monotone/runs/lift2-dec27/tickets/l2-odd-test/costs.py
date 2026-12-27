"""Explicit sparse endpoint certificates and the adaptive array control."""
from collections import deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

from examples import bits, embed, flags, par, rank, vector


def matrix(n):
    m = 2*n
    u, group, trees = [], [], []
    for i in range(2*m):
        def grow(l):
            root = len(u)
            u.append(1 << root)
            group.append(i)
            if l == 1:
                return root, [root]
            leaves = []
            for length in (l//2, l-l//2):
                child, sub = grow(length)
                if i < m:
                    u[child] |= 1 << root
                else:
                    u[root] |= 1 << child
                leaves.extend(sub)
            return root, leaves
        trees.append(grow(m))
    for i, j in product(range(m), repeat=2):
        u[trees[m+j][1][i]] |= 1 << trees[i][1][j]
    size = len(u)
    cols = [1 << i for i in range(size)]+u
    roots = [t[0] for t in trees[:m]]
    return cols, roots, group


def sparse(n):
    cols, roots, group = matrix(n)
    m, size = 2*n, len(cols)//2
    assert len(cols) == 32*n*n-8*n
    assert len(cols)+sum(c.bit_count() for c in cols) == 84*n*n-24*n
    assert max(c.bit_count() for c in cols) == 3
    graph = [[] for _ in range(size)]
    for j, v in enumerate(cols[size:], size):
        for x, y in combinations(bits(v), 2):
            graph[x].append((y, j))
            graph[y].append((x, j))
    count = 0
    for idx, column in enumerate(cols):
        # Shortest path to its support using at most two outgoing trees.
        allowed = group[next(bits(column))]
        prev = {0: None}
        queue = deque([0])
        while queue:
            x = queue.popleft()
            if column >> x & 1:
                break
            for y, j in graph[x]:
                if y in prev or (group[y] < m and group[y] not in (0, allowed)):
                    continue
                prev[y] = x, j
                queue.append(y)
        else:
            raise AssertionError("unreachable support")
        path, edges = [x], []
        while prev[path[-1]]:
            y, j = prev[path[-1]]
            path.append(y)
            edges.append(j)
        p = vector(path)
        assert column & p == 1 << x
        for j, a, b in zip(edges, path, path[1:]):
            assert cols[j] & p == (1 << a | 1 << b)
        off = [i for i in range(size) if not p >> i & 1]
        base = off+edges
        assert len(set(base+[idx])) == size
        assert rank(cols[i] for i in base+[idx]) == size
        assert rank(cols[i] for i in base) == size-1
        assert par(p & cols[0]) and all(not par(p & cols[i]) for i in base)
        extras = [size+j for j in roots if not p >> j & 1]
        assert len(extras) >= n
        assert all(cols[j] == cols[j-size] and j-size in off for j in extras)
        for g in range(1, n):
            neg = base+extras[:g+1]
            assert len(set(neg)) == size+g and idx not in neg
            # All extras duplicate a selected identity, hence rank stays
            # size-1 and p still witnesses the missing target.
            count += 1
    print("sparse index, all column/gap pairs", n, count)
    return count


def arrays():
    m, k = 2, 2
    h = m+2*m*k*(k-1)
    t, theta = (1 << m)-1, 1 << h
    data = []
    for i, c, j in product(range(m), range(2), range(k)):
        p = 1 << (m+len(data)//2)
        data.extend([p, p ^ (1 << i) ^ (c*theta)])
    n = len(data)
    data.extend([0]*(2*h-n))
    check = embed(data, [theta << 1], t, theta)

    def gate(word, orient):
        pairs = []
        for i in range(m):
            pair = []
            for c in (0, 1):
                indices = range((2*i+(c ^ orient))*k, (2*i+(c ^ orient)+1)*k)
                rows = [word >> (k*j) & ((1 << k)-1) for j in indices]
                pair.append(int(all(rows) if orient else (1 << k)-1 in rows))
            pairs.append(pair)
        return flags(pairs)[orient]

    count = 0
    full = (1 << n)-1
    for holes in product(range(k), repeat=2*m*k):
        w0 = full ^ vector(j*k+x for j, x in enumerate(holes))
        # Only the marked row of the chosen array affects the actual word.
        for active, marked in product(range(1 << m), product(range(k), repeat=m)):
            w = w0
            for i, r in enumerate(marked):
                j = (2*i+(active >> i & 1))*k+r
                w |= 1 << (j*k+holes[j])
            z = par(active)
            x, y, witness = check(w, z)
            for i in range(m):
                selected = list(bits(witness >> (i*2*k*k) & ((1 << (2*k*k))-1)))
                assert len(selected) == k
                assert all(j//(k*k) == ((active >> i & 1) ^ z) for j in selected)
            assert gate(x, z) and not gate(y, 1-z)
            count += 1
    print("adaptive marked row controls", count)


def best_hit(k, budget):
    # Along the all-baseline transcript each found missing cell contributes
    # one marked-row candidate. Maximize the expected number found.
    @lru_cache(None)
    def opt(state, left):
        if not left or not any(state):
            return Fraction()
        def after(i, x):
            return opt(tuple(sorted(state[:i]+(x,)+state[i+1:])), left-1)
        return max((1+after(i, 0)+(x-1)*after(i, x-1))/x
                   for i, x in enumerate(state) if x)
    return opt((k,)*(2*k), budget)


def lgceil(n):
    return (n-1).bit_length()


def price(p, sigma, eta):
    g = lgceil(lgceil(p))
    d = g+1
    w = (p+g)//(g+1)
    k = lgceil(w)
    R = p*16*(8*(1 << d)+2)
    D = (1 << 16)*lgceil(16*R)
    S = 4*(p+1)
    m = 2*16*(d+8)*p**(2*eta)+1
    j = lgceil(m)
    W = m*p**sigma+(1 << j)*j*(j+1)//2
    use = 32*(1 << d)*(W+1)
    paid = (p*(p+1)+4*((1 << k)-1)+4*p+S*(S+1)+1
            + S*(R*(D*use+D*(D+1)+4)+2*(p+1)*w))
    return lgceil(paid), lgceil(p)-k


if __name__ == "__main__":
    print("sparse total", sum(sparse(n) for n in range(2, 8)))
    arrays()
    cases = 0
    for k in range(1, 7):
        for t in range(k+1):
            assert best_hit(k, t*k) <= Fraction(2*t*k, k+1)
            cases += 1
    print("adaptive optimal discovery checks", cases)
    for sigma, eta in ((3, 1), (1, 1), (2, 0)):
        print("test exponents, (log size upper, NOT saving)", (sigma, eta),
              [price(1 << v, sigma, eta) for v in (32, 64, 128, 256)])
