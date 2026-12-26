"""Arithmetic test on all Boolean labels, allowing either off-promise value."""
from itertools import product


def check():
    indexed = shifts = pins = 0
    for Q in range(1, 16):
        D = Q + 9
        for P in range(Q, Q+4):
            for g in range(1, D-P+2):
                for k in range(Q+1):
                    for t in range(P-k, P-k+g):
                        live = [a for a in range(Q+1) if k >= a and t >= P-a]
                        assert k in live and all(a <= k < a+g for a in live)
                        for label, outside in product((0, 1), repeat=2):
                            bank = [label if a <= k < a+g else outside for a in range(Q+1)]
                            assert any(bank[a] for a in live) == label
                            indexed += 1
                    for a in range(max(0, k-g+1), k+1):
                        assert P <= k + (P-a) < P+g
                        pins += 1
                    for C in range(Q-k+1):
                        for t in range(2*Q+1):
                            for a in range(max(0, k+t-g+1), k+t+1):
                                count = min(D, max(0, t+P-(a+C)))
                                assert (C+k)+count == P+(k+t-a)
                                assert P <= (C+k)+count < P+g
                                shifts += 1
    print("indexed, shifts, pins", indexed, shifts, pins)


if __name__ == "__main__":
    check()
