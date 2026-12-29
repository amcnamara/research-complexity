"""Check repeated-root accounting on small labelled partitions."""
from itertools import combinations, combinations_with_replacement, product


def candidates(sizes, costs, width):
    for t in range(1, 4):
        for indices in combinations_with_replacement(range(len(sizes)), t):
            tests = []
            for k in range(1, t+1):
                for sub in combinations(range(t), k):
                    parts = frozenset(indices[i] for i in sub)
                    cap = sum(sizes[c] for c in parts) // width
                    cost = sum(costs[c] for c in parts)
                    tests.append((sub, parts, cap, cost))
            choices = [range(1, min(sizes[i]//width, costs[i]+1)+1) for i in indices]
            for values in product(*choices):
                required = []
                for sub, parts, cap, cost in tests:
                    need = sum(values[i] for i in sub)
                    if need > min(cap, cost+1):
                        break
                    if need > cost:
                        required.append(parts)
                else:
                    yield sum(values), required


def verify(sizes, costs, w):
    tests = list(candidates(sizes, costs, w))
    score = [min(s//w, a) for s, a in zip(sizes, costs)]
    base = sum(sorted(score, reverse=True)[:3])
    assert max([0]+[v for v, req in tests if not req]) == base
    cases = gaps = covered = 0
    for signs in product((0, 1), repeat=len(sizes)):
        b = max([0]+[v for v, req in tests
                     if all(any(signs[i] for i in part) for part in req)])
        assert base <= b <= sum(sizes)//w
        if not any(signs):
            assert b == base
        win = any(signs[i] and s >= (costs[i]+1)*w
                  and sum(other > score[i] for other in score) < 3
                  for i, s in enumerate(sizes))
        if win:
            assert b >= base+1
            covered += 1
        cases += 1
        gaps += b > base
    return cases, gaps, covered


def walk_checks():
    # Complement of reachability on a component of multiplicity-two contacts.
    checks = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for marks in product((0, 1), repeat=len(edges)):
            adj = [set() for _ in range(n)]
            for (x, y), bit in zip(edges, marks):
                if bit:
                    adj[x].add(y)
                    adj[y].add(x)
            r = [{x} for x in range(n)]
            no = [set(range(n))-{x} for x in range(n)]
            for _ in range(n):
                r = [r[x].union(*(r[y] for y in adj[x])) for x in range(n)]
                no = [no[x].intersection(*(no[y] for y in adj[x])) for x in range(n)]
            assert all(no[x] == set(range(n))-r[x] for x in range(n))
            checks += 1
    return checks


if __name__ == "__main__":
    cases = []
    for n in range(1, 5):
        for blocks in combinations_with_replacement(tuple(product((1, 2, 5), (0, 1, 2))), n):
            ss, cc = zip(*blocks)
            for w in (1, 2, 3):
                cases.append(verify(ss, cc, w))
    print("sign patterns, strict gaps, guaranteed", *map(sum, zip(*cases)))
    print("graphs", walk_checks())
    # A fourth component can be invisible to both scores.
    tests = list(candidates((4, 4, 4, 4), (2, 2, 2, 0), 2))
    assert max(v for v, req in tests if not req) == 6
    assert max(v for v, req in tests if all(3 in part for part in req)) == 6
