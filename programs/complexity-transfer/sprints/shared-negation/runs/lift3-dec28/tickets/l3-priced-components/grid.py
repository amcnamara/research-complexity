"""Small structural checks of the two physical restriction arguments."""

from itertools import product


def supports(columns, target):
    # Tiny binary vector test. The order is immaterial.
    basis = {}
    for value in columns:
        while value:
            i = value.bit_length()
            if i not in basis:
                basis[i] = value
                break
            value ^= basis[i]
    for i in sorted(basis, reverse=True):
        if target >> (i-1) & 1:
            target ^= basis[i]
    return not target


def array(rows, cols, bits, passing, flip, release=False):
    # The unmodified other array is independent after eliminating private rows.
    # beta=1, g=2 and g+beta always enabled.
    g, data = 2, 1
    state = [g ^ data]
    if passing:
        state.append(data)
    counter = 2

    def unit():
        nonlocal counter
        counter += 1
        return 1 << (counter-1)

    def pair(vec, on):
        extra = unit()
        one, two = extra, extra ^ vec
        if bool(counter % 2) == flip:
            one, two = two, one
        state.append(one)
        if on:
            state.append(two)

    # Mark coordinate 0 as the target. The last base is a dummy.
    dimension = 2*rows if passing else rows+1
    base = [unit() for _ in range(dimension)]
    target = data
    for i, elt in enumerate(base):
        if passing:
            target ^= elt
            if i == dimension-1:
                state.append(elt)
        else:
            pair(elt, i == dimension-1)
            pair(elt ^ g, i == 0)
    pair(g, release)

    routing = [([i for i in range(rows) if col >> i & 1], on)
               for col, on in zip(cols, bits, strict=True)]
    if passing:
        routing += [([i, rows+i-1], True) for i in range(1, rows)]
    for selected, on in routing:
        assert len(selected) <= 4
        chosen = selected + [dimension-1] * (4-len(selected))
        ports = [unit() for _ in range(4)]
        pair(sum(ports), on)
        for slot, port in zip(chosen, ports, strict=True):
            for i, elt in enumerate(base):
                pair(elt ^ port, i == slot)
    return supports(state, target)


def grids():
    count = 0
    for rows in range(1, 5):
        matrices = list(product(range(1 << rows), repeat=2))
        if rows == 4:
            matrices.extend([(15, 12, 2, 3), (7, 15, 10, 8), (0, 15, 14, 14)])
        for cols in matrices:
            for bits in product(range(2), repeat=len(cols)):
                expected = supports([c for c, on in zip(cols, bits, strict=True) if on], 1)
                for passing, flip in product(range(2), repeat=2):
                    assert array(rows, cols, bits, passing, flip) == expected
                    count += 1
                    if not passing:
                        assert array(rows, cols, bits, passing, flip, release=True)
                        count += 1
    return count


def guards():
    # Four data bits represent (a or b) and (c or d).
    # One pair of each kind. The two switches in series implement a bypass.
    cases = native = 0
    for mask in product(range(2), repeat=10):
        a, b, c, d, x, y, lo, hi, mandatory, forbidden = mask
        data = bool((a or b) and (c or d))
        answer = bool((x or y) and (data or (lo and hi)))
        lower = bool(mandatory and (x or y) and data)
        upper = bool(forbidden or (lo and hi) or data)
        if mandatory:
            assert not lower or answer
        if not forbidden:
            assert not answer or upper
        if mandatory and not forbidden and x+y == lo+hi == 1:
            assert answer == lower == upper == data
            native += 1
        cases += 1
    return cases, native


def profiles():
    # Multiple deficit profiles, including zero entries on the exterior.
    cases = supersets = 0
    for m in range(1, 5):
        for x in product(range(3), repeat=m):
            r = sum(x)
            for selected in product(range(2), repeat=m):
                n = sum(selected)
                if not n or any(a > b for a, b in zip(selected, x)):
                    continue
                for h in range(n, 6):
                    profiles = list(product(*(range(b+1) for b in x)))
                    for j in range(r+n, r+h+1):
                        for u in profiles:
                            if sum(u) >= j-h:
                                assert sum(a != b or c for a, b, c in
                                           zip(x, u, selected)) <= h
                                cases += 1
                    for j in range(r+1, r+h-n+1):
                        u = [b-a for a, b in zip(selected, x)]
                        assert j-h <= sum(u) < j
                        for e in product(range(2), repeat=m):
                            if sum(e) <= h:
                                guard = any(not b and a > c for a, b, c in zip(x, e, u))
                                assert guard or all(a <= b for a, b in zip(selected, e))
                                supersets += 1
    return cases, supersets


if __name__ == "__main__":
    print(grids(), "array and release checks")
    print(*guards(), "guard cases and native masks")
    print(*profiles(), "lower profiles and upper erasures")
