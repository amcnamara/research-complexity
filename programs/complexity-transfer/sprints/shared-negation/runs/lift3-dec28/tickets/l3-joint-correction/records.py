"""Small predetermined tables for the two-center test. No input or span search."""
from itertools import product
from math import isqrt


def par(v):
    return v.bit_count() & 1


def action(array, u):
    # Two output coordinates, two input coordinates.
    return par(array & u) | (par((array >> 2) & u) << 1)


def at_name(array, x, rhs, recv, extra):
    # Old rows: 6 reverse-chain pivots, 6 temporary slots, U (or V), X.
    block = rhs & 63
    tmp = (rhs >> 6) & 63
    primary = (rhs >> 12) & 3
    trigger = (rhs >> 14) & 1

    def chain(index, start):
        first = start ^ ((block >> (2*index)) & 1)
        second = first ^ ((block >> (2*index+1)) & 1)
        return first | (second << 1)

    q = chain(2, trigger)
    u = primary ^ ((q & x) if recv else 0)
    v = u ^ (q & x)
    assert (v if recv else u) == primary
    out = extra
    all_chains = q << 4
    choices = x << 4
    for i in range(2):
        a = ((array >> i) & 1) | (((array >> (2+i)) & 1) << 1)
        c = chain(i, (u >> i) & 1)
        choices |= a << (2*i)
        all_chains |= c << (2*i)
        out ^= c & a
    # The indicated choices of forced temporary coefficients cancel
    # exactly the selected temporary tails, also for dense lists.
    temps = tmp ^ (choices & all_chains)
    assert temps ^ (choices & all_chains) == tmp
    assert (all_chains ^ ((all_chains & 21) << 1)
            ^ (u & 1) ^ ((u & 2) << 1) ^ (trigger << 4)) == block
    return trigger, u, v, out


def verify():
    # This is the reduced coordinate geometry. Only potential variable
    # parts of each record are kept. Independent dense lists of one bit.
    lists = [0b101001100011010, 0b010111001011011]
    names = [0, *(1 << i for i in range(15))]
    send = {}
    receive = {}
    entries = holes = mistakes = 0
    arrays = range(16)
    requests = range(4)
    signatures = set()
    for array, x in product(arrays, requests):
        signatures.add(tuple(action(array, j) for j in (1, 2)))
        for name, aux, z, shear, extra in product(names, lists, range(2),
                                                 range(2), range(2)):
            rhs = name ^ (aux*z)
            xs, us, vs, os = at_name(array, x, rhs, False, extra)
            xr, ur, vr, out = at_name(array, x, rhs, True, extra)
            # V in a sender and O in a receiver are outside literal
            # and coded positions. Other prescribed slots are constant.
            key = (name, aux, z, shear, extra)
            s = (z, extra ^ (xs & shear), xs, us, os)
            r = (z, extra ^ (xr & shear), xr, ur, vr)
            assert send.setdefault((array, key), s) == s
            assert receive.setdefault((x, key), r) == r
            entries += 1
        target = at_name(array, x, 1 << 14, True, 0)
        assert target == (1, x, 0, action(array, x))
        for shear in range(2):
            label = shear
            joint = (1 << 14) | (x << 12)
            full = {a ^ shear: at_name(array, x, joint, False, a)
                    for a in (0, 1)}
            assert full[label] == target
            wrong = full[1-label]
            assert wrong[-1] ^ target[-1] == 1
            # A zero-name hole at the low count inside a high mask.
            zero = {a: at_name(array, x, 0, False, a) for a in (0, 1)}
            clipped = {0: zero[0]}
            assert clipped.items() < zero.items() and zero[1][-1] == 1
            holes += 1
            mistakes += full[0][-1] != target[-1]
    assert len(signatures) == 16
    print("pointwise pairs", entries, "unit signatures", len(signatures),
          "strict holes", holes, "bad replies reusing label zero", mistakes)


def sizes():
    count = 0
    for ell in (96, 192, 384, 768, 1536):
        P = 1 << ell
        b = isqrt(ell+5)+1
        s = 1
        while (s*b)**3*1000 <= P:
            s *= b
        S = s*s
        a = S//4
        M = 16*P
        for g in {16, isqrt(ell)*2, ell}:
            last = M-g
            r = 4*S*((last-20*S)//(4*S))+2*S
            K = r-4*a*(s+1)-2*a-2
            used = g+(last-1-K)+a*(s+1)+S+3
            fillers = 2*M-K-used
            assert r % (4*S) == 2*S and r+9*S < last
            assert 3*K >= 2*M and M+2*g-K <= P+3*g
            assert 2*(M+2*g-K-fillers) <= -M
            assert S//2 - 8*s-s >= a and s > 3*g+5
            assert s*a >= (s**3)//5
            count += 1
    print("integer size checks", count)


if __name__ == "__main__":
    verify()
    sizes()
