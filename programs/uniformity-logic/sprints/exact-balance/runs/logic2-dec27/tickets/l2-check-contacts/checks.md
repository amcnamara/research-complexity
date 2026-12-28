# Checks of joint counts, contacts and inverse folds

CHECK · [Realization](../../../../../../OBLIGATIONS.md) · [Selector checks](selector.md) · [Pinned counting argument](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md)

## Distinguishing a boundary from a contact

Compare the disjoint unions $`2C_6\sqcup C_{12}`$ and $`3C_8`$. Both have 24 live vertices. Every induced two-ball in either is a five-vertex path rooted at its centre, all degrees two. Ask whether the mark is isolated or has a vertex at distance three whose neighbours are all at distance two. The two outward paths on a six-cycle reach the same point. On the longer cycles they reach different points with an extra neighbour. The totals are **12 and 0**, so forgetting this coincidence changes exact balance. This uses only ordinary rank four. Existence of a path of length at most $j$ to the mark uses rank $j$ by alternating the names, and exact distance takes a Boolean difference. The universal neighbour condition at distance two costs rank three before the outer existential.

## Joint and component counts

[joint.py](joint.py) directly branches on labelled edges, omitting choices of degree above three. For each graph it tests five votes in order.

1. The isolated-or-saturated test just described.
2. Membership of the marked point in a triangle, by asking if two neighbours of the mark are adjacent.
3. The complement of the first.
4. The first repeated.
5. A distinct non-neighbour of the mark exists.

The fifth vote may change upon adjoining another component. Accumulating component votes directly would therefore be unsafe. Instead form a histogram of the tuple of degree, saturation and triangle membership. This projection of the records suffices for the test list given the final size. The run checks the vector against a separate calculation using explicit distance layers, including the identities in coordinates three and four.

The test also computes two deliberately corrupted sums over these labelled graphs. A component of order $s$ outside the anchor gets weight $`(s-2)/3`$ and both Boolean fields are inverted. This includes negative and zero masses. The anchored component keeps its actual histogram, with one choice per vertex. Apply the triangular extraction (7) and assembly (8) in [the parent](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md#removing-the-unanchored-presentations) over exact fractions. At every order the entire connected and unrestricted tables agree with the direct counts, before scoring. The zero entries outside the sparse table are implicit in this control.

| Order | Labelled graphs | Distinct projected histograms | Distinct joint totals | First vote at half |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 2 | 0 |
| 3 | 8 | 4 | 4 | 0 |
| 4 | 64 | 11 | 9 | 18 |
| 5 | 768 | 23 | 11 | 0 |
| 6 | 12,068 | 62 | 17 | 3,620 |

## Direct type comparison

For each marked graph compute the support after three rounds by refining each vertex with the sets of colours of its neighbours and distinct non-neighbours. Compare that with a calculation seeing just the rooted two-ball, degrees, the two boundary classes, the set of contact rows and the isolate cap. This second computation uses five placeholders for the common exterior type through round two. They supply a distinct non-neighbour even after excluding self and three neighbours. All their live neighbours have the same first-round type. To compute a row at round three use all members of a touched and fully covered class, one representative when a member is missed and none if untouched. Supply an exterior neighbour exactly for the spare-edge bit. These choices simulate sets of colours only. They need not form an undirected realization.

There were 5,277 exact support comparisons. Every mark on every labelled graph through five vertices was checked after padding by the disjoint cycles of lengths 3, 4, 6 and 11. I also checked every mark on the two graphs on 24 vertices above and twisted rings of 7, 8, 13 and 14 stars, with 0, 1, 2, 3 and 6 isolates added. All agreed. As a control, using the automatic exterior row on an unpadded six-cycle changes the support. The small-live branch is necessary for this use of the rule.

## Inverse folds and cuts

[folds.py](folds.py) uses specified links and literal vertex identities. It forms quotient edges with complete slot pairs and verifies that expanding these lists and the internal pairs recovers the original edges. It checks the graph after folding one, two or three shared middle edges, a twin case in which two projected matchings become one, and all five nonidentity matching permutations for a double pair. These are tests of the transfer under its overlap conditions. They do not require the selector to output every example.

For paths and twisted circuits of twice $t$ stars, first fold alternate transitions, where $`t\in\{6,7,12,13,14,15,20\}`$. In the path tests a further ordinary edge connects distant free tips. Check the segment contraction on the remaining $t$ stars. The test crosses both thresholds, the six-star closed circuit and the twelve-transition uncut path. Across 91 cuts all 123,474 walks of length at most five that use a cut agreed with the empty-reduction test. There were 4,404 actual returns. This test uses actual edges for cancellation. Consecutive port pairs determine the same cancellations by the unique mate at a port.

## Replay of the pin

All 12 registered files at `439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f` matched their SHA-256 digests. I read the sources via `git show` and compared the executable files to those bytes before running the Python controls. The pinned `records.py` also checks the digests of its four imported sibling sources.

* [patterns.py](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/patterns.py) and [audit.py](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/audit.py) returned the 15 codes. The independent checks and the five new Lean declarations are reported in [the selector note](selector.md).
* [records.py](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/records.py) reported 31,580 discovery presentations through nine with 275,202 roots. The additional 618 examples used 19,460 roots, 7,336 positive link queries and 1,141,090 negative ones. The 424 order-eight classes represented 5,651,384 labelled graphs. The middle masses were 1,246,070 with the full statistic and 1,058,750 with the old truncation.
* [weights.py](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/weights.py) reproduced the erroneous unnormalized contributions of zero on the three circuits and four and two on the paired examples, versus one with the stated breaks. The cut-graph counts agreed on 930 cases and the unrestricted eight-cycle test.
* [extract.py](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/extract.py) recovered the order-eight middle 1,246,070 with unanchored middle 5,040. Lean 4.19.0 with `Std` verified [Anchor.lean](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/Anchor.lean). Its `recover` and `unique` use `propext` and `Quot.sound`. They assume the scalar factorization.

The controls are finite and do not implement the full polynomial-time enumeration. They leave graph interpretation, exact presentation multiplicity, component factorization and asymptotic cost to the hand argument.

```sh
set -eo pipefail
rev=439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-contacts
for f in patterns audit weights extract records; do
  git show "$rev:$d/$f.py" | cmp - "$d/$f.py"
done
for f in patterns audit weights extract; do
  python3 -B "$d/$f.py"
done
python3 -B "$d/records.py" 9
for f in overlaps folds joint; do
  python3 -B "$here/$f.py"
done
(cd lean && git show "$rev:$d/Anchor.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin)
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/Choice.lean"
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
