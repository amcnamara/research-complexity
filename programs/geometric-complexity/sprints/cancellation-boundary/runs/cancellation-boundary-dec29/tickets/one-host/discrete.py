"""Four-label equalities and integer score tests. No matching subroutine."""
from itertools import product
from dictionary import Face, binary_reading, reciprocal, switch
from test_dictionary import config

I = (1, 2, 3, 4)
corners = [(0, 0), (1, 0), (0, 1), (1, 1)]


def delta(u):
    return u[0]-u[1]-u[2]+u[3]


def check_rectangles(targets, fallback, *, signed=True):
    f = Face(22, I)
    missing = {reciprocal(i, j) for i, j in targets}
    for i, j in targets:
        states = []
        for b, flag in corners:
            x = {h: int(h == i)*b for h in I}
            mate = {k: fallback(k, i) for k in f.J}
            assert mate[j] != i
            if flag:
                mate[j] = i
            if signed:
                assert all((mate[k] == h) == ((h,k) == (i,j) and bool(flag))
                           for h,k in targets)
            assert all(x[h]*(mate[k] == h) == b*flag*((h,k) == (i,j))
                       for h,k in targets)
            full = binary_reading(f.h, config(f, x, mate))
            assert full == f.expand(f.reduce(full))
            states.append(full)
        converted = [switch(v, to_xor=True) for v in states]
        for key in f.keep:
            target = key == reciprocal(i, j)
            assert delta([u[key] for u in states]) == int(target)
            assert delta([u[key] for u in converted]) == -2*int(target)
        assert len(f.keep)-len(missing) == 3003-len(targets)
    print("rectangles", len(targets), "unchanged coordinates", 3003-len(targets))


def letter(t, x, y):
    return t*x*y - int(t == 1)*y


def probe_test():
    for t in (-1, 0, 1):
        values = [letter(t, x, y) for x, y in corners]
        assert delta(values) == t
        assert sum(v == 0 for v in values) == 4-abs(t)
        assert min(values) == -abs(t)
    # Two shared observations with deliberately non-coordinate differences.
    # The first two rows invert the observation prices. All zero pivot probes
    # with these rows tied must therefore use one fixed vector per code.
    D = [(1, 1), (1, 2), (2, 3), (-1, 4)]
    seen = set()
    for h in product(range(-2, 3), repeat=4):
        u, v = h[1]-2*h[0], h[0]-h[1]
        residual = tuple(a*u+b*v+q for (a, b), q in zip(D, h))
        assert residual[:2] == (0, 0)
        seen.add(tuple((x > 0)-(x < 0) for x in residual[2:]))
    assert len(seen) == 9
    print("mixed observation columns, residual sign vectors", len(seen))


def planar_bank(r):
    probes = list(product((-1, 0, 1), repeat=r))
    K = r+1
    for pairs in product(corners, repeat=r):
        scores = [sum(letter(t, x, y) for t, (x, y) in zip(probe, pairs))
                  for probe in probes]
        # Each fixed label has its own finite planar set, before the probe.
        menu = [(j, score-K*j*j) for j, score in enumerate(scores)]
        for i, expected in enumerate(scores):
            assert all(2*K*i*u+v-K*i*i == score-K*(i-j)**2
                       for j, ((u, v), score) in enumerate(zip(menu, scores)))
            assert max(2*K*i*u+v for u, v in menu) - K*i*i == expected
    print("discontinuous two-price table", len(probes), "probes on", 4**r, "labels")


if __name__ == "__main__":
    check_rectangles([(i, 4+3*i) for i in I], lambda j, i: 2 if j == 7 else 1)
    check_rectangles(list(product(I[:3], range(5, 23))), lambda j, i: 4)
    check_rectangles(list(product(I, range(5, 23))), lambda j, i: 1 if i != 1 else 2,
                     signed=False)
    probe_test()
    planar_bank(4)
