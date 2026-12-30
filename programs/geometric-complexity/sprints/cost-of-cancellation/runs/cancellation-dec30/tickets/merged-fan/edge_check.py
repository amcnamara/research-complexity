"""Exact small checks for the fixed edge construction and strict integer rows."""

from itertools import combinations, product


def pairs(n):
    return list(combinations(range(n), 2))


def change(x, i):
    # Trade the cut anchor with i if distance one required it.
    return tuple(x[k] if i is None or k == i else x[k] ^ x[i] for k in range(len(x)))


def check_images(n):
    words = list(product((0, 1), repeat=n))
    result = 0
    for x in words:
        for k in range(n):
            y = change(x, k)
            assert change(y, k) == x
            for i, j in pairs(n):
                if k in (i, j):
                    val = x[k] - x[i]*x[j]
                else:
                    val = x[i]*x[j]+x[k]-x[i]*x[k]-x[j]*x[k]
                assert val == y[i]*y[j]
    for x, y in combinations(words, 2):
        diff = [k for k in range(n) if x[k] != y[k]]
        k = diff[0] if len(diff) == 1 else None
        p, q = change(x, k), change(y, k)
        i, j = [u for u in range(n) if p[u] != q[u]][:2]
        rest = [u for u in range(n) if u not in (i, j)]

        def recode(word):
            w = change(word, k)
            return w[i] ^ q[i], w[j] ^ p[j], tuple(w[l] for l in rest)

        a, b = recode(x)[2], recode(y)[2]
        zero = {w for w in words if not penalty(*recode(w), a, b)}
        assert zero == {x, y} | {w for w in words if recode(w)[:2] == (0, 0)}
        assert {recode(w)[2] for w in zero-{x,y}} == set(product((0,1), repeat=n-2))
        result += 1
    return result


def penalty(s, t, z, a, b):
    return s*t + s*sum(x != y for x,y in zip(z,a, strict=True)) + t*sum(
        x != y for x,y in zip(z,b, strict=True))


def check_menus(g, m, budget):
    width = g*m
    groups = [range(i*m, (i+1)*m) for i in range(g)]
    rows = range(1, 2**m)
    words = list(product((0, 1), repeat=2*width))
    scale = 4*budget**2*(m*m+1)
    target = scale+1
    bound = target+2*scale*(2*width)**2
    big = 3*bound+1
    a = (0, 1)*width
    b = (1,)*len(a)
    cases = columns = 0
    for menu in product(rows, repeat=g*g):
        weights = {}
        for j, k in pairs(2*width):
            if (j < width) == (k < width):
                weights[j,k] = -2*int(j//m != k//m)
            else:
                A = menu[(j//m)*g+((k-width)//m)]
                weights[j,k] = (1 if j % m == k % m else -1) if (
                    A >> (j%m) & 1 and A >> (k%m) & 1) else 0
        value = {z: sum(v*z[j]*z[k] for (j,k),v in weights.items()) for z in words}
        assert max(value.values()) == 1
        for s,t in product((0,1), repeat=2):
            for z in words:
                w = scale*value[z]+s*(target-scale*value[a])+t*(target-scale*value[b])
                w -= big*penalty(s,t,z,a,b)
                win = (s,t,z) in ((1,0,a),(0,1,b))
                assert w == target if win else w <= target-1
                cases += 1
        for i,j in product(range(g), repeat=2):
            group = list(groups[i])+[width+k for k in groups[j]]
            for subset in range(2**m):
                z = tuple((subset >> (k%m)) & 1 if k in group else 0 for k in range(2*width))
                surplus = (1-(subset & menu[i*g+j]).bit_count())**2
                assert target-scale*value[z] == scale*surplus+1
                columns += 1
    return cases, columns


if __name__ == "__main__":
    print("endpoint pairs:", sum(check_images(n) for n in range(2, 7)))
    print("target scores, column surpluses:", check_menus(2, 2, 13), check_menus(1, 4, 1))
