"""Small controls for local visits and alleged blank-machine histories."""

from dataclasses import dataclass, replace
from itertools import product


@dataclass(frozen=True)
class Arrival:
    time: int
    direction: int
    first: str
    buffer: int
    parser: str


def advance(visit, symbol, position, m):
    """A toy out-and-back. The far turn splits a variable token."""
    d = visit.direction
    first, buffer, parser = visit.first, visit.buffer, visit.parser
    if position == 0 and d == -1:
        return None
    if position == m+1:
        assert symbol == ">" and d == 1
        d, parser = -1, "X"
    elif position > 0:
        if position == 1:
            if d == 1:
                first = symbol
            elif symbol != first:
                raise ValueError("forged reread")
        if d == -1 and parser == "X":
            assert buffer in (0, 1)
            parser = "X0"
    return Arrival(visit.time + 1, d, first, buffer, parser)


def crossing_lists(bits):
    m = len(bits)
    data = "<" + bits + ">"
    cuts = [[] for _ in range(m+1)]
    here, config = 0, Arrival(0, 1, "", 1, "")
    while True:
        edge = advance(config, data[here], here, m)
        if edge is None:
            return cuts
        after = here + edge.direction
        cuts[min(here, after)].append(edge)
        config, here = edge, after


def local_visits(bits, cuts):
    m = len(bits)
    cells = "<" + bits + ">"
    if len(cuts) != m+1 or any(len(c) != 2 for c in cuts):
        return False
    for position, symbol in enumerate(cells):
        left = cuts[position-1] if position else []
        right = cuts[position] if position < len(cells)-1 else []
        incoming = [v for v in left if v.direction == 1] + [
            v for v in right if v.direction == -1]
        outward = [v for v in left if v.direction == -1] + [
            v for v in right if v.direction == 1]
        if position == 0:
            incoming.append(Arrival(0, 1, "", 1, ""))
        ordered = sorted(incoming + outward, key=lambda v: v.time)
        for j in range(0, len(ordered), 2):
            entry = ordered[j]
            if entry not in incoming:
                return False
            try:
                result = advance(entry, symbol, position, m)
            except (AssertionError, ValueError):
                return False
            if j+1 == len(ordered):
                if position != 0 or result is not None or entry.time != 2*(m+1):
                    return False
            elif ordered[j+1] not in outward or result != ordered[j+1]:
                return False
    return True


def sweeps():
    count = corrupt = 0
    for m in range(7):
        for word in product("01", repeat=m):
            bits = "".join(word)
            cuts = crossing_lists(bits)
            assert local_visits(bits, cuts)
            count += 1
            for slot in range(m+1):
                for index in (0, 1):
                    old = cuts[slot][index]
                    for change in (dict(buffer=0), dict(parser="bad"), dict(time=old.time+1)):
                        cuts[slot][index] = replace(old, **change)
                        assert not local_visits(bits, cuts)
                        corrupt += 1
                    cuts[slot][index] = old
            if m:
                assert not local_visits(str(1-int(bits[0]))+bits[1:], cuts)
    return count, corrupt


# Header and cell blocks both have four bits. Blank is zero. Each joint
# step writes the same chosen bit on both tapes and moves both heads right.
# State 0 may either continue or enter state 1, which halts accepting.
def history(choices):
    t = len(choices)
    blocks = []
    for i in range(t+1):
        blocks.append((int(i == t), choices[i] if i < t else 0, int(i+1 == t), 0))
        for j in range(t+1):
            v = choices[j] if j < i else 0
            blocks.append((v, v, int(j == i), int(j == i)))
    return tuple(bit for b in blocks for bit in b)


def verify(bits, starts_accepting=False):
    """Only verify the supplied trace by addressing its original blocks."""
    if any(v not in (0, 1) for v in bits):
        return False
    t = 0
    while 4*(t+1)*(t+2) < len(bits):
        t += 1
    if len(bits) != 4*(t+1)*(t+2):
        return False

    def read(i, j):
        start = 4*(i*(t+2)+j)
        return bits[start:start+4]

    if read(0, 0)[0] != starts_accepting:
        return False
    for i in range(t+1):
        state, write, enter, extra = read(i, 0)
        if extra or state != (i == t):
            return False
        if state and (write or enter):
            return False
        if not state and read(i+1, 0)[0] != enter:
            return False
        for tape in (0, 1):
            if sum(read(i, j+1)[2+tape] for j in range(t+1)) != 1:
                return False
            for j in range(t+1):
                cell = read(i, j+1)
                head = cell[2+tape]
                if i == 0 and (cell[tape] or head != (j == 0)):
                    return False
                if i == t:
                    continue
                if read(i+1, j+1)[tape] != (write if head else cell[tape]):
                    return False
                if head and (j == t or not read(i+1, j+2)[2+tape]):
                    return False
    return True


def histories():
    count = corrupt = 0
    for t in range(6):
        for choices in product((0, 1), repeat=t):
            bits = history(choices)
            assert verify(bits, starts_accepting=t == 0)
            assert not verify(bits, starts_accepting=t != 0)
            assert not verify(bits[:-1], starts_accepting=t == 0)
            count += 1
            for i in range(len(bits)):
                changed = bits[:i] + (1-bits[i],) + bits[i+1:]
                assert not verify(changed, starts_accepting=t == 0)
                corrupt += 1
    return count, corrupt


def long_history():
    t = 257
    bits = history(tuple(i % 2 for i in range(t)))
    assert len(bits) == 4 * (t+1) * (t+2)
    assert len(bits) > 500 * (len(bits)+1).bit_length()**2
    assert verify(bits)
    # The next-to-last cell of the final row has just been written.
    # The two tapes cannot mix the writes of two different choices.
    changed = bits[:-7] + (1-bits[-7],) + bits[-6:]
    assert not verify(changed)
    return len(bits)


if __name__ == "__main__":
    print("two sweeps and rejected stamp/parser/buffer changes", sweeps())
    print("joint histories and rejected single-bit changes", histories())
    print("long history length and mixed write check", long_history())
