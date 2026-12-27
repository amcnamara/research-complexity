"""Compare real steps with fixed position blocks on small transition tables."""
from itertools import product

YES, NO = 2, 3


def direct(table, word, start, clock, space):
    cells = '<' + word + '>'
    live = {(start, 0, 0)}
    for used in range(clock + 1):
        if any(state == YES for state, _, _ in live):
            return True
        if used == clock:
            return False
        live = {(t, min(i + d, len(cells) - 1), j + w)
                for state, i, j in live
                for t, d, w in table.get((state, cells[i]), ())
                if 0 <= j + w < space}


def positions(table, word, start, clock, space, *, fresh=False, skip_last=False):
    # Enter with an actual remaining clock. Carry exits to the next position.
    incoming = {(start, 0, clock)}
    for cell in '<' + word + '>':
        moving = set()
        active = incoming
        for _ in range(clock):
            waiting = set()
            for state, pos, fuel in active:
                if state == YES:
                    return True
                if not fuel:
                    continue
                for t, d, w in table.get((state, cell), ()):
                    if not 0 <= pos+w < space and not (skip_last and t == YES):
                        continue
                    if d and cell != '>':
                        moving.add((t, pos+w, clock if fresh else fuel-1))
                    else:
                        waiting.add((t, pos+w, fuel-1))
            active = waiting
        if any(s == YES for s, _, _ in active):
            return True
        incoming = moving
    return False


def cases():
    # Stay or leave. Read a later bit before accepting, or hit the right marker.
    for a, b in product((0, 1, YES, NO), repeat=2):
        yield {(0, '<'): ((1, 0, 1), (0, 1, 0)),
               (1, '<'): ((0, 1, 0),),
               (0, '0'): ((1, 0, 0), (a, 1, 1)),
               (0, '1'): ((0, 1, 0), (b, 0, -1)),
               (1, '0'): ((b, 1, 0),), (1, '1'): ((a, 0, 0),),
               (0, '>'): ((1, 1, 0),), (1, '>'): ((b, 1, 0),)}


def check():
    total = positive = 0
    for table in cases():
        for n in range(6):
            for bits in product('01', repeat=n):
                word = ''.join(bits)
                for q in range(9):
                    for space in (1, 2, 3):
                        a = direct(table, word, 0, q, space)
                        assert a == positions(table, word, 0, q, space)
                        total += 1
                        positive += a
    assert positions({}, '10', YES, 0, 1)
    assert not positions({}, '', NO, 0, 1)
    read = {(0, '<'): ((0, 1, 0),), (0, '0'): ((YES, 1, 0),)}
    assert not direct(read, '0', 0, 1, 1)
    assert positions(read, '0', 0, 1, 1, fresh=True)
    assert positions(read, '0', 0, 2, 1) and positions(read, '01', 0, 2, 1)
    assert not positions(read, '1', 0, 2, 1)
    move = {(0, '<'): ((YES, 1, 1),)}
    assert not direct(move, '', 0, 1, 1)
    assert positions(move, '', 0, 1, 1, skip_last=True)
    clipped = {(0, '<'): ((0, 1, 0),),
               (0, '>'): ((1, 1, 0),), (1, '>'): ((YES, 1, 0),)}
    assert positions(clipped, '', 0, 3, 1)
    assert not positions(clipped, '', 0, 2, 1)
    print(f"{total} comparisons, {positive} positives, initial halt, mixed words, "
          "clipped marker and two faulty variants checked")


if __name__ == "__main__":
    check()
