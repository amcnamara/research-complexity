"""Finite attempts to falsify the prefix and splice claims. Run with python3 -B."""
from collections import defaultdict
from paths import Catalogue, audit, path, words


def trie(ps):
    # Node numbers are local to an absolute step.
    nodes = [0] * len(ps)
    for steps in zip(*ps, strict=True):
        nxt = {}
        nodes = [nxt.setdefault((k, s), len(nxt)) for k, s in zip(nodes, steps)]
        yield nxt
    assert len(set(nodes)) == len(ps)


def exact(ps, match_phase=False):
    """All possible replays for each anchor. Retain a dead trie node
    for prefixes not matching an observed trace, in case they finish.
    Optionally match the public phase on the reference as well as its head.
    No reference handoff test is imposed on work cells.
    """
    ps = tuple(ps)
    d = len(ps)
    size = len(ps[0])
    levels = list(trie(ps))
    assert len(levels) == size
    total_digits = set()
    for anchor in range(d):
        # State is last donor, exact binary work tape, full-prefix trie node.
        # The port and the current input symbol follow from last donor and time.
        # No earlier input can be reread, so the merged states have equal futures.
        states = {(-1, 0, 0): 1}
        for t in range(size):
            steps = [p[t] for p in ps]
            key = steps[anchor].before
            # Match reference position and ordinary legal continuity at switches.
            def allowed(port):
                return port.head == key.head and (not match_phase or port.state == key.state)

            actors = defaultdict(list)
            for j, s in enumerate(steps):
                if allowed(s.before):
                    actors[s.before].append(j)
            # Equal ports at the reference position have equal available
            # successors. Pool the counts before expanding those choices.
            groups = defaultdict(int)
            for (prev, work, node), ways in states.items():
                if prev == -1:
                    context = None
                elif allowed(steps[prev].before):
                    context = steps[prev].before
                else:
                    context = prev
                groups[context, work, node] += ways
            changes = levels[t]
            out = defaultdict(int)
            for (context, work, node), ways in groups.items():
                if context is None:
                    choices = range(d)
                elif isinstance(context, int):
                    choices = (context,)
                else:
                    choices = actors[context]
                for y in choices:
                    s = steps[y]
                    j = s.before.head
                    if ((work >> j) & 1) != s.read:
                        continue
                    tape = work ^ ((s.read ^ s.write) << j)
                    child = changes.get((node, s), -1)
                    out[y, tape, child] += ways
            states = out
        assert {key[2] for key in states} == set(range(d))
        ways = sum(states.values())
        total_digits.add(len(str(ways)))
    return min(total_digits), max(total_digits)


def finite(y, both):
    prog = Catalogue(y)
    ps = audit(prog, words(prog.n) if both else sorted(prog.y))
    lo, hi = exact(ps.values())
    print('N / W / anchors / steps / digits of labeling counts',
          prog.n, prog.layout.w, len(ps), prog.layout.time(prog.n), (lo, hi))


def late_fork():
    # A long shared prefix, followed by many choices and mutually
    # incompatible tails. At the end add words with wrong tails too.
    common = '00101'*10
    y = {common + v + v[::-1] for v in words(4)}
    bad = {common + v + v for v in words(4)} - y
    prog = Catalogue(y)
    ps = audit(prog, sorted(y | bad))
    print('late fork, yes / no / shared bits / steps', len(y), len(bad),
          len(common), len(next(iter(ps.values()))))


def conflict(w):
    # Sorted labels after the first block are 00..00 and 00..01.
    y = {b+'0'*(w-1)+z+'0'*(w*w)+b for b in '01' for z in words(w-2)}
    prog = Catalogue(y)
    assert prog.layout.w == w
    pair = [b+'0'*(prog.n-2)+b for b in '01']
    paths = audit(prog, pair)
    t = prog.layout.left+prog.layout.d+1
    a, b = (paths[x][t] for x in pair)
    assert a.before == b.before and a.before.state == 'propose'
    assert a.read == b.read and a.write == 0 and b.write == 1
    before = []
    for x in pair:
        tape = 0
        for s in paths[x][:t]:
            tape ^= (s.read ^ s.write) << s.before.head
        before.append(tape)
    assert before[0]^before[1] == 1 << (a.before.head-(2*w-1))
    print('local conflict W / N / t / distance', w, prog.n, t, 2*w-1)


def unanchored():
    # Even parity of the first four bits. The fifth bit is arbitrary.
    y = {x for x in words(5) if x[:4].count('1') % 2 == 0}
    p = Catalogue(y)
    accepted = audit(p, sorted(y))
    assert p.layout.w == 5
    target = '00010'
    assert target not in p.y
    # The requested illegal trace has the exact same geometry but
    # takes the accepting label on the odd input.
    p.maps[0]['0'*5, target] = '10000'
    desired = path(p, target)
    assert desired[-1].after.state == 'yes'
    steps = tuple(accepted.values())
    donors = []
    for t, s in enumerate(desired):
        matches = [d for d, trace in enumerate(steps) if trace[t] == s]
        assert matches
        donors.append(matches[0])
    # Every step is an exact observed transition. Physical reads and
    # writes fit and adjacent ports agree pairwise on all public fields.
    assert tuple(steps[d][t] for t, d in enumerate(donors)) == desired
    assert all(a.after == b.before for a, b in zip(desired, desired[1:]))
    work = 0
    for step in desired:
        assert ((work >> step.before.head) & 1) == step.read
        work ^= (step.write ^ step.read) << step.before.head
    # No accepted reference even matches all measured crossing times.
    measured = [t for t, s in enumerate(desired) if s.before.state == 'measure']
    assert not any(all(trace[t].before == desired[t].before for t in measured)
                   for trace in steps)
    print('unanchored odd word with an accepting trace', target, len(desired))


if __name__ == '__main__':
    for y, both in [
            (('1',), True),
            (('00', '11'), True),
            (('00000', '10011', '11000'), True),
            (('00010', '00111', '10011', '10100'), False),
            (tuple(x for x in words(5) if x[:4].count('1') % 2 == 0), False)]:
        finite(y, both)
    late_fork()
    for w in (2, 3, 5, 8):
        conflict(w)
    unanchored()
