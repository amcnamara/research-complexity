"""Finite controls for erased query replay. No source decision or circuit search."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations


def words(n):
    return tuple(map("".join, product("01", repeat=n)))


def fragment(y, positions):
    return "".join(y[j] for j in positions)


def view(y, positions, positives):
    value = fragment(y, positions)
    if any(fragment(b, positions) == value for b in positives):
        return value
    return None


def exhaustive():
    """Position owner -1 denotes the fixed contribution, 0..2 are packets."""
    universe = words(3)
    stats = Counter()
    for owners in product(range(-1, 3), repeat=3):
        parts = [tuple(j for j, k in enumerate(owners) if k == i) for i in range(-1, 3)]
        for mask in range(256):
            B = {y for i, y in enumerate(universe) if (mask >> i) & 1}
            classes = []
            for idx, part in enumerate(parts):
                labels = defaultdict(set)
                for y in universe:
                    label = fragment(y, part) if idx == 0 else view(y, part, B)
                    labels[label].add(fragment(y, part))
                if idx:
                    assert len(labels) <= min(1 << len(part), len(B) + 1)
                classes.append(labels)
            for y in universe:
                picks = [classes[0][fragment(y, parts[0])]]
                for idx, part in enumerate(parts[1:], 1):
                    picks.append(classes[idx][view(y, part, B)])
                for replacement in product(*picks):
                    mixed = list(y)
                    for part, value in zip(parts, replacement, strict=True):
                        for j, letter in zip(part, value, strict=True):
                            mixed[j] = letter
                    z = "".join(mixed)
                    assert (y in B) == (z in B)
                    stats["hybrids"] += 1
                    stats["changed"] += y != z
                if y in B:
                    continue
                # Duplicate the negative certificate argument with arbitrary
                # unmarked positions. Only a tiny toy catalogue is examined.
                unfixed = tuple(j for j, k in enumerate(owners) if k != -1)
                choice = next(part for size in range(len(unfixed) + 1)
                              for part in combinations(unfixed, size)
                              if view(y, parts[0] + part, B) is None)
                marks = parts[0] + choice
                assert all(z not in B for z in universe if fragment(z, marks) == fragment(y, marks))
                stats["negative certificates"] += 1
    return stats


def oracle(y):
    """A fixed predicate. Return one exactly for a nonempty constant word."""
    return bool(y) and len(set(y)) == 1


def run(word, ignore):
    """Six visits consume two bits each, then a visit at the marker.

    Start with one previously emitted zero. A visit can end an old call,
    issue several local ones and open a new one. The controller never
    inspects pending bits. The simulator uses them to answer SUBMIT.
    """
    calls, boundaries, trace = [], [], []
    pending = "0"

    def emit(bits):
        nonlocal pending
        for b in bits:
            pending += b
            ops.append(b)

    def submit(discard=False):
        nonlocal pending
        ans = oracle(pending)
        calls.append((pending, ans, discard))
        ops.append("*" if discard else ("Y" if ans else "N"))
        pending = ""
        return ans

    def boundary():
        return (len(calls), len(pending)) if pending else None

    boundaries.append(boundary())
    for v in range(1, 8):
        ops = []
        data = word[2 * v - 2:2 * v]
        emit(data)
        if v == 3:
            ans = submit()
            for _ in range(int(data[1]) * 2):  # Entirely internal calls.
                emit(data)
                submit(discard=True)
            emit("0" if ans else "11")         # Adaptive next query.
        elif v == 4:
            ans = submit(discard=ignore)
            if ignore or ans:
                emit("1")
                submit(discard=True)
            # Leave the buffer empty on this boundary.
        elif v == 5:
            ans = submit()
            if ans:
                emit("01")
                submit(discard=True)
            emit(data[1])
        elif v == 7:
            emit("1")                         # Only after reaching the marker.
            decision = submit()
        trace.append(tuple(ops))
        boundaries.append(boundary())
    assert pending == ""
    return calls, boundaries, tuple(trace), decision


def packet_records(word, grouping, ignore):
    calls, ports, trace, decision = run(word, ignore)
    name = {}
    for v, port in enumerate(ports):
        if port is not None:
            name.setdefault(port[0], v)
    assert len(set(name.values())) == len(name)
    lookup = {key: calls[idx][0] for idx, key in name.items()}

    def info(port):
        if port is None:
            return None
        idx, offset = port
        y, _, discarded = calls[idx]
        return name[idx], offset, len(y), discarded

    def symbol(i):
        return word[i] if i < len(word) else "$"

    visits = defaultdict(list)
    for v, group in enumerate(grouping, 1):
        a, b = info(ports[v-1]), info(ports[v])
        reply = None
        if a and (not b or a[0] != b[0]) and not a[3]:
            reply = calls[ports[v-1][0]][1]
        visits[group].append((v, a, b, reply, symbol(2*v-2), symbol(2*v)))
    result = []
    cover = defaultdict(list)
    for items in visits.values():
        indices, regions, discarded = [], defaultdict(list), {}
        for v, a, b, *_ in items:
            indices.extend(range(2*v-2, min(2*v, len(word))))
            if a:
                stop = b[1] if b and a[0] == b[0] else a[2]
                regions[a[0]].extend(range(a[1], stop))
                discarded[a[0]] = a[3]
            if b and (not a or a[0] != b[0]):
                regions[b[0]].extend(range(b[1]))
                discarded[b[0]] = b[3]
        labels = []
        for key, part in sorted(regions.items()):
            cover[key].extend(part)
            if not part or discarded[key]:
                continue
            y = lookup[key]
            labels.append((key, view(y, part, ("0"*len(y), "1"*len(y)))))
        record = (tuple(items), tuple(labels))
        where = tuple(v-1 for v, *_ in items)
        result.append((record, tuple(indices), where))
    for key, y in lookup.items():
        assert sorted(cover[key]) == list(range(int(key == 0), len(y)))
    return tuple(result), trace, decision, len(calls)


def adaptive(grouping, ignore):
    stats = Counter()
    references, pool = {}, defaultdict(dict)
    for word in words(12):
        key, trace, decision, total = packet_records(word, grouping, ignore)
        references[key] = (word, total)
        for record, indices, when in key:
            pool[record][fragment(word, indices)] = (tuple(trace[v] for v in when), total)
        stats["inputs"] += 1
    for key, (reference, count) in references.items():
        stats["references"] += 1
        choices = [pool[rec].items() for rec, _, _ in key]
        stats["multi"] += sum(len(c) > 1 for c in choices) >= 2
        for pick in product(*choices):
            data, expected = [None] * 12, [None] * 7
            for (_, indices, when), (value, (events, total)) in zip(key, pick, strict=True):
                stats["different donor round count"] += total != count
                for i, b in zip(indices, value, strict=True):
                    data[i] = b
                for v, events_v in zip(when, events, strict=True):
                    expected[v] = events_v
            word = "".join(data)
            calls, _, actual, answer = run(word, ignore)
            assert actual == tuple(expected) and answer == (expected[-1][-1] == "Y")
            stats["hybrids"] += 1
            stats["different input"] += word != reference
            stats["changed round count"] += len(calls) != count
    return stats


def controls():
    # Three variables, free inputs/constants, zero gates.
    positive = {"00000000", "11111111", "01010101", "00110011", "00001111"}
    x, y = "00000001", "10000000"
    assert x not in positive and y not in positive and x[:4] + y[4:] in positive
    # Scripted monotonicity of the second bit is not oracle-set monotonicity.
    def ask(B):
        return ("b" if "a" in B else "c") in B
    assert ask({"c"}) and not ask({"a", "c"})
    # Check retaining distinct true words gives identical adaptive transcripts.
    universe = ("a", "b", "c")
    for mask in range(8):
        B = {w for i, w in enumerate(universe) if (mask >> i) & 1}
        for indices in product(universe, repeat=3):
            def replies(C):
                s, t, u = indices
                order = [s, t if s in C else u, s]
                return [(p, p in C) for p in order]
            trace = replies(B)
            assert replies({p for p, r in trace if r}) == trace
            assert trace[0][1] == trace[-1][1]
    # Exact rational arithmetic for the numerical counter-regime of (4).
    for degree in range(1, 65):
        nu, sigma = Q(1, degree+2), Q(1, 2*degree+2)
        alpha, mu = (degree+2)*sigma, 1-sigma/2
        rho = mu-sigma
        assert 0 < nu < Q(1, 2) < mu < 1
        assert alpha*nu == sigma and alpha+degree*sigma == 1
        assert 1-mu+sigma < alpha < 1
        assert rho+alpha+degree*sigma == 1+mu-sigma < 2*mu
        assert 1+mu*degree/(degree+1) <= 1+mu-sigma


if __name__ == "__main__":
    controls()
    print("projections", dict(exhaustive()))
    totals = Counter()
    for groups in ((0, 1, 0, 1, 2, 0, 2), (0, 0, 1, 2, 1, 2, 0), (0, 1, 2, 0, 1, 2, 1)):
        for ignored in (False, True):
            totals.update(adaptive(groups, ignored))
    print("adaptive", dict(totals))
    assert all(totals[k] for k in ("multi", "different donor round count", "changed round count"))
