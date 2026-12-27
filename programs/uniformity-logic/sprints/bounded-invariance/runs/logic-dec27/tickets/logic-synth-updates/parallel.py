"""Two passes over one nondeterministic output. The final row is fixed."""
from itertools import product

# States are 0 and 1, with start 0 and accepting state 1.
# A transition table has one four-bit relation per input symbol.
def move(table, bit, state):
    return tuple(b for b in range(2) if table & (1 << (4*bit+2*state+b)))


def run(table, start, word):
    states = {start}
    for bit in word:
        states = {b for a in states for b in move(table, bit, a)}
    return states


def pipeline(left, right, word):
    # Guess the state at the pass boundary once, before seeing the data.
    states = {(0, c, c) for c in range(2)}
    for bit in word:
        states = {(a, b, c) for x, y, c in states
                  for a in move(left, bit, x) for b in move(right, bit, y)}
    return any(a == c and b == 1 for a, b, c in states)


def main():
    # One column. Initial bit x is overwritten by the prescribed final bit 0.
    # A scan produces x followed by one nondeterministic bit j.
    words = tuple(product(range(2), repeat=2))
    trials = mixed = lost = badguess = 0
    for left, right in product(range(256), repeat=2):
        leftends = {h: run(left, 0, h) for h in words}
        rightstarts = {h: {s for s in range(2) if 1 in run(right, s, h)}
                       for h in words}
        actual = set()
        for h in words:
            direct = bool(leftends[h] & rightstarts[h])
            assert pipeline(left, right, h) == direct
            if direct:
                actual.add(h[0])
            trials += 1
        group_clean = not actual
        if group_clean:
            # The two passes might agree on the boundary but use different h.
            lost += any(leftends[h] & rightstarts[k] for h in words for k in words)
            badguess += any(leftends[h] & rightstarts[k] for h in words for k in words
                            if h[0] == k[0])
        mixed += len(actual) == 1
        for x in range(2):
            exhaustive = all(not pipeline(left, right, (x, j)) for j in range(2))
            assert (group_clean or exhaustive) == (x not in actual)
    assert mixed and lost and badguess and badguess <= lost
    print(f"pass comparisons {trials}, mixed groups {mixed}, false group errors "
          f"with fresh streams {lost}, even at fixed history {badguess}")


if __name__ == "__main__":
    main()
