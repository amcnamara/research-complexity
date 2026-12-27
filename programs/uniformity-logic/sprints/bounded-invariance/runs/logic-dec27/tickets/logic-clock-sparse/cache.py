"""Test fixed lookahead without letting the finite controller see positions."""
from itertools import product


def controller(k, pending, scanned, request):
    read = tuple((a+b)[0] for a, b in zip(pending, scanned))
    i, j = (int(t and symbol != ">") for t, symbol in zip(request, read))
    a, b = map(len, pending)
    if i == j:
        move = i, j
    elif i:
        move = (1, 1) if b < k else (int(a == 0), 0)
    else:
        move = (1, 1) if a < k else (0, int(b == 0))
    # Enqueue the old scanned symbol only on a requested physical move.
    buffers = tuple((u + v*p)[r:] for u, v, p, r in zip(pending, scanned, move, (i, j)))
    assert all(len(u) <= k for u in buffers)
    return read, buffers, move


def run(word, k, depth, counts):
    tape = "<"+word+">"
    end = len(word)+1

    def observe(pos):
        return tuple(tape[p] for p in pos)

    def advance(pos, move):
        return tuple(min(p+i, end) for p, i in zip(pos, move))

    def visit(old, physical, pending, left, vpeak, ppeak):
        vpeak = max(vpeak, abs(old[0]-old[1]))
        ppeak = max(ppeak, abs(physical[0]-physical[1]))
        assert ppeak == max(0, vpeak-k)
        counts[0] += 1
        if not left:
            return
        for request in product((0, 1), repeat=2):
            read, buf, move = controller(k, pending, observe(physical), request)
            assert read == observe(old)
            v, p = advance(old, request), advance(physical, move)
            for i in range(2):
                assert min(end, v[i]+len(buf[i])) == p[i]
                assert buf[i] == (tape+">"*k)[v[i]:v[i]+len(buf[i])]
                counts[1] += move[i] and physical[i] == end
            visit(v, p, buf, left-1, vpeak, ppeak)

    visit((0, 0), (0, 0), ("", ""), depth, 0, 0)


if __name__ == "__main__":
    counts = [0, 0]
    for k in range(6):
        for n in range(8):
            run("0100110"[:n], k, 7, counts)
    print("prefixes, requests clipped at EOF", *counts)
