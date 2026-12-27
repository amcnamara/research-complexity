"""Compare token traces and charge locations. The oracle bits are arbitrary."""
from itertools import chain, permutations, product


def emit(keys, g, size, tail, move):
    block = len(keys)//g
    source = [list() for _ in range(g)]
    left = list(range(size))
    name = size
    for k, key in enumerate(keys):
        lane, j = divmod(k, block)
        bridge = j == block-1 and lane+1 < g
        width = tail if bridge else size
        right = list(range(name, name+width))
        name += width
        # Each token is serialized identically in the two traversals.
        first = lane - int(move and lane > 0 and j == 0)
        source[first].append(("open", k))
        source[first].extend(("var", i) for i in left)
        source[lane].append(("key", key))
        source[lane].extend(("var", i) for i in right)
        source[lane].append(("close", k))
        left = right
    return source


def charges(parts):
    names = [{n for tag,n in sweep if tag == "var"} for sweep in parts]
    pending = 0
    for j, part in enumerate(parts[:-1]):
        for k, _ in part:
            if k == "var":
                pending += 1
            if k == "close":
                pending = 0
        live = set.union(*names[:j+1]) & set.union(*names[j+1:])
        yield len(live), pending


def traces():
    count = 0
    for g, block in [(2, 2), (3, 2), (3, 3)]:
        for keys in product(range(2), repeat=g*block):
            for size in range(1, 6):
                for tail in range(1, size+1):
                    x, y = [emit(keys,g,size,tail,b) for b in (False,True)]
                    assert list(chain.from_iterable(x)) == list(chain.from_iterable(y))
                    assert list(charges(x)) == [(tail,0)]*(g-1)
                    assert list(charges(y)) == [(0,tail)]*(g-1)
                    count += 1
    return count


def splice():
    # Chronological probe times in abstract path order. A turn must
    # avoid the closed ranges between successive selected times.
    tests = 0
    for n in range(2, 8):
        for times in permutations(range(n)):
            for c in range(1,n):
                assert any(min(i,j) < c <= max(i,j) for i,j in zip(times,times[1:]))
                for backwards in (True,False):
                    left = [(n-1-i if backwards else i) < c for i in times]
                    true_cut = n-c if backwards else c
                    assert left == [(i >= true_cut if backwards else i < true_cut) for i in times]
                    assert any(i != j for i,j in zip(left,left[1:]))
                    tests += 1
    return tests


if __name__ == "__main__":
    print("trace pairs", traces(), "directed cuts", splice())
