# CHECK of ordered ball laws without an inventory

**Confirmed under realization.** For the fixed physical scans and one-isolate compiler there is an effective $C$ for which each test separately is equivalent to existence of **one balanced graph at the prescribed size**. The conclusion concerns existence. It does not identify the input laws with restrictions of one graph or guarantee attainment of their expected type counts.

I read the [parent result](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md) and all supporting files at `53cdd81340f6437c0b64961cebe928439e183bdc` with `git show`. All eight SHA-256 digests, including the result record, matched the pin. The test and exposure were frozen before disclosure. I had substantial prior exposure through the numerical axis and row preorder checks with inventories, the incidence and decision arguments, the compiler and related controls. I cannot exclude incidental prior exposure to this question. I did not recall checking these three implications without inventories. The separate [strip calculation](potential.md) is a post-disclosure check.

## Tests and scope

Write $B$ for the formal sum of the unary vote bits. Use the scheduled sizes

```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad k=\min(n,C(j+1)).
```

| Hypothesis at level $k$ | Feasibility implies existence | Existence implies feasibility |
| --- | --- | --- |
| The first half are exactly the winners | Confirmed. Conditional incidence gives unit corner mass directly. | Confirmed at every level by relabelling. |
| $`P=L[(n-2B)(n+1-2B)]\le0`$ | Confirmed. Defects exclude each other. A row cut finds a supported corner to retain. | Confirmed at every level with $`P=0`$. |
| $`Q=4L[(B-n/2)^2]=0`$ | Confirmed. The geometry gives $`0\le P\le3Q`$ before any vote constraint. | Confirmed at every level with $`Q=0`$. |

I use the [physical scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md) with their actual buffer reuse, select-or-skip actions, inclusive deadline, strict time reserve and holding phase. I assume the [corner tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md), [reciprocal ports and disjointness](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and [square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) with the fixed guards. The answers are jointly named induced closed balls of radius $`R=10c(W+5)`$, including boundary edges. Each positive tuple has one simultaneous simple subcubic extension on the prescribed names **as balls**. Name one is the winning isolate. Other centres must be nonisolated. Test the votes at the observed centres. I address the stronger extension convention below.

Include the whole [preorder observation](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) on queried checked roots. First-row roots $Y$ tie at the bottom, strictly below other roots. Horizontal steps tie. Vertical steps increase immediately among the observed classes or enter $Y$ from a maximum. Ties are preserved by successors, strict order by two nonwrapping steps. Include the inverse tests. All answers restrict together. No numerical rank, global comparison witness or population equations are supplied.

For a positive observation $E$ let $`L_E`$ mean expectation under restriction to $E$, applied termwise. A mixed term uses the union of names, including coincident ones only once, summing all unspecified cross-comparisons. A bounded adaptive transcript is a disjoint refinement by such observations. Its joint law with a fixed test projects back to that test by successively forgetting the extra readings. This justifies both changing the order of queries and retaining a positive path. The graph witnessing the ball extension can change between outcomes.

## Incidences and the first two tests

Write $`M,A,U,F`$ for checked roots, corners, uncovered nonisolates and failures at eligible tail positions. These are sums of indicators. Put $`D=A+U+2F`$. I get the following [recount](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md) whenever two names remain available.

```math
 n-1\doteq 2cM-A+U,\qquad B-1\doteq cM-A-F,\qquad n+1-2B\doteq D.
```

Here $`\doteq`$ denotes equality after applying $`L_E`$. Expand the incidence of a root and a position in both orders. Ownership agrees on their common extension, including the root itself. Each root lists $c$ off-tail positions and $c$ tail positions except that a corner omits one tail position. The only additional vote is the isolate's. Any one unary multiplier can first be retained, so the last identity can be used on each factor of a quadratic with three names. Consequently

```math
 P=L[D(D-1)]\ge0,\qquad Q=L[(D-1)^2],\qquad P=Q+L[D-1].
```

For the sign of $P$, expand over ordered pairs of distinct unit copies of the defect indicators. The two copies of a failure give a positive penalty even on one name. This argument includes the diagonal in the original quadratic. It imposes no positivity on general squares.

**Named winners.** Here $`L_E D=1`$. Retaining a failure would already give two. Every checked owner therefore has a successful tail, which certifies its local rule and joins to checked neighbours. Retain any uncovered ordinary name and a neighbour. A covered neighbour would have an owner with an edge leaving coverage, impossible by adjoining that owner and its tail. Two uncovered neighbours exceed the budget of one. These are small support exclusions, inherited at all levels. Thus $`L_E A=1`$ and the unsigned incidence gives $`L_E M=s^2`$ through $`k-2`$.

**Split test.** Now $`P=0`$ excludes every failure and every simultaneous pair of distinct defect units. The same neighbour test eliminates $U$. Corners are pairwise exclusive. To rule out zero corners in support, write $X$ for the first-column flag and $`W_X,W_Y`$ for the sums of those flags over checked roots. There is a supported root by the unsigned count. For any retained root $a$, the vertical move $v$ satisfies

```math
 {\bf1}_{vx\preceq a}-{\bf1}_{x\preceq a}=Y_{vx}-{\bf1}_{x\sim a}.
```

This includes a wrap tied at the maximum. Reindex the destination by the inverse join, first weighted by $`X_x=X_{vx}`$, then without a weight. The tied first-column mass is $`L_E A`$ and the tied mass is $`L_E W_Y`$, with $a$ included in $E$. If no corner were supported, retaining an $X$ root would contradict the first identity. The [sign transports](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) equate the masses of $X$ and $Y$ to the zero-sign mass by summing the horizontal positive-sign and vertical negative-sign differences. Thus there would be no $Y$ either. The second identity contradicts the retained root's own unit. Fix **one** positive corner answer. Pair exclusion supplies its exact unit in every residual conditioning. The unsigned count recovers $`s^2`$ roots again, now with one fewer available name. This proves the [split step](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#an-intermediate-variant) without a long corner search.

## The centred test

There is a real obstruction to inferring the split condition just from a zero square. In the [abstract exchangeable example](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#why-the-graph-argument-matters) the first factorial moment is $`3/2`$ and the second is $`1/2`$. The centred square at one vanishes but the formal variance is $`-1/4`$. The additional geometry has to enter before excluding pairs. I checked [the proposed inequality](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md) as follows.

Set $`\Delta=D-1`$ and $`l=2\lceil\log_2(2^{15}n)\rceil`$. It suffices to prove $`L[\Delta^2]\ge L[\Delta]/2`$ on the leaves of one bounded experiment. No leaf inherits a hypothesis about the global vote mean or square.

**Partial moves.** Query the eligible tails. Call an owner good if any succeeds and count the others by $H$. Each bad owner has at least two failures. A good source certifies a checked target with a reciprocal port even when that target is bad. Thus each forward direction has exactly $H$ missing good incoming steps in conditional mass, by summing the incidence of a used edge. At a retained row $a$ use

```math
 X_{vx}({\bf1}_{vx\preceq a}-Y_{vx})=X_x{\bf1}_{x\prec a}
```

on good sources alone. Subtracting omissions bounds the tied first-column mass by $`L_E(A+H)`$ and, without $X$, the row mass by $`L_E(W_Y+H)`$. For the sign identities restrict further to good targets. Each side loses at most $`2H`$ in root mass. Each omitted sum of two bits has mass in $`[0,4L_E H]`$, so the two sides differ by at most $`4L_E H`$ in each direction. Hence $`L_E W_Y\le L_E(W_X+8H)`$.

**Initial experiment.** Read name two. On an uncovered answer adjoin a neighbour, testing its owner if needed. Otherwise start at the owner of two. Stop at a bad owner. Such exceptional leaves witness at least two units, either two uncovered positions or failed tails. Delete two witnessed copies and write $`D=2+D'`$. Products of terms of $`D'`$ are nonnegative, which suffices.

Try $l$ good vertical steps forward before wrapping, then if necessary backward from the original owner, stopping at $Y$ without crossing the cut. If both trials are short, the list from the minimum to a wrapping maximum exhausts the possible classes by immediacy. For $`r\le 2l`$ classes the preceding bounds give, in conditional mass,

```math
 W_X\le r(A+H),\qquad M\le r(W_Y+H)\le(r^2+9r)D.
```

For $`n-1\ge3(2c((2l)^2+9(2l))+1)`$ the unsigned count forces $`L_E D\ge3`$. This persists after adjoining one more unary test. Sum the resulting bound against each unit of $D$ to get $`L_E D^2\ge3L_E D`$, which gives the desired inequality.

**Long strip.** The retained increasing list distinguishes all heights. Among intact strips based at its bottom row, keep horizontal joins avoiding $X$ at the target. Let $S$ count starts. I checked $`D\doteq S+J`$ with $J$ a sum of nonnegative integral test terms in [the charge calculation](potential.md#partial-steps-and-their-charges). In particular, a good predecessor with a broken strip charges the first bad cell once. Its tie to the retained list recovers the height, and the incoming reciprocal port recovers the previous good cell. Checking the reverse path and the original horizontal step gives an inverse on the charged events. This justifies a subtraction in mass without multiplying the error by $l$.

Commuting steps preserve the multiplier word and pass the carries across each kept edge. In [the carry calculation](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip) the two products are powers of two and three. Their product is at least $`2^l`$. Reduction of the telescoping identity modulo the larger product $m$ therefore gives consecutive intervals of lengths one to six with $`m\ge2^{15}n`$. I checked both endpoint conventions. For the retained word, let $p$ be the retained beginning and $`C_z`$ the coverage at $z$. Over $`(p-t,p]`$ the difference $`C_p-C_{p-t}`$ equals the mass of starts inside less ends inside, marking an end **just after** its interval. Kept joins cancel at the same residue.

In [the submitted averaging step](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#average-the-cut), $Z$ averages $`C_{p-t}`$ over $`m/3\le t\le m/2`$. The identity $`\Delta\doteq R_*-Z`$ counts in $`R_*`$ the residual $J$, starts of other words, starts outside the arc, ends inside and extra coverage at $p$, averaged over this band. Total coverage is at most $`6n`$ in expectation under each allowed further test. Every band used has at least $`m/16`$ residues, so its average costs at most $`1/4`$.

* A positive residual term witnesses two defect units, with a neighbour refinement for an uncovered name. A start of another word or extra coverage at $p$ adds a unit to the retained one using the same band.
* After fixing an outside start, every arc for $`m/8\le t'\le m/4`$ keeps it outside. An inside end stays inside for $`5m/8\le t'\le3m/4`$. These inclusions hold even when a mark meets an endpoint. Thus each term of $`R_*`$ forces conditional mean of $`\Delta`$ at least $`3/4`$.
* In the mixed product with $Z$, the full original band for $Z$ remains available after conditioning on a term of $`R_*`$. Using just the same selected residue in both terms would lose the estimate.

Substitute the identity against $`\Delta`$ and against $Z$ separately. The resulting $`L[Z^2]`$ is a sum of nonnegative joint products.

```math
 L[\Delta^2]=L[\Delta R_*]-L[ZR_*]+L[Z^2]
 \ge \tfrac12 L[R_*]\ge\tfrac12 L[\Delta].
```

My [alternative proof](potential.md#three-fixed-functions) uses three fixed clipped linear functions. For each positive term in the middle expression one outer expression gives **that very event** coefficient one. Its diagonal lower bounds the mixed product, with total error at most $`36n/m`$ times the middle mass. This avoids the second choice of distance. Both proofs use the same strip input. Averaging the initial leaves restores the original pair probabilities. Thus $`P=Q+L[\Delta]\le3Q`$, which proves the third implication via the second.

## From the recovered counts to one computation

Use $`k'=k`$ for fixed winners and $`k'=k-1`$ after fixing a corner for either scalar test. Every subsequent use of a residual law retains that corner if needed. Under any positive external $E$ of size at most $`k'-3`$, sum the joint masses of tied checked pairs $`(a,x)`$ with $`X_x=1`$. Conditioning first on the whole answer at $a$ gives unit tied $X$ mass. Conditioning first on $x$ gives the tied mass $`L_{E,x}W_Y`$ in that refinement. The sign transport applies **inside** this latter conditioning. Hence

```math
 s^2=L_E M=L_E(W_X W_Y)=L_E(W_X^2).
```

The cost beyond $E$ is an anchor and two endpoints. Each small support exclusion was already verified on a small tuple with its tails and persists by restriction. No fresh tail certificate is needed simultaneously with a maximal $E$. The tied pair includes repeats. Interchanging the two sums is legitimate even if either root was already observed in $E$. Replacing the right side by a product of means would be unjustified.

I checked [the supervisor's proposed weighting as implemented](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#a-positive-change-of-measure) on atoms through $`k'-1`$.

```math
 p'(E)=\frac{s\,p(E)+\sum_x p(E,X_x=1)}{s+L W_X},\qquad
 L'_E T=\frac{sL_E T+L_E(W_X T)}{s+L_E W_X}.
```

The first denominator is common. Sum each numerator term over finer answers including comparisons with $x$. The union with $x$ always fits, establishing restriction and normalization. The term $`s\,p(E)`$ preserves positive support, so all required extensions and zero events survive. Apply the second equation to unary totals at $`|E|\le k'-3`$. The tied-pair identity gives $`L'_E W_X=L'_E W_Y=s`$. The extra conditioning in each weighted summand still has the two spare names needed for the root and corner identities. Thus $`L'_E M=s^2`$ and $`L'_E A=1`$.

**Adverse control.** [weight.py](weight.py) tests the distinction between a fixed second moment and a fixed first moment. On $`N=10`$ flags through level five, for a particular pattern of length $m$ with $r$ ones use the probabilities

```math
 \frac{p_5+2^{-10}p_{-5}}{1+2^{-10}},\qquad
 p_t=\frac{(t)_{\underline r}(N-t)_{\underline{m-r}}}{(N)_{\underline m}},
```

where subscripts denote falling factorials. The signed formula restricts by splitting on the last bit. Actual local atoms are positive. Add an independent fair bit to each flag, keep just the induced comparisons between these sums and erase the keys. On 63 positive observations through three names the conditional second moment is always 25. The ten first moments range from $`9785/2139`$ to $`10345/2027`$, on both sides of five, including negative formal variance. Weighting by five plus the formal total recovers the $`p_5`$ tables through four names. The script checks 25 deletion maps. This control tests the algebra with comparisons only. It makes no claim that the flags satisfy the graph rules.

**Inventory audit.** I compared the [earlier order proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md) and [my earlier check](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md) against these four identities through one less than the usable level $`k'-2`$. All further expectations are in the new laws.

1. [Cancellation](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md) now gives every retained row mass $s$, unit first and last positions and a unit head per tape. For heads, noninitial arrivals through the weak prefix pair with departures in the strict prefix. The initial contribution is one. A backward-closed violation absent at $Y$ contradicts the same prefix subtraction at a retained violation. The horizontal strip keys use the row mass, cut and local digits.
2. [Time recovery](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md) retains $`j+2`$ first-column readings. If End is late, clipping the relay positions forces at least $`(j+3)^d`$ ticks, too many. Otherwise a horizontal prefix reads timer digits in base $`g+2`$ for the observed guess $g$. Summing increments gives $`S(g)=s`$, hence $`g=j`$. This needs the column mass **after** retaining the path. A numerical rank common to all extensions of an unmeasured block is unnecessary.
3. [Tape transfer](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md) uses a single measured representative shared across each tuple and two for a step. Its unit normalization holds after retaining any tested term. The shorter stack's constant moment supplies the displacement of the position feature under a push, including a blank push. Marker counts come from blank initialization and induction on the chosen history. Their bound uses actual space with the specified buffer reuse.
4. For [choice exhaustion](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md), minimize the last measured time of any simultaneous $`j+1`$ marks. Another earlier mark would give an earlier endpoint after restriction. The first $j$ therefore exhaust the prefix. The measured cut would force one further enabled choice in the genuine prefix, contrary to the physical bound $`|e|2^a\le j`$ for table $e$ and suffix length $a$. A longest list exhausts the whole history. The [individual time laws](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/DecisionMass.lean) suffice for the count step. The witnesses need no common assignment of numerical times to all possible observations.

This obtains an accepting history with exactly $`s-1`$ transitions, hence one balanced graph of size $`2cs^2`$. Conversely the compiler gives one actual square and one isolate from a balanced graph. Label the isolate one, the remaining winners in the rest of the first half and all other vertices in the second half. Restrictions of its actual balls and row order give simultaneous point masses for all three tests. At full level a positive atom's extension suffices directly. The vote total is integral and $n$ is even, so both scalar polynomials are nonnegative there and vanish only at half.

## Levels and costs

**Observation budget confirmed.** The strip inequality is a separate calculation in the original law. A path through $`2l+2`$ steps needs at most $`(2l+3)(c+1)`$ centres for all owners and tails. The initial two trials, two strips for a join, one reverse path and its forward checks, and any one further multiplier of the same kinds fit the proposed $`10^5(c+2)(l+2)`$ bound with room for the incidence and inverse tests. Summing over the names, words, marks or distances does not retain them simultaneously. The [old level](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#effective-level) needs two additional names for fixed winners and three for a scalar condition. These are separate requirements on $k$. With $`C_0`$ from the old proof, the proposed choice

```math
 C=C_0+10+10^5(c+2)(34+2\lceil\log_2(18c)\rceil+4d)
```

covers both by $`n\le18c(j+2)^{2d}`$ and $`\log_2(j+2)\le j+1`$. Raise $C$ to reach full level over the effective finite exceptions. The short-order threshold compares an exponential lower bound in $`\lfloor\log_2 n\rfloor`$ to a fixed quadratic upper bound there. This supplies an effective cutoff.

**Extension qualification.** The [parent's union test](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cost.md#a-direct-linear-program) is exact for the balls alone. Retest degree and recompute every induced ball in the union of mandatory edges. All reported vertices retain their paths. Extra vertices or induced edges in a recomputed ball cannot disappear in a graph containing the union. Keep name one isolated and check ordinary centres are nonisolated. If the graph witnessing the tuple itself must have exactly one isolate, use the following completion as well.

* Each mentioned ordinary vertex already has positive degree, from its path or its centre test. With no unseen ordinary vertices the union works. With two or more, join the unseen ones in a separate path.
* With exactly one unseen ordinary vertex, it needs a neighbour among the mentioned ordinary vertices with degree below three, **outside the strict interior of every reported ball**. Otherwise adding the edge overloads that neighbour or reveals the unseen name. Conversely one such edge attaches a leaf and changes no reported ball.

For example, at radius at least two, two disjoint visible edges with one centre on each, an isolated name one and one unseen ordinary name pass the balls-only test and fail this stronger test. [completion.py](completion.py) compares the criterion with all subcubic graphs on five ordinary labels, fixing the isolate separately. Among 10,228 distinct radius-one tuples, 9,783 admit a sole-isolate extension. With exactly one unseen ordinary vertex the counts are 1,580 possible and 445 impossible. At radius two the totals are 17,448 and 15,303, with 720 possible and 2,145 impossible in that case. This distinction concerns individual tuples. The proof works with the weaker ball condition and the converse supplies the stronger one. Neither the existence verdict nor the asymptotic upper bounds change.

**Decision upper bounds confirmed for each variant.** Sizes outside the schedules are rejected. The following statements concern size as input.

* Explicit tables, one-centre deletion equations and nonnegative variables normalized at the empty observation suffice. Quadratic expressions are linear in singleton and pair probabilities. At most $`3\cdot2^R-2`$ names occur in a ball and $`(k+1)^k`$ rank assignments suffice. The bit cost is $`n^{O_R(k)}`$ by [polynomial bit complexity of rational linear programming, slide 6.52](https://www2.isye.gatech.edu/~nemirovs/OPTITR2024.pdf#page=464). The lower bound $`\binom nk\ge(n/k)^k`$ concerns writing a table per set.
* Averaging over relabellings fixing the isolate and any winner classes preserves every linear constraint. Use mass per named tuple. For deletion fix all old names and the particular extra centre, which can already be mentioned. Count assignments to remaining fresh names by class falling factorials divided by automorphisms fixing the prescribed data. This is the orbit size under the stabilizer. Count global ordered pairs with their roles fixed. Local records and local permutations take $`2^{O_R(k\log(k+2))}`$ possibilities, with multiplicities using $`O_R(k\log(n+2))`$ bits. The compressed upper bound is $`2^{O_R(k\log(k+2))}\mathrm{poly}(\log(n+2))`$.
* Under the specified scans and [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md), the branch bound gives the stated $`2^{O(j)}\mathrm{poly}(n)`$ simulation cost. Binary membership uses one graph with all votes counted there. The linear-output reduction lands on schedules, giving NE-completeness under those reductions. Writing the unary image of such a reduction takes single exponential time, and conversely an E procedure on the binary length costs polynomial time in the unary size. Thus polynomial unary decision is equivalent to $`\mathrm E=\mathrm{NE}`$ under these premises. The observation count gives no general running-time lower bound.

**Controls and conditional sharpness.** The [two-mode control](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) uses its own compiler and side-scale level, at least $`\min(n,800(R+W+5)s)`$ with a finite initial increase as necessary for the square estimate. The odd total excludes the parity mode. The other mode takes $`3N+5`$ transitions for $`N\ge1`$. After division by $`2c`$ and a perfect-square test, the side must be divisible by three and at least nine. This uses the [recount](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md) and the [side-scale split result](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md). On the universal schedule the [empty-table controls](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) have $`j+1=J2^a`$ for their respective fixed prefixes, with acceptance at entry or a stuck initial state.

I confirm only the transfer of the observation lower bound **conditional on** the [physical parity marginals](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md) and their [named pushforward](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#pushing-the-laws-forward). At most $`(2R+1)^2`$ letters per ball are needed there. The slot names already determine the row, so the comparisons cost no additional letters and restrict together. Prescribed winners give both scalar tests by expanding the pair sums. Thus on that rejected subsequence levels through a small positive multiple of $j$ still pass, conditionally. This is no new verification of the supporting construction or a verdict for other layouts.

## Attribution and verification limits

[The prior comparison](https://github.com/amcnamara/research-complexity/blob/088239cb8ff81f8b165a71eb0399d29b565dcec9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md) and [the supervisor's incidence argument](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md) distinguish a split certificate from arbitrary conditioned moment identities. [Burer and Letchford, Proposition 12, equation (7)](https://sburer.github.io/papers/037-miqp.pdf#page=14) give the split polynomial on an integer lift by taking all entries of the vector equal to $`-2`$ and scalar $n$. [Arratia, Goldstein and Kochman, v3, equation (9)](https://arxiv.org/pdf/1308.2729v3#page=6) give the bias identity for an actual nonnegative variable. [Konstantopoulos and Yuan, v4, Appendix A.1](https://arxiv.org/pdf/1501.06188v4#page=22) give a necessary covariance bound for finite exchangeable extension. None of these comparisons supplies the strip inequality or the conditional tied-pair identity for the present laws.

I checked program and historical searches, the semantic and Lean indexes, and primary statements on split inequalities, size bias and finite exchangeability. I sampled references and citations under preprint and publication identifiers, including [size bias](https://doi.org/10.1214/13-PS221), [exchangeability](https://doi.org/10.1090/tran/7701) and [split inequalities](https://doi.org/10.1007/s10107-012-0609-9). The first two DOI lookups missed locally. Coverage included the November 10, 2026 CS snapshot with citing years since 2020 and abstracts since 2018, July 2026 Crossref links and arXiv release 316 through December 25. The history index was stale and citation and edition coverage incomplete. Priority remains open.

* I replayed [Tilt.lean](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/Tilt.lean), [CutSquare.lean](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/CutSquare.lean) and [Potential.lean](Potential.lean) on Lean 4.19.0 build `6caaee842e94` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The 11 pinned and six additional declarations report only `propext`, `Classical.choice` and `Quot.sound`. They verify algebraic consequences of the stated identities, clipping and joint table bounds. Construction of the identities in the ball laws, the level estimates and the graph and machine implications are hand arguments.
* [cuts.py](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cuts.py) reproduced 18,585 frame cases, 443,358 arc checks and 1,552 abstract laws. [strips.py](strips.py) independently checked 209,820 partial maps, including 288 with multiple charges and 2,736 with a charge at height three, plus 111,042 intervals and 19,440 concatenations. The additional weighting and extension controls above are finite tests only.

```sh
set -eo pipefail
rev=53cdd81340f6437c0b64961cebe928439e183bdc
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free
run=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
git show "$rev:$src/cuts.py" | python3 -B -
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for f in Tilt CutSquare; do
    git show "$rev:$src/$f.lean" | "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin
  done
)
for script in strips weight completion; do python3 -B "$here/$script.py"; done
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Potential.lean"
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
