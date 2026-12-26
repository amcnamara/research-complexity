"""Small all-pair controls for the mask and power-sum restart rules."""
from collections import defaultdict
from functools import cache
from itertools import combinations


def bits(word):
    while word:
        i = word & -word
        yield i
        word -= i


@cache
def blocks(w):
    """All nodes, including off-route nodes, of a fixed binary split."""
    if w.bit_count() == 1:
        return ((w, 0, 0),)
    positions = tuple(bits(w))
    left = sum(positions[:len(positions)//2])
    right = w ^ left
    return ((w, left, right),) + blocks(left) + blocks(right)


def greater(x, v, w):
    return (x & w).bit_count() > (v & w).bit_count()


def closure(x, y, v, scope, reverse, transition):
    """Check every strict-excess comparison node, in either direction."""
    a, b = (v, x) if reverse else (x, v)
    tested = 0
    for w, left, right in blocks(scope):
        if not greater(a, b, w):
            continue
        tested += 1
        if left:
            child = left if greater(a, b, left) else right
            assert greater(a, b, child)
        elif reverse:
            assert v & w and not x & w
            transition(w)
        else:
            assert x & w and not y & w
    return tested


def mask_lift(n, r, limit):
    """Pool includes coordinates 1 through n/2. The distinguished bit is 0."""
    a = n//2
    pool = ((1 << a) - 1) << 1
    universe = (1 << n) - 1
    band = [x for x in range(1 << n) if a <= x.bit_count() < a+r]
    yes = [x for x in band if x & 1 or (x & pool).bit_count() > limit]
    no = sorted(set(band) - set(yes))
    # This finite dictionary includes multi-bit masks to test batched restarts.
    dictionary = sorted([w for w in range(1, pool + 1)
                         if not w & ~pool and w.bit_count() <= 2],
                        key=lambda w: (-w.bit_count(), w))
    states = [set(c) for j in range(r+1) for c in combinations(dictionary, j)]
    calls = tests = exits = batches = 0
    for x in yes:
        for y in no:
            assert not (y & 1) and (y & pool).bit_count() <= limit
            if (x & pool).bit_count() > limit:
                assert greater(x, y, pool)
                tests += closure(x, y, y, pool, False, None)
                continue

            def live(chosen):
                mask = 0
                for w in chosen:
                    mask |= w
                gone = (y & mask).bit_count()
                return (not (x & mask) and gone >= len(chosen), y & ~mask, gone)

            assert live(set()) == (True, y, 0)
            for chosen in states:
                ok, v, gone = live(chosen)
                if not ok:
                    continue
                if gone >= r:
                    assert greater(x, v, universe)
                    tests += closure(x, y, v, universe, False, None)
                    exits += 1
                    continue
                calls += 1
                assert not (v & 1) and (v & pool).bit_count() <= limit

                def advance(i):
                    nonlocal batches
                    found = next(w for w in dictionary if w & i and not w & x)
                    assert found not in chosen and len(chosen) < r
                    good, after, erased = live(chosen | {found})
                    assert good and after == v & ~found and gone < erased
                    batches += int(erased > gone+1)

                if not greater(x, v, pool) and not greater(v, x, pool):
                    assert x & 1 and not y & 1
                for direction in (False, True):
                    tests += closure(x, y, v, pool, direction, advance)
                # Include dispatchers that no predecessor happens to choose.
                for i in bits(v & ~x & pool):
                    advance(i)
                assert (x & ~v) == (x & ~y)
    assert calls and tests and exits and batches
    print(f"N={n}, r={r}: pairs {len(yes)*len(no)}, live copies {calls}, "
          f"strict nodes {tests}, weight entries {exits}, batched updates {batches}")


M = 6
P = 7
FULL = (1 << M) - 1


def sets_of(size):
    return [sum(c) for c in combinations(bits(FULL), size)]


def powers(mask, s, plus=FULL):
    return tuple(sum((1 if i & plus else -1)*pow(i.bit_length(), j, P)
                     for i in bits(mask)) % P for j in range(1, s+1))


def add(a, b):
    return tuple((i+j) % P for i, j in zip(a, b, strict=True))


def names(d, b):
    """Six coordinates. All prefix colorings suffice for the finite tests."""
    s = min(d//2, b//2)
    possible = sets_of(s)
    assert len({powers(a, s) for a in possible}) == len(possible)
    for public in sets_of(d-2*s):
        for k in range(M+1) if s else [0]:
            plus = (1 << k)-1
            alice, bob = defaultdict(dict), defaultdict(dict)
            for x in range(FULL+1):
                if x & public:
                    continue
                for a in possible:
                    if a & (x | public | ~plus):
                        continue
                    sig = add(powers(x, s, plus), powers(a, s))
                    assert x not in alice[sig]
                    alice[sig][x] = a
            for y in range(FULL+1):
                if public & ~y:
                    continue
                for q in possible:
                    if q & (~y | public | plus):
                        continue
                    sig = add(powers(y ^ public, s, plus), powers(q, s))
                    assert y not in bob[sig]
                    bob[sig][y] = q
            for sig in sorted(alice.keys() & bob.keys()):
                yield public, alice[sig], bob[sig]


def openings(d, b):
    """Test all local products, then the actual subset pairs they cover."""
    covered = set()
    pairs = fake_count = crossed = 0
    worst = 0
    for public, alice, bob in names(d, b):
        actual = []
        for x, a in alice.items():
            for y, q in bob.items():
                pairs += 1
                assert not (a & q or a & x or q & ~y or public & (x | ~y | a | q))
                u, v = x | a, y & ~(public | q)
                assert u.bit_count() - v.bit_count() == d + x.bit_count() - y.bit_count()
                fake = (u & ~v) & ~(x & ~y)
                assert fake.bit_count() <= b
                fake_count += bool(fake)
                worst = max(worst, fake.bit_count())
                if x & ~y or (y ^ x) != (public | a | q):
                    continue
                assert u == v
                actual.append((x, y))
                covered.add((x, y))
                # The supplied reverse comparison may pick any remaining slot.
                for mask in range(FULL+1):
                    if mask & ~(y ^ x):
                        continue
                    partial_x = x | (mask & a)
                    partial_y = y & ~(mask & (q | public))
                    remaining = (y ^ x) & ~mask
                    assert partial_y & ~partial_x == remaining
                    assert not partial_x & ~partial_y
                    assert bool(remaining) == greater(partial_y, partial_x, FULL)
        for x, _ in actual:
            for _, y in actual:
                crossed += bool(((x | alice[x]) & ~(y & ~(public | bob[y]))) & ~(x & ~y))
    required = {(x, y) for x in range(FULL+1) for y in range(FULL+1)
                if not x & ~y and (y ^ x).bit_count() == d}
    assert covered == required
    return len(covered), pairs, fake_count, crossed, worst


def witness():
    # Z={1,4}, Z'={2,5}. A false answer on the crossed pair could be 1 or 4.
    def mask(*coords):
        return sum(1 << (i-1) for i in coords)

    x, y = mask(4), mask(1, 4, 6)
    z, w = mask(5), mask(2, 4, 5)
    for c, alice, bob in names(2, 2):
        if c or alice.get(x) != mask(1) or alice.get(z) != mask(2):
            continue
        if bob.get(y) == mask(6) and bob.get(w) == mask(4):
            assert (x | alice[x]) == y & ~bob[y]
            assert (z | alice[z]) == w & ~bob[w]
            assert not x & ~w
            assert (x | alice[x]) & ~(w & ~bob[w]) == mask(1, 4)
            print("One common name gives two false coordinates on a nested crossing.")
            return
    raise AssertionError("missing witness")


if __name__ == "__main__":
    mask_lift(8, 2, 3)
    mask_lift(8, 3, 3)
    for b in range(5):
        stats = [openings(d, b) for d in range(5)]
        print("b", b, "nested / product / unsafe / crossed / peak",
              [sum(col) if i < 4 else max(col) for i, col in enumerate(zip(*stats))])
    witness()
