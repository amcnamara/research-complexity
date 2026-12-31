# Independent check of the apex summand and the accuracy bound

**Verdict.** Both exact equivalences and the simultaneous accuracy statement are confirmed under the assigned hypotheses. I checked the [published result](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/results/po-sum-centers.json) and its linked ticket `po-sum-centers` at `3383abdb236b32a7d2bcea2534994f72bce66141`. All $24$ hashes matched the pin.

| Statement | Finding |
|---|---|
| Generic simple apex coverage if and only if $`P+C=Q+K`$ | Confirmed. The height coordinate supplies the unit of length needed for exact subtraction. |
| The same coverage if and only if $`P+C=T+K`$ for some nonempty compact convex $T$ | Confirmed. Every such $T$ equals $Q$. |
| One graph per dimension and prescribed precision | Confirmed. Both displacement guarantees and both inclusions hold for the same graph. At every generic simple wall of weight at least two all wires expose points. |

Fix $`k\ge 2`$, $`N=1+k+\binom{k}{2}`$, apex $`e=(1,0,\ldots,0)`$ and $`c_x=(0,(x_i)_i,(x_i x_j)_{i\lt j})`$ for binary words $x$. Let $C$ be the hull of these base vertices and $K$ the hull after adding $e$. The finite acyclic graph takes signed prices and zero as inputs. Its wire polytopes start at coordinate points and zero, with Minkowski sums at additions and convex hulls of unions at maxima. Each physical binary addition or maximum costs one. Evaluation is exact, with unrestricted depth, sharing, repetitions and fan-out. There is no randomness or designated output. Sum all physical maximum-wire polytopes once each to form $P$, including unused maxima. Set $`Q=P\cap(P+C-e)`$ with no complexity bound on $Q$.

I disclosed my earlier reviews `po-check`, `po-check-wall` and `po-check-flags` and froze the tests before disclosure of this source. I tested exact subtraction on price segments, then probed the proposed displacements with a second price. This verdict covers only the assigned statements in [moves](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md), [pairwise comparisons](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/rays.md#pairwise-comparisons) and [precision](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/precision.md).

## Exact subtraction

Write $`H_x=e-c_x`$. A simple wall ties $e$ with just $`c_x`$ at the top. Each wall contains a relative open set in $`H_x^\perp`$. For example, single prices $`2x_i-1`$ and zero pair prices select $x$ strictly among the base words. Match the height price to its score. This includes the zero word. Difference hyperplanes of wire vertices whose differences are not parallel to $`H_x`$ remove only proper subspaces there. The remaining prices are generic, meaning each exposed wire difference lies in the span of $`H_x`$. Coverage asks that some physical maximum have a nonpoint face at **each** generic price of **each** simple wall.

Write $`h_D`$ for the support of a compact convex set $D$ and $`D^w`$ for its maximizing face at $w$. Consider the continuous homogeneous function

```math
 F(w)=h_P(w)+h_C(w)-h_K(w)
     =\min\{h_P(w),\,h_P(w)+h_C(w)-w\cdot e\}.
```

By the supporting halfspaces of $P$ and $`P+C`$,

```math
 q\in Q \quad\Longleftrightarrow\quad
 w\cdot q\le F(w)\quad\text{for every }w.
```

This test works even before nonemptiness is known. It also gives $`Q+K\subseteq P+C`$ directly. If a compact convex remainder $T$ exists, its support must be $F$, so the test gives $`T=Q`$. Conversely, any such sum identity forces coverage. At a simple wall the base face is a point and the pyramid face is a nontrivial segment. The face of $`T+K`$ contains a translate of that segment. Thus $`P^w`$ cannot be a point. Faces of a Minkowski sum add, so some physical maximum exposes more than one point. This direction even holds without genericity.

**Sufficiency by transverse crossings.** Take the finite arrangement of distinct equality hyperplanes of vertex pairs in the wire polytopes, $P$, $C$ and $K$. On each open chamber $F$ is linear. Start in a chamber and follow a segment crossing hyperplanes singly and transversely, with endpoints off the arrangement. Prices with several base winners at an apex contact lie on at least two distinct hyperplanes.

* Where the base beats the apex strictly, $`h_K=h_C`$ locally. Where the apex wins strictly, $`h_K`$ is linear. Neither case can decrease the slope of $F$ along the segment.
* At a simple apex crossing the price is generic. By coverage the exposed face of $P$ is a nontrivial segment parallel to $`H_x`$. Its endpoints are integral by induction through the physical wires. The first coordinate of $`H_x`$ is one, so its length in those units is an integer $`m\ge1`$. For segment velocity $v$, the slope jump of $`h_P`$ is the range of $`v\cdot p`$ on this exposed face. The jump of $`h_K`$ is the corresponding range on the apex edge and $`h_C`$ is linear here. The net jump is $`(m-1)|v\cdot H_x|\ge0`$.

It follows that the initial linear piece evaluated at the far endpoint is bounded by $F$ there. Indeed consecutive affine restrictions agree at the crossing and the new slope is at least the old one. With the starting price fixed, excluded endpoints lie in finitely many hyperplanes or spans of the starting price with intersections of codimension at least two. By continuity the inequality holds at every endpoint. This handles multiple contacts without assuming extra directions there.

Every chamber gradient thus belongs to $Q$ by the halfspace test. At each price at least one gradient attains $F$, by taking a chamber whose closure contains the price. This proves $`Q\ne\varnothing`$ and $`h_Q=F`$. Equality of compact convex sets follows from equality of supports. In the [parent crossing proof](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md#domain-and-derivation), the high case uses coexposure to compare the initial base vertex with the one active at the crossing. The low case proves membership by testing all prices before choosing the base point. Neither step needs a fixed winning word across the segment.

## One graph at fixed precision

Let $`B\ge0`$ be integral, $`\epsilon=2^{-B}`$, $`D=B+\lceil\log_2 N\rceil`$, $`\delta=2^{-D}`$ and $`J=D+1`$. I checked the [published pair argument](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/rays.md#pairwise-comparisons) at budget $J$, with the [longer coordinate segments](https://github.com/amcnamara/research-complexity/blob/3383abdb236b32a7d2bcea2534994f72bce66141/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/precision.md#proof-of-the-uniform-statement) of length $`2N`$.

**Why the tested ray has width.** On a nonzero integral pair of magnitude at most $`2^J`$, either an initial absolute value ties or the two absolute inputs are positive integers. In the absence of ties, each block reduces the first entry into $`[0,b]`$ for current second entry $b$. Each absolute difference at power $j$ maps $`[0,2^{j+1}b]`$ into $`[0,2^jb]`$. The resulting minimum is between zero and $`b/2`$. A zero would tie the monitored maximum, so the next second entry must be positive. This is impossible after $`J+1`$ halvings.

Before the first tie, the chosen pair of signed slopes has determinant of magnitude one. The strict operations are sign changes, shears and swaps. For a minimum of $u$ and $`b-u`$, either choice retains independence with $b$. The possible tie rows are nonzero, including $`2u-b`$ at the minimum and the selected form at the monitored comparison. In physical slots the maximum comparing $`X-Y`$ and $`Z-W`$ compares $`X+W`$ and $`Z+Y`$. This preserves the gap exactly. Earlier strict branches leave fixed slopes, so the first tie exposes distinct points on that maximum. Later Minkowski additions cannot remove their difference. The sum of the maximum-wire polytopes on that pair therefore exposes a nontrivial integral segment.

**Second-price test.** Normalize the original nonzero price $w$ to $`\lVert w\rVert_\infty=1`$. Take any largest coordinate $r$, put $`s=w_r=\pm1`$, and fix any vertex $p$ of $`P^w`$. In a decomposition of $p$, every summand point is a maximizing vertex. A nonvertex decomposition in one summand would split $p$ nontrivially. For arbitrary second price $y$, define

```math
 A=s y_r,\qquad d_i=y_i-Aw_i,\qquad
 A_+=\max(A,0),\quad A_-=\max(-A,0).
```

The quantity to bound below is $`h_P(y)-y\cdot p`$. It is a sum of nonnegative excesses. For the polygon $`P_{ri}`$ on the pair $`r,i`$ and its chosen point $z$, I obtain the following bound for every $`i\ne r`$.

```math
 S_i=h_{P_{ri}}(y)-y\cdot z\ \ge\ |d_i|-A_+\delta .
```

Choose a sign $a$ with $`ad_i=|d_i|`$. Move the second chart coordinate from $`w_i`$ to the strictly next multiple of $`\delta`$ in that direction, a change $`at`$ with $`0\lt t\le\delta`$. Even starting at an endpoint of the chart, scaling by $`2^D`$ gives integer coordinates of magnitude at most $`2^D+1\le 2^J`$. Take either endpoint $q$ of the resulting segment. With $`g=w\cdot(q-z)`$ and $`h=a(q_i-z_i)`$, optimality at the two prices gives $`g\le0\le g+th`$. Thus $`h\ge0`$. The endpoints differ in coordinate $i$ because the pivot price is nonzero. The two heights are distinct integers, so choose one with $`h\ge1`$.

Now $`S_i\ge y\cdot(q-z)=Ag+|d_i|h`$. For $`A\le0`$ this is at least $`|d_i|`$. For positive $A$ it is at least $`h(|d_i|-A\delta)`$. If the parenthesis is negative, use $`S_i\ge0`$ instead. This proves the bound for either original endpoint even when several pair faces tie.

The pivot segment contributes $`2NA_-`$. The distinct incident pairs contribute separately because their physical maxima are disjoint. Ignoring the other nonnegative terms gives

```math
 h_P(y)-y\cdot p\ \ge\ \sum_{i\ne r}|d_i|-\epsilon A_++2NA_- ,
```

using $`(N-1)\delta\le\epsilon`$. For $`\lVert u\rVert_\infty\le1`$ put $`W=w\cdot u`$. A proposed displacement $`u-\eta s f_r`$ has second-price value

```math
  \sum_{i\ne r}d_i u_i+A(W-\eta).
```

For $`\eta=\epsilon`$ and $`W\le0`$, or $`\eta=0`$ and $`W\le-\epsilon`$, one has $`-2N\le W-\eta\le-\epsilon`$ since $`W\ge-N`$ and $`\epsilon\le1`$. This proves the support inequality for both signs of $A$, including equality at the thresholds. All prices $y$ were allowed. Let $`f_r`$ be the coordinate vector at $r$. By separation, restoring the original price scale with $`s=\mathrm{sign}(w_r)`$ gives

```math
\begin{aligned}
 w\cdot u\le0 &\ \Longrightarrow\ p-\epsilon s f_r+u\in P,\\[0pt]
 w\cdot u\le-\epsilon\lVert w\rVert_\infty &\ \Longrightarrow\ p+u\in P.
\end{aligned}
```

No pivot choice, endpoint choice or test price changes the graph.

**One shift suffices for the inclusion.** For a vertex $`p+c`$ of $`P+C`$ take a common nonzero exposing price and set $`p'=p-\epsilon s f_r`$. Using $`u=0`$ gives $`p'\in P`$. Both $`c-e`$ and $`e-c`$ are in the unit box and one is inward. In the first case $`p'+c-e\in Q`$. In the other, $`p'+e-c\in P`$ implies $`p'\in Q`$. Either way $`p'+c\in Q+K`$. The error is a single vector $`\epsilon s f_r`$ of sum norm $`\epsilon`$. For $`B_1=\{u:\lVert u\rVert_1\le1\}`$, convexity now gives

```math
 Q+K\subseteq P+C\subseteq Q+K+\epsilon B_1.
```

**Generic failure.** Each physical wire uses at most two coordinates. The aggregate $P$ is an accounting sum, with no extra output wire needed. At weight at least two, $`H_x`$ has at least four nonzero coordinates. A difference supported on a pair and parallel to $`H_x`$ must be zero. Thus at every assigned generic wall every wire face is a point.

## Rate and first missing implication

The physical count is bounded by

```math
 2N^2+N^2\big(8+(J+1)(2J+6J+10)\big)
 \ \le\ 20N^2(J+1)^2
 \ =\ O\big(N^2(B+1+\log N)^2\big).
```

The first term covers all coordinate segments even with repeated addition. Per pair, two absolute values cost at most eight gates. In a block the shared powers use at most $`2J`$ additions, and each signed difference and absolute value costs at most six. The last difference, minimum and monitored maximum cost at most ten together. These counts include the negative slots. Bounding the number of unordered pairs by $`N^2`$ gives the displayed absolute bound. There is no traversal per ray, price, pivot or displacement.

**First missing implication.** Uniform error at a precision fixed before choosing the graph does not force even one nonpoint face at a generic weight-two contact. An inference of exact coverage from a numerical test would need, for example, a positive lower bound on the defect of a missed wall for the *same graph*, larger than the allowed error. This audit supplies no such bound. It gives no cost bound for a graph representing $Q$.

## Verification and adverse controls

The [independent replay](controls.py) checks the following finite cases.

* For $`k=2`$ the four $`H_x`$ form a unimodular basis. Up to translation, taking $`m_x`$ copies of each apex segment gives a box with sides $`m_x`$. In its coordinates the cut removes the region $`\sum_i(m_i-z_i)\lt1`$ from the box. Indeed one must be able to add a nonnegative vector of coordinate sum one while staying in the box. In dual coordinates $`y_x=w\cdot H_x`$, the residual after translation is $`\sum_i m_i\max(y_i,0)-\max(0,\min_i y_i)`$. Crossing the wall at $`y_i=0`$ with the other gaps fixed at two gives jump $`m_i-1`$. This detects a missing wall even with duplicated maxima elsewhere. Across $81$ cases with multiplicities zero through two, each nonempty cut was tested at $256$ prices. The all-zero box had empty cut. The $16$ cases with all multiplicities positive passed. Four fractional controls with one half-unit side have coverage but fail exact subtraction. They violate the lattice premise.
* I used the pinned first-tie and endpoint routines as data sources. There were $56$ neighboring ray tests at each of $`B=0,1,8,32`$. At $`N=4,B=1`$, for $48$ original prices I compared the support of each clipped box against the **least** slack over the original exposed face, using both endpoints of each pair face. This covers $9792$ second-price and pivot tests including $3048$ with negative signed pivot price. The clipping check uses old corners and intersections of edges with the threshold plane.
* On that same fixture take $`M=2^{256}`$ and prices $`(1+M+M^2+t,1,M,M^2)`$ for $`t=-1,0,1`$. At zero shift the apex ties only the word $`(1,1)`$. Every pair polygon exposes the same single point throughout the three prices. The coordinate segments also stay fixed. Thus $`h_P`$ is affine here while the subtracted term is $`\max(t,0)`$. Twice the middle residual exceeds the sum of its neighbors by exactly one. This independently witnesses failure of exact subtraction despite the uniform bound.

The pinned `moves`, `mirrors` and `precision` replays passed, including $528$ oriented chords and $11404$ displacement checks. The three corresponding Lean files passed with $25$ axiom reports. [Support.lean](Support.lean) checks the jump calculation, finite crossings and their limiting test, the halfspace and remainder implications, the converse face obstruction and the one-shift inclusion at a vertex. [Box.lean](Box.lean) checks the endpoint choice, second-price inequalities for both moves, sparse differences and the scalar gate bound. The $15$ new reports and all $25$ original reports use at most `propext`, `Classical.choice` and `Quot.sound`. I used Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The arrangement, separating halfspaces of compact convex sets, realization of the physical slots, geometric use of the grid and accounting of operations are written arguments. There is no end-to-end formalization.

## Attribution

[Shephard's criterion as stated by Castillo et al., Theorem 3.3 and proof](https://arxiv.org/pdf/2009.07252v3#page=5) concerns weak Minkowski summands and explains the omitted upper bound on edge multipliers. The exact question here needs the unit jump at apex contacts. The [previous lattice review](https://github.com/amcnamara/research-complexity/blob/bc949d84cee04e5ab11730fd1dbe4f9ed9270e0a/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check/review.md#lattice-test-using-edges-of-the-output-polytope) uses parity to control a different support subtraction. No output parity is assumed here. [Telgarsky, Lemma 3.8 and Corollary 3.9](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=8) concern the number of oscillations under composition. The pinned proof also needs a nonzero physical comparison row on every prescribed integral ray and a simultaneous displacement bound. The pair graph and uniform statement belong to the parent. The second-price test above is an independent verification.

**Priority remains open.** On 31 December 2026 I checked published program evidence, semantic searches on Minkowski summands and folding, and academic citation and reference records for arXiv 2009.07252 and [the journal DOI](https://doi.org/10.1112/blms.12610), and arXiv 1602.04485 and its preprint DOI. The index covered arXiv release 316 through December 29, the November 10 CS citation subset with citing year at least 2020, and July Crossref links. The cube article lacked a resolved CS citation identifier and outgoing coverage was incomplete for both papers. I used the cited v3 statement and PMLR text. I did not reconcile all editions or inspect the original Shephard chapter.

## Replay from the repository root

```sh
set -eo pipefail
ref=3383abdb236b32a7d2bcea2534994f72bce66141
src=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B - "$ref:$src" <<'PY'
from pathlib import Path
import sys, tempfile, subprocess
with tempfile.TemporaryDirectory() as tmp:
    for name in ('replay', 'sections', 'moves', 'mirrors', 'precision'):
        p = Path(tmp) / (name + '.py')
        p.write_bytes(subprocess.check_output(['git','show',sys.argv[1]+'/'+p.name]))
    for stem in ('moves','mirrors','precision'):
        subprocess.run([sys.executable,'-B',stem+'.py'],cwd=tmp,check=True)
PY
for f in Moves Mirrors Precision; do
  git show "$ref:$src/$f.lean" | (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
done
audit=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy
python3 -B "$audit/controls.py"
for f in Support Box; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$audit/$f.lean")
done
node graph/github_math.cjs "$audit/review.md"
```
