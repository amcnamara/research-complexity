"""Exact tests for projected wires, path masks and coherent weak signals."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name('i20-timing.py')))
mul, rank = base['mul'], base['rank']


def audit_field(b, modulus):
    # Verify inverses via exponentiation, not just the examples below.
    size = 1 << b

    def times(x, y):
        return mul(x, y, modulus)

    def square(x):
        return times(x, x)

    def trace(x, step):
        y = 0
        for i in range(b):
            if i % step == 0:
                y ^= x
            x = square(x)
        return y

    for x in range(1, size):
        y = x
        for _ in range(b-1):
            y = times(square(y), x)
        assert y == 1
    omega = next(i for i in range(2, size) if square(i) == i ^ 1)

    def polar(x, y):
        return times(times(x, y), x ^ y)

    for same in (True, False):
        v = omega if same else next(i for i in range(2, size) if square(square(i)) != i)
        candidates = ([i for i in range(1, size) if not trace(i, 2)] if same else
                      [next(i for i in range(size) if trace(polar(v, i), 1))] + list(range(size)))
        basis = [1, v]
        for x in candidates:
            if rank(basis + [x]) > len(basis):
                basis.append(x)
        assert len(basis) == b
        left = [polar(1, z) for z in basis[2:]]
        right = [polar(v, z) for z in basis[2:]]
        dim = rank(left + right)
        assert (dim == b-2) == same
        both = 1 << (b-dim)
        paired = 0 if rank(left + right + [polar(1, v)]) == dim else both//2
        paths = 0
        for a in range(size):
            def dot(r):
                return (a & r).bit_count() % 2
            c = dot(polar(1, v))
            f, q = tuple(map(dot, left)), tuple(map(dot, right))
            paths += (any(f) != any(q)) if c else (f == q and any(f))
        assert paths == 6 - both - paired
        assert paths == 0 if same else 3 <= paths <= 6
        print('field', b, 'basis', basis, 'path masks', paths, 'of', size)


def rotation(state, t):
    x, y = state
    return ((1-t*t)*x-2*t*y)/(1+t*t), (2*t*x+(1-t*t)*y)/(1+t*t)


def projection_game(rounds):
    # Center has (s,t), left x, right y. A single rotating qubit travels
    # center-left-right-center. Sign flips on the center give the optimal
    # deterministic baseline for xy+sx+ty. Project onto 0 at each send.
    a = b = loss = cross = reverse = pulled = 0
    for x, y, s, t in product(range(2), repeat=4):
        sign = (-1)**(x*y+s*x+t*y+s*t)
        angles = [F((-1)**bit, 64+j) for j, bit in enumerate([s ^ t, x, y]*rounds)]
        true = kept = (F(1), F(0))
        errors = []
        for angle in angles:
            true = rotation(true, angle)
            errors.append(true[1])
            kept = (rotation(kept, angle)[0], F(0))
        local_loss = sum(u*u for u in errors)
        loss += local_loss
        assert (true[0]-kept[0])**2 + true[1]**2 <= local_loss
        a += sign*kept[0]**2
        b += sign*(true[0]**2-true[1]**2)
        back = (sign*kept[0], F(0))
        linear = 0
        for angle, e in zip(reversed(angles), reversed(errors), strict=True):
            linear += back[1]*e
            reverse += back[1]**2
            back = rotation((back[0], F(0)), -angle)
        assert linear == sign*(true[0]-kept[0])*kept[0]
        pulled += back[0]**2
        cross += linear
    assert reverse <= 16 - pulled <= 4*(8-a)
    assert b <= a + 2*cross + loss
    assert b <= 8 + 5*loss
    print('rotation sends', len(angles), 'loss %.8f reverse %.8f' %
          (float(loss/16), float(reverse/16)))


def weak():
    for k in (4, 8, 16, 32):
        r = F(1, 2**k)
        t = r*r/(1+r*r)
        score = 0
        for u, v, w in product(range(2), repeat=3):
            mean = 1 if w == 0 else (-1)**(u+v)*2*r/(1+r*r)
            score += (-1)**(w*(u+v))*mean
        assert score/8 == F(1, 2)+r/(1+r*r)
        assert (score/8-F(1, 2))**2 == t*(1-t)


if __name__ == '__main__':
    audit_field(6, 0b1000011)
    audit_field(10, (1 << 10) + 9)
    for rounds in (1, 5, 20):
        projection_game(rounds)
    weak()
    print('weak phase parity passed')
