"""Finite checks of the two later visit interfaces in return.md."""
from itertools import product
from collections import defaultdict


def tile(width, cheap, size):
    if cheap:
        first, last = min(cheap), max(cheap)
        # Sites numbered from zero, edge i has i sites to its left.
        middle = range(first, last)
        ranges = [(0, max(0, first-1)), (min(last+1, width), width)]
    else:
        middle = range(0)
        ranges = [(0, width)]
    blocks = []
    for left, end in ranges:
        for a in range(left, end-size+1, size):
            blocks.append((a, a+size))
    return middle, blocks


def bounds():
    cases = blocks = empty = 0
    for width in range(1, 13):
        for mask in range(1 << (width+1)):
            cheap = {i for i in range(width+1) if (mask >> i) & 1}
            for size in (2, 3, 4):
                mid, parts = tile(width, cheap, size)
                if mid:
                    assert mid.start in cheap and mid.stop in cheap
                else:
                    empty += 1
                occupied = set(mid)
                for a, b in parts:
                    assert 0 <= a < b <= width and b-a == size
                    assert not cheap.intersection(range(a, b+1))
                    assert not occupied.intersection(range(a, b))
                    occupied.update(range(a, b))
                assert width-len(occupied) <= 2*size
                cases += 1
                blocks += len(parts)
    print("geometries", cases, "empty middles", empty, "full blocks", blocks)


def reachable(word, entrance, held, state):
    """A local transition graph with no edits. Enumerate exits even with cycles."""
    todo = [(len(word)-1 if entrance else 0, state)]
    seen, answer = set(), set()
    while todo:
        i, r = todo.pop()
        if i < 0 or i >= len(word):
            answer.add((int(i >= len(word)), r))
        elif (i, r) not in seen:
            seen.add((i, r))
            a = word[i]
            todo.append((i + (1 if (r + held) % 2 else -1), (r+a) % 3))
            if a == 1:
                todo.append((i, (r+1) % 3))
            if r == held:
                todo.append((i-(1 if (r + held) % 2 else -1), r))
    return frozenset(answer)


def relation(word):
    return tuple(reachable(word, side, x, r)
                 for side, x, r in product(range(2), range(3), range(3)))


def passages():
    # Equal relations imply identical behavior inside arbitrary fixed
    # contexts. Re-entry can occur any number of times.
    classes = defaultdict(list)
    for data in product(range(2), repeat=8):
        classes[relation(data)].append(data)
    contexts = list(product(((), (0,), (1,), (0, 1)), repeat=2))
    cases = 0
    for group in classes.values():
        if len(group) < 2:
            continue
        for before, after in contexts:
            model = relation(before + group[0] + after)
            for other in group[1:]:
                assert model == relation(before + other + after)
                cases += 1
    assert cases
    print("relations", len(classes), "distinct donor tests", cases)



def interrupted():
    """Sparse observations inside an erasing sweep, including zero-step entries.

    Observe only. The machine makes a round trip on three sites and then
    sweeps across, holding on a clear except at site two, which clears on departure.
    """
    width = 10
    paths = defaultdict(list)
    inside = landing = 0

    def simple(data):
        return sum(u != v for u, v in zip(data, data[1:])) <= 2

    for word in product(range(2), repeat=width):
        if simple(word):
            continue
        trace = [(-1, "start", 0, word)]
        for x, state in [(0, "out"), (1, "out"), (2, "turn"), (1, "back"),
                         (0, "back"), (-1, "again"), (0, "erase")]:
            trace.append((x, state, 0, word))
        data = list(word)
        parity = 0
        for x in range(width):
            if data[x]:
                data[x] = 0
                parity ^= 1
                if x != 2:
                    trace.append((x, "advance", parity, tuple(data)))
            trace.append((x+1, "erase", parity, tuple(data)))
        end = next(i for i, z in enumerate(trace) if simple(z[3]))
        counts = [0]*(width+1)
        for a, b in zip(trace, trace[1:end+1]):
            if a[0] != b[0]:
                counts[max(a[0], b[0])] += 1
        cheap = {i for i, count in enumerate(counts) if count < 2}
        mid, _ = tile(width, cheap, 2)
        if trace[end][0] not in mid:
            continue
        i = next(i for i, z in enumerate(trace) if z[0] in mid)
        assert all(z[0] in mid for z in trace[i:end+1])
        key = (mid.start, mid.stop, trace[i][:3], trace[end],
               word[:mid.start], word[mid.stop:])
        paths[key].append((trace, i, end))
        inside += 1
        landing += i == end

    swaps = duration = 0
    for group in paths.values():
        for ref, i, stop in group:
            for donor, j, handoff in group:
                if ref is donor:
                    continue
                assert ref[i][:3] == donor[j][:3]
                assert ref[stop] == donor[handoff]
                start = ref[i][0]
                assert ref[i][3][:start] == donor[j][3][:start]
                assert ref[stop+1:] == donor[handoff+1:]
                duration += stop-i != handoff-j
                swaps += 1
    assert landing and swaps and duration
    print("sparse fragments", inside, "entry stops", landing, "swaps", swaps,
          "unequal durations", duration)


if __name__ == "__main__":
    bounds()
    passages()
    interrupted()
