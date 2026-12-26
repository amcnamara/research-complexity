"""Exact split ledgers and modular slack checks for the explicit family."""
from collections import Counter
from blocks import cube, lift, link, optional, polynomial, pyramid, shrink, slack


def add(target, vector, scale=1):
    for u, w in vector.items():
        target[u] += scale*w


def collect(items):
    vector = Counter()
    for w, u in items:
        vector[u] += w
    return vector


def child(u, bit, value):
    assert all(key != bit for key, _ in u)
    return tuple(sorted(u + ((bit, value),)))


def split_expansion(vector):
    """Write a vanishing vector as parent minus children, over the integers."""
    moves, positive = Counter(), Counter()

    def reduce_term(u, a):
        for bit, val in u:
            if not val:
                parent = tuple(lit for lit in u if lit[0] != bit)
                moves[parent, bit] -= a
                reduce_term(parent, a)
                reduce_term(child(parent, bit, 1), -a)
                return
        positive[u] += a

    for u, a in vector.items():
        reduce_term(u, a)
    assert not any(positive.values())
    return {k: a for k, a in moves.items() if a}


def split(board, u, bit, a):
    """A negative multiplicity means merge. Check every prerequisite."""
    if a >= 0:
        assert board[u] >= a
    board[u] -= a
    for v in (0, 1):
        z = child(u, bit, v)
        board[z] += a
        assert board[z] >= 0


def refine(board, start, extension, count, undo=False):
    # Park all other leaves on the board. Undo restores them when required.
    steps = []
    for x, v in extension:
        steps.append((start, x))
        start = child(start, x, v)
    if undo:
        steps.reverse()
    for u, x in steps:
        split(board, u, x, -count if undo else count)


def replay_catalyst(n):
    sa = collect(lift(optional(n)))
    aux = collect(lift(slack(n)))
    delta = sa.copy()
    add(delta, aux, -1)
    delta[()] -= 1
    moves = split_expansion(delta)
    catalyst = Counter()
    for (u, x), a in moves.items():
        if a > 0:
            catalyst[u] += a
        else:
            for v in (0, 1):
                catalyst[child(u, x, v)] -= a
    # Use an actual lifted internal implication as the six-bit guard.
    guard = max((u for _, u in lift((1, p) for p in pyramid(n))), key=len)
    assert len(guard) == 6
    k = catalyst.total()
    board = +sa
    board[guard] += k
    for u, a in catalyst.items():
        refine(board, guard, u, a)
    for u, a in (+sa).items():
        refine(board, u, guard, a)
    for (u, x), a in moves.items():
        split(board, tuple(sorted(guard+u)), x, a)
    for u, a in catalyst.items():
        refine(board, guard, u, a, undo=True)
    assert board[guard] >= k+1 and min(board.values()) >= 0
    assert max(map(len, board)) <= 14
    print('guarded copy', n, 'catalyst', k, 'net gain', board[guard]-k)


def replay_batches(n):
    binary = collect(lift(shrink(n)))
    target = Counter({(): 1})
    delta = binary.copy()
    delta[()] -= 1
    moves = split_expansion(delta)
    # Recheck the signed expansion against the bare-clause vector.
    source = Counter()
    for (u, x), a in moves.items():
        source[u] += a
        for v in (0, 1):
            source[child(u, x, v)] -= a
    assert source == delta
    for r in (2, 3, 4, 5, 9, 17):
        board = Counter({u:a % r for u, a in binary.items()})
        batches = 0
        for (u, x), a in moves.items():
            a %= r
            if not a:
                continue
            # r copies of an entire nonterminal proof yield r empties
            # after all r-fold leftovers are deleted. Start at that boundary.
            board[()] += r
            batches += 1
            refine(board, (), u, r)
            split(board, u, x, a)
        for u, a in board.items():
            assert a >= target[u] and (a-target[u]) % r == 0
            board[u] -= ((a-target[u])//r)*r
        assert board == target
        print('terminal', n, 'modulus', r, 'batches', batches, 'of', len(moves))


def modular(n, r):
    """Direct all-nonnegative certificate before XOR. Do not expand 2^n copies."""
    old = [1]*(n+1)
    a = 1
    left, excess = [], []

    def emit(weight, u):
        if weight < 0:
            weight += r
            excess.append((1, u))
        if weight:
            left.append((weight, u))

    for i in range(n):
        bits = [f'x{i}_{j}' for j in range(2*n)]
        for sign, u in link(f'L{i}', old+[1]*n, bits+bits):
            emit(a*sign, u)
        if 2*a >= r:
            excess.append((n, ()))
            for x in bits:
                for sign, u in optional(n):
                    emit(sign*r, cube(u+((x, 1),)))
                for _, u in slack(n):
                    excess.append((1, cube(u+((x, 1),))))
        old = bits
        a = 2*a % r
    for sign, u in link('end', old, [1]*n):
        emit(a*sign, u)
    assert all(0 < w <= r and len(u) <= 5 for w, u in left)
    assert all(w > 0 and len(u) <= 5 for w, u in excess)
    diff = collect(left)
    add(diff, collect(shrink(n)), -1)
    assert all(w % r == 0 for w in diff.values())
    eq = left + [(-r*w, u) for w, u in excess]
    assert polynomial(eq) == {frozenset(): 1}
    if n == r == 2:
        assert polynomial(lift(eq)) == {frozenset(): 1}


if __name__ == '__main__':
    for n in (2, 3):
        replay_catalyst(n)
        replay_batches(n)
    for n in (2, 3, 4, 5):
        for r in range(2, 20):
            modular(n, r)
    print('72 compatible residue and slack identities')
