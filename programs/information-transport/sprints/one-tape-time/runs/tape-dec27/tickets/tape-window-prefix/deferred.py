"""Copy first. Resolve all nonlocal choices on the marker. See deferred.md."""
from paths import Port, Step, words
from checks import exact


def deferred(y, x):
    n = len(x)
    assert n and y and {len(z) for z in y} == {n}
    state, head, cursor = 'init', 0, 0
    tape, trace = 0, []

    def port():
        return Port(state, head, cursor, (x+'#')[cursor])

    def step(move, new=None, write=None, advance=0):
        nonlocal head, cursor, state, tape
        before = port()
        read = (tape >> head) & 1
        val = read if write is None else write
        tape ^= (read ^ val) << head
        head += move
        assert head >= 0
        cursor += advance
        state = new or state
        trace.append(Step(before, port(), read, val))

    def walk(to, next_state):
        assert head != to
        direction = 1 if to > head else -1
        while head != to:
            step(direction, next_state if head+direction == to else None)

    step(1, 'test')
    while port().symbol != '#':
        step(1, 'copy')
        step(1, 'advance', int(port().symbol))
        step(1, 'test', advance=1)
    assert head == 3*n+1 and len(trace) == head

    # Choice of layout and all layer functions occurs after first arrival on #.
    w = max(2, len(y).bit_length())
    c = w.bit_length()-1
    g = (n+w-1)//w
    q = 6*((w+c-1)//c)
    span = 6*w+1
    period = 2*(q+1)+2*(w+1)+2+2*span
    block_time = 2*span+2*(q+1)+q*period
    far = 3*(g+1)*w+1

    def bits(start, count, stride=1):
        return ''.join(str((tape >> (start+j*stride)) & 1) for j in range(count))

    def mark(clear):
        assert head == right
        stop = right+q+1
        step(1)
        while head < stop:
            phase, bit = state, (tape >> head) & 1
            if clear:
                bit = 0
            elif phase == 'seek' and not bit:
                phase, bit = 'marked', 1
            if head+1 == stop:
                phase = 'cleared' if clear else 'marked-return'
            step(1, phase, bit)
        walk(right, 'seek' if clear else 'early')

    step(1, 'align')
    walk(far, 'prepare')
    labels = {'': '0'*w}
    for i in reversed(range(g)):
        left = 3*i*w
        right = left+span
        assert head == right and state == 'prepare'
        start = len(trace)
        walk(left+1, 'prepare')
        step(-1, 'write', 1)
        assert bits(1, i*w+1, 3) == '0'*(i*w)+'1'
        # Read old label and block from the whole tape for the selection.
        tails = {z[i*w:] for z in y}
        now = {s: (format(j, '0%db' % w) if i else '1'+'0'*(w-1))
               for j, s in enumerate(sorted(tails))}
        transition = {(labels[s[w:]], s[:w].ljust(w, '0')): name for s, name in now.items()}
        dead = '1'*w if i else '0'*w
        labels = now
        while head != right:
            val = None
            if left < head <= left+3*w and head % 3 == 0:
                old = bits(left+3*w+3, w, 3)
                data = bits(left+2, w, 3)
                out = transition.get((old, data), dead)
                val = int(out[(head-left)//3-1])
            step(1, 'clear' if head+1 == right else None, val)
        mark(True)
        for row in range(q):
            mark(False)
            count = bits(right+1, q).count('1')
            assert count == row+1
            group, part = divmod(count-1, q//6)
            packet = bits(left+1+group*w, w)[part*c:(part+1)*c]
            a = 1 + int(packet[::-1], 2)
            b = w+1-a
            walk(right+a, 'early')
            step(0, 'early-return')
            walk(right, 'measure')
            walk(left, 'back')
            walk(right, 'late')
            walk(right+b, 'late')
            step(0, 'late-return')
            walk(right, 'leave' if count == q else 'seek')
        assert len(trace)-start == block_time
        if i:
            walk(right-3*w, 'prepare')
        else:
            walk(3, 'answer')
    step(0, 'yes' if (tape >> head) & 1 else 'no')
    assert (state == 'yes') == (x in y)
    assert len(trace) == far + g*block_time + (g-1)*3*w + span-3+1
    return tuple(trace)


def check():
    actions, prefixes = {}, {}
    cases = ({'1'}, {'01', '10'}, {'000', '011', '101', '110'},
             {'00001', '10111', '10001'}, {'0110010', '1101100', '1100001', '1111111'})
    for y in cases:
        n, = {len(z) for z in y}
        xs = sorted(words(n) if n <= 3 else y)
        paths = []
        for x in xs:
            trace = deferred(y, x)
            paths.append(trace)
            last = Port('init', 0, 0, x[0])
            work = 0
            for t, step in enumerate(trace):
                p = step.before
                assert p == last and p.symbol == (x+'#')[p.cursor]
                assert (work >> p.head) & 1 == step.read
                assert actions.setdefault((p, work), step.action()) == step.action()
                work ^= (step.read ^ step.write) << p.head
                last = step.after
                if step.action()[3]:
                    # Include different-length words and visits reaching the marker.
                    prefix = x[:last.cursor]
                    history = (trace[:t], p, step.read, step.action(), work)
                    assert prefixes.setdefault(prefix, history) == history
            assert last.symbol == '#' and last.cursor == n
        exact(paths, match_phase=True)
        print('deferred N / anchors / steps', n, len(paths), len(paths[0]))
    print('common action keys / copied prefixes', len(actions), len(prefixes))


if __name__ == '__main__':
    check()
