"""Exact spelling and timing controls for limits.md, with supplied waiter laws."""


def unary(n):
    return "1"*n + "0"


def rows(bill, illegal):
    for step in range(bill):
        for letter in (1, 2, 0):
            last = step == bill-1
            halt = last and not letter
            target = bill if halt else 0 if last else step+1
            fail = int(halt and illegal)
            yield (step, target, letter, letter, 1+int(last and not halt),
                   0, fail, 1-fail)


def description(bill, extra, illegal):
    header = (bill+1, 2, 3+extra, 3*bill)
    return "".join(map(unary, header)) + "".join(unary(field) for row in
            rows(bill, illegal) for field in row)


def audit(word, bill, extra, illegal):
    assert word.endswith("0")
    fields = tuple(len(x) for x in word[:-1].split("0"))
    assert fields[:4] == (bill+1, 2, 3+extra, 3*bill)
    assert len(fields) == 4+24*bill
    for j in range(3*bill):
        st, to, read, write, move, col, paint, action = fields[4+8*j:12+8*j]
        assert read == write == (j+1) % 3 and st == j//3 and col == 0
        assert 0 <= to <= bill and 0 <= move <= 2
        if j == 3*bill-1:
            assert (to, move, paint, action) == (bill, 1, int(illegal), 1-int(illegal))
        else:
            assert (paint, action) == (0, 1)
            assert (to, move) == ((st+1, 1) if st+1 < bill else (0, 2))


def pairs():
    widths = {}
    for b in (1, 49, 129):
        for x in range(9):
            a, c = (description(b, x, fail) for fail in (False, True))
            audit(a, b, x, False)
            audit(c, b, x, True)
            assert len(a) == len(c) and int(c, 2)-int(a, 2) == 2
            if not x:
                widths[b] = len(a)
            assert len(a) == widths[b]+x
    return widths


def pure_power(j, r):
    """Check (2) after dividing by the target population.

    All shorter lengths agree by the shared bound at the last shorter
    length, all longer lengths fail by the bound at the next length.
    """
    N = 1 << j
    H = 32*N
    assert N <= r < 2*N
    assert (16 << r.bit_length()) == H
    assert 129*r <= 16*H
    assert 49*(r+2) > H
    assert 49*(r+1) <= 4*H < 129*(r+1)
    assert r+1 <= H


def mixed(r):
    # Sum every active data length in the bin, once per word.
    a = r.bit_length()+4
    def count(b, after):
        return sum(1 << l for l in range(r+(a+2)//2+1)
                   if b*(l+1) <= (1 << (2*r+a+2-2*l))
                   and not (after and b == 49 and l == r))
    slow = count(129, False)
    assert count(49, False)-slow == 1 << r
    assert count(49, True)-slow == 0


def charges(widths):
    prev = {}
    count = 0
    for j in range(19, 257):
        N = 1 << j
        for x in (0, j.bit_length()-1):
            for b, shift in ((1, 0), (49, 2)):
                k = widths[b]+x
                a = j+5+shift
                for r in ([N] if not x else [N, N+1, 2*N-2, 2*N-1]):
                    pure_power(j, r)
                    ell = 2*k+2*r+a+2
                    assert 2*N <= ell <= 5*N
                    assert (k+1)*(1 << a) > ell
                    assert ell > prev.get((b, bool(x)), 0)
                    prev[b, bool(x)] = ell
                    for p in (2, 6, 18):
                        h0 = 95
                        h = p*ell+h0
                        logQ = p*ell-2*k-3
                        # log_2 of the factor in (16) after removing sqrt(h/H').
                        assert 2*p*(logQ+r-h)-h+p*a == -2*p*(3*k+4+h0)-h0
                        assert (1 << a)*p <= 64*h
                        count += 1
    return count


if __name__ == "__main__":
    w = pairs()
    for r in range(1, 1025):
        mixed(r)
    print("27 pairs, base widths", w)
    print("1024 mixed bins, charges", charges(w))
