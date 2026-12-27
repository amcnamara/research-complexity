"""Exhaustive stub-word test for short cycles, including loops and double edges."""

from collections import Counter, deque


def pairings(stubs):
    if not stubs:
        yield ()
        return
    a = min(stubs)
    for b in sorted(stubs - {a}):
        for tail in pairings(stubs - {a, b}):
            yield ((a, b),) + tail


def mates(edges):
    return {a: b for pair in edges for a, b in (pair, pair[::-1])}


def choice(stub, bit):
    return 3*(stub//3) + (stub + 1 + bit) % 3


def alternate(pairs, x, y, cap):
    todo = deque([(x, ())])
    seen = {x//3}
    while todo:
        current, seq = todo.popleft()
        if current//3 == y//3:
            return seq + (int(choice(current, 1) == y),)
        if len(seq) + 2 >= cap:
            continue
        for bit in range(2):
            via = choice(current, bit)
            if via in pairs and pairs[via]//3 not in seen:
                seen.add(pairs[via]//3)
                todo.append((pairs[via], seq + (bit,)))
    return None


def recover(remaining, words, high_first):
    pairs = remaining.copy()
    todo = dict(words)
    waits = 0
    while todo:
        for start in sorted(todo, reverse=high_first):
            word = todo[start]
            at = start
            for bit in word[:-1]:
                via = choice(at, bit)
                if via not in pairs:
                    waits += 1
                    break
                at = pairs[via]
            else:
                end = choice(at, word[-1])
                assert end != start and end not in todo and end not in pairs
                pairs[start], pairs[end] = end, start
                del todo[start]
                break
        else:
            raise AssertionError("no readable word")
    return pairs, waits


def test(cap, full, counts):
    rest = full.copy()
    words = {}
    while True:
        for x in sorted(rest):
            y = rest[x]
            if x > y:
                continue
            word = alternate(rest, x, y, cap)
            if word is None:
                continue
            assert 1 <= len(word) < cap
            words[x] = word
            del rest[x], rest[y]
            for high in (False, True):
                answer, waits = recover(rest, words, high)
                assert answer == full
                counts["prefixes by order"] += 1
                counts["blocked reads"] += waits
            break
        else:
            break
    counts["pairings"] += 1
    counts["pivots"] += len(words)


if __name__ == "__main__":
    for cap in (3, 4, 5):
        counts = Counter()
        for edges in pairings(set(range(12))):
            test(cap, mates(edges), counts)
        print("length threshold", cap, dict(counts))
