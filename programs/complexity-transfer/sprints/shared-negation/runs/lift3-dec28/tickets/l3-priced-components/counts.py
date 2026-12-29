"""Finite profile and signed-exterior replay. All tests are deterministic."""
from itertools import product


def labels(m, h):
    # Small instance. Use the exact integer base, then reduce to the first
    # modulus on which all short deficits still have distinct labels.
    weights = [(h+1)**i for i in range(m)]

    def value(u):
        return sum(a*b for a, b in zip(u, weights))

    marks = [value(u) for u in product(range(h+1), repeat=m) if sum(u) <= h]
    q = len(marks)
    while len({n % q for n in marks}) < len(marks):
        q += 1
    return weights, q


def extend(terms, weight, available, modulus):
    return {(s+n, (b+weight*n) % modulus)
            for s, b in terms for n in range(available+1)}


def project(p, weights, q):
    m = len(p)
    left = [{(0, 0)}]
    right = [{(0, 0)}]
    for i in range(m):
        left.append(extend(left[-1], weights[i], p[i], q))
        right.append(extend(right[-1], weights[-i-1], p[-i-1], q))
    out = {pair: [set() for _ in p] for pair in left[-1]}
    for i in range(m):
        for s, a in left[i]:
            for t, b in right[m-i-1]:
                for j in range(p[i]+1):
                    out[s+t+j, (a+b+j*weights[i]) % q][i].add(j)
    return out


def audit(m, h, n):
    w, q = labels(m, h)
    profiles = copies = branches = 0
    for p in product(range(n+1), repeat=m):
        tab = project(p, w, q)
        expected = {}
        for u in product(*(range(x+1) for x in p)):
            c = sum(x*y for x, y in zip(u, w)) % q
            expected.setdefault((sum(u), c), []).append(u)
        assert set(expected) == set(tab)
        for pair, candidates in expected.items():
            marks = tab[pair]
            assert all(marks[i] == {u[i] for u in candidates} for i in range(m))
            if sum(p)-pair[0] > h:
                continue
            assert len(candidates) == 1
            u, = candidates
            bad = {j for j in range(m) if u[j] != p[j]}
            assert len(bad) <= sum(p)-pair[0]
            branches += 1
            for i, count in enumerate(p):
                slack = sum(any(n-j >= t for j in marks[i]) for t in range(1, n+1))
                for bit in (0, 1):
                    if 0 <= count-bit < n:
                        rail = int(count-bit+slack >= n)
                        assert rail == int(count-bit >= u[i])
                        assert rail == 1-bit or i in bad
                        copies += 1
        profiles += 1
    return q, profiles, branches, copies


if __name__ == "__main__":
    for spec in [(3, 2, 3), (4, 3, 2), (5, 2, 2)]:
        print(spec, "modulus, profiles, branches, rails", audit(*spec))
