"""Finite controls on the paid exterior readout and its repetition budgets."""

from itertools import product


def rows():
    cuts = counts = wrong_without_carry = 0
    for r in range(1, 101):
        for z, x, a, b in product(range(r), range(2), range(2), range(2)):
            out = 0
            for i in range(r+1):
                raw = z+x
                value = raw > i or (raw >= i and ((z >= i and a) or (x and b)))
                assert value == (raw > i or (raw == i and (b if x else a)))
                # The full count does not supply the opposite sign on a tie.
                bad = raw > i or (raw >= i and ((raw >= i and a) or (x and b)))
                wrong_without_carry += int(bad != value)
                out += value
                cuts += 1
            assert out == raw + (b if x else a)
            counts += 1
    assert wrong_without_carry
    return cuts, counts, wrong_without_carry


def budgets():
    checks = joints = 0
    for ell in range(16, 201):
        M = 16 * 2**ell
        for g in range(16, ell+1):
            for k in range(g+1):
                q = g + 2*k
                denom = g*(k+1)
                R = (16*M + denom - 1)//denom
                R += (R+1) % 2
                assert (R-2)*denom < 16*M <= R*denom
                assert 4*(2*M+q) < R*denom
                assert M+g-1+k < M+q-k
                checks += 1
            k = g//2
            q = 2*g
            assert M+g-1+k < M+q-k
            assert q+g <= g*(k+1)
            # 2^B (9*2^(-g))^(B/2) = (6*2^(-g/2))^B.
            assert 6**4 <= 2**g
            joints += 1
    return checks, joints


if __name__ == "__main__":
    print("routed cuts, rows, wrong full-count substitutions", rows())
    print("repetition choices, joint draws", budgets())
