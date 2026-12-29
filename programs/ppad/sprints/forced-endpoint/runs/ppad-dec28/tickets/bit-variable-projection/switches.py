"""Finite comparison in which truth entries may contain computed controls."""

from itertools import permutations, product


def setup(target):
    """For token i, target[i] is its output position."""
    n = len(target)
    if n == 2:
        return (target[0],)
    # Each token has one mate on the left and one on the right.
    inverse = [None] * n
    for i, j in enumerate(target):
        inverse[j] = i
    color = [None] * n
    for first in range(n):
        if color[first] is not None:
            continue
        color[first] = 0
        work = [first]
        while work:
            token = work.pop()
            for mate in (token ^ 1, inverse[target[token] ^ 1]):
                if color[mate] is None:
                    color[mate] = 1-color[token]
                    work.append(mate)
                assert color[mate] != color[token]
    left = tuple(color[::2])
    right = tuple(color[j] for j in inverse[::2])
    sub = [setup([target[i]//2 for i in range(n) if color[i] == lane])
           for lane in range(2)]
    return left + sub[0] + sub[1] + right


def execute(tokens, program, reverse=False):
    n = len(tokens)
    h = n//2
    def pairs(items, flags):
        return [items[i ^ flags[i//2]] for i in range(n)]
    if n == 2:
        return pairs(tokens, program)
    items = pairs(tokens, program[-h:] if reverse else program[:h])
    size = (len(program) - n)//2
    outputs = [execute(items[l::2], program[h+l*size:h+(l+1)*size], reverse)
               for l in range(2)]
    return pairs([outputs[i%2][i//2] for i in range(n)],
                 program[:h] if reverse else program[-h:])


def lookup(n, request):
    width = 1 << (3*n-1).bit_length()
    # The following preparation is permitted only in the comparison model.
    order = sorted(range(3*n), key=lambda i: (i if i < n else request[i-n], i >= n, i))
    order.extend(range(3*n, width))
    program = setup([order.index(i) for i in range(width)])
    assert len(program) == width * (width.bit_length()-1) - width//2
    for data in product((0, 1), repeat=n):
        tokens = [(True, x) for x in data] + [(False, 0)] * (width-n)
        last = 0
        scan = []
        for live, x in execute(tokens, program):
            if live:
                last = x
            scan.append(last)
        results = execute(scan, program, reverse=True)
        assert results[n:3*n] == [data[j] for j in request]


if __name__ == "__main__":
    count = 0
    for n in (2, 4, 8):
        for target in permutations(range(n)):
            program = setup(target)
            assert execute(target, program) == list(range(n))
            assert execute(list(range(n)), program, reverse=True) == list(target)
            count += 1
    print("permutations in both directions", count)
    totals = 0
    for n in range(1, 4):
        for request in product(range(n), repeat=2*n):
            lookup(n, request)
            totals += 1 << n
    print("lookups", totals)
