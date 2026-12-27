"""Targeted controls for the opening heads.py. No new search procedure."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[6]))
from heads import direct, graph


def table(*rows):
    """Nonterminal states 0..3. Halt at 4 (true) or 5 (false)."""
    machine = {key: (5, 0, 0) for key in product(range(4), '<01>', '<01>')}
    for q, first, second, dest, i, j in rows:
        for x, y in product(first, second):
            machine[q, x, y] = (dest, i, j)
    return machine


def cases():
    # Head one reads 0 at position 1, passes it, then head two
    # checks position 1. A fresh unconstrained bit would be unsound.
    for bit in '10':
        yield 'reread ' + bit, table(
            (0, '<', '<', 1, 1, 0),
            (1, '0', '<', 2, 1, 0),
            (2, '01>', '<', 3, 0, 1),
            (3, '01>', bit, 4, 0, 0),
        ), (lambda w, bit=bit: 2 if bit == '0' and w.startswith('0') else None)
    yield 'cross at a bit', table(
        (0, '<', '<', 1, 1, 0),
        (1, '0', '<', 2, 0, 1),
        (2, '0', '0', 3, 0, 1),
        (3, '0', '>', 4, 0, 0),
    ), lambda w: 1 if w == '0' else None
    yield 'stall then move', table(
        (0, '<', '<', 1, 0, 0),
        (1, '<', '<', 2, 1, 1),
        (2, '1', '1', 4, 0, 0),
    ), lambda w: 0 if w.startswith('1') else None
    yield 'stall forever', table(
        (0, '<', '<', 1, 0, 0),
        (1, '<', '<', 0, 0, 0),
    ), lambda w: None
    yield 'clip at EOF', table(
        (0, '<', '<', 1, 1, 0),
        (1, '>', '<', 2, 1, 1),
        (2, '>', '>', 4, 1, 1),
    ), lambda w: 1 if not w else None
    yield 'EOF loop', table(
        (0, '<', '<', 1, 1, 1),
        (1, '01>', '01>', 1, 1, 1),
    ), lambda w: None
    yield 'halt across cap', table(
        (0, '<', '<', 1, 1, 0),
        (1, '0', '<', 2, 1, 0),
        (2, '0', '<', 4, 1, 0),
    ), lambda w: 3 if w.startswith('00') else None
    yield 'word length cap', table(
        (0, '<', '<', 1, 1, 0),
        (1, '0', '<', 2, 1, 0),
        (2, '0', '<', 3, 1, 0),
        (3, '>', '<', 4, 0, 0),
    ), lambda w: 3 if w == '00' else None
    yield 'past cap then meet', table(
        (0, '<', '<', 1, 1, 0),
        (1, '0', '<', 2, 1, 0),
        (2, '0', '<', 3, 1, 0),
        (3, '>', '<0', 3, 0, 1),
        (3, '>', '>', 4, 0, 0),
    ), lambda w: 3 if w == '00' else None


def test():
    word_checks = graph_checks = 0
    for name, machine, peak in cases():
        for length in range(7):
            for cap in range(length + 2):
                some_word = False
                for bits in product('01', repeat=length):
                    word = ''.join(bits)
                    required = peak(word)
                    answer = required is not None and required <= cap
                    assert direct(word, machine, cap) == answer, (name, word, cap)
                    some_word |= answer
                    word_checks += 1
                assert graph(length, machine, cap) == some_word, (name, length, cap)
                graph_checks += 1
        if name in ('word length cap', 'past cap then meet'):
            # ceil(log2(length+2)) = bit_length(length+1).
            assert not any(graph(n, machine, (n+1).bit_length()) for n in range(4))
            assert graph(2, machine, (3+1).bit_length())
        print(name, 'ok')
    print(word_checks, 'individual words,', graph_checks, 'graph comparisons')


if __name__ == '__main__':
    test()
