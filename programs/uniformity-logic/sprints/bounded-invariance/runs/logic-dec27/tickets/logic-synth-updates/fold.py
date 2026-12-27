"""Verify terminal owners, weighted folds and exact versus grouped answers."""
from collections import defaultdict
from itertools import product

from pages import expand, rows_stream, words


def owner(w, b, i, j):
    r = min(b, i)
    if j >= r:
        return j
    return w+j+((r-1-j)//w)*w


def folded(t, w, b, z):
    # Consume each independent input exactly once. Enumerate its uses.
    val = 0
    for h, bit in enumerate(z):
        if bit == '1':
            for i in range(t):
                for j in range(w):
                    for side in range(2):
                        if owner(w, b, i+side, j) == h:
                            val += 2*(w*i+j)+side+1
    return val % 7


def controlled():
    checked = groups = losses = 0
    for w, t in ((1, 3), (2, 5), (3, 5), (4, 7)):
        for b in range(t+1):
            classes = defaultdict(list)
            for z in words(w+b):
                rows = expand(t, w, b, z)
                raw = rows_stream(rows)
                end = ''.join(z[owner(w, b, t, j)] for j in range(w))
                f = folded(t, w, b, z)
                expected = sum(i+1 for i, bit in enumerate(raw) if bit == '1') % 7
                assert end == rows[-1] and f == expected
                classes[(end, f)].append(z)
                checked += 1
            groups += len(classes)
            # An arbitrary end test on the claimed pair cannot bypass feasibility.
            feasible = set(classes)
            via_guesses = set()
            for guess in words(w+b):
                # Independent constrained scan, never construct intermediate rows.
                terminal = ['']*w
                for h, bit in enumerate(guess):
                    j = h % w
                    if h == owner(w, b, t, j):
                        terminal[j] = bit
                via_guesses.add((''.join(terminal), folded(t, w, b, guess)))
            assert via_guesses == feasible
            # Deliberately coarsening to the last page loses mixed correctness.
            losses += sum(len({f for y, f in classes if x == y}) > 1 for x in words(w))
    assert losses > 0
    print(f"folded streams {checked}, feasible summaries {groups}, mixed terminal groups {losses}")


def mixed():
    # A single final bit. The initial bit is forgotten by overwriting it.
    a, c = ('00', '10')
    assert expand(1, 1, 1, a)[-1] == expand(1, 1, 1, c)[-1]
    assert folded(1, 1, 1, a) == 0 and folded(1, 1, 1, c) == 1
    # For any error table, the exact summary preserves pointwise and joint
    # errors; accepting an unachievable summary can introduce a false witness.
    tuples = [(z, expand(1, 1, 1, z)[-1], folded(1, 1, 1, z)) for z in words(2)]
    feasible = {(r, f) for z, r, f in tuples}
    bad = 0
    for flags in product((0, 1), repeat=14):
        def hit(x, f):
            return bool(flags[7*int(x)+f])
        live = {(x, f) for x, f in feasible if hit(x, f)}
        assert all(hit(x, f) == ((x, f) in live) for z, x, f in tuples)
        assert bool(live) == any(hit(x, f) for z, x, f in tuples)
        bad += not live and any(flags)
    assert bad == 2**(14-len(feasible))-1
    print(f"16384 final predicates, false joint errors without feasibility {bad}")


if __name__ == '__main__':
    controlled()
    mixed()
