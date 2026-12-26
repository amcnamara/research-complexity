"""Test nested restrictions of one numerical rank at all majority nodes."""
from collections import Counter
from itertools import product
from random import Random


def test(depth, ballots, rank, counts):
    # Use two independent bits per ballot. Child 0 is the local pivot ballot.
    def row(i):
        if 2*i+1 >= len(ballots):
            return i, 3 << (2*i), []
        kids = [(i, 3 << (2*i), []), row(2*i+1), row(2*i+2)]
        return i, sum(k[1] for k in kids), kids

    root = row(0)

    def eval_node(node, x):
        i, _, kids = node
        if not kids:
            return ballots[i][(x >> (2*i)) & 3]
        return int(sum(eval_node(k, x) for k in kids) >= 2)

    def visit(node, fixed, lo, hi):
        i, mask, kids = node
        assert not fixed & mask
        counts["nodes"] += 1
        if not kids:
            for w in range(4):
                x = fixed | (w << (2*i))
                r, f = rank[x], ballots[i][w]
                assert eval_node(root, x) == f
                assert lo <= r or not f
                assert hi >= r or f
                for key in range(1, 2*(hi-lo)+2):
                    assert (2*r+f >= 2*lo+key) == (2*(min(hi, max(lo, r))-lo)+f >= key)
                    counts["cuts"] += 1
            return hi-lo
        saved = []
        for k in range(3):
            mid, left, right = kids[k], kids[(k+1) % 3], kids[(k+2) % 3]
            base = fixed | left[1]
            choices = [[], []]
            word = mid[1]
            while True:
                r = rank[base | word]
                choices[eval_node(mid, word)].append((min(hi, max(lo, r)), word))
                if word == 0:
                    break
                word = (word-1) & mid[1]
            p, y = min(choices[1])
            z, no = max(choices[0])
            if p <= z:
                counts["equality" if p == z else "positive gap"] += 1
                counts["nonfirst pivot"] += int(k != 0)
                return (visit(left, fixed | y, lo, p)
                        + visit(mid, base, p, z)
                        + visit(right, base | no, z, hi))
            saved.append((mid, base, p, p))
        counts["all easy"] += 1
        return sum(visit(*child) for child in saved)

    assert len(ballots) == 2**(depth+1)-1
    assert visit(root, 0, 0, max(rank)) <= max(rank)
    counts["instances"] += 1


if __name__ == "__main__":
    rng = Random(153)
    rules = [(0, a, b, 1) for a, b in product((0, 1), repeat=2)]
    totals = Counter()
    # All two-bit monotone endpoint ballots, with ignored second coordinates allowed.
    for ballots in product(rules, repeat=3):
        for subset in range(64):
            test(1, ballots, [(x & subset).bit_count() for x in range(64)], totals)
    for _ in range(24):
        ballots = [rng.choice(rules) for _ in range(7)]
        terms = [rng.randrange(1, 1 << 14) for _ in range(13)]
        rank = [sum((x & t).bit_count() * 2 >= t.bit_count() for t in terms)
                for x in range(1 << 14)]
        test(2, ballots, rank, totals)
    print(dict(totals))
