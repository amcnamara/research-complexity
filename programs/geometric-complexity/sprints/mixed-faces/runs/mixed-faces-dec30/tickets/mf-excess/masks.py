"""Finite controls for masks.md. Integer scaling except probabilities."""
from itertools import product
from fractions import Fraction as F

def words(n):
    return list(product((0, 1), repeat=n))

def capacity():
    trials = 0
    for t,u,v in product(range(1, 13), repeat=3):
        peak = F(8*t*u*v, 2**(t+u+v))
        assert peak <= 1
        assert (peak == 1) == (max(t,u,v) <= 2)
        assert peak == 1 or peak <= F(3,4)
        assert (u*v)**2 <= 16*2**(u+v)
        for delta in (F(1,32), F(1,64), F(1,1024)):
            assert t*(1-delta/2)**t <= 1/delta
            if peak == 1:
                # Sharp mean when all other labels reach their caps.
                mean = (1-t*delta)/2**(u+v)
                assert 16*mean >= 1-2*delta
                assert (1-2*delta)*(1+2*delta)**2 >= 1
            trials += 1
    return trials

def freeze():
    # Each label mask is unmarked with probability 1/2, else a fair bit.
    count = 0
    for t in range(1,7):
        for required in words(t):
            mass = 0
            for pins in product((-1,0,1), repeat=t):
                if all(u in (-1,v) for u,v in zip(pins,required)):
                    mass += 2**pins.count(-1)
                count += 1
            assert F(mass, 4**t) == F(3,4)**t
    return count

def check_columns():
    # Active vertices at p=m=2, including locally consistent frustrated cycles.
    # Row units of 1/2. Use the four possible two-label masks themselves as
    # the 2pd tight list. Every nonempty marked set and all literal tests.
    edges = words(2)
    columns = []
    for j in (0,1):
        for x,y in product(words(2), repeat=2):
            columns.append((j, True, [2*r for r in x], [2*r for r in y],
                            [2*x[a]*y[b] for a,b in edges]))
        for diag in words(4):
            if sum(diag) % 2 == 1:
                columns.append((j, False, [1,1], [1,1], list(diag)))
    count = nonzero = 0
    tests = list(product(product(range(2), words(2)), repeat=2))
    for pins in product((-1,0,1), repeat=2):
        if pins == (-1,-1):
            continue
        for test in tests:
            for j, atom, x, y, z in columns:
                side, vals = test[j]
                prescribed, free = (x,y) if side == 0 else (y,x)
                loss = sum(2-v if q else v for v,q in zip(prescribed,vals))
                provisional = 0
                diff = 0
                for i,(a,b) in enumerate(edges):
                    u,v = (x[a],y[b]) if side == 0 else (y[b],x[a])
                    q = vals[(a,b)[side]]
                    q1 = q if pins[j] == -1 else pins[j]
                    D = 2-u if q else u
                    diag = z[i]+q*(2-x[a]-y[b])
                    opposite = v-z[i] if q else u-z[i]
                    assert diag + opposite == D
                    # Reserve the last edge. On others truncate only marked atoms.
                    truncated = atom and pins[j] != -1
                    if i == 3:
                        copy = diag
                    else:
                        copy = 0 if truncated else z[i]+q1*(2-x[a]-y[b])
                        copy += diag if truncated else 0
                    err = (q1-q)*(2-x[a]-y[b]) if i != 3 and not atom else 0
                    assert copy >= 0
                    assert copy-q*D-err == z[i]-q*v
                    diff += err
                    provisional += copy+opposite
                    nonzero += int(err != 0)
                    count += 1
                assert provisional-2*loss == diff
    assert nonzero == 0  # On the four-bit frustrated cycle every mean is 1/2.
    return count

def changed_fractional_columns():
    # A third fixed bit on each bank can give a nonzero correction
    # on the fractional vertices. Keep the first 2x2 frustrated.
    count = nonzero = 0
    for x2,y2 in words(2):
        x, y = [1,1,2*x2], [1,1,2*y2]
        for side, vals, pin in product((0,1), words(3), (0,1)):
            loss = sum(2-u if q else u for u,q in zip((x,y)[side], vals))
            provisional = diff = 0
            for a,b in product(range(3), repeat=2):
                z = int(a*b == 0) if a < 2 and b < 2 else x[a]*y[b]//2
                u,v = (x[a],y[b]) if side == 0 else (y[b],x[a])
                q = vals[(a,b)[side]]
                D = 2-u if q else u
                opposite = v-z if q else u-z
                copy = z+pin*(2-x[a]-y[b])
                err = (pin-q)*(2-x[a]-y[b])
                assert min(opposite, copy) >= 0
                assert copy-q*D-err == z-q*v
                diff += err
                provisional += copy+opposite
                nonzero += int(err != 0)
                count += 1
            # True L' is (3 loss + provisional)/6.
            assert provisional-3*loss == diff
            lam = 2
            assert abs(diff) <= 9*lam
            # beta=1/8 leaves a strictly positive common allocation.
            assert 7*lam*3 > abs(diff)
    return count, nonzero

if __name__ == "__main__":
    print("capacities", capacity())
    print("marking assignments", freeze())
    print("mixed entries", check_columns())
    print("third-bit entries and nonzero changes", changed_fractional_columns())
