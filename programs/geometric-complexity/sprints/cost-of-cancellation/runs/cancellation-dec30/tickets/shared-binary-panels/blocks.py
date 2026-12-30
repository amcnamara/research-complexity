"""Payment identities on simultaneous binary roles and fractional gates."""
from itertools import combinations, permutations, product
from panels import penalty, payment, subsets


def reports(n, W, role, h, g):
    slots = []
    for i in range(n):
        active = int(i in W and i in role)
        payload = W - role if active else ()
        u = active
        v = active + active * len((W & role)-{i})
        w = int(i in W-role) * (1+len((W-role)-{i}))
        a = h * int(i in W-role)
        b = g * active
        slots.append((u, v, w, a, b, len(payload)**2))
    return slots


def weighted(row, k, C):
    u, v, w, a, b, _ = row
    if k == 0:
        return C*(w-2*a)+v-3*u-b
    return C*(v-2*k*u)-k*w


def check(n):
    C = 100*n**3
    J = 20*C*n
    cases = tight = 0
    labels = set(range(n))
    sets = subsets(labels)
    profiles = []
    for A in sets[1:-1]:
        for perm in product(permutations(sorted(labels-A)), repeat=len(A)):
            profiles.append((A, dict(zip(sorted(A), perm))))
    l = n.bit_length()
    for W in sets:
        for bits in product([0, 1], repeat=l+l*(l-1)//2):
            h = sum(bits[i] << i for i in range(l))
            E0, g = penalty(n, 0, bits)
            all_reports = {role: reports(n, W, role, h, g) for role in sets}
            for role, xi in all_reports.items():
                for k in [0, 1, 2]:
                    constant = C*E0+2 if k == 0 else C*k*k
                    H = constant + sum(weighted(r, k, C)+r[-1] for r in xi)
                    assert H >= 0
                    for A, pi in profiles:
                        if len(A) < k:
                            continue
                        gap = len(A ^ role)
                        expected = payment(n, W, A, pi, bits, k) + n*J*gap
                        total = H
                        for i, r in enumerate(xi):
                            odd = sum(2*pi[i].index(j)+1 for j in W-A) if i in A & W else 0
                            delta = weighted(all_reports[A][i], k, C)-weighted(r, k, C)
                            block = odd-r[-1]+delta+J*gap
                            assert block >= 0
                            total += block
                        assert total == expected
                        cases += 1
                        tight += int(total == 0)
    return cases, tight


def gates(q):
    # Scale all quantities by q. At both extreme outputs of each gate
    # enumerate the targets and include errors from the first gating.
    total = 0
    def bounds(x, y):
        return {min(x, y), max(0, x+y-q)}
    for x, a, b in product(range(q+1), repeat=3):
        for y in bounds(x, a):
            for z in bounds(y, b):
                for t, u in product([0, 1], repeat=2):
                    assert abs(z-t*u*x) <= abs(a-t*q)+abs(b-u*q)
                    total += 1
    return total


if __name__ == "__main__":
    print("fractional gates", gates(16))
    for n in [3, 4]:
        print("data labels", n, "identities and ties", check(n))
