"""Exact checks for the two regular designs and the three-edge comparison."""
from collections import Counter
from itertools import combinations, product
from math import factorial
from fractions import Fraction


def compare(r):
    s = r * r
    g = 2 * s + 1
    h = s * g
    assert g % 3 == 0 and all(r % k for k in range(2, r))
    pairs = [set(), set()]
    degrees = [Counter(), Counter()]
    cross = {}
    for j, a, b in product(range(g), range(r), range(r)):
        idx = a * r + b
        local = [j*s + x*r + (a*x+b) % r for x in range(r)]
        # Control cycles go from the preceding group to the current one.
        near = (j - j%3 + (j-1)%3) * s + idx
        i = (j - idx - 1) % g
        far = i * s + idx
        assert len(set(local)) == r and near // s != j != far // s
        assert near // (3*s) == j // 3
        assert (i,j) not in cross and (j,i) not in cross
        cross[i,j] = (far,local[a])
        for k, port in enumerate((near,far)):
            batch = local + [port]
            degrees[k].update(batch)
            for edge in combinations(sorted(batch),2):
                assert edge not in pairs[k]
                pairs[k].add(edge)
    for k in range(2):
        assert degrees[k] == Counter({u:r+1 for u in range(h)})
        assert len(pairs[k]) == h*r*(r+1)//2
    assert len(cross) == h
    for endpoints in zip(*cross.values()):
        assert sorted(endpoints) == list(range(h))

    # Aggregate all ordered endpoint pairs by the two group numbers.
    # At either end the admissible rows form a Cartesian factor.
    bad = g*s*s
    for (i,j),(a,b) in cross.items():
        assert tuple(sorted((a,b))) in pairs[1]
        sizes = []
        for group,rep in ((i,a),(j,b)):
            count = 0
            for u in range(group*s,(group+1)*s):
                linked = tuple(sorted((u,rep))) in pairs[1]
                assert linked == ((u%s)//r != (rep%s)//r)
                count += linked
            sizes.append(count)
        bad += 2*(s*s - sizes[0]*sizes[1])
    assert bad == h*h - 2*h*(s-r)**2
    assert Fraction(bad,h*h) <= Fraction(1,g)+Fraction(2,r)
    # Worst row loss when the local list is served, even with repetitions.
    worst = 0
    for letters in product(range(2), repeat=r+1):
        for truth in product(range(2), repeat=2):
            for out in product(range(2), repeat=2):
                if all(out[u] == truth[u] for u in letters[:-1]):
                    worst = max(worst,sum(out[u]!=truth[u] for u in letters))
    assert worst == 1
    print(f"prime {r}, rows {h}, pairs per design {len(pairs[0])}, "
          f"three-edge tests {h*h}, excluded {bad}, worst row loss {worst}")


def column_checks():
    # Check a <= f + 2/h by integer powers for these finite sizes only.
    # Also check the variance identity for binary columns.
    tests = 0
    for h in range(2,65):
        for t in range(1,h+1):
            lhs = factorial(t)**h * h**(h*t)
            rhs = factorial(h)**t * (t + 2)**(h*t)
            assert lhs <= rhs
            assert 2*t*(h-t) == Fraction(h*h,2)-2*(t-Fraction(h,2))**2
            tests += 1
    print(f"{tests} positive column sizes checked")


if __name__ == "__main__":
    for prime in (2,5,7):
        compare(prime)
    column_checks()
