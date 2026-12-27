"""Length-three separation between clocked steps and clocked cuts.
Only delta defines the machine. The rest records and checks actual executions.
"""
from itertools import combinations, product
from typing import NamedTuple

N = 3
SUPPLY = ("100", "010", "001")
MARKER = "#"
ACCEPT = ("accept",)
REJECT = ("reject",)


def delta(state, bit, symbol):
    """One binary read/write step. Return new state, write, move, advance."""
    phase, i, *aux = state
    if phase == "wait":
        q = ("wait", i-1) if i > 1 else ("in", 0)
        return q, bit, 0, 0
    if phase == "in":
        if symbol == MARKER:
            return REJECT, bit, 0, 0
        q = ("in", i+1) if i+1 < N else ("seek", 0)
        return q, int(symbol), 1, 1
    if symbol != MARKER:
        return REJECT, bit, 0, 0
    if phase == "seek":
        if bit:
            q = ("seek", i+1) if i+1 < N else ("wipe", 2*N)
            return q, bit, 1, 0
        return ("go", i, N-1), 1, -1, 0
    if phase == "go":
        if aux[0]:
            return ("go", i, aux[0]-1), bit, -1, 0
        if i:
            return ("return", i-1, bit), bit, -1, 0
        return ("scan", 0, bit), bit, 0, 0
    if phase == "return":
        if i:
            return ("return", i-1, aux[0]), bit, -1, 0
        return ("scan", 0, aux[0]), bit, 0, 0
    if phase == "scan":
        q = ("scan", i+1, aux[0]) if i+1 < N else ("seek", 0)
        return q, bit, 1, 0
    if phase == "answer":
        return ACCEPT, bit, 0, 0
    assert phase == "wipe"
    return (("wipe", i-1) if i else ("answer", 0)), 0, (-1 if i else 0), 0


class Cut(NamedTuple):
    state: tuple
    pos: int
    cursor: int
    symbol: str
    tape: tuple

    def port(self):
        return self[:4]


class Path(NamedTuple):
    cuts: list
    steps: list
    previous: list


def execute(word, delay=False):
    tape = [0]*(2*N+1)
    last = [None]*len(tape)
    q = ("wait", 10) if delay else ("in", 0)
    head = cursor = 0
    word += MARKER
    cuts, steps, prev = [], [], []
    while True:
        assert 0 <= head < len(tape)
        cuts.append(Cut(q, head, cursor, word[cursor], tuple(tape)))
        if q in (ACCEPT, REJECT):
            break
        prev.append(last[head])
        last[head] = len(steps)
        read = tape[head]
        q, write, direction, advance = delta(q, read, word[cursor])
        assert read in (0, 1) and write in (0, 1) and abs(direction) <= 1
        assert advance in (0, 1) and cursor + advance < len(word)
        steps.append((read, write, direction, advance))
        tape[head] = write
        cursor += advance
        head += direction
    assert q == ACCEPT
    return Path(cuts, [(a.port(), action, b.port()) for a, action, b in
                       zip(cuts, steps, cuts[1:])], prev)


def links(path, rule):
    for j, p in enumerate(path.cuts[:-1]):
        if j and "control" in rule:
            yield "control", j-1, j
        if path.previous[j] is not None and "cell" in rule:
            yield "cell", path.previous[j], j


def witnesses(path, ref, kind, i, j, width):
    a, b = path.cuts[i+1], path.cuts[j]
    for t, cut in enumerate(ref.cuts):
        if width and not (i+1)//width <= t//width <= j//width:
            continue
        if kind == "control" and b.port() == cut.port():
            yield t
        if kind == "cell" and a.cursor <= cut.cursor <= b.cursor:
            assert b.tape[b.pos] == a.tape[b.pos]
            if b.tape[b.pos] == cut.tape[b.pos]:
                yield t


def domains(path, donors):
    return [{word for word, donor in donors.items() if donor.steps[t] == step}
            for t, step in enumerate(path.steps)]


def admits_on_last_cursor(path, donors, ref, rule):
    """Exact step and cut times. Drop all earlier links.
    A missing witness forces equality of the two donor names. All
    trajectories are shared, so equal names suffice for consecutive visits.
    """
    owner = list(range(len(path.steps)))
    for kind, i, j in links(path, rule):
        if path.cuts[i].cursor < N:
            continue
        if not list(witnesses(path, ref, kind, i, j, 1)):
            old, new = owner[j], owner[i]
            owner = [new if a == old else a for a in owner]
    allowed = [set(donors) for _ in owner]
    for a, choices in zip(owner, domains(path, donors)):
        allowed[a].intersection_update(choices)
    return all(allowed)


def feasible(path, donors, ref, rule, width, terminal_only, time_steps=True):
    """Cuts and optionally steps are binned. An unsupported link requires the
    actual successor occurrence, a partial bijection in either direction.
    Thus one occurrence fixes the whole connected component.
    """
    options = [{(w, t) for w, d in donors.items() for t, record in enumerate(d.steps)
                if record == step and (not time_steps or t//width == j//width)}
               for j, step in enumerate(path.steps)]
    if not all(options):
        return False
    successor = {w: {i: j for j, i in enumerate(d.previous) if i is not None}
                 for w, d in donors.items()}
    adj = [[] for _ in options]
    for kind, i, j in links(path, rule):
        if terminal_only and path.cuts[i].cursor < N:
            continue
        if not list(witnesses(path, ref, kind, i, j, width)):
            adj[i].append((j, kind, 1))
            adj[j].append((i, kind, -1))

    def extend(root, item):
        assigned = {root: item}
        work = [root]
        while work:
            i = work.pop()
            w, t = assigned[i]
            for j, kind, d in adj[i]:
                if kind == "control":
                    u = t+d
                else:
                    u = successor[w].get(t) if d == 1 else donors[w].previous[t]
                if (w, u) not in options[j]:
                    return None
                if j in assigned:
                    if assigned[j] != (w, u):
                        return None
                else:
                    assigned[j] = (w, u)
                    work.append(j)
        return assigned

    seen = set()
    for root in range(len(options)):
        if root in seen:
            continue
        for item in sorted(options[root]):
            component = extend(root, item)
            if component is not None:
                seen.update(component)
                break
        else:
            return False
    return True


def delayed():
    """A second instance uses only step bins. Check a complete certificate,
    including witnesses at reused occurrences of the same donor.
    """
    paths = {"".join(w): execute("".join(w), delay=True) for w in product("01", repeat=N)}
    names = ("001", "100")
    ref = paths["001"]
    target = paths["000"]
    chosen = "0"*10 + "01101000010001000010000011001100000001000"
    at = {19: 28, 29: 20, 36: 25, 37: 26}
    assert len(chosen) == len(target.steps) == 51
    witness_count = 0
    for j, letter in enumerate(chosen):
        donor = paths[names[int(letter)]]
        t = at.get(j, j)
        assert j//19 == t//19 and donor.steps[t] == target.steps[j]
    for kind, i, j in links(target, {"control", "cell"}):
        donor = paths[names[int(chosen[j])]]
        t, u = at.get(i, i), at.get(j, j)
        earlier = u-1 if kind == "control" else donor.previous[u]
        if chosen[i] == chosen[j] and t == earlier:
            continue
        assert any(c < len(ref.steps) for c in witnesses(target, ref, kind, i, j, None))
        witness_count += 1
    print("width 19 verified with", witness_count, "links using one reference")

    for word, path in paths.items():
        if word in names:
            continue
        absent = [j for j, record in enumerate(path.steps)
                  if not any(t//20 == j//20 and step == record for w in names
                             for t, step in enumerate(paths[w].steps))]
        print("width 20", word, "first absent step", absent[0])
        assert (19 if word[1] == "0" else 10) in absent


def run():
    paths = {"".join(w): execute("".join(w)) for w in product("01", repeat=N)}
    assert len({tuple((c.pos, c.cursor) for c in p.cuts) for p in paths.values()}) == 1
    donors = {w: paths[w] for w in SUPPLY}
    target, ref = paths["000"], donors["100"]
    choices = domains(target, donors)
    assert all(choices)
    selected = [min(a) for a in choices]
    assert all(any(a.isdisjoint(pair) for a in choices) for pair in combinations(donors, 2))
    count = {"control": 0, "cell": 0}
    shifted = {"control": 0, "cell": 0}
    for kind, i, j in links(target, {"control", "cell"}):
        if selected[i] == selected[j]:
            if kind == "control":
                assert i+1 == j
            else:
                assert donors[selected[j]].previous[j] == i
            continue
        count[kind] += 1
        available = list(witnesses(target, ref, kind, i, j, None))
        assert available and available[0] < len(ref.steps)
        if not list(witnesses(target, ref, kind, i, j, 1)):
            print(kind, (i, j), 'earliest untimed witness', available[0])
            shifted[kind] += 1
    assert all(shifted.values())
    for kind, i, j in links(target, {"control", "cell"}):
        if selected[i] != selected[j]:
            assert list(witnesses(target, ref, kind, i, j, 26))
    print("steps", len(choices), "supporting donor indices",
          "".join(str(SUPPLY.index(w)) for w in selected))
    print("nonconsecutive links", count, "using off-interval cuts", shifted)
    for rule in ({"control"}, {"cell"}, {"control", "cell"}):
        cases = 0
        for w, p in paths.items():
            if w in donors:
                continue
            for y in donors.values():
                cases += 1
                assert not admits_on_last_cursor(p, donors, y, rule)
        print("+".join(sorted(rule)), "clocked outsider/reference cases excluded", cases)
        for w, p in paths.items():
            if w in donors:
                continue
            for y in donors.values():
                assert not feasible(p, donors, y, rule, 1, True)
                assert not feasible(p, donors, y, rule, 1, True, time_steps=False)
                if "cell" in rule:
                    assert not feasible(p, donors, y, rule, 27, True)
        print('  same exclusions with unlabelled donor steps and exact cut times')
        assert feasible(target, donors, ref, rule, 26, False)

    print("width 26 admits 000 with both rules. Width 27 excludes all outsiders by cell.")
    for w, y in donors.items():
        k = w.index("1")
        visits = [t for t, c in enumerate(target.cuts)
                  if c.cursor == N and t < 27 and c.pos == k]
        first = next(t for t, c in enumerate(y.cuts) if c.cursor == N and c.tape[k] == 0)
        assert first >= 27
        # Each first visit is a unique go state. Even allowing all donors,
        # no single path supplies all five visits of that chain.
        for d in donors.values():
            supported = [t for t, s in enumerate(d.steps) if s == target.steps[visits[0]]]
            assert supported in ([], [visits[0]])
            assert any(d.steps[t] != target.steps[t] for t in visits)
        print(w, "forced visits", visits, "first available zero", first)


if __name__ == "__main__":
    run()
    delayed()
