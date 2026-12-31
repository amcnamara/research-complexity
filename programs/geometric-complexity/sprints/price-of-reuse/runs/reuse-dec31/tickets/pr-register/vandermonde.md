# Can all the payloads at one stage use the same recipients?

**REGISTER · [faces](../../../../../../OBLIGATIONS.md) · author test of the adaptive argument.** Yes, on a prescribed path with genuine payments. At a common end, every payload uses **the same** $`m+k`$ inequalities for all its nonzero mixed contributions. These positions survive common cancellation and give the same large edges after interval reselection. Distinct stages use separate sets. The gap is the order of the choices of path and lift.

## 1. Scope

Use [DESIGN's adaptive test](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`, including its enlarged matched average. Set
```math
 k=\left\lfloor\frac{d}{256\log_2 n}\right\rfloor,\quad
 r'=m+k,\quad \lambda=n^9,\quad T'=2^{d/128}.
```
Take any starting real pair $`Q,R=Q+C_n`$ with widths $a,b$ and $`a+b\le n^3`$. We also give an unconditional case starting at a point with the positive simplex lift and no width cap. Fix one ordinary layout, one legal price tree with multipliers at least one, all old negative multipliers, terminal optimizers and lifts. For every leaf fix old positive preimages above each old negative optimizer plus each matched component word, before drawing any path. A set of paths of probability $`1-2^{-\Omega(d)}`$ under the mask law has the following property.

**For each such path $P$ there exists a presentation depending on it.** Use a paid common addition, scaled padding and redesign of total width at most $`2a+2b+O(D)`$. Both bodies are exact for all prices. Fix one set of choices on the resulting presentation. There are $`tm`$ distinct unit sources. At each stage $h$ we have the following simultaneously.

* All $m$ sources have a switch **from the path mask** to a common sibling $v$ with suffix fixed to the path. The start is nonexceptional in the exact sense of DESIGN Section 3. Every raw entry at least one belongs to that source's $`N'_i`$, defined by maximum disjoint clipped payment $`W_{i\ell}\ge T'`$. We can make the start and end adjacent in each order. All $m$ columns survive deletion of any $k$ physical rows with rank $m$.
* The same $`r'`$ positions give unit capacity on every one of these switches and can receive exponential allocations from **every** source at this stage by reselecting intervals. The other raw entries of size at least one on the switches can receive exponential allocations simultaneously. Old positions may recur between stages on other switches.
* On **any** nonexceptional switch starting on this path at this stage, including other ends and suffixes, all active nonzero data and payload mixed contributions lie on these same $`r'`$ positions. All $`r'`$ are necessary if the entire mixed array is preserved by subpayments, even just on that switch. The graph edges on the displayed positions also survive common column reductions preserving the mixed arrays across all starts. This tests [ENERGY's cancellation proposal](../pr-energy/marks.md) at `964edf491e816c7d49e009f6bb415a8c58d61b87`.
* Consequently any marking of $k$ **mixed** positions per source on these nonexceptional path starts, including re-marking after cancellation, has at most $`Br'`$ selectable edges per stage at cap $B$. For $`B=o(n/\log^3 n)`$ this is $`o(mk)`$. Positions with zero mixed differences remain legal raw recipients. At old $`a=0`$ even the union of **all** raw payers on the path starts has size $`O(m+d+k)`$ per stage for the chosen multipliers. This last example has exponential full cost.

We construct the choices directly and do not assume DESIGN's existence theorem. In particular near-full probability **before** constructing the presentation does not imply any probability for a presentation fixed first. The test permits other multipliers, preimages, paths, starts or cuts to do better. At $`a+b=o(n^3)`$ the new size is eventually below $`2n^3`$. Widths at a sharp finite cap need not be preserved. The [sprint decision](../../../../SPRINT.md) remains open.

**Credit.** JOINT independently investigated redundant positive matrices with kernel perturbations for a prescribed path, as relayed by the supervisor. Here we specify the Vandermonde entries, prove the exception bound against the **entire** lift, preserve every mixed entry under the common test and realize the large graph weights on those exact positions. We use JOINT's earlier box calculation, CYCLE's positive displacements, the DESIGN columns and CUT's graph. [CHECK](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` concerns the two historical statements only.

## 2. Choosing the path and protecting the old payments

First fix a linear injection $`Z:\mathbb R^k\to\mathbb R^d`$ whose range meets the span of any list of at most $`t+1`$ binary masks and any $k$ dictionary entries as in item 2 below only at zero. Use all possible leaves and payloads in imposing these conditions. Also avoid the line of every nonzero binary mask difference. Such a choice exists. Add columns one at a time outside the finite union of these spaces enlarged by preceding columns. All are proper since $`t+1+2k\lt d`$ eventually.

Draw the path with independent bit probability $`1/3`$. Also draw an independent sibling mask $`v_h`$ at each stage from the same law. When considering $h$, keep **all** other masks equal to those of $P$, including the suffix. Write $`v=v_h`$ and $`\Delta=P_h-v`$. With the asserted probability the following hold at every stage.

1. There is an anchor $`o_h\in P_h\setminus v`$, and at least $`d/4`$ coordinates agree between the masks. The separate events per coordinate have probabilities $`2/9`$ and $`5/9`$ respectively, so the failure bound follows from independence and a binomial tail.
2. For each payload $j$ take a dictionary of the data axes and the $b$ mixed slack vectors on the fixed **old positive** component preimages at this end leaf, using the four differences in Section 4. For the point example use the simplex coordinates of the actual words. Each such mixed vector is zero, a signed axis or a signed all-ones vector, since each singleton word is indexed by its own data bit and the empty-data words are common. Thus we can use at most $`d+1`$ dictionary entries in that case. For every set $S$ of at most $k$ dictionary entries, $`P_h`$ has distance greater than $`1/3`$ in maximum norm from the span of the other path masks, $v$, the range of $Z$ and the vectors in $S$. Indeed, conditional on the other masks and $v$ the dictionary is fixed. At most $`9^{t+2k}`$ binary masks are within $`1/3`$ of any such span. Their approximants have norm at most $`4/3`$ and separation at least $`1/3`$. Pack open balls of radius $`1/6`$ in the span, treating dimension zero directly. Union bound with at most $`m(d+n^3+2)^k`$ choices and maximum atom $`(2/3)^d`$.
3. At substep $j$ and old negative position $`\ell`$, form a directed graph on masks. Include $`A\to Y`$ if $`A\setminus Y\ne\varnothing`$ and
```math
      (1+\lambda)\beta^0_{A,j,\ell}\, z^0_\ell(q^0_{Y})\ge1.          \qquad (18)
```
The prefix and suffix are held fixed as stated, with the old endpoint preimage. If $`P_h\to v`$ belongs, the graph has a matching of size at least $`G=\lfloor2^{d/16}\rfloor`$, with no mask repeated on either side or across sides. Otherwise the fewer than $`2G`$ endpoints of a maximal matching meet every edge. Conditional on the other masks, the graph is already fixed. The probability either designated mask meets this cover is at most $`4G(2/3)^d`$. Union bound over $`tma`$ graphs.

The simultaneous failure probability is exponentially small. In particular path choices **admitting** such siblings have the stated probability. Fix the path and one such sibling per stage. The bank choices and old tree stay fixed.

## 3. A positive matrix and the actual slacks

Use $`r'`$ nodes $`\nu=1,\ldots,r'`$. Define the positive matrix $M$ by $`M_{j\nu}=\nu^{j-1}/\sum_{u=1}^{r'}u^{j-1}`$ for $`1\le j\le m`$. Every $m$ columns are independent by the Vandermonde determinant. Take any right inverse $L$ and a matrix $K$ of $k$ columns forming a basis of the kernel. Every $k$ rows of $K$ are independent. Otherwise a nonzero vector in its column span vanishes there and gives a dependence among the complementary columns of $M$. Also $`[L\mid K]`$ is invertible by applying $M$ and then using independence of the columns of $K$.

Let $`z_\nu=Z K_{\nu,*}^{\top}`$. Use this same choice for every stage.

Write $`F_{h,P_h,j}`$ for the path's elementary reading on an arbitrary word as in [alignment, Section 2](alignment.md#2-the-altered-bodies-and-the-prices). With $x,y$ its data and payload bits, put
```math
 D_\nu=\sum_j L_{\nu j}F_{h,P_h,j}
           +\Gamma\langle z_\nu,x\rangle\sum_j y_j.                 \qquad (19)
```
Take $`\Gamma`$ large as in Section 4. Then take $J$ so large that every $`J\pm D_\nu`$ is at least $`2/\min_{j,\nu} M_{j\nu}`$ on every word and at every stage. All choices are finite. The row sums and the inverse and kernel identities give
```math
 \sum_\nu M_{j\nu}(J+D_\nu)=J+F_{h,P_h,j},\qquad
 \sum_\nu \frac{M_{j\nu}}2\big((J+D_\nu)+(J-D_\nu)\big)=J.         \qquad (20)
```

### Financing (20) on every column

Use $`g_{hi}=E_{u_{h,1}}-2E_{u_{h,0}}+E_{u_{h,1},i}`$ with register bits indexed from zero. Its readings are $`1-2A_i`$ and $`2-4A_i`$. Write $`U=2^r-1`$, $`M_0\ge3d(2d+2U+1)`$. Use the sum $B$ of the following segments, each starting at zero.

* One of length parameter $`2M_0`$ on $`g_{hi}`$ at every stage and data index. Call its endpoint parameter $`B_{hi}`$.
* One more at each stage on $`g_{h,o_h}`$ with parameter length $J$. Call its endpoint parameter $`b_h`$.

At every terminal optimizer the parameters are the respective mask bits. Add $`(\lambda B+W)/(1+\lambda)`$ to both starting bodies with the unit toggles $W$ of [alignment, Section 2](alignment.md#2-the-altered-bodies-and-the-prices). After padding the bodies are
```math
       Q^*=Q+\lambda R+\lambda B+W,\qquad
       R^*=(1+\lambda)R+\lambda B+W.
```
The original prices still work by the consistent signs on the new segments. Start with their product presentations.

For every sampled payload price, meaning any stage on the path with any current sibling, factor the target plus $B$ gap on every word and independent endpoint choice. Write $`\alpha_{gj},\mu_g`$ for the full weights on payload and closing readings and $`c_g=\sum_j\alpha_{gj}/2+\mu_g`$. Use the following **one** list of column functions.

1. For a row ending on the path, pay the entire first box cost using indicators $`[B_{gi}\ne p]`$ at the visited stages and row bits $`p=A_{gi}`$, with weights $`4M_0c_g`$. For a row deviating at its current stage, use those same positions at half weight, for every visited stage.
2. On deviating rows only, pay the remaining half of the first box and the current target reading by [JOINT, Section 2](../pr-joint/path.md#the-column-chooses-just-one-mask) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`. The directions here give $`W_{gi}=2M_0c_g`$, enough for every debit there. Include the earlier readings separately in step 3. For specificity, the column mask $C$ is the first $`B_g`$ differing from $`P_g`$, zero if absent. The base readings use $C$ at the indexed stage. Each difference at bit $i$ uses JOINT (2) with column factor $`1+(2p-1)x_i(1-2y_j)`$ on its payload term and bit gate $`[C_i=1-p]`$. All other correction and refund columns are independent of payload. This is the original JOINT version without a zero-payload gate.
3. At **every** stage with known path reading, including prior stages of deviating rows, replace the direct payload factors by $`[b_g=1]F_{g,P_g,j}`$ with their original weights, and the following $`2r'`$ inequalities per stage represented by column values
```math
                [b_g=0](J+D_\nu),\qquad [b_g=0](J-D_\nu).            \qquad (21)
```
For each such payload reading give its weight times row $j$ of $M$ to the plus positions only. By (20) this pays the rest of the payload reading and the anchor segment loss, since the path contains its anchor. At a deviating current stage containing the anchor use half the matrix weight on **each** sign, paying just the anchor loss. At a deviating current stage omitting the anchor pay the ordinary opposite indicator $`[b_g=1]`$ with weight $`J\sum_j\alpha_{gj}`$. All earlier closings use the direct path square and $`2J\mu_g[b_g=0]`$ for the anchor. A sampled row never ends at a close.

This accounts for the full gap on independent words and endpoints. It costs $`O(td+tm+d^2+dm+tk)`$ factors. To realize them physically use [alignment (13)](alignment.md#4-realizing-the-products-as-physical-positions) verbatim with $B$ in place of the old flagged box and this factor list. Keep the full product lift, add $a$ nonnegative variables for old $Q$ slacks and one per factor for the column values. At each sampled price equate the negative gap to the old term scaled by $`1+\lambda`$, these products scaled by $`\lambda`$, and the ordinary toggle gap. Feasibility follows by decomposing the $R$ output, taking the common old slack vector and a product mixture of words and endpoints. The equations supply the chosen multipliers at every sampled price, zero on the unused product factors. At all other prices use product certificates. This proves the total width and all-price assertion with free equations and arbitrary lifted fibers.


## 4. Every physical position in the mixed test

For each leaf $V$ use its old terminal optimizer and the component outputs
```math
  (1+\lambda)q_V^0+\lambda c_V(X,y)+\lambda B_V+W_V.
```
Use the matched words of [DESIGN Section 1](../pr-design/adaptive.md#1-scope-and-costs), with the same endpoint and old choices throughout. Use the actual column functions above for each word, then average the preimages uniformly. Denote the number of words by $`N=1+d+\binom d2+m(d+1)`$. The full loss at any row is [alignment (15)](alignment.md#5-one-set-of-columns-and-positive-witnesses) with the new segment loss, including every earlier price. In particular each stage of $B$ costs
```math
      4M_0c_g|A_g\triangle V_g|+
                  2Jc_g[A_{g,o_g}\ne V_{g,o_g}]
```
before multiplication by $`\lambda`$. Take the corresponding other row and other leaf for the reverse loss. Use the unit CYCLE translations of that same section on the positive side. The matched average in the old positive mixture still wins each own price. The last probe with current register zero wins on disjoint data. The toggles restore its singleton and all its pairs, giving a sole unit payer at the relevant substep. This fixes genuine positive columns for every sampled occurrence and keeps them across losing rows. As there, taking $`M_0`$ sufficiently large separates leaf outputs. The independent data-pair coordinates of the box see differences at least $`\lambda M_0`$, including the additional anchor in the same direction. Coincidences can also be indexed as separate fixed preimages under the brief.

At the designated end $`V_h=v`$ with other masks $`P_g`$, take the four component slack differences of DESIGN Section 3 for each payload $j$. Normalization by each row's mean slack does not enlarge any span. A zero mean has all four entries zero. We first ignore this normalization. Consider all positions, even inactive ones.

* Old $Q$ slacks, toggle and endpoint slacks, box columns, refunds, gates and squares have zero mixed differences. The known direct payload columns vanish in mixed differences since either the gate at $h$ is off or the other stage matches its register.
* The retained product lift of $R$ uses its preselected component choices. Although its multipliers are zero here, the $b$ positions could still help approximate $`\Delta`$. This is why Section 2 includes them in its dictionary.
* In the deviating correction list the base mask $`C=v`$. Thus the base mixed columns are zero or in the span of $v$ and the other $`P_g`$. The other payload columns give only coordinate axes.
* The active new terms of (21) have mixed vectors, up to their signs,
```math
                    -L_{\nu j}\Delta+\Gamma z_\nu.                 \qquad (22)
```
At stages other than $h$ these terms vanish by the anchor gates.


Here the mixed vector has one entry for each data bit $i$. For a slack $z$ that entry is
```math
 z(\{i\},e_j)-z(\{i\},0)-z(\varnothing,e_j)+z(\varnothing,0).
```
For the designated end, take any at most $k$ positions, merge opposite signs on (22), and let $S$ contain the selected dictionary entries. Write $E$ for the span of $S$, $v$ and the other path masks. We have $`\mathrm{dist}_\infty(\Delta,E+\mathrm{im}\,Z)\gt1/3`$ by Section 2. In the quotient by $`E+\mathbb R\Delta`$, any at most $k$ distinct $`z_\nu`$ are independent by the choices of $Z,K$. Thus coefficients $`a_\nu`$ in a putative approximation
```math
 \left\|\Delta-e-\sum_\nu a_\nu
          (-L_{\nu j}\Delta+\Gamma z_\nu)\right\|_\infty\le1/4,\qquad e\in E
```
would satisfy $`\max_\nu|a_\nu|\le C_1/\Gamma`$. This follows by the bounded inverse on the image with the quotient norm, uniformly over finitely many subsets and payloads. Choose $`\Gamma`$ large enough that $`\sum_\nu |a_\nu L_{\nu j}|\lt1/4`$. Then the distance from $`(1+\sum_\nu a_\nu L_{\nu j})\Delta`$ to $`E+\mathrm{im}\,Z`$ exceeds $`1/4`$, a contradiction. This proves nonexceptionality against the complete list, for every payload. In particular no bound on the coefficients of a signed approximation has been assumed.

### Which positions are indispensable?

Now take **any** sibling end at this stage, with mask $Y$ and arbitrary suffix. If $`o_h\in Y`$, one of the gated direct path readings has mixed vector $`-(P_h-Y)`$ for its own payload. For a switch the difference is nonzero, hence this slot has positive mean. This end is exceptional for the given start. Otherwise the only active positions with nonzero mixed vectors for a path start are precisely the $`r'`$ plus slots at this stage. Earlier stages match on the component words and have zero payments. The old $Q$ and toggle terms are constant in the component, and the original product $R$ terms have zero multipliers. Every plus coefficient at every substep is positive. Its mean payment exceeds one by the choice of $J$ and the factor $`\lambda`$.

For these plus slots stack (22) over **all** payload coordinates, replacing $`\Delta`$ by $`P_h-Y`$. The resulting $`r'`$ vectors are independent. A dependence with coefficients $`a_\nu`$ has separately zero signal and noise, since the latter range misses this line. Thus $`a^\top L=0`$ and $`a^\top K=0`$, so $`a=0`$. The same holds after normalization by positive means. Any reweighting of this one switch preserving its entire mixed array must keep the full payment on every plus slot. This includes the common scaling of [ENERGY](../pr-energy/marks.md) when that switch is among the preserved rows. It does not require the reweighted columns to be feasible preimages. Even if only the current payload is preserved at the designated end, any exact representation uses more than $k$ independent positions by nonexceptionality. In the polynomial-width regime discarding subunit entries still leaves rank greater than $k$, since the maximum error after division by $`\lambda`$ is at most $`a_* N/\lambda\lt1/4`$ for new negative width $`a_*`$. Each normalized difference has magnitude at most $N$, as each positive and negative partial sum is bounded by the sum of the $N$ nonnegative component slacks.

On the designated switches the $m$ rows of coefficients on these plus slots are the rows of $M$ multiplied on the left by a triangular matrix with unit diagonal and scaled by $`\lambda`$. Right multiplication by the positive diagonal of mean slacks gives the raw payment matrix in source-by-position order. It retains rank $m$ after deleting any $k$ physical positions. Dividing by total payments preserves this conclusion.

## 5. The same positions really have large edges

For each stage the disjoint unit probes on every mask have the **same** positive multiplier one at the corresponding toggle. We specify the ties in their orders, separately for each source. Use empty data for the path start, and data $`\{o_h\}`$ for the designated end $v$. Put this pair first, consecutively. In all comparisons below keep the prefix and suffix equal to the other path masks.

Reserve $`K_0=\lfloor2^{d/32}\rfloor`$ more disjoint consecutive pairs. For each use a distinct nonempty subset $F$ of the agreement coordinates of $`P_h,v`$ and take
```math
           A=P_h\triangle F,\qquad Y=v\triangle F .
```
The two groups of masks are separated by the anchor and all masks are distinct. Use empty start data and the same singleton end mark. These switches are legal. Every plus position has capacity at least one by the half weights in (20) applied to the last, unit payload coefficient. Every ordinary oriented box position paying at the designated switch pays at least one by the doubled box and the unchanged orientations. Every paying negative data toggle of $W$ pays at least one since $`P_h\setminus v=A\setminus Y`$. These exhaust the positive raw payments at the designated switch except for old terms. In particular all plus positions have $`W_{i\ell}\ge K_0`$. The path mask itself also hits **each** of these ends with the same mark, earlier in the order. Hence preserving every mixed array on all legal starts at those columns forces their plus weights to remain one, even though the off-path starts use both signs. This justifies retaining the same large edges under a common column reduction. A separate reduction on each off-path switch need not preserve them.


For each old position with raw payment at least one on the designated switch take $`K_0`$ additional pairs from the matching in Section 2. Avoid every previously used mask. This is possible since even after all polynomially many lists, the forbidden count is at most $`2+2(a+1)K_0\lt G`$, and a forbidden mask kills at most one edge per matching. Make these directed pairs consecutive too, with empty start data and any singleton in the start minus the end as end data. Negative old raw payments are exactly (18) by the fixed component choices. Allocate these units to the respective old positions. Allocate the previous $`K_0`$ units cyclically among the plus, box and toggle positions. Each receives at least $`\lfloor K_0/(r'+2d)\rfloor\gt T'`$ eventually. Complete the order arbitrarily and split the initial unit on any plus position. Thus the named allocations coexist in a disjoint family in each order. No recipient amount is counted twice on a switch. In particular the adjacent designated comparison has no offending position in DESIGN's graph test. All the data and payer choices can be fixed on the common set of columns. The ties concern only order, never the size of a multiplier.

For the point example, at **all** end leaves of switches starting at the path mask, at most $`r'+m+2d`$ positions can pay per stage. These are the plus slots, direct payload slots, matching oriented box slots for the start, and negative data toggles. A disjoint interval need not itself start on the path in the reselection argument. The bound is on the original path-start union. The point case has exponential full cost by [the duplicate exposure](alignment.md#7-scope-and-verification), using the same balanced segments without flags. For general $Q$ the extra $a$ slots can still pay. The simultaneous graph construction **keeps** these earlier opportunities.

## 6. Limits and checks

The [on-path separation](../pr-design/adaptive.md#4-one-path-and-two-tests) is respected. Every later end optimizes this earlier path price. No earlier marked plus position is needed at a later stage. The new test rules out inferring small degree from the nonexceptional switches, large individual graph capacities, common-end rank and impossibility of common cancellation alone. It does not obstruct using a different path on this same presentation. In [JOINT's signed test](../pr-joint/many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa`, one list is fixed across a set of paths before the next mask is drawn. The present matrix depends on the path and allows arbitrarily large signed contributions individual to a position. No estimate on optimized signed sizes follows here, either for that test or when the end may change by payload. No gain over the reviewed unrestricted rate follows.

[Exact arithmetic](vandermonde.py) checks a small instance with $`m=4,k=2,d=12`$ independently of the asymptotic formula for $k$. It verifies the inverse and kernel, all maximal minors of $M$, the transverse noise estimate in a coordinate example, 12,288 direct or balanced payments, 576 mixed entries, 2,040 disjoint allocations and matching covers on all 4,096 directed graphs without loops on four labels. [Lean](Vandermonde.lean) proves the two payment identities, preservation under the separation and joint injectivity premises and the full-weight implication. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The choice of spaces, combinatorial estimates, factorization assembly, graph and exposure are hand proofs. The [earlier comparison record](crosses.md#controls-comparisons-and-checks) applies. No independent review of this construction or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
python3 -B "$d/vandermonde.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Vandermonde.lean")
node graph/github_math.cjs "$d/vandermonde.md"
```
