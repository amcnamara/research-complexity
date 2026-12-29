# Three gates per free data bit up to a constant

**Candidate for the circuit obligation.** Yes, the full unique promise gives the requested strict gain. In fact the placement restriction can be dropped. The argument uses arbitrary binary truth tables and charges each physical gate once, with free signs, constants and fan-out. It makes no assumption on uniformity or how an implementation was designed.

Use the [explicit locality-two print](lists.md) for [forced endpoint colour](../../../../../../CONTROL.md). At vertex width $m$, the two maps each have $m$ records containing two arity bits, two one-based names and four truth-table bits, with zero padding. The answer is the first coordinate of the endpoint other than zero. A mutual edge from $v$ to $w$ requires $`S(v)=w`$ and $`P(w)=v`$. The source satisfies $`P(0)=P(S(0))=0\ne S(0)`$. With $G$ physical binary gates, the claimed bound at every sufficiently large width is

```math
\begin{aligned}
\ell&=\lceil\log_2(m+1)\rceil,\qquad N=2m(6+2\ell),\\[0pt]
r&=\ell-2\lceil\log_2\ell\rceil,\qquad n=2r(m-80-11\cdot 2^r),\\[0pt]
G&\ge6n-13=(3-o(1))N.
\end{aligned}
```

| Required inputs | Gate lower bound | Reason |
| --- | --- | --- |
| Exactly one other endpoint | $`6n-13`$ | The controls used in the proof give one path of at most four edges and isolated vertices. |
| All other endpoints have a common colour | $`6n-13`$ | The same inputs are included. No extra cost for the larger domain is proved. |

Either answer remains free on mixed inputs and off the respective promise. In particular for any fixed $`0\lt\epsilon\lt1/2`$, for example $`\epsilon=1/4`$, the bound exceeds $`(5/2+\epsilon)N`$ eventually. It holds for every placement with $`o(N)`$ distinct crossing producers, in any order, and for every other placement too.

## Proof and the first failed addition

1. [Joint tests](triples.md) use the **same** $`2n`$ independent low name bits for all settings. A step fails on the first failed literal, whether read from the head or the tail. This programs $`A\land(\neg K\lor B)`$ on any three signed digits, including three predecessor digits or a mix at the same row. Either operand can be the projection at the killing value of the third input. No XOR on two separated predecessor rows is required.
2. [Elimination](local.md) with every gate and input together charges at least three per deletion, allowing complete redesign. At a stall, cut the wires into the surviving AND-type entries. [Project the branch that a third input can see](projection.md) proves that a pair meeting before a split or a mark has just two operands through which outside subtrees can affect it. Each such subtree needs access to one of them, even when one entry can control another. Paying for the marks leaves at most eleven extra leaves beyond one per first stop. This gives (8).
3. An earlier, separately checkable [local count](paths.md) gives $`3G+9C\ge17n-6r-16`$, where $C$ counts each raw pin or gate feeding any opposite gate once. This already gives $`(17/6-o(1))N`$ at $`C=o(N)`$. It prices each side with arbitrarily many returns. The stronger argument uses (7) instead of this intermediate estimate.
4. The [physical overlap test](overlap.md) keeps the [two-message lower bounds](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/gates.md) and the [earlier gate restrictions](https://github.com/amcnamara/research-complexity/blob/377681ab4c4a913d2ba13162e5507f86a5ad8576/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md) on one tagged family. Two opposite input bits can have linearly many receiving ports. The first gates forced to vary with both maps on each hard game can all be XORs removed on the surviving control cubes. This identifies the failed inference of disjointness. The polynomial-size example makes no claim about the optimum, and the proof of (8) adds no communication charge.

## Stress test for the graph argument

One cannot simply ignore gates used only to enable other entries. Take two bits $x,y$, separate relays of each and a control $t$. Select $`C=(x\land t)\lor(y\land\neg t)`$ on their output paths. Make a private gate $`D=x\land y`$ feeding only the operand of a third entry $`E=k\land\neg D`$, then return $`C\land\neg E`$. At $`k=0`$ either projection is available by the control. At $`k=1`$ the answer is always the product. After cutting into entries, the private gate is outside the output graph and both branches can reach it. With no marks the pair could be declared merged even though the third entry never reaches either earlier operand. In the concrete graph both relays feed $D$ directly. Charging the private gate permits marking one of those two relays. Its prefix then stops before the merge. This is a local adverse case, with no assertion of minimality or of other settings on that tiny graph.

[routes.py](routes.py) reproduces the adverse case in both counts and evaluates all 16 choices of its bits. It also generates 12,000 finite acyclic graphs of three to nine entries, retaining 10,775 with entry paths to the output and all excluded data gates used by operands. Of these 1,410 used marks. On 92,221 same-tree pairs it separately deletes the meeting and recomputes reachability. There were 134,174 pair and outside-entry tests, with no two surviving branches reaching that third operand. It checks the distinct outside subtrees per operand, including 5,033 pair choices with more than two such subtrees. These graphs test the structural prerequisites. Many fail the necessary condition for implementing (7). No claim about the distribution of optimal circuits follows.

## Exposure and comparisons

At starting revision `ff306f978c022f1e65fe49d45e64eeb0fb2772e1` I had worked on related printed grids, feedback and stability bounds with other gate conventions. Before comparing the two assigned arguments I expected that a single opposite producer could fan out to gates that also disappear under the earlier restrictions. I recorded that prediction and the competing possibility of extra local ports. The unrestricted bound arose later. In particular I read and used the component marking of [the related candidate](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/price.md), published after that first prediction. The present derivation is a candidate for review. No independent review is claimed.

* [Checked lower bound](https://github.com/amcnamara/research-complexity/blob/377681ab4c4a913d2ba13162e5507f86a5ad8576/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md) and [original settings](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md) give the earlier leading coefficient $`5/2`$ on this print. [The switched conjunction](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md) has a successor switching both signs, with a candidate coefficient $`11/4`$ using the initial elimination. Here either map can switch between a projection and a product. The new use of the markers is the choice of projection, followed by the height count simultaneously across all trees.
* [Paul, Theorem 1 and Theorem 3, Cases I–IV, pp. 429–437](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=8) supply the projection and deletion methods. [Lemmas 8–9, pp. 438–440](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=12) use paths and mergers for an addressed pair. [Blum, Theorem 3.1, Lemmas 3.3–3.7, pp. 340–344](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4) obtains $`3t-3`$ on $t$ data bits with an addressed XOR inside a conjunction. The coefficient here matches that leading coefficient under a different test, using first-failure lists on the actual print. No address encoder is given for free.
* [Carmosino, Dang and Jackman, Theorem 12](https://arxiv.org/pdf/2604.23958v1#page=8) concerns the De Morgan basis for a multiplexer. [Mishra and Santhanam, TR26-260 revision 1, Theorem 4.1](https://eccc.weizmann.ac.il/report/2026/260/revision/1/download/#page=21) uses an affine disperser. Every completion on our print already has a constant affine subcube of dimension $`2n-1`$ by requesting one projection and fixing its value. Thus a small-dimension disperser premise fails on this representation.

I compared the local semantic and program indexes with primary sources and public searches for gate elimination, addressing, multiplexer, full binary basis and general circuit bounds. Local and some academic vectors were stale. Offline coverage included S2AG CS v2 from 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and Crossref to arXiv from July 2026. Bidirectional searches found 15 citing records for the [Paul conference version](https://doi.org/10.1145/800116.803750), 13 for [Blum](https://doi.org/10.1016/0304-3975%2883%2990029-4) and no outgoing S2AG records on those seeds. The [Paul journal DOI](https://doi.org/10.1137/0206030) did not resolve in that citation graph. The [February](https://arxiv.org/abs/2602.17942) and [April](https://arxiv.org/abs/2604.23958) Carmosino et al. preprints returned 42 and 16 references with no incoming records. The older indexed Mishra and Santhanam title gave no edges, so the revised disperser statement was checked separately. I did not resolve the older Wegener report discussed in the [source comparison](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/sources.md). Priority and the possibility of a stronger applicable result remain open.

## Replay and limits

Use Lean 4.19.0 and the recorded mathlib revision. The encoder is taken from [the earlier pinned source](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/pins.py). The replay checks that its bytes match.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts
for file in lists triples overlap routes; do
    python3 -B -Werror "$d/$file.py"
done
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for file in Projection Budget Merges; do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/$file.lean"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Projection.lean](Projection.lean) checks the contradiction given the two signal dependencies, the two-port obstruction, the tree count and final arithmetic. The first two use no axioms. The arithmetic and induction use at most `propext` and `Quot.sound`.
* [Merges.lean](Merges.lean) checks the local truth-table restrictions for the earlier bound, using at most `propext`. [Budget.lean](Budget.lean) checks its forest and slot arithmetic with axioms among `propext`, `Classical.choice` and `Quot.sound`.
* [lists.py](lists.py) checked 2,880 predecessor-list prints, including all digits at the smaller width and sampled unselected digits at the larger width. [triples.py](triples.py) checked 26,112 joint test prints as detailed in [the construction](triples.md). [overlap.py](overlap.py) checked 8,640 order cases, 4,224 pair cases and 8,192 deletion cases. These are structural replays. Construction for all widths, deletion, graph extraction, paths into operands and the game embeddings are hand proofs.

**Next decision.** Review the reachability implication in (10) with particular attention to paths through other entries and reconvergence into the third operand. For a larger coefficient, the terminal tree count alone can give no gain on a sequence with only one survivor and only three gates saved per deletion. A new step would have to find extra savings on such sequences or rule them out by further control settings. The superpolynomial circuit obligation remains open.
