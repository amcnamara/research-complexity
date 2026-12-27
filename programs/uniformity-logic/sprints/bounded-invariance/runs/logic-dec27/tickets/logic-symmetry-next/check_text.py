"""Check the text interpretation on fixed traversals and corruptions."""

from itertools import permutations, product
from pathlib import Path
from runpy import run_path
import re

from text_guard import Text
from direct import ALL, E, I, S, power, ran, union


def path(size):
    return {(i, i+1) for i in range(size-1)}


def parts(text, letters, second):
    k = text.k
    starts = [k*i for i in range(len(letters))]
    tails = [k*i+j for i in second for j in text.codes[letters[i]]]
    return starts, tails


def decode(text, letters, second, check_swap=True):
    """Force the expected diagonals and both relations in the term test.
    These extra assertions are only in the test, never the translation.
    """
    starts, tails = parts(text, letters, second)
    traversal = starts + tails
    size = len(traversal)
    edges = path(size)
    saved = len(text.rules)
    rank = [ran((I-ran(S)) @ power(S, i)) for i in range(len(letters))]
    text.same("all starts", text.starts, union(rank))
    for i, label in enumerate(letters):
        text.subset("read letter", rank[i], text.letter[label])
    for rel, order in ((text.first, list(range(len(rank)))), (text.second, second)):
        text.same("exact successor", rel, union(
            rank[i] @ ALL @ rank[j] for i, j in zip(order, order[1:])))
    failed = text.violations(size, edges, traversal)
    assert not failed, (letters, second, failed)
    del text.rules[saved:]
    if check_swap:
        swapped = traversal[:]
        swapped[0], swapped[1] = swapped[1], swapped[0]
        assert text.violations(size, edges, swapped)
    return traversal


def mutations():
    text = Text(2)
    assert text.violations(0, [])
    # Two starts and a false single coincidence from offset one to offset one.
    order = decode(text, [1, 0], [0, 1])
    assert order == [0, 3, 2, 1, 4, 5]
    assert [x for x,y in zip(order, order[1:]) if x+3 == y] == [0, 1]

    # Three complete runs of starts after a permutation of two sublists.
    # This preserves prefix membership and every label and tail constraint.
    a, b = parts(text, [0]*9, range(9))
    permuted = a[:3] + a[6:] + a[3:6] + b
    assert text.violations(27, path(27), permuted) == {"alignment"}

    # Two separate three-start runs. The last three comprise a detached cycle.
    a, b = parts(text, [0]*6, range(6))
    cycle = (path(18) - {(8, 9)}) | {(17, 9)}
    assert text.violations(18, cycle, a+b) == {"alignment"}

    # Two path components with a complete suffix group between their starts.
    broken = a[:3] + b[:2] + a[3:] + b[2:]
    assert text.violations(18, path(18) - {(8, 9)}, broken) == {"prefix"}
    assert Text(1).violations(3, path(3), [0, 2, 1]) == {"allowed letter"}

    # Repeated endpoints and an outer live variable across the macro.
    sample = ("exists", "z", ("exists", "x", ("exists", "y",
              ("and", ("and", ("second", "x", "y"), ("eq", "x", "z")),
               ("and", ("letter", 1, "x"), ("not", ("first", "x", "x")))))))
    formula = text.translate(sample)
    assert "(x = z)" in formula and "(not (x = x))" in formula
    assert not re.sub(r"exists|and|or|not|[ESxyz(),=\s]", "", formula)
    assert text.check_printing()
    print("Swaps, isolated coincidence, prefix, alignment, detached cycle,")
    print("unused code and sample translation checked.", len(formula), "characters")


def samples():
    total = 0
    for q, largest in [(1, 3), (2, 4), (3, 2), (7, 1)]:
        text = Text(q)
        for n in range(1, largest+1):
            for labels in product(range(q), repeat=n):
                for second in permutations(range(n)):
                    decode(text, labels, second)
                    total += 1
    print(total, "text encodings checked, including both decoded successors")


def streams():
    # The original two-step fixture has rear events at positions 5,7,11.
    src = Path(__file__).resolve().parent.parent / "logic-synth-text" / "streams.py"
    old = run_path(str(src))
    act = old["OUT"]
    data = old["events"](old["history"](0, (act, act), lambda _: act), 2)
    second = old["canonical"](data)
    assert old["regular"](data, old["zero"]) and old["matches"](data, second)
    assert not old["matches"](data, second, 3)
    # Fixed alphabet of all event pairs for this check of the representation.
    # Regularity is checked separately by the original driver.
    q = 2 * (2**old["B"])
    labels = [2*symbol + (side == "R") for side, symbol in data]
    text = Text(q)
    combined = decode(text, labels, second)
    assert len(combined) == 2*text.k*3*4
    print("Two-step event fixture", len(data), "text points,", len(combined), "vertices")


if __name__ == "__main__":
    mutations()
    samples()
    streams()
