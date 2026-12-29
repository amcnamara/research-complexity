"""Verify positive row recovery, gap vetoes, switched supports and compensation."""
from itertools import product, permutations


def bits(n):
    return product((0, 1), repeat=n)


def partition(n, selected):
    ids = []
    for k in range(n + 1):
        start = k and (selected[k] or selected[k - 1])
        ids.append(ids[-1] + int(start) if ids else 0)
    return ids


def guards():
    count = 0
    for n in range(6):
        for keep in bits(n + 1):
            idx = partition(n, keep)
            assert max(idx) <= 2 * sum(keep)
            for c in bits(n):
                k = sum(c)
                for data in range(4):
                    actual = idx[k] + data
                    for guess in range(idx[-1] + 4):
                        veto = actual >= guess + 1
                        upper = actual >= guess
                        decoded = []
                        for q in range(n + 1):
                            j = guess - idx[q]
                            if keep[q] and 0 <= j <= 3 and idx[k] >= idx[q] and data >= j:
                                neg = [k - bit >= q for bit in c]
                                decoded.append((q, j, neg))
                        if actual == guess:
                            assert decoded == ([(k, data, [not b for b in c])] if keep[k] else [])
                        hit = (veto or (upper and bool(decoded))) and not veto
                        assert hit == bool(keep[k] and actual == guess)
                        count += 1
    return count


def switched():
    # Switch three independent guards across two tests with unrelated permutations.
    count = 0
    permutations3 = list(permutations(range(3)))
    for perm in product(permutations3, repeat=2):
        for z in bits(9):
            for block in range(2):
                outputs = []
                padding = []
                used = [0] * len(z)
                for slot in range(3):
                    pair = (perm[block][slot], 3 + 3 * block + slot)
                    mask = [z[i] if i in pair else 0 for i in range(len(z))]
                    y = int(all(z[i] for i in pair))
                    a = sum(mask)
                    # On a slice simulate the complement of a masked AND.
                    guards_on = []
                    for k in range(len(z) + 1):
                        complement = any(a - mask[i] >= k for i in pair)
                        guards_on.append(a > k or (a >= k and complement))
                    assert sum(guards_on) == a + 1 - y
                    outputs.append(y)
                    padding.append(sum(guards_on))
                    for i in pair:
                        used[i] += 1
                assert max(used) == 1
                outside = sum(x for x, u in zip(z, used) if not u)
                assert sum(outputs) + sum(padding) + outside == sum(z) + 3
                count += 1
    return count


if __name__ == "__main__":
    print("control cells", guards(), "permuted supports", switched())
