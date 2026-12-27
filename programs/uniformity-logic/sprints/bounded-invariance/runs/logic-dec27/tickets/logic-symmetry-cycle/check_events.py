"""End-to-end finite event control and checks using the pinned scan fixtures."""

from itertools import permutations
from runpy import run_path

from check_cycle import Cycle, source, siblings, readings
from cycle import power, union


def table():
    # Blank tape with a stationary head. The control goes a -> b, then
    # b -> a or b -> h, with h accepting and halting. All cells have the
    # same state and the unchanged tape and head data can be suppressed.
    transitions = [("F", "a", "start", "initial"), ("F", "#", "initial", "grow a")]
    for old, new in (("a", "b"), ("b", "a"), ("b", "h")):
        copy = "copy " + old + new
        rear = "rear " + old + new
        transitions += [
            ("F", new, "grow "+old, copy),
            ("F", new, copy, rear),
            ("R", old, rear, copy),
            ("R", "#", rear, "end "+new),
        ]
    for new in "abh":
        dest = "drain" if new == "h" else "grow "+new
        transitions.append(("F", "#", "end "+new, dest))
    for symbol in "abh#":
        transitions.append(("R", symbol, "drain", "drain"))
    return transitions


def fixture(t, alphabet):
    # Annotate the fixed schedule. With no authorized stop we deliberately
    # splice into drain mode and expect just the state continuity test to fail.
    states = ["ab"[i % 2] for i in range(t+1)]
    if t and t % 2 == 0:
        states[-1] = "h"
    word = "".join(c*(2*i+1)+"#" for i, c in enumerate(states))
    sides = "FF"+"".join("F"+"FR"*(2*i+2)+"F" for i in range(t))+"R"*(2*t+2)
    cursors = {"F": iter(word), "R": iter(word)}
    lookup = {(a, b, c): (i, d) for i, (a, b, c, d) in enumerate(alphabet)}
    assert len(lookup) == len(alphabet)
    state = "start"
    letters = []
    for j, side in enumerate(sides):
        if j == len(sides)-(2*t+2):
            if states[-1] == "h":
                assert state == "drain"
            state = "drain"
        letter, state = lookup[side, next(cursors[side]), state]
        letters.append(letter)
    assert all(next(v, None) is None for v in cursors.values())
    p = [i for i, a in enumerate(sides) if a == "F"]
    q = [i for i, a in enumerate(sides) if a == "R"]
    return letters, [x for pair in zip(p, q) for x in pair]


def even():
    alphabet = table()
    formula = Cycle(len(alphabet))
    formula.streams(alphabet, {"start"}, {"drain"})
    fmt = source(formula)
    print("letters", len(alphabet), "scale", fmt.scale)
    for t in range(5):
        letters, second = fixture(t, alphabet)
        mate = fmt.encode(letters, second)
        n = len(mate)
        assert n == 2*fmt.scale*(t+1)*(t+2)
        edges = set(enumerate(mate))
        failed = formula.failures(range(n), edges)
        print(t, n, sorted(failed))
        if t in (2, 4):
            assert not failed
            assert formula.failures([0, 2, 1, *range(3, n)], edges)
        else:
            assert failed == {"state"}

    letters, second = fixture(2, alphabet)
    mate = fmt.encode(letters, second)
    # Alter a terminal drain symbol, preserving the accepting control run.
    wrong = letters[:-1] + [alphabet.index(("R", "a", "drain", "drain"))]
    corrupt = fmt.encode(wrong, second)
    assert formula.failures(range(len(mate)), set(enumerate(corrupt))) == {"paired"}
    # Keep the full test and ask for an extra, tighter inclusion.
    formula.subset("three", formula.q @ formula.q,
                   union(power(formula.p, j) for j in range(1, 4)))
    assert formula.failures(range(len(mate)), set(enumerate(mate))) == {"three"}
    print("wrong symbol and tighter gap rejected independently")


def pinned():
    # The earlier two-tape scan is checked separately from the letter layout.
    # Here the 256 colours include only (side, symbol), no state annotations.
    s = run_path(str(siblings / "logic-synth-text" / "streams.py"))
    stop, zero, move = s["STOP"], s["zero"], s["OUT"]
    h0 = s["ref"]["binary"]([s["code"](stop, zero, (1, 1)), s["END"]])
    g = Cycle(2 << s["B"])
    fmt = source(g)
    for t, word, args in [(0, h0, {"start": (stop,)}),
                          (2, s["history"](0, (move, move), lambda _: move), {})]:
        data = s["events"](word, t)
        second = s["canonical"](data)
        assert s["regular"](data, zero, **args)
        assert s["matches"](data, second)
        letters = [2*v + (side == "R") for side, v in data]
        mate = fmt.encode(letters, second)
        assert not g.failures(range(len(mate)), set(enumerate(mate)))
        assert len(mate) == 2*fmt.scale*(t+1)*(t+2)
        print("pinned, regular check separate", t, len(letters), len(mate))


def arbitrary_cut():
    # Some linear reading can start with an unmatched pair on every
    # four-point cycle, even though this linear test admits disagreement.
    def linear(seq):
        return seq[0] ^ 1 != seq[1]

    assert sum(linear(p) for p in permutations(range(4))) == 16
    hits = [sum(linear(v) for v in readings([0, *p]))
            for p in permutations([1, 2, 3]) if p[0] < p[-1]]
    assert sorted(hits) == [4, 4, 8]
    print("some cut passes on each four-cycle", hits)


if __name__ == "__main__":
    arbitrary_cut()
    even()
    pinned()
