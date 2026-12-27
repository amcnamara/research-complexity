"""Finite checks of the ordered-to-simultaneous transfer, hour eight."""
from itertools import product


def partitions(q):
    if q == 0:
        yield ()
        return
    for head in partitions(q - 1):
        for a in range(max(head, default=-1) + 2):
            yield head + (a,)


def verify():
    q = 4
    indices = range(q)
    arcs = [(j, i) for i in indices for j in range(i)]
    graphs = cases = comparisons = 0
    # Singletons, overlapping incidences, and repeated words in a group.
    for raw in [(1, 2, 4, 8), (3, 6, 12, 9), (3, 3, 6, 12)]:
        for flags in product([False, True], repeat=len(arcs)):
            parents = [set() for _ in indices]
            for (j, i), flag in zip(arcs, flags):
                if flag:
                    parents[i].add(j)
            past = []
            for i in indices:
                past.append({i}.union(*(past[j] for j in parents[i])))
            graphs += 1
            # The gates include parity, biased and nonlinear tests.
            traces = []
            for x in range(16):
                bits = []
                for i in indices:
                    a = (x & raw[i]).bit_count()
                    b = sum(bits[j] for j in parents[i])
                    bits.append([(a + b) % 2, int(a != b), int(a + b == 1),
                                 int(a == 0 or b == 1)][i])
                traces.append(sum(v << i for i, v in enumerate(bits)))
            for owner in partitions(q):
                groups = range(max(owner) + 1)
                own = [{i for i in indices if owner[i] == g} for g in groups]
                cones = [set().union(*(past[i] for i in s)) for s in own]
                expanded = [0 for _ in groups]
                for g in groups:
                    for i in cones[g]:
                        expanded[g] |= raw[i]
                    seen = {}
                    for x, transcript in enumerate(traces):
                        val = transcript & sum(1 << i for i in own[g])
                        assert seen.setdefault(x & expanded[g], val) == val
                for labels in product([False, True], repeat=len(groups)):
                    # Only marked groups actually touching a kept input matter.
                    valid = {g for g in groups if labels[g] and
                             all(not labels[owner[i]] for i in cones[g] - own[g])}
                    selected = observed = 0
                    for k in range(4):
                        bit = 1 << k
                        incident = {owner[i] for i in indices if raw[i] & bit}
                        if incident <= valid:
                            assert {g for g in valid if expanded[g] & bit} == incident
                            selected |= bit
                            for g in incident:
                                for i in own[g]:
                                    observed |= 1 << i
                    if not selected:
                        continue
                    cases += 1
                    seen = {}
                    for x, transcript in enumerate(traces):
                        key = (x & ~selected, transcript & observed)
                        assert seen.setdefault(key, transcript) == transcript
                        comparisons += 1
    print("networks, nonempty selections, table checks", graphs, cases, comparisons)


def controls():
    # Every earlier answer can matter on attainable histories. Nevertheless
    # each actual answer uses only two raw blocks, by cancellation.
    for width in range(2, 11):
        images = set()
        for x in product([0, 1], repeat=width):
            answers = []
            for i, xi in enumerate(x):
                answers.append(xi ^ (sum(answers) % 2))
                assert answers[-1] == xi ^ (x[i - 1] if i else 0)
            images.add(tuple(answers))
        assert len(images) == 2**width
    # 0 reads z, 1 copies 0, 2 computes y XOR answer 1.
    # Looking only at immediate predecessors permits marking 0 and 2.
    def chain(z, y):
        middle = z
        return z, middle, y ^ middle
    assert chain(0, 0)[2] != chain(1, 0)[2]
    # The invisible middle step cannot be erased from the dependency cone.
    # A dense broadcast reaches every last reader despite just two raw rounds.
    for width in (3, 5, 9):
        cones = [set(range(width)) | {width + j} for j in range(width)]
        for take in range(1 << width):
            eligible = [j for j in range(width)
                        if (width + j in cones[j] and
                            all(not (take >> i & 1) for i in cones[j] if i < width))]
            assert len(eligible) == (0 if take else width)
    print("cancellation, transitive predecessor and broadcast controls passed")


if __name__ == "__main__":
    verify()
    controls()
