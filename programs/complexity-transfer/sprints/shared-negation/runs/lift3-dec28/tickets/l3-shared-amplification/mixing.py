"""Fixed finite rank and arithmetic controls, without any large circuit."""
from itertools import combinations, permutations, product
from math import isqrt

# Two blocks of four with the cut at four, and the offset block 3 through 6.
# Coordinates 1,2,3,5 are exactly the active directions. The original tape
# is onto through three and injective on this space through five.
basis = (1, 2, 3, 5)
left = tuple(permutations(range(1, 5)))
right = tuple(permutations(range(5, 9)))
middle = tuple(permutations(range(3, 7)))
one = fixed = still = 0
for p, q in product(left, right):
    first = p + q
    assert sum(j in basis for j in first[:4]) == 3
    one += 1
    for mid in middle:
        result = first[:2] + tuple(first[j-1] for j in mid) + first[6:]
        if set(result[:4]) == set(basis):
            fixed += 1
        else:
            still += 1
assert fixed and still and one == 576
print("unchanged cut", one, "two-stage repairs", fixed, "unrepaired", still)

# Two-coordinate boundary in a four-coordinate space, two coordinates
# already fixed by the common prefix. Enumerate each subspace on which
# the retained equations vanish and whose boundary view is injective.
def span(generators):
    w = {0}
    for y in generators:
        w |= {x ^ y for x in w}
    return tuple(sorted(w))


def restrict(r, vectors):
    return tuple((r & y).bit_count() % 2 for y in vectors)


spaces = {span(g) for j in range(3) for g in combinations(range(1, 16), j)}
checked = 0
for w in spaces:
    if len(set(x >> 2 for x in w)) < len(w):
        continue
    # The common equations may be missing when the early part is empty.
    # Because the boundary embeds this subspace, random boundary forms
    # have equal multiplicity on every one of its functionals.
    small = [restrict(r << 2, w) for r in range(4)]
    assert set(small) == {restrict(r, w) for r in range(16)}
    assert len(set(small)) == len(w)
    assert all(small.count(f) == 4//len(w) for f in small)
    checked += 1
print("injective restrictions", checked)

# Use log-scale arithmetic for growing n. Let n=2^l. Then u=l+1.
tests = 0
for ell in range(256, 2049):
    u = ell + 1
    b = isqrt(u-1)+1
    h, s, p = 0, 1, 1
    while (b*s)**4 <= 1 << ell:
        h, s, p = h+1, b*s, 16*b*p
    assert p == 16**h*s
    assert s**4 <= (1 << ell) < (s*b)**4
    assert p <= 1 << ell and 8*s >= s+ell
    t = 16*u+1
    f = 2*(isqrt(48*u-1)+1)
    d = 2*f+6
    for g in {16, isqrt(ell), ell}:
        q0 = g+d+2*f+6
        q = q0+(4*q0-1).bit_length()
        assert q <= 2*q0
        assert 64*q < 1 << (q-(g-1+d+2*f))
        assert d+2*q0 == 2*g+10*f+30
        assert 2*((s+1)//2-1) < s
        assert 2*((s+3)//4-1) + 2*(s//4) < s
        # The estimates use the largest direction or label count.
        assert t**4*(16*s+2) <= 1 << (4*u)
        tests += 1
print("arithmetic controls", tests)
