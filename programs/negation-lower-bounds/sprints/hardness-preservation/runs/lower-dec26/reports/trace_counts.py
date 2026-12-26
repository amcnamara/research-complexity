"""Small structural replay of root monomials and shared-gate counts."""
from itertools import combinations

# Four overlapping blocks on six bits, all zero on the empty input.
BLOCKS = (0b000011, 0b000110, 0b001100, 0b110000)
CHOICES = (3, 5, 6, 7)  # nonzero terms of ternary majority
NAMES = 6


def diagrams(n, gates=()):
    if len(gates) < n:
        for children in combinations(range(4+len(gates)), 3):
            yield from diagrams(n, gates+(children,))
        return
    uses = [0]*(4+n)
    for children in gates:
        for v in children:
            uses[v] += 1
    if all(1 <= u <= 2 for u in uses[4:-1]):
        yield gates, uses


def support(gates):
    # Compute coefficients directly by differences on the Boolean cube.
    values = []
    for x in range(1 << NAMES):
        state = [bool(x & s) for s in BLOCKS]
        for children in gates:
            state.append(sum(state[c] for c in children) >= 2)
        values.append(int(state[-1]))
    for bit in range(NAMES):
        for x in range(1 << NAMES):
            if x >> bit & 1:
                values[x] -= values[x ^ (1 << bit)]
    return {x for x, v in enumerate(values) if v}


def traces(gates, uses):
    shared = [0]*4
    for v, children in enumerate(gates, 4):
        shared.append(1+max(shared[c] for c in children) if uses[v] == 2 else 0)
    bound = max(shared)
    parents = [0]*len(uses)
    root = len(uses)-1

    def visit(v, size, low, depths, terminals):
        if v == 3:
            incoming = sum(parents[:4])
            assert low <= incoming
            assert all(depths.count(j) <= incoming for j in set(depths))
            assert size <= (bound+1)*incoming
            yield size, incoming, terminals
        elif v < root and not parents[v]:
            yield from visit(v-1, size, low, depths, terminals)
        else:
            # The depth is measured from children upwards for this check.
            # Any run of two-parent gates is also such a run in the full DAG.
            twice = parents[v] == 2
            extra = [shared[v]] if twice else []
            for mask in CHOICES:
                chosen = [a for j, a in enumerate(gates[v-4]) if mask >> j & 1]
                tx = terminals
                for a in chosen:
                    parents[a] += 1
                    if a < 4:
                        tx |= 1 << a
                yield from visit(v-1, size+1, low+int(not twice), depths+extra, tx)
                for a in chosen:
                    parents[a] -= 1

    yield from visit(root, 0, 0, [], 0)


def main():
    networks = paths = coefficients = 0
    for n in range(1, 5):
        for gates, uses in diagrams(n):
            networks += 1
            read = max(sum(uses[i] for i, block in enumerate(BLOCKS) if block >> bit & 1)
                       for bit in range(NAMES))
            candidates = set()
            for size, incoming, terms in traces(gates, uses):
                paths += 1
                candidates.add((incoming, terms))
            for x in support(gates):
                coefficients += 1
                meets = sum(1 << i for i, s in enumerate(BLOCKS) if x & s)
                assert any(terms & meets == terms and incoming <= read*x.bit_count()
                           and all(any(terms >> i & 1 and s >> bit & 1
                                       for i, s in enumerate(BLOCKS))
                                   for bit in range(NAMES) if x >> bit & 1)
                           for incoming, terms in candidates)
    print("diagrams, traces, nonzero coefficients", networks, paths, coefficients)


if __name__ == "__main__":
    main()
