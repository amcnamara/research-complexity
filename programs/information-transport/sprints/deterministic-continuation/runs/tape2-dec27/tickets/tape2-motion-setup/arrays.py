"""Trial geometry, held-zero detection and recovery without looking ahead."""
from collections import Counter
from itertools import product


def make(t, k, h, p):
    assert k % p == t % (k*h) == 0
    m = k//p
    right_to_left = []

    def emit(tag, count):
        assert count & (count-1) == 0
        for j in range(count, 0, -1):
            right_to_left.append((tag, j == 1, j == count))

    for _ in range(t//(k*h)):
        emit("guard", m*h)
        emit("wide", m*h)
        for _ in range(h):
            for tag in ("guard", "scratch", "guard", "data"):
                emit(tag, m)
    emit("guard", m)
    emit("scratch", m)
    tags = list(reversed(right_to_left))
    first, stop = 2*m, len(tags)
    slots = [x for x, item in enumerate(tags) if item[0] == "data"]
    assert slots[0] == first
    assert len(slots)*p == t and stop-first == 6*t//p
    assert len(tags) == 2*m+6*t//p
    assert all(slots[i*m] == first+4*m*i+2*m*h*(i//h) for i in range(t//k))
    last_data = -m
    last_space = -m
    for pos, (tag, start, end) in enumerate(tags):
        assert start == (pos == 0 or tags[pos-1][0] != tag)
        assert end == (pos+1 == stop or tags[pos+1][0] != tag)
        if tag == "data":
            assert pos-last_space >= m
            last_data = pos
        elif tag != "guard":
            assert pos-last_data >= m
            last_space = pos
    assert stop-last_data >= m
    return slots, stop


def exercise(word, trial, p, stats):
    # A trial is installed on an actual advance, never on a peek.
    history = []
    out = ""
    t = 0
    fields = []
    pending = ""
    ordinary = False
    has_one = False
    for i, letter in enumerate(word, 1):
        if ordinary:
            out += letter
        elif t == 0:
            out += letter
            if letter == "1":
                ordinary = True
            elif len(out) == min(trial):
                t = len(out)
                slots, stop = trial[t]
                head = slots[0]
                history.append((i, t))
        elif len(fields) == len(slots):
            # A further actual letter after an unsuccessful prediction.
            out = "0"*t + "".join(fields) + letter
            ordinary = True
            stats["overrun"] += 1
        else:
            pending += letter
            has_one |= letter == "1"
            if len(pending) == p:
                if len(fields)+1 == len(slots) and not has_one:
                    # The last bit is currently held. The consumed tape
                    # carries only zeros and is safe to dispose of.
                    assert not any("1" in x for x in fields)
                    pending = ""
                    fields = []
                    t *= 2
                    slots, stop = trial[t]
                    head = slots[0]
                    history.append((i, t))
                    stats["rebuild"] += 1
                else:
                    fields.append(pending)
                    pending = ""
                    dest = slots[len(fields)] if len(fields) < len(slots) else stop
                    assert dest > head
                    head = dest
                    if len(fields) == len(slots):
                        assert head-slots[0] == 6*t//p
        if not ordinary and t:
            assert "0"*t + "".join(fields) + pending == word[:i]
        else:
            assert out == word[:i]
    initial = len(word)-len(word.lstrip("0"))
    assert history == [(s, s) for s in sorted(trial) if s <= initial]
    if t and not ordinary:
        stats["held partial at marker"] += bool(pending)
        stats["fresh prediction at marker"] += not fields and not pending
    stats["words"] += 1


def main():
    geometries = 0
    for i in range(2, 12):
        for j in range(1, i+1):
            for g in range(i-j+1):
                for width in range(min(j, 4)+1):
                    make(2**i, 2**j, 2**g, 2**width)
                    geometries += 1
    stats = Counter()
    for p in (1, 2, 4):
        trial = {2**i: make(2**i, 4, 1 if i == 2 else 2, p) for i in range(2, 12)}
        for n in range(15):
            for word in product("01", repeat=n):
                exercise("".join(word), trial, p, stats)
        for i in range(2, 11):
            B = 2**i
            for first in range(0, B, max(1, B//16)):
                exercise("0"*(B+first)+"1"+"0"*(B-first-1), trial, p, stats)
            exercise("0"*(2*B-1)+"1", trial, p, stats)
            exercise("0"*(2*B), trial, p, stats)
    print("geometries", geometries)
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
