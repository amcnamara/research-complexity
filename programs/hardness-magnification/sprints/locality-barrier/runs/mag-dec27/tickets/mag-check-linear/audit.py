"""Local request checks and exact arithmetic. No search over circuits."""

from fractions import Fraction as Q
from itertools import product


def local_cases():
    # A bit per corner. The neutral bit specifies OR (0) or AND (1).
    masks = list(product(range(2), repeat=2))
    checked = 0
    first_failure = False
    for neutral, left, right, same, visits in product(range(2), masks, masks, range(2), masks):
        if same and left != right:
            continue
        wire = (0, 0 if same else 1)
        values = (left, right)
        out = tuple(neutral if x == y == neutral else 1 - neutral for x, y in zip(*values))
        options = []
        for b in range(2):
            if not visits[b]:
                options.append([()])
            elif out[b] == neutral:
                options.append([(0, 1)])
            else:
                options.append([(i,) for i in range(2) if values[i][b] == out[b]])
        for choice in product(*options):
            checked += 1
            demand = {out[b] for b in range(2) if visits[b]}
            args = {(wire[i], values[i][b]) for b in range(2) for i in choice[b]}
            assert len(args) <= len(demand) + 1
            if len(args) < len(demand) + 1:
                continue
            assert not same
            reverse = {b for b in range(2) if visits[b] and out[b] != b}
            if not reverse:
                assert choice[neutral] == (0, 1)
            # Prefer a common controlling pin when both corners have one.
            common = [pin for pin in options[0] if len(pin) == 1 and pin in options[1]]
            initial = (common[0],) * 2 if common else (options[0][0], options[1][0])
            # A naive first-pin rule need not have the varying-child property.
            if (neutral, left, right, visits, choice) == (
                1, (0, 1), (0, 0), (1, 1), ((0,), (1,))
            ):
                assert out == (0, 0) and reverse == {1} and initial == ((1,), (1,))
                first_failure = True
            if choice != initial:
                continue
            if reverse and all(out[b] != neutral for b in reverse):
                # A full gate with reverse requests, none branching, must
                # read a child that varies between corners at that request.
                assert all(visits) and len(demand) == 1
                for b in reverse:
                    (i,) = choice[b]
                    assert values[i][b] != b and values[i][0] != values[i][1]
    assert first_failure
    return checked


def constants():
    n = 48
    N = 1 << n
    reject, accept = Q(1, 128), Q(1, 2**36)
    # Parent. The lower bounds on N propagate by doubling.
    d = 8192
    assert N >= 2 * d + 2 * d**2 * n
    u = reject + accept * 2 * d**2
    beta = Q(13, 2**12)
    eta = (u + beta) / (1 - 2 * u)
    assert u == Q(5, 512) and eta == Q(53, 4016) < Q(1, 64)
    extra = Q(1, 672) - Q(25, 12 * d) - Q(1, 64 * 84)
    assert extra == Q(103, 98304) and (extra - Q(1, 1000)) * N > 1

    # Alternate proof. Bound the fraction of seeds that fail each test.
    d = 16384
    assert N >= 2 * d * (n + 1)
    good = 1 - 2 * (reject + accept * 2 * d**2)
    assert good == Q(31, 32)
    delta = Q(1, 1000) + Q(1, N) + Q(2, d)
    assert delta < Q(1, 800)
    assert Q(44, 800) + Q(2, d) + Q(1, N) < Q(1, 16)
    assert Q(1, 16) - beta > Q(1, 20)
    assert good * Q(7, 8) * Q(1, 20) > reject + accept
    for r in range(4):
        width = (n + r + 3) // 4
        assert 4 * (width - 1) + 1 <= n + r


if __name__ == "__main__":
    print("binary request cases", local_cases())
    constants()
    print("finite bounds verified")
