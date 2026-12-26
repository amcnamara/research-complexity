"""Literal scalar construction and finite controls. Run as described in mask.md."""

from functools import lru_cache
from itertools import combinations, islice, permutations

from check_shared_negations_on_matching_products import pack
from nullity import Dual, GateList, Packed, all_of, any_of, graph_levels, interval, level
from optimal_shared_inversions_for_matching_by_forest_parity import compile_optimal_matching


def recover(c, cuts, slots):
    """Use all binary prefixes so the actual NOT inputs encode the numeric rank."""
    bits = (slots-1).bit_length()
    flags = [c.one]
    for depth in range(bits):
        prev = c.zero
        for index, flag in enumerate(flags):
            middle = (2*index + 1) << (bits-depth-1)
            if middle < slots:
                prev = c.either(prev, c.both(flag, cuts[2*middle]))
        neg = c.gate(1, (prev,))
        flags = [c.both(parent, side) for parent in flags for side in (neg, prev)]
    return any_of(c, (c.both(flags[i], cuts[2*i+1]) for i in range(slots)))


def scalar(c, n, x, z, query):
    """query takes the gate basis, flattened incidence wires and mask wires."""
    L = (n-1)**2 + len(z)
    slots = (L+1)//2
    bypass = query(c, [c.zero]*len(x), z)
    cuts = [c.one]
    for j in range(1, 2*slots):
        fixed = level(c, n, x, z, j)
        above = fixed.count[j+1]
        if j % 2:
            two = interval(c, n, x, z, j, min(j+1, L))
            yes = query(c, [y for y, _ in fixed.word], z)
            hit = c.both(two, c.either(above, yes))
            result = c.either(hit, c.both(cuts[j-1], bypass))
        else:
            no = query(Dual(c), [v for _, v in fixed.word], fixed.neg_mask)
            one = c.both(fixed.count[j], fixed.feasible)
            result = c.either(above, c.both(one, no))
        cuts.append(result)
    return recover(c, cuts, slots), cuts


def coded_query(n, k, extra):
    """Equal-weight address codes. Optionally add one free bypass bit."""
    length = k-int(extra)
    codes = list(islice(combinations(range(length), length//2), n*n))
    assert len(codes) == n*n

    def build(c, word, mask):
        terms = [c.both(bit, all_of(c, (mask[i] for i in code)))
                 for bit, code in zip(word, codes, strict=True)]
        return any_of(c, terms + ([mask[-1]] if extra else []))

    return build, [sum(1 << i for i in code) for code in codes]


@lru_cache(None)
def data(n):
    """Use the original fixed matcher on yes inputs, and zero on no inputs."""
    levels, feasible = graph_levels(n)
    if n < 4:
        rows = list(range(1 << (n*n)))
    else:
        examples = {4415}
        for group in levels:
            for part in (group & feasible, group & ~feasible):
                if part:
                    examples.add((part & -part).bit_length()-1)
        for p in permutations(range(n)):
            examples.add(sum(1 << (n*i+j) for i, j in enumerate(p)))
        rows = sorted(examples)
    program = compile_optimal_matching(n)
    v = program.circuit.evaluate(pack(rows, n*n), (1 << len(rows))-1)
    results = []
    for i, x in enumerate(rows):
        d, = [j for j, g in enumerate(levels) if g >> x & 1]
        p = feasible >> x & 1
        w = sum((v[u] >> i & 1) << e for e, u in enumerate(program.incidence)) if p else 0
        assert w.bit_count() == n*p and not (w & ~x)
        results.append((x, d, p, w))
    return results


def verify(n, k, extra=False):
    query, codes = coded_query(n, k, extra)
    rows, scores = [], []
    for x, d, p, w in data(n):
        for z in range(1 << k):
            rows.append(x | z << (n*n))
            bypass = int(extra and z >> (k-1))
            hit = int(any(code & z == code and w >> i & 1 for i, code in enumerate(codes)))
            answer = bypass | hit
            target = max(0, d+z.bit_count()+p-1)
            guarded = answer & p
            score = target - ((target - guarded) % 2)
            assert score >= 0
            scores.append(score - guarded + answer)
    packed = pack(rows, n*n+k)
    c = Packed(len(rows))
    out, cuts = scalar(c, n, packed[:n*n], packed[n*n:], query)
    assert len(c.not_inputs) == (((n-1)**2 + k - 1)//2).bit_length()
    for j, cut in enumerate(cuts):
        assert cut == sum((score >= j) << i for i, score in enumerate(scores))
    for i, score in enumerate(scores):
        r = sum((v >> i & 1) << j for j, v in enumerate(reversed(c.not_inputs)))
        assert 2*r + (out >> i & 1) == score

    net = GateList(n*n+k)
    wire, _ = scalar(net, n, list(range(n*n)), list(range(n*n, n*n+k)), query)
    assert len(net.inversions) == len(c.not_inputs)
    # Check flat storage on a dispersed sample as well as the full gate replay.
    sample = [(137*i) % len(rows) for i in range(256)]
    values = net.evaluate(pack([rows[i] for i in sample], n*n+k), (1 << len(sample))-1)
    assert values[wire] == sum((scores[i] & 1) << j for j, i in enumerate(sample))
    for j, inv in enumerate(reversed(net.inversions)):
        assert values[net.left[inv-net.inputs]] == sum(
            ((scores[i] >> (j+1)) & 1) << t for t, i in enumerate(sample))
    print(f"n={n} k={k} bypass={extra} rows={len(rows)} "
          f"NOTs={len(net.inversions)} total gates={len(net.ops)-2}")


if __name__ == "__main__":
    verify(2, 4)
    verify(3, 5)
    verify(3, 6, True)
    verify(4, 6)
    verify(4, 7, True)
    verify(4, 8, True)
