# Recounting after adaptive queries

CHECK of [short returns](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md) and [row gluing](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/square.md) at `b291d19f5068e2a5bee202b845d6df31a5ffa0d4`. The existence implication and convex-hull conclusion survive the attempted changes of origin, size and seam.

Here is an independent test of where the count information is needed. **The two upper conclusions already hold for the vector of unconditional expected type counts, without prescribing a histogram or assuming integrality.** Keep consistency, simultaneous extendibility of each positive tuple, one isolated name and the prescribed winning names. Recover the original conclusions by equating that vector to the assigned $H$ at the empty tuple. The resulting distribution need only realize the histogram in expectation. The two separations require their own checks with the full conditioning requirement.

Use the specific [one-isolate geometry](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md), [port checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and [square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md), including the independent sign and multiplier fields. The spectrum formula alone would be insufficient. Write $H$ for the histogram to distinguish it from the horizontal move $h$. Use the assigned even $`n\ge6`$, $`R=10c(W+5)`$, $`s=\max(1,\lfloor\sqrt{n/(2c)}\rfloor)`$ and $`k=\min(n,200(R+W+5)s)`$.

## Full level and local semantics

At $`k=n`$ take the full law and one extension for each positive atom. The guards are correct because there is one isolate and at least five nonisolates in a subcubic graph. Thus every extension is balanced with the given winners and the mean of the histograms is $H$. Under the full assigned equations there is even attainment. Condition on $`n-1`$ answers and subtract their known type indicators. The remaining probability vector is integral and sums to one. This includes the case of a single-cell history.

Suppose now $`k\lt n`$. A checked cell here passes the geometric test with its four neighbours. Its own letter rule is a further condition. A position sees its possible root within $c$ steps. With arm length $P$ the hub distance $`L=2P+1`$ satisfies $`c=4L+7`$. The parse at a root, the join to a neighbouring root and that root's parse have slack even allowing $`4c`$ per parse. For the vote, count the initial layer tests through $`c+P+1`$, the tail, at most $`W+1`$ moves of $`3L`$ steps, and a final cell check. These bounds fit strictly inside $R$, including the one additional edge to test exhaustiveness. This uses the [fixed ballot](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md), with its global guards given. It never infers an exterior degree at distance $R$.

In a joint extension a shared cell position determines the same nearest hub by the exact arm, leaf and opposite-tip checks. Its codes determine the role and the inward path to the root. Thus owner and slot coincide in both readings. These local facts, eligibility and the vote are functions of the unlabelled rooted type. Actual pointer comparisons still use names.

## Sampling with a changing list of names

Pad the possible answers to a common finite set. Give a multiset $D$ of pairs of names and answers mass $p(D)$ by forgetting repetitions, using zero for contradictions. For a transcript shorter than the budget, for any proposed next name $x$,

```math
  \sum_y p(D+\{(x,y)\})=p(D).
```

Restriction gives the formula for a fresh name. For a repeat only one answer can survive on a positive record. Thus a choice made as a function of the previous answers has the same splitting law. The leaf record of a deterministic query tree determines its branch by running the tree against those answers. The formula also works for branches of different lengths. A repeated request can be contracted before counting depth.

For two explorations after $D$, each specified in terms of its own previous answers and the fixed record, give a pair of leaves with records $A,B$ mass $`p(A+B+D)/p(D)`$. When the sum of their depth bounds and $`|D|`$ fits, summing on either side recovers exactly the standalone law. The proof uses the splitting identity up one tree for each fixed leaf of the other tree. [Experiments.lean](Experiments.lean) proves this summation, preservation of any observable of the first record and interchange of the leaf sums. It does not require an ambient sample space of graphs.

Two uses of this rule must be distinguished.

* To compare probabilities retain the entire bounded joint experiment. In particular a test at an endpoint found by following a path is justified by summing over **fixed** possible names there.
* To rule out a bad supported answer, extend a positive record, rule out the bad answer and restrict again. A restriction of a positive record stays positive. No conditional probability is transported through forgetting a name by this second argument.

## A second way to count the roots

Take **any** fixed positive transcript $D$ leaving two spare requests. Write $`m_D,A_D,u_D,f_D`$ for the sums of conditional probabilities of being a checked root, a checked corner, an uncovered nonisolate and an eligible nonvoter respectively. These are real numbers. Define $H$ by the corresponding empty-transcript sums for each rooted type. This agrees with the supplied $H$ when one is given.

For one putative owner and one slot name read both answers under $D$. In the common extension a listed slot and that name's owner test agree in both directions. Sum both readings over pairs, allowing the owner to list itself. This counts $c$ off-tail slots per root and $c$ eligible tail slots less one for each corner. Every nonisolated winner is eligible, and **the number of winners under this conditioning is still exactly** $`n/2`$ because their names are fixed. Hence

```math
 n=1+2cm_D-A_D+u_D,\qquad n/2=1+cm_D-A_D-f_D,\qquad
 A_D+u_D+2f_D=1.
```

[Glue.lean](Glue.lean) checks the resulting bounds and the final recount. Two spare names are important for the incidence comparison. We make no substitution of pair information after conditioning on $`k-1`$ centres.

1. A positive answer at an eligible failure would give $`f_D\ge1`$ when it alone is retained. The third identity rules this out. Every positive root observation can therefore be extended to its first tail name, which must win. This supplies checked destinations, inverse joins and the starting rule.
2. Suppose a name has a positive uncovered nonisolated answer. Take that alone for $D$. It names a particular neighbour. In any positive extension to that neighbour, coverage there would allow queries to its owner and first tail. In the common graph extension all edges from the covered cell go either inside it or to checked cells. This contradicts the first answer. The neighbour must therefore also be an uncovered nonisolate with conditional probability one. Now $`u_D\ge2`$, again impossible.
3. The exclusions hold in all positive records by restriction. Substituting gives $`A_D=1`$ and $`m_D=n/(2c)`$ for every $D$ leaving two spare names. In particular one positive corner answer excludes any distinct second one, and the conditional root sum after reading the axes is fixed.

The parent first uses empty integrality to exclude failures, and the assigned singleton identity to exclude uncovered names. Both steps check out. This alternative recalculates the two quantities actually needed, without recovering an arbitrary conditional type count. The [related signed and unsigned incidences](https://github.com/amcnamara/research-complexity/blob/088239cb8ff81f8b165a71eb0399d29b565dcec9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md#interface-to-the-proposed-one-isolate-test) consider a different setting with no prescribed nonisolated winners. The second identity here uses the prescribed votes for every short transcript.

## Why an undiscovered component cannot take up the slack

Put $`m=n/(2c)`$ and $`t=\lfloor\sqrt m\rfloor=s`$. Indeed $`m\ge1`$ by the corner mass. Here $m$ is still only a sum of probabilities. The rounding cases matter.

**Path comparisons.** From a positive reading at a root we know the neighbouring names. The first-tail certificate forces the four checked destinations. A positive path observation therefore has reversed edges and commuting forward diamonds. A negative step can be moved past a perpendicular step using the forward diamond at the appropriate preceding vertex and reversing the required edges. Test this using the predecessor, the two intermediate vertices, the endpoint and the one tail certifying the rule there at the base. Swap perpendicular letters and cancel inverse neighbours to compare two paths with the same signed totals. Retain both endpoints, the comparison path and the current path while changing one intermediate name, then restrict. Repeated names cause no conflict because queries reuse answers. This proves equality on supported paths. It does not assert that all paths were jointly sampled.

**A target must see all its matches together.** Fix one positive answer at a root $x$ and the four axial paths through distance $t$. If there is no relation $`h^a x=v^b x`$ for a nonzero pair with $`|a|,|b|\le t`$, consider each possible target $y$ in turn. Read its reverse vertical path of length $t$ if it is a root. In this **one experiment** count all matches

```math
 h^i x=v^{-j}y,\qquad 0\le i,j\le t .
```

Two matches would yield a forbidden relation by taking differences, even if a single axis returns to itself. Thus the conditional sum over targets of expected matches is at most $m$. For a fixed pair, adjoining a forward path from $`h^i x`$ shows the match is equivalent to the forward endpoint being $y$. The law of this forward path is independent of which extra comparison is summed out. Summing first over targets gives one per pair. The resulting $`(t+1)^2\gt m`$ is impossible. Mere pairwise exclusion in distinct experiments would not give that bound.

**No missing mark on a returning axis.** The transport identity for a bounded observable summed over possible root names follows by adjoining one edge to its experiment. Expand by ordered pair of endpoints. A forward edge read at one end equals the reverse edge read at the other end, so summing on either side gives the same value. Use this on the original laws, before conditioning on a particular corner. For a fixed relation take the event that it occurs and one nonzero axis misses its mark on the forward segment from zero up to but excluding the absolute displacement. Translating the relation preserves it. The mark sequence on that axis repeats at the displacement by transverse invariance, also for negative displacement. Thus the event is invariant under both moves.

Write $`P_+,P_-,Z`$ for the three sign indicators. On uncut horizontal steps the increase of $`P_+`$ equals $Z$ at the source. On a cut the source is nonnegative and the target nonpositive. This gives, with the corresponding reversed signs vertically,

```math
 P_+(hx)-P_+(x)=Z(x)-X(hx),\qquad
 P_-(vx)-P_-(x)=Z(x)-Y(vx).
```

Summing on the invariant event shows that both flag masses equal the zero-sign mass. One flag mass vanishes, so all three vanish. Any violation visible in a further bounded experiment would project to a positive violation of this equality of nonnegative masses.

For a return $`v^j x=h^i x`$ with $`j\gt0`$, keep the word of $j$ multiplier pairs above $x$ on a positive part of that event. This refinement is invariant **under horizontal steps** by commutation and absence of cuts. Vertical invariance of the word would be unjustified and is unnecessary. Sum the digit at each height over this part with root weights. The carry contributions cancel by horizontal transport. Successive positive sums double or divide by three as prescribed by the word. The final sum equals the first by transport through the signed horizontal shift, even though the digits at the two endpoints need not agree at the starting column. A nonempty product cannot equal one by unique factorization. For negative vertical displacement reverse the relation first.

For a purely horizontal return of length $p$, a whole row sum along its $p$ steps lies between $p$ and $`6p`$ with repetitions counted. The two-row experiment gives each supported sum a successor in that same finite set of supported values via doubling or division by three. A directed cycle would give the identical contradiction. This second argument does not assume a path into a later row can be iterated indefinitely in one law.

**Pure returns and the endpoint.** A horizontal return now sees $X$. If the first $p$ vertical positions miss $Y$, retain also their predecessor. Compare successive closed rows of length $p$ over this vertical segment, two at a time. Each row has a zero by the horizontal identity. All $p$ vertical steps are uncut, so the expected number of negatives increases by at least one at every step under this common conditioning. The final count is at most $`p-1`$. Omitting the predecessor would lose the contradiction. Interchange signs and axes for a vertical return. Consequently the two forward distances $I,J$ to the respective flags always belong to $`\{0,\ldots,t-1\}`$.

## Saturation, seams and the histogram

Condition on a positive corner answer $z$, retaining its name. Each root reaches that corner by $I$ horizontal and $J$ vertical steps because the marks persist transversely. For each pair $`i,j`$ and each name $x$ compare its coordinate reading against the inverse word of that pair from the corner. The event that $x$ is a root at this pair implies that the inverse endpoint is $x$. Thus the sum of coordinate probabilities over names for this pair is at most one. All pair sums together are exactly $m$. Now

```math
 t^2\le m\le t^2.
```

This forces the exact square even just below the next one. Every pair sum and then every termwise comparison is tight. In particular the inverse word has the right coordinate almost surely. Two real names read at the same pair must coincide by the joint comparison. This excludes a smaller occupied square with unused mass.

Moving east preserves $J$ and decreases positive $I$ by one. From $`I=0`$ a successor at $`i'\lt t-1`$ would have a second predecessor at $`i'+1`$ by the inverse experiment for that coordinate. Uniqueness of the inverse edge would force $`0=i'+1`$. Thus the east step wraps at zero with no shift. The vertical conclusion follows by exchanging directions. Negating the distances modulo $t$ gives increasing cyclic coordinates.

Read a prescribed row by the canonical vertical path from the corner to column zero and then the horizontal walk. The same procedure works wherever that row is used. A positive collection of rows has all its coordinate and port comparisons correct because any one violation could be tested with spare names. The joint laws project correctly by the leaf calculation. Compare the [earlier discussion of fixed row procedures](https://github.com/amcnamara/research-complexity/blob/799d270a671ee31a64bb82a5872c0a05467a8e63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/comparison.md#what-a-transfer-has-to-pay).

Set $`b=R+W+2`$. For each height take the rows within cyclic distance $b$ together with the first and last $b$ rows, dropping duplicates. Each row belongs to an interval of bags in ordinary height order. A row near a seam is permanent, and a nonpermanent row can never be reached by wrapping within radius $b$. Consequently the shared rows of a new bag and its predecessor are exactly the overlap with the entire past. For each fixed assignment to them use the product of the past and new masses divided by the common mass, or zero on a zero fibre. [Glue.lean](Glue.lean) proves both marginal identities and support preservation even with zero probabilities. This glues the **letters only**.

Every rule walk and equality comparison is now within a bag at its source. Hence every supported complete array is a true square, with one common joint instruction on every active row, a legal stop at time $`s-1`$ and no transition through the final cut. Build its port graph with the shortened corner tail and the isolate. Put name one at the isolate and biject the remaining winning and losing names to their corresponding slots. This constructs balanced graphs with exactly the required names. It makes no claim to align names throughout the original observations.

For each fixed slot, the surrounding bag includes every cell within $`R+1`$ grid steps. On one positive bag reading all slots there are distinct across different cells, all exits through the ports have the prescribed destinations where needed, and the checked cells exclude extra incidences. Each assertion can be tested separately at that fixed reading. In a common extension a path of length at most $R$ cannot escape the patch. Edges joining two boundary vertices are also prescribed. The unlabelled type at the slot is therefore determined by the bag letters. A query to its listed name has exactly that type. Conversely, for any fixed nonisolated name, query its owner and read the owner's coordinates. Compare one coordinate and slot at a time with the traversal. By saturation and disjointness these tests identify the same slot in both directions.

Let $`g_T(z)`$ be the rebuilt expected count of type $T$ under corner answer $z$. Summing the last comparison and adding the isolate gives

```math
 g_T(z)=\sum_x \Pr(T_x=T\mid z).
```

Under the assigned conditional equation this is $`H_T`$ already. As an independent check, let $z$ now run over all possible corner name and answer pairs, weighted by their original one-name masses $`p_z`$. They sum to one. Given **any** one answer at $x$, the recount still gives corner mass one. Thus even without the conditional equation,

```math
 \sum_z p_z g_T(z)=\sum_x\sum_z \Pr(T_x=T,\ z)
 =\sum_x\Pr(T_x=T)=H_T.
```

The middle step splits on each complete answer at $x$, including the case when it is itself the corner. This is a mixture of separately rebuilt distributions with the same weights for every type. It never conditions the entire joint family on a disjunction over all names.

## Resource check

A signed reading uses $`4t+1`$ centres. The target test adds at most $`2t+2`$. At the transport or strip steps, even four signed readings, four paths of length $`6(t+1)`$ and twenty temporary names fit in $`100(t+1)`$. Local certificates can be released once an individual contradiction is excluded. Counting a row at $`2s+1`$, two whole bags, the retained corner, one slot and its owner, and the extra comparisons cost at most

```math
 2(4b+1)(2s+1)+3+100(s+1)
 \le (24b+209)s\lt 200(R+W+5)s .
```

The recount uses only the initial short records with two spare names. The full-level case was handled separately. This charges simultaneous centres only. It does not bound work to specify or solve the system.

## Replay and limits

Run the following at the repository root with the project Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for part in Experiments Glue; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$part.lean" || exit
  done
)
```

`mass`, `projection` and `recount` use `propext` and `Quot.sound`. `interchange`, `splice`, `mix` and `defects` also use `Classical.choice`. The splitting semantics, geometry, path and cost comparisons and interpretation of the sums are hand arguments. The alternative recount is derived here from the same local readings and fixed winners. Its relaxed premise has no separate CHECK verdict.
