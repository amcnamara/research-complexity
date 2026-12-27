# A common rectangle of genuine NOs

**PREFIX · [update](../../../../../../OBLIGATIONS.md) · candidate.** The requested rectangle exists at $`\Omega(DB/K)`$ on **each** rejection. One can preserve the earlier time and motion exactly. For each matching column individually, the original YES and every chosen NO can also pay on the same retained sites. A bound of $`\Omega(DB)`$ on every NO for genuine MCSP remains open. Two controls quantify what would have to change to get it.

## Decision

Use the exact [guarded source](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` and [the first cut](../tape2-prefix-compress/return.md#result) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff` before the payload. Here $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, $`B=S\lfloor\log_2 S\rfloor`$, $`k=\lfloor(\log_2 S)/16\rfloor`$, $`K=2^k`$, $`R=32K^4`$, $D=N/R$. Fix rational $`0\lt\mu\lt1/8`$ and real $`0\lt\epsilon\lt1/2`$. Use the full increasing-address table and the ordinary blank-start deterministic machine with one local work head, pausable forward input, no supplied length and one verdict through halt.

For each fixed exact decider and fixed $`A_0\gt0`$, outside mass $`2^{-\Omega(B)}`$ of the original field seed, take any experiment $`\beta`$, payload $u$ and selection $A$ whose history has $`P\le A_0N`$ earlier work moves. Then the [joint exchange](rectangle.md) and [retained-site refinement](sites.md) give a set of $O(RB)$ prefix positions and $`2^{\Omega(B)}`$ edited prefixes on that set. The edits can depend on that machine and row. **Every edited prefix** gives genuine NOs on all $K$ unmodified columns $`s_\beta(u,T)`$, $`T\subseteq A`$. Each actually rules out every completion by a forbidden projection of the entire YES catalogue. The motion assertion is on the indicated columns.

1. Earlier step and move counts, head, control and span are preserved. The positions can be covered by $O(R)$ input intervals of total length $O(RB)$.
2. For each matching suffix there are $`\Omega(DB/K)`$ later unit departures from sites nonblank at the cut, with at most $B$ selected per site, common in order to the original and all the edited runs on that suffix. At every instant through the first $`\Omega(DB/K)`$ moves, $`\Omega(D)`$ sites are still nonblank on each such run. This latter charge uses the parent retention argument. Sites can be rewritten.
3. There are even $`\Omega(D/B)`$ disjoint edit sets with independently mixable alternatives for the decision and clipped-motion conclusions. The stronger common-site claim compares all changes on **one** such set at a time. More generally any integral targets summing to at most $cDB$ can be specified before choosing the sets. This is an allocation of record space. Every time bound concerns an individual execution.

The earlier proof gave separate products indexed by a cheapest continuation on each tile. Here every retained record supplies **one donor with all its stopped continuations**. The same prefix results on all columns. A purported early acceptance would accept a hybrid outside the whole catalogue. An early rejection cannot occur inside the matched history of a deterministic decider. The stronger variant chooses the two edges around a middle interval by **total** traffic across columns and sends the sparse exterior of the common cut tape just once. Even a huge excursion into new space is allowed.

## The factor from the number of endings

| Test | Price per column | What follows |
|---|---|---|
| [Exact MCSP crossing records](ports.md) | $O(N)$ through the cut, $O(DB/K)$ later steps to the recorded point | For one machine, even filtered leftward crossing lists at sufficiently dense old edges determine the prefix jointly across all matching suffixes. No different prefix can match those records for longer on every column. Exact decisions after this point can be expensive. |
| [Actual comparison verdicts](screen.md) | $O(N)$ through the cut, $O(DB/K)$ further steps to a negative verdict on at least one matching suffix | For one decider of the full parent comparison language, every nearby prefix negative on all matching suffixes has such a fast column. The comparison has the same guarded display labels, flips and order of log catalogue size. The rectangle can exclude its positives and genuine positives together. |

Thus maintaining these crossing lists longer fails on a real decider, and the order of rejection time is sharp for the comparison. Neither result supplies a faster exact MCSP rejection just because a structural check fails. A further improvement would need to permit differences in the observed boundary histories and to use genuine labels outside the comparison. One distinct test is whether an actual MCSP YES can be supplied for each early failed check with the same observed part of the tape, even as other parts vary across columns. The known obstruction to splicing disjoint pools does not answer that question.

No deterministic separation follows here. Different guesses can have different histories through the cut, and a nondeterministic rejecting instance has no accepting witness for the substitution. Even on the specified capped histories the balanced price is only $`\Theta(NS^{11/16}\log S)`$ as a scale. This does not settle the [endpoint](../../../../../../STATE.md) or the overall update obligation.

## Comparisons and attribution

* The [guard review](../tape2-check-guards/review.md) at `d359e3139614aac07d72407ef69ec6232240cacc` checks the parent labels and earlier inequality. The new rectangle is unreviewed. [Density](../tape2-prefix-density/density.md) at `79972a714f7be3dd35087fe12e14b4300e4bdde8` supplies tile portions and one representative per name. Its [affine test](../tape2-prefix-density/control.md#obtaining-the-dimension-without-advice) enables the suffix-independent choice among candidate field predictions.
* The [stopped rejection calculation](../../reports/2026-12-27-151842-rejection.md#stop-before-using-soundness) at `5ca7ff84271b80e1587f4ffd45a74407260a0b46` and [MOTION's opposite decisions](../tape2-motion/opposite.md) at `c3d7149bb75bc159b316d5b0d1400e402fd13e09` are prior uses of observing before applying soundness. See the [chronology](../../reports/2026-12-27-162942-motion-attribution.md) at `9c978c159486939e268a5cf863e9a3dd01cb312a`. [SOURCE](../tape2-source-pairs/joint.md#combine-enough-changes-to-force-genuine-no) at `95949b193d4b85e9cce483cfd5368cd45d61c6cb` combines changes across machines on a half-field law. This proof uses the same earlier visits on one machine with a growing number of later histories. It deletes entire projections before joining disjoint batches.
* The [folded-reader test](../tape2-source-folds/separation.md) at `36f03a389612bbd7538d03a45e19a84cf81cbc54` separates the modification pools of different readers. Here one exact machine, one common earlier representation and the varying suffix alone suffice for the trace obstruction. The comparison additionally concerns actual halting times.
* [Pighizzini, cut-and-paste discussion](https://arxiv.org/pdf/0905.1271#page=5) discusses matching crossing sequences in the off-line model. With a separate input, the earlier visits here also carry input cursors and exposed letters. [Thistlethwaite, simultaneous multi-window splicing](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L84-L173) gives a product bound for accepted combinations. [Khanukov, local records and compatibility](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L74-L112) supplies the original-law projection method. Here the products must preserve several partial trajectories before their verdicts and give rejected hybrids. No improvement on unrestricted worst-case bounds from other sources is claimed.
* Program and public index searches covered stopped joint substitution, rejection, crossing sequences and one-tape lower bounds. The local snapshot included S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv through 2026-07. Title and both citation directions for [Hennie's paper](https://doi.org/10.1016/S0019-9958%2865%2990399-2) and arXiv 0905.1271 returned 31 and 12 S2AG citing records respectively with no outgoing references there, plus two Crossref citations to the latter. These are partial discovery counts. Priority remains open.

## Verification

Run from the checkout root.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-rectangle
python3 -B "$d/replay.py"
python3 -B "$d/screen.py"
for file in Exchange Retained
do
    here="$PWD/$d"
    (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Exchange.lean](Exchange.lean) checks the survivor count, catalogue deletion and all-column consequence from joint replay, plus coverage by indices. [Retained.lean](Retained.lean) checks the crossing imbalance on a projected walk, aggregation with separate clips and the incident-edge inequality. Lean 4.19.0 reports `propext` and `Quot.sound` for `survivors`, `routed`, `balance`, `clipped`, `aggregate` and `atSite`, additionally `Classical.choice` for `subtractCatalogue` and `joint`. The actual interface substitution, gate and seed premises, resource bounds, asymptotics and machine constructions remain hand proofs.

* [replay.py](replay.py) uses a finite catalogue with four columns and four tiles. Each sentinel separately permits 128 tile patterns, together only 16. Batching pairs allows 240 alternatives each and gives 232,320 negative executions, including 219,328 different durations and 231,648 changed internal crossing profiles at the same clipped price. The test separates 36,855 changed variable-length examples by their routed records.
* [screen.py](screen.py) compares the binary and four-element fields on eight-bit addresses. Among 65,536 candidate seed words, eight predictions coincide and the rest have separating probes. Among 65,536 pairs of locally coherent range lists, four are globally valid. Omitting the overlap misses 16,380 inconsistencies. Each of 16 individual seed changes between halves has exactly one responsible index.

These are finite checks of specific mechanisms. They do not search for circuits or simulate the entire asymptotic machine.
