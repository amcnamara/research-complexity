"""Exact finite controls for equal masses and the hidden coefficient equations."""
from itertools import combinations, product


def digit_test():
    # Exhaust the possible common bit totals. Joint discrepancies can
    # agree only if changed bits carry equal totals (twoBits).
    words = list(product((0, 1), repeat=4))
    naive = kept = 0
    for x, y in combinations(words, 2):
        changed = [i for i in range(4) if x[i] != y[i]]
        for totals in product(range(3), repeat=4):
            if sum((x[i] - y[i]) * 2**i * totals[i] for i in changed):
                continue
            naive += 1
            if len({totals[i] for i in changed}) != 1:
                continue
            kept += 1
            assert all(totals[i] == 0 for i in changed)
    assert naive > kept
    print("equal native weighted sums:", naive, "remaining after pair check:", kept)


# A two-coordinate toy table. Group j selects D = a e_j^T and has
# decoder z_j. Encode the two four-bit query coordinates as one address.
# Storage in this toy is deliberately unrestricted.
def index(a):
    return a[0] + 16*a[1]


def columns(coeff):
    """Apply the augmented column map. Use three coordinates for x squares,
    four for xy, and five for U^2, Ux and Uy. U denotes the whole register."""
    tau = sum(v for key, v in coeff.items() if key[0] == "z")
    z = [0, 0]
    bits = [[0]*4 for _ in range(2)]
    counts = [[0]*4 for _ in range(2)]
    joint = {(p, l, m): [0]*3 for p in range(2) for l, m in combinations(range(4), 2)}
    groups = {(copy, j): [0]*3 for copy in ("X", "Y") for j in range(2)}
    squares = [0]*3
    mixed = [0]*4
    for key, mass in coeff.items():
        kind, *args = key
        if kind == "z":
            if args:
                j, sign = args
                z[j] += sign*mass
        elif kind == "bit":
            p, l, bit = args
            counts[p][l] += mass
            bits[p][l] += mass*bit
        elif kind == "pair":
            p, l, m, x, y = args
            pair = joint[p, l, m]
            pair[0] += mass
            pair[1] += mass*x
            pair[2] += mass*y
        else:
            j, a, sign = args
            total = groups[kind, j]
            b = sign*16*mass
            total[0] += mass
            total[1] += b
            total[2] += index(a)*mass
            for p in range(2):
                if kind == "Y":
                    mixed[2*p+j] += b*a[p]
                else:
                    squares[p+j] -= b*a[p]  # x0^2, x0*x1, x1^2
    c = [sum(2**l * x for l, x in enumerate(row)) for row in bits]
    native = [-tau, 2*c[0], 2*c[1], -z[0], -z[1], *squares, *mixed]
    hidden = [n-tau for row in counts for n in row]
    for (p, l, m), (n, x, y) in joint.items():
        hidden.extend([n-tau, x-bits[p][l], y-bits[p][m]])
    for (copy, j), (n, b, address) in groups.items():
        hidden.extend([n-tau, b-(c if copy == "X" else z)[j], address-index(c)])
    return native, hidden


def cones():
    tau = 64
    cases = 0
    for a in product(range(16), repeat=2):
        for signs in product((1, -1), repeat=2):
            z = [16*sign for sign in signs]
            # Double the entire certificate to avoid halves.
            coeff = {("z",): 2*(tau-sum(map(abs, z)))}
            for j, sign in enumerate(signs):
                coeff["z", j, sign] = 2*abs(z[j])
            for p, n in enumerate(a):
                bits = [(n >> l) & 1 for l in range(4)]
                for l, x in enumerate(bits):
                    coeff["bit", p, l, x] = 2*tau
                for l, m in combinations(range(4), 2):
                    coeff["pair", p, l, m, bits[l], bits[m]] = 2*tau
            for j, sign, copy in product(range(2), (1, -1), ("X", "Y")):
                v = tau*a[j] if copy == "X" else z[j]
                coeff[copy, j, a, sign] = tau + sign*(v//16)
            assert min(coeff.values()) > 0
            native, hidden = columns(coeff)
            l, h = a
            target = [-tau, 2*tau*l, 2*tau*h, -z[0], -z[1], -tau*l*l,
                      -2*tau*l*h, -tau*h*h, *(v*w for v in a for w in z)]
            assert native == [2*v for v in target]
            assert not any(hidden)
            cases += 1
    print("strict certificates:", cases)

    # Before the address coordinate, the two sign pairs agree.
    left, right = [columns({("Y", 0, a, sign): 1 for sign in (1, -1)})
                   for a in ((0, 0), (1, 0))]
    assert left[0] == right[0] and not any(left[0])
    changes = [i for i, (x, y) in enumerate(zip(left[1], right[1])) if x != y]
    assert changes == [8+12*3+2*3+2]
    print("former pair collision separated at hidden coordinate", changes[0])


if __name__ == "__main__":
    digit_test()
    cones()
