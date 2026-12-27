"""Finite check of block coverage and cut destinations. Run with python3 spread.py."""
from itertools import product
from random import Random

# Two direction states. Each cell has a fixed tag and a writable bit.
# A branch at ? can keep the direction and leave the bit unchanged.
def step(q, letter, cell, toss):
    tag, bit = cell
    consume = tag == "I" and letter != 2
    halt = tag == "!"
    change = tag == "W" and bit == 0
    choice = tag == "?"
    if tag == "R" or (choice and toss) or (tag == "I" and letter == 1):
        q = -q
    if tag == "W" and bit == 1:
        q = -q
    return q, (tag, bit | change), consume, halt, change, choice


def partition(length, origin, radius, width):
    def index(i):
        x = i - origin
        if abs(x) <= radius:
            return 0
        return (1 if x > 0 else -1) * (1 + (abs(x) - radius - 1) // width)

    labels = [index(i) for i in range(length)]
    blocks = {}
    for i, b in enumerate(labels):
        blocks.setdefault(b, []).append(i)
    return labels, blocks


def graph(tape, labels, blocks):
    adj = {b: {b - 1, b + 1} & blocks.keys() for b in blocks}
    for b, sites in blocks.items():
        for start, q, letter in product((sites[0], sites[-1]), (-1, 1), range(3)):
            i = start
            seen = set()
            while (q, i) not in seen:
                seen.add((q, i))
                q, _, take, stop, edit, branch = step(q, letter, tape[i], 0)
                if take or stop or edit or branch:
                    adj[b].add(labels[i])
                    break
                i += q
    assert max(map(len, adj.values())) <= 14
    jumps = 0
    for cut in range(min(blocks), max(blocks)):
        targets = {y for x in blocks for y in adj[x] if (x <= cut) != (y <= cut)}
        assert len(targets) <= 14
    dist = {0: 0}
    todo = [0]
    for x in todo:
        for y in adj[x]:
            jumps += abs(y - x) > 1
            if y not in dist:
                dist[y] = dist[x] + 1
                todo.append(y)
    return dist, jumps


def trial(tape, origin, q, word, tosses):
    cells = list(tape)
    events = []
    cursor = choices = 0
    i = origin
    for _ in range(400):
        letter = word[cursor] if cursor < len(word) else 2
        q, cells[i], take, stop, change, branch = step(q, letter, cells[i], tosses[choices % len(tosses)])
        if take or stop or change or branch:
            events.append((i, change or branch, take))
        if stop:
            break
        choices += branch
        cursor += take
        i += q
    return events


def check():
    rng = Random(101544)
    checks = jumps = returns = joint = 0
    for _ in range(40):
        tags = ["!"] + rng.choices("...IWR?", weights=(5, 5, 5, 2, 2, 1, 2), k=125) + ["!"]
        tape = [(tag, 0) for tag in tags]
        origin = 63
        radius = rng.randrange(5)
        scales = []
        for width in (1, 2, 4, 8):
            labels, blocks = partition(len(tape), origin, radius, width)
            dist, count = graph(tape, labels, blocks)
            jumps += count
            scales.append((labels, dist, 8 // width))
        for q, word, toss in product((-1, 1), product(range(2), repeat=3), product(range(2), repeat=3)):
            events = trial(tape, origin, q, word, toss)
            paid = [i for i, mark, _ in events if mark]
            returns += len(paid) > len(set(paid))
            cheap = []
            listed = set()
            for labels, dist, cap in scales:
                used = {0}
                consumed = 0
                for i, mark, take in events:
                    if mark:
                        used.add(labels[i])
                    consumed += take
                    bound = 2 * (len(used) - 1 + consumed + 1)
                    assert dist[labels[i]] <= bound
                    checks += 1
                cheap.append(len(used) - 1 <= cap)
                listed.update(i for i, b in enumerate(labels) if dist.get(b, 10**6) <= 2 * (len(word) + cap + 1))
            if any(cheap):
                assert all(i in listed for i, _, _ in events)
                joint += not all(cheap)
    assert min(returns, jumps, joint) > 0
    print(checks, "event checks,", jumps, "long edges,", returns,
          "traces revisiting paid sites,", joint, "traces cheap on only some scales")


if __name__ == "__main__":
    check()
