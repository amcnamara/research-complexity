"""Finite arithmetic tests of the capacity boundary.  No circuit search."""
from itertools import combinations, pairwise
from math import comb


def compressed(z, default, marks):
    """Return the score from the new cuts and check nesting."""
    bits = [True]
    for p, q in pairwise(marks):
        bits.extend((2*q <= z+1 or (2*p+1 <= z and default), 2*q <= z))
    assert bits == sorted(bits, reverse=True)
    assert not bits[-1]
    return sum(bits)-1


def check_maps(limit):
    checked = 0
    for a in range(1, limit+1):
        for b in range(a):
            for chosen in combinations(range(1, a+1), b):
                marks = (0, *chosen, a+1)
                last = [-1, -1]
                for z in range(2*a+2):
                    scores = [compressed(z, t, marks) for t in (False, True)]
                    assert scores[0] <= scores[1]
                    for t, s in enumerate(scores):
                        retained = (z+1)//2 in marks
                        assert last[t] <= s < 2*b+2
                        assert s % 2 == (z % 2 if retained else t)
                        last[t] = s
                        checked += 1
    return checked


def check_votes(limit):
    cases = 0
    for a in range(2, limit+1):
        for b in range(1, a):
            for z in range(2*a+2):
                for terms in range(1, 10):
                    # Constant one of mass (terms-1)/(2*terms-1).
                    # At an extremal yes exactly one term passes.
                    ones = terms-1 + z % 2
                    denom = 2*terms-1
                    correct = 0
                    for shift in range(a):
                        chosen = sorted(1+(shift+i) % a for i in range(b))
                        marks = (0, *chosen, a+1)
                        for t, mass in enumerate((denom-ones, ones)):
                            s = compressed(z, bool(t), marks)
                            if s % 2 == z % 2:
                                correct += mass
                    assert 2*correct-a*denom >= b*denom+(a-b)
                    cases += 1
    return cases


def check_affinity():
    # gamma = u/d.  With equal priors and symmetric biases the count
    # has the same variation distance as the entire transcript.
    cases = 0
    for d in range(2, 16):
        for u in range(1, d+1):
            for s in range(1, 31):
                law = [comb(s, j)*(d+u)**j*(d-u)**(s-j) for j in range(s+1)]
                gap = sum(abs(a-b) for a, b in zip(law, reversed(law))) // 2
                scale = (2*d)**s
                assert sum(law) == scale
                assert gap**2 <= scale**2 - (4*(d*d-u*u))**s
                if 2*gap >= scale:
                    assert 4*s*u*u >= d*d
                cases += 1
    return cases


if __name__ == "__main__":
    print("maps", check_maps(11))
    print("votes", check_votes(11))
    print("affinity", check_affinity())
