"""Finite read and copy controls. All inputs to the checks are prescribed."""
from itertools import combinations, permutations

from recode import bank, bitonic, odd_even, bits, check, encode, flip, order, reference, verifier


def parity(x, indices):
    return sum(x[i] for i in indices) & 1


def extend(message, windows):
    # Tiny systematic core. Each extra bit checks the other three in a nibble.
    x = message + [0]*(-len(message) % 4)
    core = x + [parity(x, (i ^ 1, i ^ 2, i ^ 3)) for i in range(len(x))]
    return core + [parity(core, w) for w in windows]


def valid(message, supplied, windows):
    n = len(message) + (-len(message) % 4)
    if len(supplied) != 2*n + len(windows) or supplied[:len(message)] != message:
        return False
    if any(supplied[len(message):n]):
        return False
    for start in range(0, n, 4):
        for i in range(start, start+4):
            if parity(supplied, [j for j in range(start, start+4) if i != j]+[n+i]):
                return False
    return all(parity(supplied, w) == supplied[2*n+j] for j, w in enumerate(windows))


def pack(word):
    return sum(x << i for i, x in enumerate(word))


def small():
    pairs = list(combinations(range(8), 2))
    windows = list(combinations(range(8), 3))
    extensions = [extend(bits(x, 4), pairs + windows) for x in range(16)]
    assert all(valid(bits(i, 4), z, pairs + windows) for i, z in enumerate(extensions))
    words = [pack(z[:8+len(pairs)]) for z in extensions]
    assert min(sum(z[:8]) for z in extensions[1:]) == 4
    # Agreement off an arbitrary edit set. The best edits are exactly the
    # sites where the candidate differs from both proposed parents.
    blocked = [((a ^ c) & (b ^ c)).bit_count() for a, b, c in permutations(words, 3)]
    projections = [pack([int(i in w) for i in range(8)]) for w in windows]
    blocked3 = [sum(all((p ^ z) & mask for p in (a, b, c)) for mask in projections)
                for a, b, c, z in permutations(words, 4)]
    assert min(blocked) > 0 and min(blocked3) >= 44
    print("triples/min edits", len(blocked), min(blocked),
          "quadruples/min missed windows", len(blocked3), min(blocked3), "of", len(windows))


def read(names, table):
    assert len(names) == len(table) == 16
    return [d for a in names for d in bits(a, 4)] + table + [table[a] for a in names]


def controls():
    # Each used name occurs once in each half. The table flip and permutation
    # change are both confined to group zero.
    names = [0, 4, 8, 12, 1, 5, 9, 13]*2
    swap = names.copy()
    swap[0], swap[4] = names[4], names[0]
    table = [0]*16
    other = flip(table, 0)
    parents = [read(names, table), read(names, other), read(swap, table)]
    true = read(swap, other)
    n = len(true)
    windows = list(combinations(range(2*n), 2))  # all pairs only at this finite size
    a, b, c = [extend(p, windows) for p in parents]
    bad = [i ^ j ^ k for i, j, k in zip(*parents, strict=True)]
    forged = [i ^ j ^ k for i, j, k in zip(a, b, c, strict=True)]
    assert all(f in (i, j, k) for f, i, j, k in zip(forged, a, b, c, strict=True))
    assert [i for i in range(n) if true[i] != bad[i]] == [80, 84]
    assert valid(bad, forged, windows)
    assert forged == extend(bad, windows)
    assert not valid(true, forged, windows)
    for j in range(n):
        altered = flip(true, j)
        assert not valid(altered, extend(true, windows), windows)
        assert valid(altered, extend(altered, windows), windows)
    for j in [0, n, 2*n-1, 2*n, len(forged)-1]:
        assert not valid(bad, flip(forged, j), windows)
    print("unguarded read", n, "public bits", len(forged), "additional bits",
          "false reports at rows", [0, 4], "old and fresh single changes", n)


def composed(schedule):
    t = bank(16, schedule)
    perm = order(t)
    circuit, _ = verifier(t, perm)
    names = [0, 4, 8, 12, 1, 5, 9, 13]*2
    x = [0, 1]*8
    baseline = encode(t, perm, reference(t, names, x))
    rows, labels = [], []
    for j in range(16):
        altered = names.copy()
        altered[j] ^= 1
        good = encode(t, perm, reference(t, altered, x))
        outdated = flip(baseline, 4*j)
        bad = flip(good, len(good)-16+j)
        rows.extend([good, outdated, bad])
        labels.extend([True, False, False])
    check(*circuit, rows, labels)
    # Representative windows in this control. The experiment only checks
    # how exact extension composes with the genuine longer histories.
    n = len(baseline)
    windows = [(i, i+n, (i+1) % n) for i in range(n)]
    base_ext = extend(baseline, windows)
    for v in rows:
        fresh = extend(v, windows)
        assert valid(v, fresh, windows)
        assert not valid(v, base_ext, windows)
        assert not valid(v, flip(fresh, -1), windows)
    print(schedule.__name__, "base bits", n, "supplied extension", len(base_ext),
          "valid", sum(labels), "stale and wrong", labels.count(False))


if __name__ == "__main__":
    small()
    controls()
    for route in (bitonic, odd_even):
        composed(route)
