# One path for large payments and rank after deletion

**Independent CHECK of `pr-design`, [recourse](../../../../../../OBLIGATIONS.md).** I checked the two assigned assertions of [adaptive.md, §§1–4](../pr-design/adaptive.md) with the [setup in pairs.md](../pr-design/pairs.md) at `3588393a65f28ba10b7384be3b0525d05a5066c1`. Only those assertions and their joint quantifiers are under review.

* **Cost confirmed.** The supplied lifts use $`a+b`$ negative and $b$ positive inequalities. The conclusions hold under every redesign of the two enlarged bodies with $`a_*+b_*\le 2n^3`$.
* **Large payments confirmed.** All $`tm`$ path sources are distinct. For each, one switch from the path has $k$ marked negative rows with raw payment at least one each. Different stages have disjoint marks. With reselected intervals one split gives **each of these same source and row pairs** strictly more than $`2^{d/256}`$.
* **Deletion confirmed.** In each full group of $k$ steps at least $`\lceil k/2\rceil`$ switches from the path use one end mask, leaf and data set. Their normalized columns are independent after any deletion of up to $k$ physical negative rows. The switches are fixed before the deletion.
* **Simultaneity confirmed.** For arbitrary permitted choices made before sampling, the probability over paths admitting both tests is at least $`1-2^{-\Omega(d)}`$. One probe data set per stage suffices for the same sources. The two tests may use different switches. The payment conclusion is existential in the split.

This leaves within-stage sharing open. Neither a cheap starting pair nor a stronger unrestricted rate follows.

**Exposure and method.** I previously reviewed the historical register consequences and two common-addition diagonal assertions. I knew the sprint definitions, opening questions, program records, some titles and related references, sibling coloring, fixed-column arguments, padding, and the ordered segment and asymmetric gap constructions. The freeze records that exposure. I considered possible failures from concentration on $k$ rows, nesting of all useful intervals at one mask, conflicting tie orders and an end suffix that varies with the start. Before reading the pinned proof I recorded a two-component mask test, a maximal minor method for counting exceptions, a way to repeat all marks on each interval and a recursive count for multiple orders. I give these below. After comparison I also obtained a shorter unweighted count from the parent's common-data idea. I checked the pinned proof separately in §6.

## 1. Bodies, prices and physical rows

Let $`C_n`$ be the convex hull of the single bits and distinct unordered pair products of binary words. For any nonempty real polytope $Q$, let $`R=Q+C_n`$ and assume real lifts of sizes $a,b$ with $`a+b\le n^3`$. At $`\lambda=n^9`$, convexity gives

```math
 Q_* = Q+\lambda R=(1+\lambda)Q+\lambda C_n,\qquad
 R_*=(1+\lambda)R=Q_*+C_n .
```

Project a product by adding outputs on the negative side. Rescale the positive output. This costs $`a+2b\le 2n^3`$ inequalities in total. From now on use any presentations of these bodies within the stated cap. All prices are real, projections affine, equations free, sharing arbitrary, fibers possibly unbounded. Charges count physical inequalities once per lift.

For minimization, let $`d^S_w(x)=w\cdot x-\min_{u\in S} w\cdot u`$. For every decomposition of an output of a sum, the gaps add. Every decomposition of a winner therefore uses winners. For each price the optimal dual expresses the gap on **every** feasible lifted point as a sum of nonnegative multiplier times slack products, since equation residuals vanish. Finite optima exist on the projected polytopes. No choice of a bounded fiber or unique preimage is needed.

Use the question's parameters, with logarithms to base two,

```math
 d=2\lfloor n/6\rfloor,\quad m=\lfloor n/3\rfloor,\quad
 r=\lceil\log_2(d+1)\rceil,\quad t=\lfloor n/(3r)\rfloor,\quad
 k=\lfloor d/(256\log_2 n)\rfloor .
```

For large $n$ we have $`k\ge 1`$. For mask $A$ at stage $h$, with the unsigned register $`u_h`$, successive payload and closing readings are

```math
 z=\sum_{i\in A}x_i-u_h,\qquad
 F_j=z(z+1)/2-zy_j=(z-y_j)(z-y_j+1)/2,\qquad G=z^2 .
```

These formulas hold on words after reducing squares of bits. Integer $z$ makes every reading nonnegative. Matched counts give common zeros. The preceding cumulative price enters with a sufficiently large positive coefficient, the new reading with coefficient one. All multipliers and tie choices are fixed.

For each history $V$ take the stipulated old terminal point $`q_V^0`$. Form the negative lifts over

```math
 (1+\lambda)q^0_V+\lambda c_V(X,y)
```

using the matched counts at every stage and zero spares. Use $`|X|\le 2`$ at zero payload and $`|X|\le 1`$ at each unit payload. There are $`N=1+d+\binom d2+m(d+1)`$ components. Each wins along its history by gap additivity and nesting of the optimizing faces. This also follows for the old summand from successive minimization on the sum. Average the preimages **once**. The resulting lifted point projects to $`q_V`$ and each slack $`\bar z_\ell^V`$ is its component average. All positive preimages over $`q_V+p`$ are likewise fixed across prices. We keep every cross, including at losing prices.

**Source and demand check.** With data $B$ disjoint from the current mask, earlier counts matched, current register one, later registers zero and payload $`e_j`$, the current $`z=-1`$. All previous readings vanish and the paying one is one. Thus the positive gap is one. Some row pays at least $`1/(2b_*)`$. Use the prescribed payer. Its multiplier is positive. Any later probe below that node has zero gap at this earlier price, so that row has zero slack there. This proves both uniqueness of a row's paying substep at a given sibling mask, even across continuations, and distinctness of all $`tm`$ path payers.

For a legal switch, the end data hit the earlier mask once. They give $`z=0`$ there and match the prefix. Thus the target contributes zero at the start price. At the same positive end column the source multiplier at the start is at least its multiplier at the end. Hence for start price $w$ and end leaf $V$,

```math
 \frac1{2b_*}\le p_e\le 1,\qquad
 p_e\le d_w^{Q_*}(q_V)=\sum_\ell Y_{\ell e},\qquad
 Y_{\ell e}=\beta_{w\ell}\bar z_\ell^V .
```

Here $`\beta`$ denotes the fixed negative multipliers. This verifies the witnesses before any numerical selection of recipients.

## 2. Which starts can fail at a fixed end?

Fix $h$ and **every other mask**, including the suffix. Then an end mask $v$ determines its leaf $V$. Write $`\delta=\mathbf1_A-\mathbf1_v`$ for a start mask $A$. Write $`Y_p`$ for the raw column at its step $p$ on this end, even before testing for a hit. Let $`z_\ell(X,y)`$ denote a component slack at $V$.

For each payload $j$ take the two-component difference

```math
 U_{j,i\ell}=
 \frac{z_\ell(\{i\},0)-z_\ell(\{i\},e_j)}
      {\lambda\bar z_\ell^V}.
```

At zero denominator take zero. Both slacks are then zero by nonnegativity. Each slack is bounded by $`N\bar z_\ell^V`$, so $`|U_{j,i\ell}|\le N/\lambda`$. These matrices depend on the end alone. At the start, earlier registers match, the old point is the same in both components, and the singleton has current $`z=\delta_i`$. Subtracting the two full dual identities gives

```math
 U_j Y_p=\alpha_{p,j}\delta,\qquad
 \alpha_{p,p}=1,\quad \alpha_{p,j}=0\ \text{if }p\lt j.                 \qquad (1)
```

Here $`\alpha_{p,j}`$ is the coefficient of the current stage's $j$-th reading. Only the diagonal and the indicated zeros will matter. No inverse with bounded coefficients is assumed.

Set $`\eta=a_*N/\lambda`$. Since $`N=O(n^2)`$ and $`a_*\le2n^3`$, we have $`2(k+1)\eta\lt1`$ eventually. Call $A$ exceptional at $v$ if for some $j$, $`\delta`$ is within maximum distance $`\eta`$ of a linear combination of at most $k$ columns of $`U_j`$. There are at most

```math
 H=m(a_*+1)^k\,2^k,\qquad
 \log_2 H\le (3/256+o(1))d                                            \qquad (2)
```

such starts per end. Indeed, encode the columns by a padded list. If their span has dimension $s$, choose a basis matrix with $s$ columns and $s$ coordinate rows giving the largest absolute minor. Every other row is a combination of these rows with coefficients of magnitude at most one, by row replacement in the determinant. If two possible starts agree on those $s$ bits, their approximants differ there by at most $`2\eta`$. They differ everywhere by at most $`2s\eta`$. The actual differences of masks are therefore less than one in maximum norm, forcing equality. This includes dimension zero and gives at most $`2^s`$ starts. Holding the suffix fixed is essential to counting these spans.

For a nonexceptional start both deductions hold for **every** step at this end.

1. **Unit entries.** More than $k$ raw entries of $`Y_p`$ are at least one. Otherwise retain just those entries for this estimate. Under $`U_p`$ the discarded part costs at most $`a_*N/\lambda=\eta`$ per coordinate. This contradicts (1) and nonexceptionality.
2. **Erasure.** Suppose a nontrivial linear combination of any chosen steps vanishes outside a set of at most $k$ rows. Take the last step $j$ with nonzero coefficient. By (1), applying $`U_j`$ yields exactly that coefficient times $`\delta`$, which would put $`\delta`$ in the corresponding span. This is impossible. Dividing each legal column by its own positive total before deleting rows is an invertible column scaling. The result covers all deletions with one selection and keeps every small payment.

## 3. Counting failed cells without a common order

A cell $`(A,B)`$ has $`A\cap B=\varnothing`$. In a fixed color class suppose the same list of one or more source orders applies to its masks. A forward direction from $A$ to $v$ means $A$ precedes $v$ in at least half of those orders. Allow both directions at a tie. For counting, also allow equality, which never gives a hit at its own cell. A failed cell has no forward comparison to a cell $`(v,C)`$ of this color with $`|A\cap C|=1`$ and $A$ nonexceptional at $v$.

Let $F$ be the failed cells in this color, $`F_v`$ their data sets at $v$, and $`n_B`$ the number of masks marked by $B$ in $F$. We count ordered pairs of masks sharing a data set. Cauchy gives

```math
 |F|^2\le 2^d\sum_B n_B^2
       =2^d\sum_{v,A}|F_A\cap F_v| .
```

For each $v$ take forward incoming nonexceptional masks $A$ with $`F_A`$ nonempty. No such $A$ hits **any** member of $`F_v`$ exactly once. The rectangle of these masks against $`F_v`$ contains at most $`2^d`$ disjoint pairs. Thus their total common data count is at most $`2^d`$. Incoming exceptions add at most $`H2^d`$ more. Every pair is counted in at least one direction and the overlap is symmetric. Consequently

```math
 |F|^2\le 2(H+1)2^{3d}.                                               \qquad (3)
```

This counts exceptional starts directly. The data set shared for counting can differ from the data set witnessing the forward hit.

**Rectangle check.** The ingredient is the valid-set estimate in [Kaibel and Weltge, v6, 25 February 2016, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1307.3543v6#page=3). Here is a proof for the exact use. Among the disjoint pairs split by the last bits into $`00,10,01`$ and project away that bit. The union of the first and second projections and the union of the first and third each have no single-hit cross. The second and third projections cannot overlap, since an overlap would give a single hit on the last bit. Hence the two union sizes sum to at least the original count. Induct from one pair on zero bits. The proof needs only the restriction on crosses among counted pairs.

## 4. Repetition of the same recipients

Set $`L=\lceil 2^{d/128}\rceil`$. Fix one step and one possible source. Use its sibling order. For each set $S$ of $k$ negative rows take the legal intervals at this step and fixed suffix on which **all** rows of $S$ have raw entry at least one. Call $S$ poor if fewer than $L$ of those intervals can be disjoint.

For each poor $S$, cut at fewer than $L$ gaps hitting all its intervals. To see this, repeatedly choose an interval with earliest right endpoint, mark the last gap it crosses, and remove all intervals crossing that gap. Any remaining interval begins at or after the chosen endpoint. Thus the intervals selected to produce the cuts are disjoint. This uses half-open intervals, so touching is allowed. Even a large family nested at one mask is removed by a single cut if it shares a gap.

Take the union of these cuts over poor sets. Color each cell by the chosen payer and the block of its mask between successive cuts in that source order. There are at most

```math
 C_1=b_*\big(1+(a_*+1)^k L\big)
 \quad\text{colors},\qquad \log_2 C_1\le(5/256+o(1))d .
```

Use (3) with one order. A successful cell supplies a legal switch from its own mask to the same color, with this suffix and a nonexceptional start. Mark any $k$ unit entries by §2. This exact set cannot be poor, since its witnessing interval crosses no cut. Reselect $L$ disjoint intervals for it in that same sibling order. On each interval give each marked row $`p_e/k`$ and nothing to the other rows. The shares sum to the demand and each is at most one. Every marked row receives

```math
 \sum_e p_e/k\ \ge\ L/(2b_* k)\ \gt\ 2^{d/256}
```

for all sufficiently large $n$. This proves the required existential split without combining any loads from the first witnessing switch with the reselected family. It does not force these payments for every split.

## 5. Common ends and the same random path

For each consecutive full group of $k$ steps, color cells by the ordered tuple of the $k$ chosen positive payers. Now $`C_2\le b_*^k`$ and $`\log_2 C_2\le (3/256+o(1))d`$. Use their $k$ orders in (3). At a successful cell one end cell has the same tuple and a single hit from this start. Its one data set works for each of the at least $`\lceil k/2\rceil`$ forward steps. The end mask fixes one leaf since all other masks are unchanged. Section 2 applies to their actual normalized columns simultaneously. No transitivity of the majority comparisons is required. The leftover steps outside full groups still participate in §4.

For both uses of (3) the log count of failures divided by $d$ is at most

```math
 \frac32+\frac{3}{512}+\frac5{256}+o(1)\ \lt\ \log_2 3 .
```

Draw the masks as in the question. At each stage independently sample one uniform subset of the complement of its mask for **all** its steps. Conditional on all the other masks, the present cell is uniform on the $`3^d`$ disjoint cells. Indeed each bit lies in the mask, lies in the data set, or belongs to neither, each with probability $`1/3`$. The bounds above are uniform in the conditioning. Union over the polynomial number of steps and groups at the visited stages. Joint failure is exponentially small without any independence between the success events. A path admitting no successful choice fails for every data draw, so its probability is bounded by this same error. In particular we require no union over all suffixes, all presentations or all choices of multipliers.

Suppose an earlier switch starting on the path has a strictly positive raw entry at a negative row. Its multiplier on that row must be positive. Every end chosen at a later stage still extends that start. Its optimizer wins the earlier price, so nonnegative dual terms force that row's slack there to vanish. Thus the supports of the columns for the original switches starting on the path are disjoint between stages, including across the two tests. This proves the claimed separation of the marks. Reselection keeps the marks and the sources. The sources are all distinct, so the per-source families and splits coexist. There is no shared budget across different switch demands. Nothing here asserts that arbitrary unmarked payments on reselected switches have disjoint support.

## 6. Independent checks on the counting and selection steps

**A second count from the initial test.** I first derived a recursive argument before reading the mutual-pair proof. It verifies the direction quantifier even if the orders disagree at almost every pair. Join two distinct masks if either is exceptional at the other. Each induced subgraph has average degree at most $`2H`$ by (2). Delete minimum-degree vertices and color in reverse with $`2H+1`$ colors. Refine each original color by this coloring. Among failed cells in one part there is now no forward single hit at all.

Suppose there are $`q\in\{1,k\}`$ orders. At a node divide the current masks in each order into $`J=n^{16}`$ consecutive bins as equal as possible, allowing empty bins. For any $`\lceil q/2\rceil`$ orders and a bin threshold in each, consider the rectangle of masks at or below all those thresholds against data sets occurring at a mask strictly above all of them. Such a hit would be forward. Remove all current cells in these rectangles. The rectangle check bounds removals by $`2^d 2^q J^{\lceil q/2\rceil}`$ per node.

For each remaining data set pick one surviving representative mask. Every other surviving mask at those data shares a bin with it in some order. Otherwise one direction would have strict bin separation in at least half the orders. The cell at the earlier mask would already have been removed, since the later one also carries those data. Send each surviving cell to a child indexed by one such order and bin. There are at most $`qJ`$ children, each with at most a rounded-up $`1/J`$ fraction of the masks. **Each data set occurs in at most $q$ children** since only its representative's bins can be used.

After $`u=\lfloor d/(33\log_2 n)\rfloor`$ levels, total removals and remaining cells per refined color are bounded respectively by

```math
 u(qJ)^u 2^d 2^q J^{\lceil q/2\rceil},
 \qquad q^u 2^d\left\lceil 2^d/J^u\right\rceil .
```

Their log counts divided by $d$ are at most $`1+17/33+1/32+o(1)`$ and $`2-15/33+o(1)`$. Even adding $`(5+3)/256+o(1)`$ for all colors leaves both below $`\log_2 3`$. This coarser bound suffices independently of (3).

**Comparison with the pin.** The parent uses four component slacks in place of two, subtracting the analogous empty-data difference. That extra difference reads zero because the empty word has matching current count. The signed four-term numerator has magnitude at most the sum of the four nonnegative slacks. With its normalization this gives the stated bound $N$. The parent's radius $`1/4`$ permits at most $`6^k`$ masks per span by comparing disjoint open balls of radius $`1/4`$ to the containing radius $`6/4`$ in the span's own dimension. Its exception budget $`\lfloor 2^{d/32}\rfloor`$ therefore suffices.

For the parent's mutual-pair count, in a set of density $`\rho`$ without mutual hits, weighted Cauchy gives $`6^d\rho^2\le\sum_B 2^{|B|}n_B^2`$. One of the two directions has no hit on any marked data of its target. For fixed target $v$, remove its bits and allow $`2^{|v|}`$ choices of the incoming mask on them. On the remaining $l$ bits, expand the weight by subsets $`S\subseteq B`$ and apply the rectangle estimate on $`l-|S|`$ free bits. The weighted budget is $`3^l`$. Summing both directions gives $`2\cdot5^d`$, as claimed. Orienting mutual pairs by the actual orders gives a common end witness in the chosen direction. Removing sparse exceptions by graph coloring is valid. The two hit witnesses for a mutual pair need not be the same cell.

The parent's selection uses individual recipient lists. For $`T'=2^{d/128}`$ any disjoint family carrying a unit raw entry on a row whose maximum clipped sum is below $`T'`$ contributes at least $`1/(2b_*)`$ to that row per assigned interval. Assigning one offending row to each such interval gives a bound $`2a_* b_* T'`$ on their disjoint count. The largest prefix count increases across each offending interval by appending it, so equality of the counts excludes all such rows. Each selected row now has a list of clipped payments of total at least $`T'`$. Stopping each consecutive group as soon as it reaches $`T'/k-1`$ consumes at most $`T'/k`$, allowing $k$ groups. Choose a hull with earliest right endpoint, discard its list and all intersecting hulls. Use the **last gap before the endpoint** for left-closed, right-open intervals. All intersecting remaining hulls meet this gap, hence at most one per other list is lost. This gives one group per recipient, worth at least $`T'/k-1\gt 2^{d/256}`$. Any residual demand fits since total raw capacity covers the demand. Section 4 obtains the split directly by packing the same set of recipients.

## 7. Scope, attribution and checks

A large rank surviving deletions does not force a small degree within a stage. For example the $m$ columns of powers from zero through $`m-1`$ at $`m+k`$ distinct positive points share full support and retain rank after $k$ deletions by the polynomial root bound. This is a linear control only. [Dvir, Saraf and Wigderson, v1, 2 November 2012, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1211.0330v1#page=2) relate rank to row sparsity, column supports and pair overlaps. Within a stage the intersection can still be the full smaller support. Their result supplies no further control of that overlap here. The open issue for the [sprint test](../../../../SPRINT.md#c-select-a-fraction-of-the-forced-partners) is a recipient degree $`o(n/\log^3 n)`$ on a constant fraction of the $`tmk`$ pairs. Stage separation alone gives a cap of $m$.

The local comparison used only the supplied pin. For attribution I checked the two preprint statements above and used public semantic searches and references and citations under both preprints and their [Kaibel–Weltge](https://doi.org/10.1007/s00454-014-9655-9) and [Dvir–Saraf–Wigderson](https://doi.org/10.1017/fms.2014.2) publication identifiers. Coverage includes the 10 November 2026 CS snapshot, July Crossref links and arXiv changes through 29 December. Two broad title lookups reached the local temporary storage limit. Direct identifier lookups succeeded. Citation coverage remains partial. I use the indicated preprint numbering and leave priority open.

* [FixedEnd.lean](FixedEnd.lean) checks the component quotient including zero averages, the unit-entry bound and linear independence after arbitrary physical deletions with nonzero column scalings. It assumes the indicated component bounds, the triangular identities and the distance hypothesis where needed.
* [Collisions.lean](Collisions.lean) proves the bit induction for the rectangle estimate and (3) under the direction, disjointness, missed-hit and exception-count hypotheses. The seven printed review declarations and four pinned declarations used only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 at trust zero. The geometry, distance count, selection, arithmetic of exponents and probability argument are hand proofs.
* [control.py](control.py) uses exact arithmetic on two stages with $`n=18`$, $`d=m=6`$, and $`N=64`$. The old body is a sum of two word segments of length parameter $`10^{40}`$. Use their interval lifts and a simplex over all words for the target copies. The negative average is fixed. For each of 12 stage and step choices at the path prefixes, add a nonnegative scalar to the positive lift, bounded above by each of the 64 corresponding sibling gaps. This gives $`4+2^{18}`$ inequalities on the negative side and $`4+2^{18}+12\cdot65`$ on the positive side. Setting all scalars to zero preserves every output. At a listed price the lower and corresponding upper bounds with multipliers one express the gap. At other prices use the product dual. At each translated output set every scalar to its minimum upper bound and keep this preimage across prices. The selected sibling has gap one. A different sibling has a mismatched singleton count, so one component contributes at least $`\lambda/N`$ to its gap. Thus the selected lower bound pays one, with tied multipliers. These are expensive all-price lifts. The actual $k$ at this size is zero, so the tests use trial widths two and three outside the asymptotic hypotheses.
* The control checks 12 path sources, 48 intervals, 60 marked pairs across the two trials, 144 negative and 144 positive crosses, 312 component differences and 10 common-end groups. It checks 3,894 two-row and 36,860 three-row deletions on the union of nonzero rows. All other rows vanish, so removing them cannot increase the damage. It also checks all 1,024 interval families on five positions and 3,072 failed-cell calculations on two bits with one, three and four orders and zero or one allowed incoming exception.
* Replaying the pinned `adaptive.py` checked 65,814 weighted rectangles, 512 mark tables, 1,512 mixed readings and 2,184 single deletions. Its `Adaptive.lean` checks the weighted count ingredients and mixed identity. These tests give no verdict on the other results in the pinned directory.

### Replay from the repository root

Use the matching Mathlib build for the pinned Lean toolchain.

```sh
set -eo pipefail
ticket=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check-03
parent=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design
rev=3588393a65f28ba10b7384be3b0525d05a5066c1
python3 -B "$ticket/control.py"
python3 -B - "$rev" "$parent" <<'PY'
import subprocess, sys, tempfile
from pathlib import Path
rev, parent = sys.argv[1:]
with tempfile.TemporaryDirectory() as tmp:
    for name in ("adaptive.py", "deletion.py"):
        data = subprocess.check_output(["git", "show", f"{rev}:{parent}/{name}"])
        (Path(tmp) / name).write_bytes(data)
    subprocess.run([sys.executable, "-B", "adaptive.py"], cwd=tmp, check=True)
PY
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in FixedEnd.lean Collisions.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file"
  done
  git show "$rev:$parent/Adaptive.lean" |
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
node graph/github_math.cjs "$ticket/review.md"
```
