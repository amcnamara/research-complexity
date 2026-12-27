"""Independent exact tests of the leading-order argument, standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def scale():
    # F(11/2,1/2) < 1/2 < F(6,1/2), using exponents 2 and 4.
    assert F(8, 11)**6 * F(20, 11)**5 < 3
    assert F(13, 18)**13 * F(11, 6)**11 > 9
    # 1/8 < c < 2/15
    assert 2**8 > 3**5 and 2**30 < 3**19
    assert F(11, 2) * F(1, 8) > F(2, 3)
    assert 6 * F(2, 15) < 1


def near_center(k):
    # For k=2,3 the selected positive or zero magnitude is k mod 2.
    return F(sum(comb(k, j) * 3**j for j in range(k + 1)
                 if abs(2 * j - k) == k % 2), 4**k)


def selected_menu():
    # A single color. Two complementary lists can concentrate fresh
    # observations on either of two groups, leaving the other uncovered.
    p = [near_center(k) for k in [2, 3] * 6]
    t = min(p)
    assert t == F(3, 8)
    law = Counter()
    for bits in product((0, 1), repeat=6):
        prob = prod(q if b else 1 - q for b, q in zip(bits, p))
        law[sum(t / q for b, q in zip(bits, p) if b)] += prob
    assert sum(law.values()) == 1
    fixed = sum(x * w for x, w in law.items())
    chosen = sum(min(x, y) * u * v for x, u in law.items() for y, v in law.items())
    assert fixed == 6 * t and chosen < fixed
    assert sum(F(7, 10)**k / factorial(k) for k in range(5)) > 2
    assert chosen >= fixed / 2 - F(7, 10)
    print("weighted count at fixed and most adverse choice", fixed, chosen)


def network(b):
    """Index each nonperimeter edge by its two dual faces."""
    inside = list(product(range(1, b-1), repeat=2))
    sites = {v: 1 << i for i, v in enumerate(inside)}
    stars = [0] * len(inside)
    faces = []
    primal = {}
    for i, j in product(range(b), repeat=2):
        for di, dj in ((0, 1), (1, 0)):
            v, w = (i, j), (i + di, j + dj)
            if v not in sites and w not in sites:
                continue
            e = 1 << len(faces)
            primal[v, w] = e
            faces.append(((i, j), (i-dj, j-di)))
            for u in (v, w):
                if u in sites:
                    stars[sites[u].bit_length() - 1] |= e
    up = [primal[(i-1, j), (i, j)] for i, j in inside]
    left = [[primal[(i, k-1), (i, k)] for k in range(j, 0, -1)] for i, j in inside]
    return faces, up, left, stars


def square(b):
    faces, up, left, stars = network(b)
    cuts = [0]
    for star in stars:
        assert star.bit_count() == 4
        cuts.extend([x ^ star for x in cuts])
    assert len(set(cuts)) == 1 << len(stars)
    return faces, up, left, cuts


def peel(mask, faces):
    # Follow unused edges to the first repeated face. Keep the cycle
    # and put any initial path back for the next iteration.
    incident = {}
    while mask:
        bit = mask & -mask
        for face in faces[bit.bit_length()-1]:
            incident[face] = incident.get(face, 0) | bit
        mask ^= bit
    assert all(row.bit_count() % 2 == 0 for row in incident.values())
    for start in incident:
        while incident[start]:
            seen = {}
            trail = 0
            v = start
            while v not in seen:
                seen[v] = trail
                e = incident[v] & ~trail
                assert e
                e &= -e
                trail |= e
                a, b = faces[e.bit_length()-1]
                v = a if b == v else b
            q = trail ^ seen[v]
            yield q
            while q:
                e = q & -q
                a, b = faces[e.bit_length()-1]
                incident[a] ^= e
                incident[b] ^= e
                q ^= e


def geometry(b):
    faces, up, left, cuts = square(b)
    words = {q: x for x, q in enumerate(cuts)}
    checked = set()
    for bits, mask in enumerate(cuts):
        union = flips = 0
        for q in peel(mask, faces):
            assert not q & union
            union |= q
            cell = words[q]
            flips ^= cell
            if q in checked:
                continue
            checked.add(q)
            k = q.bit_count()
            assert k >= 4 and k % 2 == 0
            if k == 4:
                assert cell.bit_count() == 1
            for i, row in enumerate(left):
                if cell >> i & 1:
                    assert sum(bool(e & q) for e in row) % 2 == 1
                    assert any(e & q for e in row[:k])
                    assert up[i] & q or k >= 6
        assert (union, flips) == (mask, bits)
    print("side, masks, distinct cycles", b, len(cuts), len(checked))
    return checked


def profile():
    cycles = geometry(4)
    faces, up, _, cuts = square(4)
    assert len(faces) == 12
    for h in (0, 2):
        requests = [0] * 4
        error = [0] * 4
        missed = 0
        ambiguous = 0
        for failures in range(1 << len(faces)):
            weight = 3**(len(faces) - failures.bit_count())
            # Subtract the loss at truth, so all truths give these same
            # costs. Inspect both possible results at a final tie.
            losses = [q.bit_count() - 2 * (q & failures).bit_count() for q in cuts]
            for i, e in enumerate(up):
                def best(bit, fixed=0):
                    return min((loss for x, loss in enumerate(losses)
                                if (x >> i & 1) == bit and not cuts[x] & fixed),
                               default=1000)
                diff = best(1) - best(0)
                local = [loss for x, loss in enumerate(losses)
                         if x >> i & 1 and cuts[x] in cycles]
                assert min(local) <= diff
                if abs(diff) <= h:
                    requests[i] += weight
                    assert min(local) <= h
                    value = best(1, e) - best(0, e)
                    if value <= 0:
                        ambiguous += value == 0
                        assert any(x >> i & 1 and cuts[x] in cycles
                                   and not cuts[x] & e and cuts[x].bit_count() >= 6
                                   and loss <= 0 for x, loss in enumerate(losses))
                        error[i] += weight
                elif diff < 0:
                    assert min(local) < -h
                    missed += 1
                    error[i] += weight
        assert ambiguous and missed
        print("gap, max request, max error with adverse ties, repair ties, wrong skips",
              h, F(max(requests), 4**len(faces)), F(max(error), 4**len(faces)),
              ambiguous, missed)


def final_vote():
    tests = 0
    for v in range(17):
        for j in range(33):
            overlap = sum(comb(j, u) * min(3**(v + u), 3**(j - u))
                          for u in range(j + 1))
            risk = F(overlap, 4**j * (1 + 3**v))
            if j <= v:
                assert risk == F(1, 1 + 3**v)
            assert 12 * ((j + 1) * risk * 3**v)**2 >= F(3, 4)**j
            tests += 1
    print("odds and final batch checks", tests)


def legal_examples():
    # On an allowed side, generate large and nested contours directly,
    # without enumerating the possible labels of the whole square.
    b = 20
    faces, up, left, stars = network(b)
    inside = list(product(range(1, b-1), repeat=2))

    def mask(letterset):
        z = 0
        for i in letterset:
            z ^= stars[i]
        return z

    def layer(v):
        return min(*v, b-1-v[0], b-1-v[1])

    tests = [
        set(range(len(inside))),
        {i for i, v in enumerate(inside) if layer(v) <= 2 or layer(v) >= 8},
        {i for i, v in enumerate(inside) if sum(v) % 2 == 0},
        {i for i, v in enumerate(inside) if v[0] == v[1]},
        {i for i, v in enumerate(inside) if layer(v) % 2 == 1},
    ]
    for chosen in tests:
        recovered = set()
        lengths = []
        for q in peel(mask(chosen), faces):
            k = q.bit_count()
            lengths.append(k)
            cell = {i for i, row in enumerate(left) if sum(bool(q & e) for e in row) % 2}
            assert mask(cell) == q
            assert k >= 4 and k % 2 == 0
            for i in cell:
                assert any(e & q for e in left[i][:k])
                assert up[i] & q or k >= 6
            recovered ^= cell
        assert recovered == chosen
        print("side 20: changed sites, cycles, longest", len(chosen), len(lengths), max(lengths))


if __name__ == "__main__":
    scale()
    selected_menu()
    final_vote()
    legal_examples()
    profile()
    geometry(5)
    geometry(6)
