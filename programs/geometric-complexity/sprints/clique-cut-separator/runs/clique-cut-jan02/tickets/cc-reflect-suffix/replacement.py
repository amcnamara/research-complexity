"""Exact products for both controls and the two crossing rectangles."""
from itertools import product
from fractions import Fraction as F
from switch import rank


def encoding(x):
    # Two displays per literal. The second is complemented and reversed.
    return x+tuple(1-v for v in reversed(x))


def outside(code, l, eps):
    pairs = 0
    patterns = {encoding(x) for x in code}
    for y in product(range(2),repeat=l):
        if y in patterns:
            continue
        j = next(i for i in range(l//2) if y[i]+y[-1-i] != 1)
        for x in patterns:
            chosen = (j, l-1-j)
            products = [(a ^ b) for i,(a,b) in enumerate(zip(x,y)) if i not in chosen]
            products.append((x[j]^y[j])+(x[-1-j]^y[-1-j])-eps)
            assert min(products) >= 0
            assert sum(products) == sum(a^b for a,b in zip(x,y))-eps
            pairs += 1
    return pairs


def pieces(x, y, eps):
    m = len(x)//2
    h = lambda z: sum(a*b for a,b in zip(z[::2],z[1::2]))
    a,b = h(x),h(y)
    # The rank-one rows for the count correction, restricted to this column.
    correction = eps*((a-b)**2-1)
    terms = []
    for i,(u,v) in enumerate(zip(x,y)):
        if u == v:
            continue
        flag = x[i+1] if i%2 == 0 else y[i-1]
        # Each factor is restricted by the bit direction and one literal.
        terms.append(m*(1-flag))
        if u == 1:
            terms.extend([flag*(m-eps*a),flag*eps*b])
        else:
            terms.extend([flag*(m-eps*b),flag*eps*a])
    assert min(terms+[0]) >= 0
    assert sum(terms)+correction == m*sum(u^v for u,v in zip(x,y))-eps
    return correction


def signed_checks(m):
    words = list(product(range(2), repeat=2*m))
    parity = lambda z: sum(a*b for a,b in zip(z[::2],z[1::2])) % 2
    targets = [y for y in words if not parity(y)]
    used = 0
    for x,y in product(words,targets):
        correction = pieces(x,y,F(1))
        if parity(x):
            assert correction >= 0
        if x == y:
            assert correction == -1
        used += 1
    return used


def half_checks(m):
    # Full tables, including both virtual diagonals. All prefix factors on
    # each half span only functions of the context digits of the same half.
    words = list(product(range(2), repeat=m))
    split = m//2
    def ch(c,z,a,b):
        return (-1)**sum(c[i]*z[i] for i in range(a,b))
    # Error on common contexts after the two telescoping sums.
    errors = [[ch(c,z,0,split)*ch(c,v,0,split) +
               ch(c,z,split,m)*ch(c,v,split,m)
               for z,v in product(words,repeat=2)] for c in words]
    expected = 2**split+2**(m-split)-1
    assert rank(errors) == expected
    return expected


if __name__ == "__main__":
    print("Guard payments", sum(outside(list(product(range(2),repeat=4)),8,e)
                                for e in (F(1),F(1,2**111))))
    print("Signed completion pairs", sum(signed_checks(m) for m in (2,3,4)))
    print("Context ranks", [half_checks(m) for m in (2,3,4,5)])
