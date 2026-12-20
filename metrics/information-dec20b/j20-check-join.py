"""Exact controls for a singular child evaluator and an earlier history."""
from fractions import Fraction as F
from itertools import product

for s in (2, 3, 5, 8, 16):
    # Original left child is uniform on (i,j), right child constant.
    # Condition off the diagonal in the fitted child.
    m = F(s-1, s)
    a = F(1, s*s)
    fit = [[a/m if i != j else 0 for j in range(s)] for i in range(s)]
    assert sum(abs(x-a) for row in fit for x in row)/2 == 1-m
    # Original flattening has equal rows. Check an explicit inverse
    # for the thinned flattening at the interior cut.
    for i, j in product(range(s), repeat=2):
        val = sum(fit[i][k]*(F(1, s-1)-int(j == k))*s*(s-1) for k in range(s))
        assert val == int(i == j)
    # Actual and thinned sibling laws at the cut after i.
    overlap = sum(min(F(1, s**3), s*fit[i][j]*fit[i][k])
                  for i, j, k in product(range(s), repeat=3))
    assert overlap == m*m
print("5 singular fits, tight pair overlap and rank increase 1 to alphabet size")

for size in (8, 80, 512, 4096):
    # Before the interval H is Bernoulli(p). Inside, the prefix is constant,
    # then W copies H. Use the same scalar test on each suffix.
    p = F(1, 2**size)
    v = (-p, 1-p)
    true = ((1-p)*v[0]+p*v[1])**2
    observed = (1-p)*v[0]**2+p*v[1]**2
    assert true == 0 < observed == p*(1-p)
print("4 strict increases of Gram energy on a marginal null direction")

checked = 0
for leaves in product(range(-2, 4), repeat=4):
    total = sum(leaves)
    if total <= 0:
        continue
    c = [max(0, sum(leaves[:2])), max(0, sum(leaves[2:]))]
    output = []
    for i, x in enumerate(leaves):
        pair = leaves[i//2*2:i//2*2+2]
        denom = sum(max(0, y) for y in pair)
        val = F(c[i//2], sum(c))*F(max(x, 0), denom) if denom else 0
        assert val <= F(max(0, x), total)
        output.append(val)
    assert sum(output) == 1
    checked += 1
print(checked, "signed forward normalizations")
