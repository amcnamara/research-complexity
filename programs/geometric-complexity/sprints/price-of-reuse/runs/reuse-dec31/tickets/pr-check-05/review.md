# CHECK · shared physical rows on a prescribed path

**Confirmed for the two assigned assertions in [vandermonde.md](https://github.com/amcnamara/research-complexity/blob/7ead91fa2c73e63a53777729b4cebf94fbbf251a/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register/vandermonde.md).** The full local pin of `pr-register` is `7ead91fa2c73e63a53777729b4cebf94fbbf251a`. All 16 file digests matched. This review addresses [faces](../../../../../../OBLIGATIONS.md). It covers the assigned parts of Sections 1–5 only.

| Claim | Verdict and scope |
|---|---|
| Common end and deletion rank | **Confirmed.** At each stage the $m$ columns at one sibling have rank $m$ after any $k$ physical rows are deleted. All $`m+k`$ shared positions have raw payment at least one for every source there. |
| Exact mixed support | **Confirmed.** For a path start in the specified prefix order and any nonexceptional end, including changed suffixes, exactly the same $`m+k`$ positions have nonzero stacked contributions. These are independent on that switch. The sets at different stages are disjoint. |
| Simultaneous allocation | **Confirmed.** With one choice of ties and the same columns, each source can give strictly more than $`2^{d/128}`$ to every specified recipient, including all extra unit recipients of its designated comparison. The disjoint intervals can start off the path. |
| Cost and quantifiers | **Confirmed.** For any starting pair as stated, fix the old choices first. With probability $`1-2^{-\Omega(d)}`$ over the path, a presentation chosen for that path works at all prices and costs at most $`2a+2b+O(D)`$. The existence of starting pairs of this size and a guarantee for paths drawn after redesign are outside the conclusion. |

**Exposure and test.** This CHECK session previously reviewed the historical register counts and ordered estimate, common-addition tables, the adaptive mixed test, stage separation and the prescribed-direction and allocation arguments. I had read the sprint and program records and related titles and summaries, including grouped rays and perturbations. The public freeze records that exposure. Before opening this parent I targeted a possible sparse inverse after deleting rows, zeros forced on the same slacks by other prices, and an old unit payment stranded on one interval. I checked the surviving minor directly, tested separation against the inactive rows and checked simultaneous reservations in a single mask universe. The test is independent of the parent's verdict, with the earlier exposure disclosed.

## Good paths and a fixed dictionary

Use the given word hull of bits and distinct pair products in $`D=n(n+1)/2`$ coordinates. Fix the old real lifts with $`a+b\le n^3`$, prices, multipliers, terminal columns and old positive preimages of every matched label. Take $`\lambda=n^9`$ and
```math
\begin{aligned}
d&=2\lfloor n/6\rfloor,\quad m=\lfloor n/3\rfloor,\quad r=\lceil\log_2(d+1)\rceil,\quad t=\lfloor n/(3r)\rfloor,\\[0pt]
k&=\lfloor d/(256\log_2 n)\rfloor,\quad s=m+k,\quad U=2^r-1 .
\end{aligned}
```
All estimates below are for sufficiently large $n$, so $`k\ge1`$. A matched word at leaf $V$ has data support $X$, all counts in the corresponding registers and zero spares. Use $`|X|\le2`$ with zero payload and $`|X|\le1`$ with each unit payload. At each leaf and payload take the $d$ axes and the $b$ mixed vectors of the old positive preimages as the dictionary. Each mixed vector is the change from empty data to singleton data with this payload minus that change with zero payload. These vectors must be tested even on rows of multiplier zero.

Use $H$ for the parent's linear injection to distinguish it from the added polytope $Z$. Choose its $k$ columns before sampling. Require the range to intersect trivially every span of at most $`t+1`$ binary masks and at most $k$ entries of any one dictionary. This also excludes all nonzero mask-difference lines. At each step adjoining the preceding columns to each forbidden space gives dimension at most $`t+1+2k-1\lt d`$. A finite union of proper real subspaces cannot fill the ambient space.

Draw the path $P$ and independent sibling masks $`v_h`$ with bit probability $`1/3`$. Fix $h$ and condition on the other path masks. At the proposed end replace just $`P_h`$ by $`v=v_h`$. The following simultaneous tests account for the dependence on the path.

* The probabilities of start-only membership and of agreement at a coordinate are $`2/9`$ and $`5/9`$. Absence of an anchor $`o_h\in P_h\setminus v`$ has probability $`(7/9)^d`$. Fewer than $`d/4`$ agreements has exponentially small probability by a binomial tail.
* Condition also on $v$ for the distance test. Let $E$ span $v$, the other path masks and at most $k$ dictionary entries at that end and payload. The dimension of $`E+\mathrm{im}\,H`$ is at most $`t+2k`$. Binary points within maximum distance $`1/3`$ have approximants there of norm at most $`4/3`$, pairwise separated by at least $`1/3`$. Open balls of radius $`1/6`$ in that subspace fit in radius $`3/2`$. Thus at most $`9^{t+2k}`$ masks qualify, also valid in dimension zero. Using the largest atom, total failure over stages, payloads and lists is at most
```math
tm(d+b+1)^k 9^{t+2k}(2/3)^d\space
 \le 2^{(-\log_2(3/2)+3/256+o(1))d}.
```
  In particular $`\Delta=P_h-v`$ has distance strictly greater than $`1/3`$ from each such space, since $`v\in E`$.
* For old payments condition only on the other path masks. For every payload and old negative position $`\ell`$, form the directed graph on a single copy of the masks with edges
```math
 A\setminus Y\ne\varnothing,\qquad (1+\lambda)\beta^0_{A,j,\ell}\,\xi_\ell(Y)\ge1 .
```
  Here $`\xi_\ell(Y)`$ is the old negative slack with that prefix and the path suffix. The graph precedes both draws $`P_h,v`$. If it lacks $`G=\lfloor2^{d/16}\rfloor`$ mutually endpoint-disjoint edges, endpoints of a maximum matching give a cover of size below $`2G`$. The probability that $`(P_h,v)`$ is then an edge is at most $`4G(2/3)^d`$. Multiplication by $`tma`$ still leaves exponential decay.

Projecting the joint good event onto paths can only increase its probability. Fix one simultaneous sibling choice there. The remaining construction may depend on that choice and $P$. No random choices are needed after the witnesses are fixed.

## Paying for the prescribed rows

For $`z=A\cdot x-u_g`$ write $`F_{g,A,j}=z(z+1)/2-zy_j`$ and use $`z^2`$ for the close, linearizing bit squares. These are nonnegative on words, and setting the registers to the counts gives common zeros. Expand a cumulative price at a payload step following the path prefix, with current mask arbitrary, into weights $`\alpha_{gj},\mu_g`$ on these readings. Let $`c_g=\sum_j\alpha_{gj}/2+\mu_g`$. At the current stage $h$, $`\mu_h=0`$ and the last payload has weight one. Every earlier stage has $`c_g\ge c_h\ge1/2`$ by the multiplier assumption.

**Segments and signs.** Denote the two lowest register bits by $`l_g,w_g`$ in increasing weight. On $`E_{w_g}-2E_{l_g}+E_{w_g,i}`$ the readings are $`1-2A_i`$ and twice that, since the payload price has singleton coefficients one and zero and pair coefficient $`-2A_i`$. Take independent segments from zero of length parameter $`2M_0`$ along each such direction and another of length parameter $J$ along the anchor direction at each stage. Call their sum $B$ and their endpoint bits $`B_{gi},b_g`$ respectively. At leaf $V$ they are the corresponding mask bits. The visited stage gap is
```math
4M_0c_g |A_g\triangle B_g|+2Jc_g[b_g\ne A_{g,o_g}].
```

For $W$ use the unit segments in [alignment, Sections 2 and 5](../pr-register/alignment.md#2-the-altered-bodies-and-the-prices). Direct evaluation gives the following coefficients at the indicated stage. Other stages see zero.

| Direction | Payload step $q$ | Close | Parameter at $V$ |
|---|---|---|---|
| $`E_{l_g}+E_{l_g,y_j}`$ | $`[q=j]`$ | $1$ | $0$ |
| $`-E_{l_g,i}`$ for data $i$ | $`A_i`$ | $`2A_i`$ | $`1-V_{gi}`$ |
| $`-E_{l_g,u}`$ for an earlier register bit $u$ | $0$ | $0$ | $1$ |

These signs never reverse along a branch. Hence $`Z=\lambda B+W`$ preserves the fixed price tree. Use the two products in the assignment. Convexity and $`R=Q+C_n`$ give $`R_*=Q_*+C_n`$.

**Offset and zero-slack check.** Take $`M_{j\nu}=\nu^{j-1}/\sum_{i=1}^s i^{j-1}`$ for $`1\le\nu\le s`$. Each maximal minor is a nonzero Vandermonde determinant times positive row scales. Let $L$ be a right inverse and $K$ a kernel basis in columns. Applying $M$ to a dependence proves that $`[L\mid K]`$ is nonsingular. If a nonzero kernel vector vanished in $k$ entries, it would give a dependence on at most $m$ columns of $M$. Thus any $k$ rows of $K$ are independent.

Set $`z_\nu=H K_{\nu,*}^{\mathsf T}`$. For each stage put
```math
 T_\nu=\sum_j L_{\nu j}F_{g,P_g,j}+\Gamma\langle z_\nu,x\rangle\sum_j y_j,\qquad f^\pm_{g\nu}=[b_g=0](J\pm T_\nu).
```
Choose $`\Gamma\gt0`$ as justified below, then $J$ with $`J\pm T_\nu\ge2/\min M`$ uniformly on the finite words and stages. On the path at that stage, pay each elementary reading with $`[b_g=1]F_{g,P_g,j}`$ plus the positive slots weighted by $`M_{j,*}`$. The latter total $`[b_g=0](J+F_{g,P_g,j})`$ by $`ML=I,MK=0`$. Thus a zero elementary reading can coexist with strictly positive slots exactly when the anchor mismatch finances them. Closings use the direct square and $`2J[b_g=0]`$. For a deviating current mask containing the anchor, half the weights on each sign pay $`J[b_h=0]`$ per elementary payload. For one omitting it use $`J[b_h=1]`$. The deviating target reading is charged separately.

**All-column check.** I expanded the debit in [JOINT Section 2](https://github.com/amcnamara/research-complexity/blob/60067bfc060b26f3dc9fa486c4ef8b1640997756/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint/path.md#the-column-chooses-just-one-mask) with the actual half weights. Pay oriented box mismatches with $`4M_0c_g`$ at path starts and $`2M_0c_g`$ on all visited stages at deviating starts. Only a deviating start needs the next list.

Let $C$ be the first endpoint mask differing from the path, at index $p$, or zero with $`p=t+1`$ if none. For the current mask $A$ put $`a_x=A\cdot x,b_x=C\cdot x,c=c_h`$, $`z_*=\sum_j\alpha_{hj}(1/2-y_j)`$ and $`\rho=(2d+2U+1)c`$. Start with the payload readings at $C$. At every bit where $A$ differs from $C$, put $`s_i=(A_i-C_i)x_i`$ and add
```math
 c(d+s_i a_x)+c(d+s_i b_x)+2c(U-s_i u_h)+(c+s_i z_*).
```
Summing the variable terms gives $`(a_x-b_x)(c(a_x+b_x-2u_h)+z_*)`$, the exact target correction. The constant overcharge is $`\rho|A\triangle C|`$. Gate by the row's bit value and the opposite column bit. The four nonnegative terms then require $`2d,1,t,m`$ products per gate. The first splits over data coordinates and row bits, the third selects the register, and the last uses factors $`1+s_i(1-2y_j)`$ with weights $`\alpha_{hj}/2`$. No current closing term is needed.

The other half of the box has weight $`2M_0c_g`$ per mismatch. Take $`M_0\ge3d(2d+2U+1)`$, so a single such weight covers $`d\rho`$.

* If $`p=h`$, subtract $`\rho`$ per current mismatch.
* If $`p\lt h`$, subtract $`d\rho`$ once from the first marked prefix mismatch.
* If $`p\gt h`$, then $`B_h=P_h\ne A`$. Subtract $`d\rho`$ from the total current charge.
* For either strict case return $`\rho`$ per bit of agreement of $A$ with $C$.

These are nonnegative products even for unrelated words and endpoints. The prefix needs $`2td`$ positions for marked and unmarked mismatches. At the current stage equality and the earlier case use $`4td`$ by orientation, the later case uses $t$ and refunds use $`2td`$ by matching bit. All tests of $p$ here are column tests against a fixed index of the factor.

**Physical budget and common columns.** Let $S$ be the segment count on one side and $F$ the number of auxiliary product positions if all the listed slots are kept. The following counts suffice.
```math
\begin{aligned}
 S &= t(d+1)+tm+td+rt(t-1)/2, \\[0pt]
 F &= 2td+(tm+t+2ts+2t)+tm+2d(2d+1+t+m)+(8td+t), \\[0pt]
 b_* &= b+2S,\qquad a_* = a+b+2S+a+F, \\[0pt]
 a_*+b_* &= 2a+2b+4S+F=2a+2b+O(D).
\end{aligned}
```
The first three groups of $F$ cover oriented box positions, gated path readings with closings, signed slots and anchor indicators, then the base payload readings at $C$. The last two cover the correction and repayment. The register term in $S$ uses $`rt\le n/3`$. There is no coefficient size bound. Both bounds of each segment on each side are counted.

Keep the original product constraints and add nonnegative variables $`\xi`$ for the $a$ old slacks and $`\eta`$ for the $F$ factors. For every sampled price $w$ impose the free affine equation, with $`d_w`$ denoting a gap from the minimum and $`U_w`$ the factor weights,
```math
 d_w^{Q_*}=(1+\lambda)\beta^0_w\cdot\xi+\lambda U_w\cdot\eta+d_w^W .
```
For any product point write the two old outputs as $`q_1,q_2+c'`$. Use a single lifted slack vector at $`(q_1+\lambda q_2)/(1+\lambda)`$ and a product mixture of words for $`c'`$ and segment endpoints for $B$. The all-column identity solves every equation at once. Projection is therefore exact. At sampled prices the equation supplies valid multipliers using the ordinary segment certificate for $W$, with zero weights on retained old product and $B$ constraints. Elsewhere the product certificates suffice. This uses additivity of minima and ordinary linear programming duality for finite attained optima, even with unbounded fibers.

At leaf $V$ set $`z_V=\lambda B_V+W_V`$ and take $`q_1=q_2=q^0_V`$. Use the fixed old negative lift also for $`\xi`$, the prescribed old positive preimages for the product $R$, and the actual word and endpoint factors. All $`1+d+\binom d2+m(d+1)`$ components win along the branch. Their uniform lifted average gives $`q_V`$ and the slack means. The same equality holds on every losing cross before and after averaging.

**Positive witnesses.** Average the old matched positive lifts with total weight $`\lambda/(1+\lambda)`$. Give the remaining weight to a lift at $`q^0_V`$ plus the probe with current register zero. That word wins through the paying substep by disjointness. In $W$ increase the corresponding payload parameter from zero to one. Decrease from one to zero the parameters for the probe's active data and earlier register bits. They are available because the data miss the mask. The net change restores the current low bit and precisely all its pairs. The decreased parameters have zero cost. The increased one has multiplier and slack one and is the sole payer, above $`1/(2b_*)`$. These $`tm`$ lower bounds are different physical inequalities. Fix the preimages for all masks and continuations, retaining them on losing crosses. The last nonzero register and payload determine the probe step. Different leaves can be separated by enlarging $`M_0`$ since a changed box bit moves its register and data pair coordinate by at least $`2\lambda M_0`$, with any anchor change in the same direction.

## Deletion and mixed support

At the designated end, the payload component of a signed slot has mixed vector
```math
 \pm(-L_{\nu j}\Delta+\Gamma z_\nu).
```
Indeed on a singleton the path register difference is $`\Delta_i`$, and changing from zero payload to $`e_j`$ subtracts precisely that quantity in reading $j$. The perturbation contributes $`\Gamma z_\nu`$ in every payload. The constant offset disappears. The other stages' slots are gated off. I checked the rest of the physical list including inactive positions.

* The two old negative slack copies and all segment slacks are constant over labels. Squares, box positions, gates and refunds are independent of payload. The direct readings at other stages have register difference zero, and at stage $h$ the direct gate is off.
* In the remaining products $`C=v`$. Base readings have mixed vectors in the span of $v$ and the other path masks. Each correction involving payload has mixed vector along a data axis.
* The $b$ retained old positive slacks on the negative side can vary arbitrarily over labels. They are precisely the additional dictionary entries allowed in the probability bound.

For an independent distance test, fix up to $k$ positions, absorb the nonslot vectors in $E$ and merge repeated signs by index. Work modulo $E$ with the quotient of the maximum norm. Divide each selected slot vector by $`\Gamma`$ and ignore its overall sign. As $`\Gamma\to\infty`$ the resulting vectors converge to the corresponding $`z_\nu`$, independent modulo $E$ by the injection and the kernel minor test. Were approximations within $`1/4`$ possible for unbounded $`\Gamma`$, their coefficients in these rescaled vectors would be bounded. Otherwise dividing by the largest absolute coefficient and taking a convergent subsequence would give a nontrivial dependence among the limits. Passing to a subsequence with bounded coefficients would then place $`\Delta`$ within $`1/4`$ of $`E+\mathrm{im}\,H`$, contradicting the strict $`1/3`$ separation. The empty slot set follows immediately. Finiteness gives a common $`\Gamma`$ for all designated tests. This allows arbitrary signed coefficients.

Now allow any sibling $Y$ and suffix at the same prefix. If the anchor is present, the direct row for the switched payload has mixed vector $`-(P_h-Y)`$. One position suffices, so that switch is exceptional. Otherwise all earlier stages match, later ones have zero weights, and the path start uses no deviating correction. The only active nonzero arrays are on the $s$ positive slots of stage $h$. Every multiplier is positive since even the last payload weight alone uses all of $M$'s corresponding row. At each component the payment is at least $`2\lambda`$ by the offset choice.

Write $`\delta=P_h-Y\ne0`$. In a relation among the stacked contributions absorb each positive multiplier into a coefficient $`a_\nu`$. For each payload $j$ it gives
```math
 (a^{\mathsf T}L)_j\delta=\Gamma H K^{\mathsf T}a .
```
The common vector is zero by line avoidance. Injectivity of $H$ and invertibility of $`[L\mid K]`$ now give $`a=0`$. Thus every claimed position occurs and is independent. The stage index is part of its physical label.

For the $m$ designated comparisons with one common end, let $`D_f`$ be the diagonal of the $s$ positive mean slacks, $T$ the upper triangular matrix whose column $j$ contains the current-stage weights through substep $j$, and $`D_p`$ the diagonal of reciprocal **full** column totals. The normalized block in position-by-source orientation is
```math
 \lambda D_f M^{\mathsf T} T D_p .
```
Here $T$ has diagonal one, and both diagonals are positive. After any at most $k$ physical deletions choose $m$ surviving rows of this block. Their minor is nonsingular by the Vandermonde determinant. Rows outside the block can affect normalization but cannot invalidate the minor. This computation uses a common end for the means. It does not assert a rank result at unrelated ends.

## One split at all stages

All masks tie at multiplier one for their own source. For each order reserve first the adjacent pair $`P_h,v`$ with empty start data and singleton end data $`\{o_h\}`$. The singleton misses the end and hits the start once. The positive demand is exactly one. At the designated comparison the full list of possible unit recipients consists of the following.

* The $s$ positive slots of this stage.
* At most $d$ oriented box positions on disagreements, with payment $`4\lambda M_0 c_h`$ each, and at most $d$ data parameters of $W$ on start-only bits, with payment $`2c_h`$ each.
* The old $`\xi`$ positions satisfying the graph inequality above.

The earlier and direct terms vanish there, and the product copies have zero multipliers except for $W$. This exhausts the list even when some old slacks are very large.

Put $`q=\lfloor2^{d/32}\rfloor`$. Choose $q$ distinct nonempty subsets $`F'`$ of the agreement coordinates, possible since there are at least $`d/4`$ such coordinates. Reserve the pairs $`P_h\triangle F',v\triangle F'`$ with the same probe convention. The anchor distinguishes sides and agreement flips are injective on each side. All pairs are disjoint and avoid the designated pair. Each new start deviates and contains the anchor. On every such pair each positive slot still provides at least $`\lambda`$ from the half weight on the last reading. Each original oriented mismatch still pays $`2\lambda M_0 c_h\ge1`$ and each original data parameter still pays $`2c_h\ge1`$, using the new start's weights. Assign these $q$ units cyclically among the first two groups. The minimum allocation is at least
```math
 \left\lfloor\frac{q}{s+2d}\right\rfloor\gt2^{d/128}
```
eventually, since the denominator is polynomial.

For each old unit recipient the good event supplies a matching of size at least $G$. The forbidden set starts with $`2+2q`$ masks and a reserved mask strikes at most one edge of any given matching. Since $`2+2q+2aq\lt G`$ eventually, take $q$ pairs for every old recipient avoiding all prior masks, including masks used on the opposite side. The end data can be any singleton from the start minus the end. The fixed slack $`\xi`$ at the end makes its raw payment exactly the graph weight, so that recipient takes the entire unit on each of those edges.

Fix the ties by placing the reserved pairs consecutively as blocks, then append unused masks. Keep the prefix and suffix from the path. Every interval within an order is disjoint from the others. The first unit can go to any positive slot. Each unit is used once, and different source orders carry separate demands. Thus the allocation is simultaneous even for old positions repeated across sources. This argument chooses the ties once as part of the witness. Arbitrary preassigned orders and requiring all reselected starts on the path are outside its scope.

## Coverage, dependence and replay

* **Independent formal check.** [Deletion.lean](Deletion.lean) proves the rank assertion for all finite physical row types and deletion sets under the displayed entry formula, injective nodes, nonzero scales and triangular hypotheses. [Matching.lean](Matching.lean) proves the matching-or-cover dichotomy, loss bound and simultaneous reservations given the matching sizes and space inequality. It keeps the directed edges and one common mask universe. Both ran with Lean 4.19.0 at trust zero and warnings as errors. The printed axioms are `propext`, `Classical.choice` and `Quot.sound` only.
* **Independent arithmetic.** [payments.py](payments.py) uses toy $`d=m=r=t=2,k=1`$, with prices scaled by 12, before multiplying by $`\lambda`$. It checks 16 price rows against 256 words and 64 independently chosen endpoint tuples, giving 262,144 identities on 104 factor positions. It also checks 20 weighted mixed supports on 10 sibling blocks with 30 surviving minors, eight anchor-present witnesses and 36 probe displacements including pair coordinates. These parameters test algebra only. No finite instance here verifies the asymptotic distance, the old polytope or the probability law.
* **Pinned replay.** The parent's `Vandermonde.lean` verified its direct and balanced sums, conditional separation and preservation argument and scalar full-weight step with the same axiom list. Its `vandermonde.py` reported 12,288 payments, 576 mixed entries, 2,040 allocations and 4,096 directed graph checks. These are separate from my tests.
* **Hand proof.** I used the parent's construction, its [segment and lift identities](../pr-register/alignment.md#4-realizing-the-products-as-physical-positions) and the cited JOINT debit. I rechecked their instantiation on independent endpoints, the signs, actual widths, common preimages and all-price projection. The generic injection, probability, distance limit, support classification, physical payment formula, graph interpretation and asymptotic amounts remain hand arguments. No historical ordered estimate or prior existence conclusion is needed here.

**Comparison only.** [Alexeev, Cahill and Mixon, v1, Lemma 2, p. 4](https://arxiv.org/pdf/1110.3548v1#page=4) gives the distinct-node Vandermonde property. [Gouveia, Parrilo and Thomas, v1, Theorem 3.3, p. 8](https://arxiv.org/pdf/1111.3164v1#page=8) relates full-dimensional polytope slack factorizations and cone lifts, with properness in the forward implication. Neither comparison identifies payments on prescribed rows of an existing product over all crosses. That part uses the explicit equations above. I checked the program index for the shared path and public semantic matches for full spark erasures and slack factorization. The offline reference and citation check used both preprints and [the frame DOI](https://doi.org/10.1007/s00041-012-9235-4) and [the lift DOI](https://doi.org/10.1287/moor.1120.0575) with four results per direction and source. S2AG CS v2 is dated 2026-11-10 with citing years from 2020, Crossref to arXiv 2026-07 and arXiv updates through 2026-12-29. Outgoing S2AG references were empty for both. The comparison uses the linked preprint versions, with later edition differences and priority unresolved.

The check establishes compatibility at the claimed cost. It leaves open the effect of fixing a presentation before drawing a path and gives no unrestricted rate improvement.

```sh
set -eo pipefail
review=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check-05
python3 -B "$review/payments.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Deletion Matching; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$review/$f.lean"
  done
)
node graph/github_math.cjs "$review/review.md"
rev=7ead91fa2c73e63a53777729b4cebf94fbbf251a
parent=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
git show "$rev:$parent/Vandermonde.lean" | (
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
python3 -B - "$rev" "$parent" <<'PY'
import subprocess, sys, types
def pinned(name):
    path = sys.argv[2] + "/" + name + ".py"
    return compile(subprocess.check_output(["git", "show", sys.argv[1] + ":" + path]), path, "exec")
mod = sys.modules["alignment"] = types.ModuleType("alignment")
exec(pinned("alignment"), mod.__dict__)
exec(pinned("vandermonde"), {"__name__": "__main__"})
PY
```
