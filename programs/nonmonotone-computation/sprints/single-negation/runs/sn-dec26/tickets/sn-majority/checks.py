"""Finite tests for sn-majority. Run with python3 -B checks.py (no -O)."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

def sub(x, y):
    return x & y == x

def table(mask, x):
    return (mask >> x) & 1

def increasing(f):
    return all(not f[x] or f[y] for x in range(len(f))
               for y in range(len(f)) if sub(x, y))

def first_site():
    n = 3
    words = range(1 << n)
    pairs = [(x, y) for x in words for y in words if sub(x, y)]
    trials = drops = 0
    for g in product((0, 1), repeat=len(words)):
        if not increasing(g):
            continue
        for x, y in pairs:
            for u, v in pairs:
                trials += 1
                hx, hy = sub(x, u), not sub(v, y)
                a = (g[u] and hx) and not (g[v] and hy)
                b = (g[u] or hx) and not (g[v] or hy)
                if a or b:
                    drops += 1
                    assert (a and g[u] and sub(u, y)) or (b and not g[v] and sub(x, v))
    print("ordered site pairs", trials, "drops", drops)

def core_filter():
    # Sparse words have one bit per block. Use deliberately small samples
    # to exercise the pruning step, including terms of positive width.
    rng = Random(10683)
    cases = mass_checks = discarded = 0
    widths = Counter()
    for m, blocks in [(8, 1), (24, 2)]:
        pop = [sum(1 << (m*i+j) for i, j in enumerate(index))
               for index in product(range(m), repeat=blocks)]
        size = len(pop)
        masks = [sum(1 << h for h, x in enumerate(pop) if table(x, j))
                 for j in range(m*blocks)]
        incident = [sum(1 << h for h, x in enumerate(pop) if not x & t) for t in pop]
        if blocks == 1:
            ports = list(range(1 << size))
        else:
            ports = [a & b for a, b in product(masks[:m], masks[m:])]
            ports += [rng.getrandbits(size) & a for a in masks]
            ports += [rng.getrandbits(size) for _ in range(32)]
        live = (1 << size)-1
        for step, port in enumerate(ports):
            if step % 9 == 0 or blocks == 1:
                live = (1 << size)-1
            floor = 1 + (step % (blocks*3))
            original = todo = live & port
            terms = []
            while todo.bit_count() >= floor:
                hits = todo
                cover = (1 << size)-1
                s = 0
                while True:
                    j = next((i for i, a in enumerate(masks) if not table(s, i)
                              and 4*blocks*(a & hits).bit_count() > hits.bit_count()), None)
                    if j is None:
                        break
                    s |= 1 << j
                    cover &= masks[j]
                    hits &= masks[j]
                w = s.bit_count()
                widths[w] += 1
                assert hits.bit_count()*(4*blocks)**w >= floor
                assert hits.bit_count()*m**w <= size
                terms.append((s, hits))
                todo &= ~cover
            assert todo.bit_count() < floor
            live &= ~todo
            discarded += todo.bit_count()
            for h, x in enumerate(pop):
                if table(original & live, h):
                    assert any(sub(s, x) for s, _ in terms)
                for s, hits in terms:
                    if not x & s:
                        mass_checks += 1
                        assert 4*(hits & incident[h]).bit_count() >= 3*hits.bit_count()
                        assert not hits & ~original
            cases += 1
    print("filter cases", cases, "widths", dict(widths), "hole checks", mass_checks,
          "discarded", discarded)

def block_law():
    # One block at d=2, m=6, one retained bit and one hole. Compare exact
    # weights of the joint law after conditioning on the count event H.
    m = 6
    total = 0
    for b in (0, 1):
        joint = Counter()
        for state in product((0, 1, 2), repeat=m):  # 2 denotes a star
            a, c = state.count(1), state.count(0)
            if not (1 <= a <= 2 and 1 <= c <= 2):
                continue
            # Scale by 4 * 4**m: star has twice the mass of a specified value.
            mass = 4*(2**state.count(2))//(a*c)
            z = sum((v if v != 2 else b) << i for i, v in enumerate(state))
            for x, t in product(range(m), repeat=2):
                if state[x] == 1 and state[t] == 0:
                    joint[x, t, z] += mass
        edge = Counter()
        holes, lower = defaultdict(dict), defaultdict(dict)
        for (x, t, z), value in joint.items():
            assert table(z, x) and not table(z, t)
            edge[x, t] += value
            holes[z, x][t] = lower[z, t][x] = value
        assert len(edge) == m*(m-1) and len(set(edge.values())) == 1
        for (z, _), h in holes.items():
            assert len(h) == m-z.bit_count() and len(set(h.values())) == 1
        for (z, _), h in lower.items():
            assert len(h) == z.bit_count() and len(set(h.values())) == 1
        total += len(joint)
    print("conditional one-block atoms", total)

def path(terms, restriction):
    """Longest path in the tree that tests one whole term per stage."""
    for t in terms:
        if any(restriction[i] == 0 for i in t):
            continue
        free = [i for i in t if restriction[i] == 2]
        if not free:
            return ()
        paths = []
        for answers in product((0, 1), repeat=len(free)):
            progress = list(restriction)
            group = []
            for j, (i, bit) in enumerate(zip(free, answers)):
                progress[i] = bit
                group.append((t.index(i), bit, j == len(free)-1, i))
            paths.append(tuple(group) + path(terms, progress))
        return max(paths, key=len)
    return ()

def replay(terms, encoded, record):
    work = list(encoded)
    changed = []
    new_group = True
    for pos, answer, end in record:
        if new_group:
            t = next(t for t in terms if all(work[i] != 0 for i in t))
        j = t[pos]
        assert work[j] == 1 and j not in changed
        changed.append(j)
        work[j] = answer
        new_group = end
    for j in changed:
        work[j] = 2
    return tuple(work)

def switching():
    n = 4
    bank = [t for k in (1, 2) for t in combinations(range(n), k)]
    instances = prefixes = partial = 0
    for which in range(1 << len(bank)):
        terms = [t for i, t in enumerate(bank) if table(which, i)]
        for rho in product((0, 1, 2), repeat=n):
            instances += 1
            queries = path(terms, rho)
            for d in range(1, len(queries)+1):
                encoded = list(rho)
                record = []
                partial += not queries[d-1][2]
                for pos, answer, end, j in queries[:d]:
                    encoded[j] = 1
                    record.append((pos, answer, end))
                record[-1] = (pos, answer, True)
                assert replay(terms, encoded, record) == rho
                prefixes += 1
    print("DNF restrictions", instances, "decoded prefixes", prefixes,
          "partial last groups", partial)

def parity():
    guards = monomials = 0
    for d in range(1, 7):
        odd = [sum(1 << (2*i+table(b, i)) for i in range(d))
               for b in range(1 << d) if b.bit_count() % 2]
        g = {}
        for w in range(1 << (2*d)):
            e, o = True, False
            for i in range(d):
                a, b = table(w, 2*i), table(w, 2*i+1)
                e, o = (e and a) or (o and b), (o and a) or (e and b)
            assert o == any(sub(t, w) for t in odd)
            g[w] = int(o)
            guards += 1
        signs = []
        for b in range(1 << d):
            w = sum(1 << (2*i+table(b, i)) for i in range(d))
            assert g[w] == b.bit_count() % 2
            signs.append(2*g[w]-1)
        for monomial in range((1 << d)-1):
            assert sum(v for j, v in enumerate(signs) if sub(monomial, j)) == 0
            monomials += 1
    print("selection guards", guards, "signed cancellations", monomials)

def scales():
    for d in range(3, 1025):
        m, ell, k = 2**14*d**6, 16*d*d, 32*d**3
        assert 4*k*8*d*ell == m and 2*d*ell*ell*32*d == m
        assert ell*m//(4*d) == 4*d*m
        assert 32*d**3 < m  # Chebyshev failure bound below one half
        j = 0
        while (8*d)**(16*j) < 2**d:
            assert 48*j < d and (4*k)**(16*j) <= 2**(3*d)
            assert 32*j <= d-1
            j += 1
    print("parameter checks", 1022)

if __name__ == "__main__":
    first_site()
    core_filter()
    block_law()
    switching()
    parity()
    scales()
