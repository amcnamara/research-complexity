"""Trial changes with one training window, raw fallbacks and a prospective end."""
import runpy
from pathlib import Path
from random import Random

# Reuse the published affine cells and simultaneous-equation check.
helpers = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'tape2-layout' / 'predict.py'))
model, raw, histogram, replay = (helpers[name] for name in ('model', 'RAW', 'histogram', 'replay'))


def train(bits, start, choice):
    keys = [choice.lookup(start+i) for i in range(len(choice.cells))]
    assert sorted(keys) == list(range(len(keys)))
    seed = [0]*len(keys)
    for i, key in enumerate(keys):
        seed[key] = bits[start+i]
    return tuple(seed)


def phase(bits, s, models, log):
    start, stop = 1 << (s-1), (1 << s)-2
    train_size = max(len(x.cells) for x in models)
    assert start+train_size < stop

    def literal(left, right):
        log.extend((i, i+1, raw, bits[i:i+1]) for i in range(left, right))

    literal(start, start+train_size)
    cursor = start+train_size
    mismatches = 0
    for choice in models:
        if cursor >= stop:
            break
        seed = train(bits, start, choice)
        left = cursor
        while cursor < stop and bits[cursor] == seed[choice.lookup(cursor)]:
            cursor += 1
        if cursor > left:
            log.append((left, cursor, choice, seed))
        if cursor == stop:
            break
        mismatches += 1
        literal(cursor, cursor+1)
        cursor += 1
    raw_tail = stop-cursor
    literal(cursor, stop+1)
    prefix = replay(log)
    assert prefix == bits[:stop+1]
    for target in models:
        seed = train(prefix, 0, target)
        counts = histogram(s, log, target)
        checked = all(row[1-seed[key]] == 0 for key, row in enumerate(counts))
        oracle = all(seed[target.lookup(i)] == b for i, b in enumerate(prefix))
        assert checked == oracle
        assert sum(map(sum, counts)) == len(prefix)
    literal(stop+1, stop+2)
    assert replay(log) == bits[:stop+2]
    return mismatches, raw_tail


def tests():
    rng = Random(68147)
    models = [
        model(0, [(1,)], [1]),
        model(1, [(9,), (5,)], [0, 1]),
        model(0, [(5, 10)], [1]),
        model(1, [(37, 14), (9, 18)], [1, 3]),
    ]
    phases = trials = tails = fits = 0
    for target in [None] + models:
        for _ in range(20):
            if target is None:
                bits = tuple(rng.randrange(2) for _ in range(128))
            else:
                seed = tuple(rng.randrange(2) for _ in target.cells)
                bits = tuple(seed[target.lookup(i)] for i in range(128))
            for final in (0, 1):
                word = bits[:-1]+(final,)
                log = [(i, i+1, raw, word[i:i+1]) for i in range(16)]
                for s in range(5, 8):
                    failed, tail = phase(word, s, models, log)
                    if target is not None:
                        assert not tail and failed <= models.index(target)
                    phases += 1
                    trials += failed
                    tails += bool(tail)
                if target is not None:
                    assert train(replay(log), 0, target) == seed
                    fits += 1
    assert tails and trials
    print('phases, mismatches, raw tails, fitted endings', phases, trials, tails, fits)


def noisy():
    """All pairs of errors before the free block, including clustered errors."""
    from itertools import combinations, product
    target = model(0, [(5, 10)], [1])
    seed = (1, 0, 1, 1)
    bits = tuple(seed[target.lookup(i)] for i in range(32))
    total = same = 0
    for damaged in combinations(range(28), 2):
        prefix = tuple(bits[i] ^ int(i in damaged) for i in range(28))
        samples = [train(prefix, i, target) for i in range(0, 20, 4)]
        recovered = tuple(int(sum(column) > 2) for column in zip(*samples))
        assert recovered == seed
        log = []
        start = 0
        for stop in damaged:
            if start < stop:
                log.append((start, stop, target, recovered))
            log.append((stop, stop+1, raw, prefix[stop:stop+1]))
            start = stop+1
        if start < 28:
            log.append((start, 28, target, recovered))
        counts = histogram(5, log, target)
        assert sum(row[1-recovered[c]] for c, row in enumerate(counts)) == 2
        same += target.lookup(damaged[0]) == target.lookup(damaged[1])
        for extension in product((0, 1), repeat=4):
            assert replay(log) + extension == prefix + extension
            total += 1
    print('noisy endings, same-cell error pairs', total, same)


if __name__ == '__main__':
    tests()
    noisy()
