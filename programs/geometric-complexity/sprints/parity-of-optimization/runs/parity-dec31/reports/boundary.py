"""Fixed certificates for the boundary failure. No optimizer or instance input."""
from itertools import combinations, permutations, product
from math import factorial, lcm


def check(t, m, b, skew, shrink):
    assert m % b == 0
    h = 40*m*lcm(*range(1, m+1))
    unit = h//(10*m) if shrink else h
    size = m//b
    big = (4*m*m+4)*h
    K = 4*m+4
    words = [tuple(j for j in range(m) if z >> j & 1) for z in range(1 << m)]
    links = list(combinations(range(m), 2))
    pair = {(j, k): 2*unit+(1+(2*j+k) % 3 if skew else 0)
            for j, k in links}
    within = {z: sum(pair[j, k] for j, k in combinations(z, 2)) for z in words}
    target_masks = set()
    checks = quiet = 0
    perms = list(permutations(range(b)))
    for pattern in product(perms, repeat=t*(size-1)):
        mixed, target, seen = [], {(1, ())}, []
        for i in range(t):
            names = list(range(b))
            for row in pattern[i*(size-1):(i+1)*(size-1)]:
                names.extend(row)
            q = [0]*m
            before = ()
            chain = []
            for g in range(b):
                block = [j for j in range(m) if names[j] == g]
                after = tuple(j for j in range(m) if names[j] <= g)
                for j in block:
                    q[j] = (1-len(before)-len(after))*unit
                if skew:
                    q[block[0]] += 3*unit//4
                    q[block[1]] -= 3*unit//4
                q[block[0]] += (unit if i and g == 0 else 0) - (
                    within[after]-within[before] -
                    (len(after)*(len(after)-1)-len(before)*(len(before)-1))*unit)
                target.add((1 << i, after))
                chain.append(after)
                before = after
            mixed.append([v-h for v in q])
            for chosen in chain:
                # Test the two declared support values and their slope difference.
                a = [v+(2*len(chosen)-1)*h for v in q]
                gap = -unit if i else 0
                active = set()
                terms = [((j,), v) for j, v in enumerate(q)]+list(pair.items())
                for S, f in terms:
                    base = K*sum(a[j] for j in S)
                    other = max(base-K*a[j] for j in S)
                    assert (base-other)*(base+f-other) > 0
                    gap += max(base+f, other)-max(base, other)
                    if base > other:
                        active.add(S)
                    elif len(S) == 2 and a[S[0]] == a[S[1]]:
                        quiet += 1  # tied omissions both have even slopes
                assert gap == 0
                ref = tuple(range(m)) if shrink else chosen
                assert active == {(j,) for j in ref} | set(combinations(ref, 2))
                seen.append(tuple(j for j in ref if (j,) in active))
        target_masks.add(tuple(seen))
        # All scores are checked against the fixed reference and named faces.
        for y in range(1 << t):
            on = [i for i in range(t) if y >> i & 1]
            fixed = big*(1-(len(on)-1)**2)-unit*sum(i != 0 for i in on)
            for z in words:
                value = fixed+h*len(z)+within[z]+sum(mixed[i][j] for i in on for j in z)
                assert value <= big and (value == big) == ((y, z) in target)
                checks += 1
    cases = factorial(b)**(t*(size-1))
    assert len(target_masks) == (1 if shrink else cases)
    print((t, m, b), "skew", skew, "shrink", shrink, "faces", cases, "scores", checks,
          "records", len(target_masks), "tied omissions", quiet)


if __name__ == "__main__":
    for params in ((2, 6, 2), (3, 6, 3)):
        check(*params, False, False)
        check(*params, True, False)
        check(*params, False, True)
