# One path can keep all the translated columns at quadratic extra rank

**JOINT · author counterexample to a sampled rank argument.** Take a path through the [register experiment](../../../../SPRINT.md). Include **every sibling price at every prefix** on this path, all payload orders, every closing step, every negative point and every target word at every negative point. There is an addition of $`O(n^2)`$ inequalities per side for which this joined table has nonnegative rank at most $`a+O(n^2)`$, where $a$ is the **old** negative width. The same addition works for every choice of the path. The factorization may depend on it.

Thus no lower bound above the [reviewed rate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) follows from the numerical nonnegative rank of that sample alone with cheap negative diagonals. For the pure box the rank gap between these rows and all prices is exponential. The unrestricted decision remains **open**. The pure box has an expensive positive lift. Starting with any cheap pair would preserve its order of cost, but no such pair is assumed to exist.

## 1. Quantifiers and the added inequalities

Use the sprint dimensions $d,m,t,r$ with $`r\ge2`$, and write $`U=2^r-1`$. Use the same affine display, arbitrary real coefficients and unbounded fibers. The target $`C_n`$ is the hull of the singles and distinct pair products $`p(x,y,u)`$ of a binary word with registers $`u_g`$ interpreted as unsigned integers. Spare bits may be arbitrary. Fix any nonempty polytope $Q$ and put $`R=Q+C_n`$. For every minimization price $w$ write $`d_w^Q`$ and $`H_w`$ for the respective gaps above the minima on $Q$ and $`C_n`$.

Let $Z$ be a sum of $N$ segments, containing a distinguished segment $`[0,Mv_{gi}]`$ for each stage $g$ and data bit $i$. Here $`K=2d+2U+1`$ and $`M\ge 3dK`$. Add $Z$ to both bodies. Product lifts cost at most $`a+b+4N`$ in all if the original sizes were $a,b$. There is no claim of preserving a sharp finite cap. Each version below uses $`N=O(n^2)`$ before arbitrary further additions. The universal versions include the indicated directions on all ordered pairs of distinct bit locations, so the banks can be chosen afterwards.

Use $`E_s,E_{si}`$ for coordinate vectors. In the first three rows $s$ is the weight-two register bit of $g$, and $l$ its weight-one bit. In the last row $s$ has the highest weight $`B=2^{r-1}`$. The table credits parallel tests relayed during this run. We derive the evaluations directly. Set $`p=A_i`$ for the current binary mask $A$, and $`q=A\cdot x-u_g`$. The elementary target gaps are $`F_j=q(q+1)/2-qy_j`$ and $`G=q^2`$. All are nonnegative and simultaneously zero at the all-zero word.

| Source of segment | $`v_{gi}`$ | $`F_j(v_{gi})`$ | $`G(v_{gi})`$ |
|---|---|---|---|
| REGISTER, fixed banks | $`E_s/2+E_{il}`$ | $`1/2-p`$ | $`2-2p`$ |
| CYCLE | $`E_s+E_{is}`$ | $`1-2p`$ | $`4-4p`$ |
| RED | $`E_s+2E_{is}`$ | $`1-4p`$ | $`4-8p`$ |
| ENERGY | $`E_s/B+E_{is}`$ | $`(B-1)/2-Bp`$ | $`B-2Bp`$ |

Indeed the coefficient of a bit of weight $L$ in $`u_g^2`$ is $`L^2`$ and in $`-2(A\cdot x)u_g`$ its mixed coefficient with $i$ is $`-2Lp`$. Other stages vanish on the distinguished segment. No condition is imposed on the other $`N-td`$ segments.

Fix *any* path $`P=(P_1,\ldots,P_t)`$ of masks. A row at stage $h$ uses masks $`P_g`$ at each $`g\lt h`$ and any mask $A$ at $h$. Form a cumulative price by taking payload steps in any permutation at each stage, with the closing square after all payload steps. Each new step multiplies the previous price by any scalar at least one and adds the new reading. This includes sufficiently large choices to implement the successive faces. Include arbitrary finite lists of these rows, even different orders and multipliers in the same sample. Write $`\lambda_{gj},\mu_g`$ for the resulting weights of $`F_j,G`$, zero on unused steps. For each visited stage put

```math
 L_g=\sum_j\lambda_{gj},\qquad c_g=L_g/2+\mu_g,\qquad
 z_g=\sum_j\lambda_{gj}(1/2-y_j).
```

Here $`L_g\ge\mu_g`$ and $`c_g\ge c_h`$ for $`g\le h`$. Earlier stages are complete, and earlier weights are weakly larger than later ones. The target gap is the sum over visited stages of $`c_g q^2+z_g q`$. This is a shared minimum statement on the target only. We use the actual minima on the other summands.

For a negative point $`q'=q_0+z`$ in $`Q+Z`$ fix any decomposition, including segment parameters, **once** over the whole row set. It suffices to treat endpoints, since general parameters give convex combinations with coefficients independent of the row and word. Write $`B_g\in\{0,1\}^d`$ for the endpoint bits of the distinguished segments. For row mask $`A_g`$ the total loss on these segments is

```math
 D_w(B)=\sum_{g\le h,i} W_{gi}\,[B_{gi}\ne A_{gi}],\qquad
 W_{gi}=M\lvert w\cdot v_{gi}\rvert
 \ \ge\ M L_g/2\ \ge\ dKc_h.                                      \qquad (1)
```

Brackets denote indicators. Even where the square alone ties, the cumulative price has a strict sign from the payload terms. Formula (1) is the full loss with no diagonal restriction.

## 2. A common list of products

The joined columns are the negative point and all its translates. Their entries are

```math
 S=d_w^Q(q_0)+d_w^Z(z),\qquad T=S+H_w(p(x,y,u)).
```

A nonnegative rank bound counts products of a nonnegative row function and a nonnegative column function. Keep the old $`d_w^Q(q_0)`$ on **both** blocks using the same $a$ factors from the old negative lift. The optimal multiplier identity applies at every selected preimage, with no slack from equations or directions of recession. The other segments take two factors apiece on both blocks together, by the positive and negative parts of their prices. On the negative block keep (1) in $`2td`$ positions indexed by $`g,i,A_{gi}`$. Further products below have right factor zero on the negative block.

Call a row ordinary if $`A=P_h`$. On ordinary rows charge (1) directly in another $`2td`$ positions. For every stage whose mask is given by the path, use $`t(m+1)`$ products for the elementary word losses at that known mask, with the corresponding weights on the row. This includes all prior stages of a deviating row. It remains to pay (1) and the current stage of rows with $`A\ne P_h`$.

### The column chooses just one mask

Let $`\ell`$ be the first stage at which $`B_\ell\ne P_\ell`$, or $`t+1`$ if none. Put $`C=B_\ell`$ on a deviation and $`C=0`$ otherwise. This mask is computed entirely on the column. It need not equal the current endpoint mask. Write $`a_x=A\cdot x`$, $`b_x=C\cdot x`$, $`c=c_h`$, $`u=u_h`$ and $`z_*=z_h`$. Pay the current word loss evaluated at $C$ in $`t(m+1)`$ positions, again one per elementary reading. Set $`k=Kc`$ and $`J=\{i:A_i\ne C_i\}`$. For each $`i\in J`$ write $`s_i=(A_i-C_i)x_i`$. Add the following nonnegative expression.

```math
 c(d+s_i a_x)+c(d+s_i b_x)+2c(U-s_i u)+(c+s_i z_*).                \qquad (2)
```

Since $`\sum_{i\in J}s_i=a_x-b_x`$, summing (2) changes the word loss at $C$ into the word loss at $A$ **plus** $`k|J|`$. This follows by subtracting the two quadratics. It holds for every word, including all losing payloads.

Use gates $`[A_i=p]`$ on the row and $`[C_i=1-p]`$ on the column for $`p=0,1`$. Inside them $`s_i=(2p-1)x_i`$ is a column quantity. For each $`(i,p)`$ the four terms in (2) cost at most $`2d,1,t,m+1`$ products respectively.

* For each data index $v$ split by the two values $`A_v=e`$. The column reads $`1+s_i e x_v`$ and the row supplies $c$ on the indicated case.
* The second column reads $`d+s_i b_x`$.
* For each stage the column reads $`U-s_i u_h`$ and the row selects that stage with coefficient $`2c`$.
* For each payload index use $`1+s_i(1-2y_j)`$ with weight $`\lambda_{hj}/2`$. The remaining constant has weight $`\mu_h`$.

Each listed column function is nonnegative. In particular the $`2d`$ data terms have **no stage index**. Their total over all gates is $`4d^2`$.

### Repaying the correction exactly

We need the remaining loss $`D_w(B)-k|J|`$. A nonnegative number on each cell would be insufficient. Here are separate row and column factors for the full remainder.

1. **Prefix.** At each $`(g,i)`$ let the column mark the lexicographically first differing coordinate of $B$ and $P$, if there is one. Use two indicators, marked difference and unmarked difference. For $`g\lt h`$ the respective row coefficients are $`W_{gi}-dk`$ and $`W_{gi}`$, and otherwise both are zero. This removes exactly $`dk`$ when $`\ell\lt h`$. It takes $`2td`$ positions.
2. **Current stage with $`\ell=h`$ or $`\ell\lt h`$.** Use $`4td`$ positions indexed by the stage, data index, mask bit and which of these two cases holds. The row selects its stage and bit. The column tests the stated case at that stage and the opposite endpoint bit. Take row weight $`W_{hi}-k`$ for equality and $`W_{hi}`$ for the earlier case. At equality $`C=B_h`$, so exactly $`k|J|`$ comes out.
3. **Current stage with $`\ell\gt h`$.** Here $`B_h=P_h`$. Use $t$ positions with column test $`[\ell\gt h]`$ and the row selecting its stage with weight $`\sum_i W_{hi}[A_i\ne P_{hi}]-dk`$. This is nonnegative by deviation and (1).
4. **Refund.** In both strict cases the amount removed was $`dk`$. Return $`k(d-|J|)`$ via $`2td`$ positions, with row weight $k$ at $`(h,i,A_i)`$ and column test $`[\ell\ne h][C_i=A_i]`$ using the indexed bit.

All four families are used only on deviating rows. No first disagreement with an unknown row has to be computed by the column. These counts give the explicit bound

```math
 \mathrm{rank}_+([S\mid T])\le
 a+2(N-td)+12td+t+2t(m+1)+2d(2d+t+m+2).                           \qquad (3)
```

Every column is fixed across all the rows. If the same translated point occurs several ways, the slack vectors are equal and any one representation works throughout. Old optimizer changes, all crossed losses, and payments outside any selected set of negative rows are included. The low rank applies also to a subtable selected using witnesses from actual lifts. It says nothing about altering specific physical multipliers or preserving the identity of a payer in a new factorization.


## 3. What changes when more rows are required

**Cheap diagonals.** On the pure box $`Q=\{0\}`$ before addition, the negative table on *any* prices has width at most $`2N`$. In sprint test (3) its actual terms show that the total feasible weight is at most $`2N`$ on every positive diagonal selection. For arbitrary old $Q$ the same argument gives $`a+2N`$. For sibling starts with earlier masks identical and terminal endpoints compatible with the earlier prefix, each change of a mask bit incurs its whole positive term in (1). The ability to split a diagonal many ways, or to select a dense graph on the same recipients, does not change the joined entries. The three cases in the proof retain losses on *other* columns even if a chosen split uses none of them. A modified table deleting physical terms, or one requiring common payments by named factors, needs its own argument.

**Full lists.** By the [review of the two blocks](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`, a generating list for the negative body, every sum and all relative facet prices of the two bodies suffice to sandwich the joined rank between the larger minimum cost and the sum. A point before addition contributes zero, leaving $H$ alone. With full lists, the supervisor's observation about adding $Z$ also follows by repeating old column factors on a fixed decomposition and using the same segment factors on both blocks. It costs at most $`2N`$ extra in rank. The sampled estimate (3) replaces the old *positive* part on this price set. It cannot be applied to the full facet lists without further proof.

**An explicit missing direction.** Use the pure box and any of the four stated additions with no other segments. Duplicate $`p=\lfloor n/2\rfloor`$ bits in pairs, and penalize a spare bit if present. For REGISTER choose the pairing so that the two low bits of each register are partners. Set

```math
 L=\sum_{i=1}^{p}(x_{2i-1}-x_{2i})^2+
       \begin{cases}x_n& n\text{ odd},\\[0pt]0& n\text{ even}.\end{cases}
```

Here $x$ indexes the entire display after relabeling. At a direction $`E_s+\alpha E_{is}`$ with $`\alpha=1,2,B`$, the evaluation is one or $`1-2\alpha`$. The high-bit direction differs by a positive scale. On each REGISTER direction the evaluation is $`1/2`$. Thus the box has one optimizer at $L$. For all nonempty $`A\subseteq[p]`$, minimize the linearized price

```math
 \Lambda L+\left(1-\sum_{i\in A}x_{2i-1}\right)^2 .
```

A common sufficiently large $`\Lambda`$ keeps that box optimizer. The target minimum is zero. On the columns using this optimizer and duplicated words indexed by $`B'\subseteq[p]`$, the entries are $`(1-|A\cap B'|)^2`$. There are $`3^p-2^p`$ disjoint entries. The support rectangle of a nonnegative term avoids singleton intersections and covers at most $`2^p`$ of them by the valid-set bound in [Kaibel and Weltge, v6, Theorem 1 proof](https://arxiv.org/pdf/1307.3543v6#page=3). Thus the full nonnegative rank is at least $`(3/2)^p-1`$. This exposes the failure even with the very same complete translated list. An arbitrary old summand may vary at these prices.

**Communication.** [Faenza, Fiorini, Grappe and Tiwary, v3, Section 3.2 and Theorem 2](https://arxiv.org/pdf/1105.4127v3#page=7) gives $`c_{\min}=\lceil\log_2 r_+\rceil`$ for a finite nonzero matrix of nonnegative rank $`r_+`$. The communication is worst-case binary depth with private randomness and nonnegative output of the specified expectation at **each** input. Hence a lower bound of $s$ integer bits forces $`r_+\gt 2^{s-1}`$. The desired rate needs more than $`\log_2(D\log_2 D)`$ by a diverging additive amount. The sampled table with $`a=O(D\log D)`$ falls short by (3). The column holder has the entire column label including the translation. No list index is sent to select $C$ because $P$ is fixed for this matrix and $C$ is a column function. In a reduction where the row holder selects one of $J_0$ translations or paths for the column holder, explicit selection takes up to $`\lceil\log_2 J_0\rceil`$ extra bits and the direct sum of factorizations may cost $`J_0`$ times their width. A row-dependent selector is not free. Equality in expectation supplies no bounded-error decision protocol.

## 4. Limits, checks and provenance

The first failure with branching is in the **prefix**. A path different from $P$ may agree with $B$ before $h$ even when $`\ell\lt h`$. For example, let the new row follow $B$ through $h$ while $`B_1\ne P_1`$ and $`B_h\ne B_1`$ at $`h=2`$. Then $`D_w(B)=0`$ while the proposed correction uses a positive reserve. This prevents using this proof unchanged to share one factorization. Pricing that simultaneous requirement on arbitrary pairs remains open.

The [crossed-zero estimate](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns sums of logarithmic rectangle bounds under separation hypotheses. Here (3) is a numerical bound on the entire sampled matrix. The [midpoint test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` forbids certain common assignments of payments at two prices. We have made no such assignment. [Ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` can precede this test by replacing $a$ by at most $`a+b`$ and the original pair cost by at most $`a+2b`$. Any previous common addition, including the one in the [separated histories test](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at `55c00c3a1a8808b606add2e417e9718e2b0c3c2f`, is paid in the old widths. Its special representative choices need not be retained to compute the same total slacks.

The [ordered mask calculation](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-annihilator/closed.md) at `1b131cb3af034328fae1ab671f927cacddbc981d` already uses a column-chosen mask plus a paid mismatch on different prices. Here a single first deviation allows the same quadratic correction on every sibling layer, with real segment losses, all old points and all words. We use the [register prices](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6` independently of the proposed switch count.

**Coverage.** [Path.lean](Path.lean) checks nonnegativity of (2), its finite sum identity from the signed difference sum, and the earlier first-mark debit and refund under the weight bounds. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero. All three declarations report only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](path_check.py) builds row and column records separately and compares 789,504 entries at $`d=m=t=r=2`$ with both endpoints of an old interval, four types of distinguished segment, multiplier three, one payload order and all words and box endpoints. It checks duplicate signs on small universal boxes, and the all-ones, identity and off-diagonal $`1/k`$ energy controls through order 17. The corresponding uniform energies are $1$, $`1/k`$ and $`1/k+(k-1)/k^3\le2/k`$. The geometry, enumeration of products and asymptotic conclusions are hand arguments. No independent review.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/path_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Path.lean")
```

**Prior art.** The expectation comparison is established prior work, [v3 of 13 May 2013](https://arxiv.org/abs/1105.4127v3), [journal version](https://doi.org/10.1007/s10107-014-0755-3). For the rectangle count use the [corrected v6 of 25 February 2016](https://arxiv.org/abs/1307.3543v6) in preference to the [2015 edition](https://doi.org/10.1007/s00454-014-9655-9) whose Lemma 2 definition the authors flag. Only the valid-set count is required. I checked the primary statements, program and historical search, semantic results and the local academic graph under both arXiv and journal identifiers. The historical shard warned of staleness. Local coverage includes arXiv 316 with changes through 29 December 2026, S2AG CS of 10 November and July 2026 Crossref links. Earlier references are incomplete and the conference DOI `10.1007/978-3-642-32147-4_13` had no S2AG match here. No priority finding or new external dependency for (3).
