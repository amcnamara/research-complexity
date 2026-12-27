"""Small structural controls for the pinned grid statement. Run with Python 3.12+."""

from functools import cache
from itertools import product


def grid(r):
    return [(v, w) for v in range(r*r)
            for w in (v+1, v+r) if w < r*r and (w == v+r or w % r)]


def incidence(r, edges):
    return [[j for j, e in enumerate(edges) if v in e] for v in range(r*r)]


def consistent(point, edges, inc):
    if None in point:
        return False
    return all(point[u][inc[u].index(j)] == point[v][inc[v].index(j)]
               for j, (u, v) in enumerate(edges))


def coefficient_check():
    # Over F2 a set stores the monomials of coefficient one. Repetitions stay.
    edges = grid(2)
    inc = incidence(2, edges)
    retained = list(product(range(2), repeat=2))
    dummy = [(i, i) for i in (2, 3, 3, 2)]
    z = {tuple((v, tuple(a[i] for i in inc[v])) for v in range(4))
         for a in product(range(4), repeat=len(edges))}
    tail = tuple((v, (0, 0)) for v in range(1, 4))
    x = (0, (0, 0))
    alias = {tail} | {((0, a),) + tail for a in product(range(4), repeat=2)}
    # Both high branches use the same degree-four monomial. The cancellation
    # U^16 + (U+1)^16 + 1 is formal, well before evaluating at Boolean points.
    shared = {(x,) + tail}
    high = lambda p: {tuple(sorted(m * 16)) for m in p}
    assert max(map(len, high(shared))) == 64
    hidden = high(shared) ^ high(shared ^ {()}) ^ {()}
    assert not hidden
    outputs = [z ^ alias ^ hidden, z ^ shared ^ {(x, x) + tail} ^ hidden]

    def specialize(p):
        out = set()
        for m in p:
            factors = []
            for v, a in m:
                if a == dummy[v]:
                    factors.append([()] + [((v, b),) for b in retained])
                elif a in retained:
                    factors.append([((v, a),)])
                else:
                    break
            else:
                for terms in product(*factors):
                    out ^= {sum(terms, ())}
        return out

    assert (x,) + tail in z
    for h, p in enumerate(outputs):
        assert max(map(len, p)) == 4 + h and (x,) + tail not in p
        restricted = specialize(p)
        for point in product(retained, repeat=4):
            target = consistent(point, edges, inc)
            chosen = set(enumerate(point))
            support = sum(set(m) == chosen for m in restricted) % 2
            parity = bad = 0
            for keep in product((False, True), repeat=4):
                exact = [point[v] if k else dummy[v] for v, k in enumerate(keep)]
                active = set(enumerate(exact))
                val = sum(active.issuperset(m) for m in p) % 2
                assert val == consistent(exact, edges, inc)
                parity ^= val
                wrong = [point[v] if k else dummy[0] for v, k in enumerate(keep)]
                bad ^= consistent(wrong, edges, inc)
            assert parity == target == support
            assert bad == 1 - target
    print("2x2: two aliases, 256 tuple choices x 16 masks each, single-dummy control fails")


@cache
def shapes(n):
    # Postorder. True is a leaf. False joins the two most recent subtrees.
    if n == 1:
        return [(True,)]
    return [a + b + (False,) for i in range(1, n)
            for a in shapes(i) for b in shapes(n-i)]


def balanced(n):
    if n == 1:
        return (True,)
    return balanced(n//2) + balanced(n-n//2) + (False,)


def partition(shape, flags, d, h, k):
    # Include an edge above the root. A residual triple counts remaining
    # leaves, remaining marks and edges down to already detached components.
    stack, pieces = [], []
    marks = iter(flags)
    for leaf in shape:
        if leaf:
            n, m, p = 1, next(marks), 0
        else:
            n, m, p = stack.pop()
            i, j, l = stack.pop()
            n, m, p = n+i, m+j, p+l
        if n >= k:
            pieces.append((n, m, p+1))
            n, m, p = 0, 0, 1
        stack.append((n, m, p))
    assert len(stack) == 1 and next(marks, None) is None
    u = len(pieces)
    assert u*4*k >= d and sum(x[2] for x in pieces) <= 2*u
    # Minimize boundary + d * marks / (4kh), using integer comparisons.
    n, m, p = min(pieces, key=lambda a: 4*k*h*a[2] + d*a[1] if h else a[2])
    assert k <= n <= 2*k and p <= 4 and d*m <= 16*k*h
    if 512*h <= d:
        assert k <= 2*(n-m) <= d


def tree_check():
    small = large = 0
    for t in range(4, 9):
        for shape in shapes(t):
            for mask in product((0, 1), repeat=t):
                for k in range(1, t//4 + 1):
                    partition(shape, mask, t, (sum(mask)+1)//2, k)
                    small += 1
    d = 4096
    for h in (0, 1, 2, 4, 8):
        t = d+h
        comb = (True,) + (True, False)*(t-1)
        for shape in (comb, (True,)*t + (False,)*(t-1), balanced(t)):
            # All h extras on one slot, h doubled slots in a cluster, or
            # h doubled slots at widely spaced positions.
            for count, stride in ((h+bool(h), 1), (2*h, 1), (2*h, t//max(1, 2*h))):
                flags = [0]*t
                for pos in range(count):
                    flags[pos*stride] = 1
                for k in (1, 2, 5, 16, 32, 128, 513, 1024):
                    partition(shape, flags, d, h, k)
                    large += 1
    print(f"tree selections: {small} small, {large} concentrated or spread cases")


def boundary_check():
    count = 0
    for r in (2, 3, 4):
        d = r*r
        edges = grid(r)
        for mask in range(1, 1 << d):
            if 2*mask.bit_count() <= d:
                # Check the largest admissible k for these slots.
                k = min(d//4, 2*mask.bit_count())
                b = sum(((mask >> v) ^ (mask >> w)) & 1 for v, w in edges)
                assert 4*b*b >= k
                count += 1
    print(f"grid cuts checked: {count}")


def layout(r, width, alternate, edges, inc):
    strips = [range(lo, min(lo+width, r-1)+1) for lo in range(0, r-1, width)]
    owned = [set() for _ in strips]
    for j, (v, w) in enumerate(edges):
        choices = [i for i, rows in enumerate(strips) if v//r in rows and w//r in rows]
        owner = choices[-1] if alternate and v % 2 else choices[0]
        owned[owner].add(j)
    occurrences = r*sum(map(len, strips))
    assert occurrences == r*r + r*(len(strips)-1)
    assert (occurrences-r*r)*width <= r*r and occurrences < 2*r*r
    for rows, use in zip(strips, owned):
        sweep = []
        for c in range(r):
            vertices = [(v, [(i, j) for i, j in enumerate(inc[v]) if j in use])
                        for v in (r*a+c for a in rows)]
            labels = {j for _, keep in vertices for _, j in keep}
            assert len(labels) <= 3*width+2
            incoming = sorted(j for j in labels if edges[j][0] % r < c)
            outgoing = sorted(j for j in labels if edges[j][1] % r > c)
            sweep.append((vertices, incoming, outgoing))
        yield sweep


def strip_product(sweeps, point):
    # Sparse evaluation of the column sum. On this promise there is at most
    # one nonzero marginal tuple per vertex, hence at most one transition.
    for sweep in sweeps:
        previous = ()
        for vertices, incoming, outgoing in sweep:
            column = {}
            for v, keep in vertices:
                if point[v] is None:
                    return False
                for i, j in keep:
                    a = point[v][i]
                    if column.setdefault(j, a) != a:
                        return False
            if previous != tuple(column[j] for j in incoming):
                return False
            previous = tuple(column[j] for j in outgoing)
        assert not previous
    return True


def strip_check():
    checked = 0
    for r in range(2, 8):
        edges = grid(r)
        inc = incidence(r, edges)
        base = [tuple((j ^ (j//2)) % 4 for j in ids) for ids in inc]
        cases = [base]
        for v, ids in enumerate(inc):
            cases.append(base[:v] + [None] + base[v+1:])
            for i in range(len(ids)):
                flip = list(base[v])
                flip[i] ^= 1
                cases.append(base[:v] + [tuple(flip)] + base[v+1:])
        if r == 2:
            cases.extend(product([None] + list(product(range(2), repeat=2)), repeat=4))
        for width in range(1, r+2):
            for alternate in (False, True):
                sweeps = list(layout(r, width, alternate, edges, inc))
                for point in cases:
                    assert strip_product(sweeps, point) == consistent(point, edges, inc)
                    checked += 1
    print(f"strip cases: {checked}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    coefficient_check()
    tree_check()
    boundary_check()
    strip_check()
