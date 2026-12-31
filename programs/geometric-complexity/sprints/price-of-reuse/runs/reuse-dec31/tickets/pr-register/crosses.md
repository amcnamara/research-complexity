# Which zeros survive a change of leaf?

**REGISTER · [faces](../../../../../../OBLIGATIONS.md) · author argument, open decision.** On a path, later tests inherit an earlier start price only if it belongs to their prefix or they happen to share its optimizer. This distinction can affect almost the entire forced family. One addition to both bodies, costing $`8n(n-1)`$ inequalities in total, has the following property for the ordinary [register experiment](../../../../SPRINT.md#statement-for-check).

* Fix any path and disjoint switch lists based at its successive prefixes. For each list, except at most two intervals, **every** interval has $`K_{ef}=1`$ with every comparison at every later stage. This holds before choosing the lifts of the new bodies, price scales, retained payments or terminal points. It holds simultaneously over placements and orders of the prescribed bits.
* The two possible exceptions have different behavior. A start on the path forces a forward zero. An end mask on the path permits a reverse zero exactly when its chosen continuation agrees through the later start. One earlier column cannot use conflicting continuations in different crosses. Section 4 gives actual positive payments throughout a leaf change.
* Thus taking the many forced intervals on different lists gives no automatic triangular separation or small products across stages. This is a countertest on altered bodies. It constructs no cheap initial pair, and leaves restrictions, changes of the bodies and selection by **actual** physical payments open.

## 1. One table, with all the prices and columns

Use the sprint's $`d,m,r,t`$, arbitrary nonempty real polytope $Q$, $`R=Q+C_n`$, and fixed real lifts of sizes $a,b$ for all real prices. Affine outputs, free equations, unbounded fibers and arbitrary sharing are allowed. At mask $X$ in stage $h$ set $`z=\sum_{i\in X} x_i-u_h`$. The readings in order are $`F_j=z(z+1)/2-zy_j`$ for $`1\le j\le m`$ and the close $`G=z^2`$. Use their linear parts in the displayed bit and pair coordinates. Use positive multiples of previous cumulative prices with unit coefficient on the new reading, chosen to give exactly the successive optimizing faces on all three bodies. All sums and gaps below are for minimization.

Fix one tree of prices and optimal multipliers. For each leaf $L$ choose its terminal optimizer $`q(L)`$ on $Q$. Fix preimages over these points and all tested sums with target words, once across all prices. Multiple indexed choices, if used, each give a whole column. A path $P$ identifies the prefixes. A comparison $e$ at stage $h$ of source $i$ uses the following data.

1. The starting mask $`X_e`$ after $`P_{\lt h}`$, with a retained positive use at substep $`j_e`$ and full price $`w_e`$. The end mask $`Y_e`$ at the same prefix has a retained use of $i$ at its own substep and price $`w'_e`$. Order each list by decreasing paying multiplier, breaking ties once. The starting mask precedes the end mask. The selected end leaf $`L_e`$ extends $`P_{\lt h},Y_e`$. The start occurrence can have its own leaf.
2. The original end probe $`c_e`$ has data indexed by $`B_e`$ disjoint from $`Y_e`$ and meeting $`X_e`$ once. It has the previous counts, current register one, later registers zero, and the unit payload of the **end** substep. Write $`q_e=q(L_e)`$. Its target loss is one at the end and zero at the start, irrespective of $`j_e`$. If $`s_i`$ is its fixed positive slack, then
```math
 1/(2b)\le p_e=\lambda_{w'_e i}s_i(q_e+c_e)
 \le\lambda_{w_e i}s_i(q_e+c_e)\le d_{w_e}(q_e),\qquad p_e\le 1.
```
3. Keep the whole array $`A_{ef}=d_{w_e}(q_f)=\sum_\ell\beta_{e\ell}z_\ell(q_f)`$, including every losing cross. Here $`z_\ell`$ is the slack in the chosen negative lift. These identities follow from support additivity and linear programming duality on every preimage. A split assigns $`p_e`$ across these diagonal terms, each share between zero and its term. The experiments can all be fixed together since the inequalities apply per comparison. No budget across comparisons is implicit. If a leaf changes, recheck **both** the positive use and the entire new column. Optimality for the end mask by itself need not preserve the positive use.

The [historical input, §§2–4](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6` is used conditionally. The distinct $`tm`$ source positions come from paying on $P$ itself. Their disjoint lists are on its siblings. Their simultaneous exponential allocations to $`\Omega(n/\log n)`$ recipients **per source** use selected end leaves there. Section 3 applies to those lists with those leaves, as well as to reselected legal lists. It does not require independent choices of all end leaves, or a common optimizer across siblings.

For an exact scale convention let $`\alpha_{es}`$ be the product of multipliers of all steps strictly after step $s$ through the start of $e$, including that start as the last step (empty product one). Write $`H_{es}`$ for the elementary reading at $s$ on this start branch. Let $`C_{el}`$ be the sum of these weights on payload readings of stage $l$, $`G_{el}`$ the weight on its close or zero if absent. Put $`C_e=C_{eh}\ge1`$. Choose a leaf optimizer $`q_e^*`$ extending the start. For $e$ at $h$ and $f$ at $`k\gt h`$, the actual entries are
```math
\begin{aligned}
 A_{ef}&=\sum_{s\text{ at } h}\alpha_{es}
     (H_{es}(q_f)-H_{es}(q_e^*)),\\[0pt]
 A_{fe}&=\sum_{l=h}^k\ \sum_{s\text{ at } l}\alpha_{fs}
     (H_{fs}(q_e)-H_{fs}(q_f^*)).
\end{aligned}                                                    \qquad (1)
```
The sums stop at the respective starts. All readings before stage $h$ agree because all the relevant points win the earlier prefix. Later summands of the reverse difference may have either sign. For a diagonal or same-stage cross use the first formula with its actual column. No zero follows merely because $e$ and $f$ came from the same path's lists.

## 2. Increasing a price without changing the payments being compared

At the first step of each new stage one can increase the multiple of the previous close. Keep the multipliers **between** readings within each stage fixed. Recursing, every changed price equals its old value plus a nonnegative combination of old preceding closes. Indeed, writing a new step as $`F+\rho' w'`$, the increment over $`F+\rho w`$ is $`(\rho'-\rho)w+\rho'(w'-w)`$, with $`\rho'\gt \rho`$ allowed only across stages. All original winners minimize every added price. Consequently the faces stay exactly the same. Add the same combinations of old optimal dual vectors on both lifts, including equality terms.

Every added multiplier times its slack vanishes on the current mask's disjoint probes and descendant optimizers. Thus **all** retained payments and their paying coefficients stay fixed, including the order of each list. Every diagonal term, permissible split, same-stage and forward loss stays fixed. A reverse loss grows without bound when the previous close of the later start loses strictly at the earlier end and its multiple is increased without bound. This observation alone cannot demonstrate increased physical reuse.

In fact let $`L(e)`$ be the negative positions whose slacks are not identically zero on the full lifted parent face before stage $h$. Alongside the full table retain
```math
 B_{ef}=\sum_{\ell\in L(e)}\beta_{e\ell} z_\ell(q_f).
```
This still uses at most $a$ rank-one terms, by zeroing entries in row factors only. Diagonal terms and splits, same-stage entries and forward entries are unchanged from $A$ since their columns lie on the parent. Every added dual vector is zero on $`L(e)`$ by optimality on that parent. Thus $B$ is invariant under these price changes with the specified dual choices. It may have smaller reverse entries. The sprint's overlap argument applies also to $B$ on its unchanged diagonals. No small-overlap estimate on $B$ is assumed.

## 3. Forcing large crosses at every legal scale

Use RED's weight-two segment direction and ENERGY's suggestion of coupling different register prices, communicated via the supervisor. CYCLE separately suggested the unit pair coefficient variant. The all-ordered-pairs choice below lets us force strict comparisons independently of the banks. The issue here is the **two different stages**, including the closing reading.

Write $`E_b,E_{bi}`$ for singleton and unordered pair coordinate vectors (here $b$ in a subscript is a bit label). Add to **both** bodies the sum of the following segments over every ordered pair of distinct bit labels.
```math
 [0,Mg_{bi}],\quad g_{bi}=E_b+2E_{bi},
 \qquad [0,\tau(E_b-J E_i)].                                      \qquad (2)
```
Take $`M\ge1`$ at least the largest single $`F_j`$ width on the old $Q$ over all prescribed placements, masks and substeps. Take $`T\ge1`$ such that after just the first set of segments all those widths are at most $`M(T-1)`$. Set $`J=T^2`$ and then $`\tau\gt 0`$ small enough that the second set contributes at most $M$ to each width. There are only finitely many readings. Each segment costs two inequalities per body by a product lift. The full support difference is unchanged on every real price. Total cost is at most $`a+b+8n(n-1)`$. This is constant-factor overhead by dimension alone, preserves $`o(n^3)`$ and $`O(D\log D)`$ regimes, and need not preserve a strict finite cap. Use the actual new counts for retention. Arbitrary lift replacement on these bodies is allowed.

For clarity, if $`[0,v_s]`$ runs over the added segments, write each selected negative column as $`q_f=q_f^0+\sum_s t_{fs}v_s`$, $`0\le t_{fs}\le1`$, choosing any decomposition once. On the new bodies the whole table is
```math
 A_{ef}=d^0_{w_e}(q_f^0)+\sum_s
 \big(t_{fs}\langle w_e,v_s\rangle-\min(0,\langle w_e,v_s\rangle)\big).      \qquad (3)
```
Here $`d^0`$ uses the old $Q$. Interchange $e,f$ for the reverse. Each summand is nonnegative. Every summand point separately wins its leaf's prefix prices by additivity. A segment tied before a step and then strictly exposed must keep that endpoint strictly exposed at every subsequent cumulative price. Otherwise a different endpoint could occur in a minimizer, contradicting the inherited face. This also proves the assertion for nonunique decompositions.

Let $`b_l`$ now denote the bit of weight two of register $l$. Before stage $l$ its coordinate and all its pairs have coefficient zero. In $`F_j,G`$ at mask $X$, $`g_{b_l i}`$ for a data label $i$ evaluates to $`1-4{\bf1}_{i\in X},4-8{\bf1}_{i\in X}`$ respectively. Later stages have zero reading on this direction. Hence the segment variable equals the mask bit in every terminal decomposition. A mismatch costs at least $`M(C_{el}+4G_{el})`$ at a start including stage $l$. This proves the **exact** zero rule
```math
 A_{ef}=0\quad\Longleftrightarrow\quad
 L_f\text{ agrees with the start branch of }e\text{ through its current mask}.
                                                                    \qquad (4)
```
Agreement suffices by inherited optimality. In particular at $`h\lt k`$ the forward zero is equivalent to $`X_e=P_h`$. The reverse zero is equivalent to $`L_e`$ agreeing with $P$ through $`k-1`$ and then having mask $`X_f`$. For an earlier column and several later rows, all required start prefixes must be mutually consistent to give all these reverse zeros. Even then the retained witness must exist on a leaf extending them.

In the later price $`w_f`$ the segment from $`E_{b_h}-J E_{b_k}`$ in (2) has to retain its strictly positive direction from stage $h$. Thus
```math
 C_{fh}+4G_{fh}\gt J C_f.
```
If $`X_e\ne P_h`$ and $`Y_e\ne P_h`$, there is a mismatch in **each** direction at $h$. Equation (1) and the width bound apply on each diagonal. Consequently
```math
 A_{ef}\ge M C_e,\qquad A_{fe}\gt MJ C_f,\qquad
 A_{ee}\le MT C_e,\qquad A_{ff}\le MT C_f,\qquad K_{ef}=1.          \qquad (5)
```
Even a tiny positive coupling suffices. Its strict sign is essential. A mere freely chosen large scaling would only give Section 2.

Each list orders distinct masks. In a disjoint family of half-open intervals at most one starts and one ends at the position of $`P_h`$. Deleting these loses at most two units of demand per list and at most two units from any one recipient on it. In particular the conditional exponential guarantees survive, with the very same splits restricted to the remaining intervals. The many remaining comparisons at an early stage all satisfy (5) with **every** later comparison.

For these remaining comparisons let $`\epsilon`$ be the smallest optimal energy among the nonempty individual stages. For weights of total mass one with stage masses $`x_h`$, the energy is at least $`\epsilon\sum_h x_h^2+2\sum_{h\lt k} x_h x_k\ge\epsilon`$, attained on a single best stage. With $N$ exceptional comparisons restored to the collection, an exceptional mass $p$ gives a lower bound $`p^2/N+\epsilon(1-p)^2`$ for $`N\gt 0`$. Thus inverse energy is at most $`N+1/\epsilon`$, with $`N\le2tm`$ for the selected lists. If only exceptional comparisons exist, the diagonal gives the bound $N$. This calculation makes no claim for a union of arbitrarily many disjoint families. In particular it does not multiply a single-stage bound by the number of stages.

## 4. A leaf change with the positive uses intact

For all sufficiently large sizes take just the fixed-bank $`[0,Mg_{b_l i}]`$ for the data bits and stages as $Q$, with $`M\ge1`$. Use a product with the simplex on target words for $R$. This unconditional example has an **expensive** positive lift. The low-overhead test on a hypothetical cheap pair is Section 3. Set every previous-price multiple to a common $`L\ge2`$. This implements successive optima on the segments by the consistent signs, and on the target by nonnegativity and a common zero.

Use substep one of stages one and two. Path masks are $P,U$ in these stages. Compare $`X\to Y`$ at the first and $`U\to V`$ after $P$ at the second. Use leaves beginning $`Y,W`$ and $`P,V`$ respectively. Write $`C=L^2\sum_{i=0}^{m-1} L^i`$ and define
```math
 H(X,Y;c,g)=M\big((3c+4g)|X\setminus Y|+(c+4g)|Y\setminus X|\big),
 \qquad H(X,Y)=H(X,Y;1,0).
```
At the later start the preceding close has weight $L$ and the preceding payloads have total weight $C$. The table on the two comparisons, in order, is exactly
```math
 \begin{pmatrix}
 H(X,Y)& H(X,P)\\[0pt]
 H(P,Y;C,L)+H(U,W)& H(U,V)
 \end{pmatrix}.                                                    \qquad (6)
```
Take $`P=U=\{1\}`$, $`X=V=\{2\}`$. With $`Y=P`$ change $`W=U`$ to $`W=V`$. The reverse entry changes from zero to $`4M`$. Both diagonals and the forward entry remain $`4M`$. Thus $K$ changes from zero to one. With $`Y=\{3\}`$ even $`W=U`$ gives reverse entry $`M(4C+8L)`$.

Here are simultaneous witnesses. Add two variables to the positive lift. Bound each below by zero and above by **each** full positive support gap in its group, evaluated at the projected output. The first group consists of the first substep prices for $`P,X,Y`$. The second uses $`U,V`$ after $P$. One can include all three singleton masks in the first group for both examples. This costs at most seven inequalities and setting both variables to zero preserves the entire image. Set each variable to the minimum of its group's gaps at every tested point, once. At each grouped price use multiplier one on the lower bound and on that price's upper bound. The two slacks sum to its gap on every preimage. Use ordinary optimal multipliers elsewhere.

For a mark at its own mask choose empty data or, at a switch end, a singleton in the start minus the end. Use the prescribed registers and first unit payload. At its price the gap is one. Every other mask in the group incurs at least $M$ already in negative loss. Thus the **same** lower-bound row pays one on all marks of its group, including the two path uses. Break the unit coefficient ties in the indicated start-before-end order. A negative product-lift split pays one from the bit in the start minus the end (capacity $`3M`$). This works at both continuations, with the same column rule and all cross prices retained. These are genuine comparisons, without any assertion of exponential lists in this particular presentation.

## Controls, comparisons and checks

For point $Q$ there is no negative switch. The positive lift is for a translate of $`C_n`$, covered by [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) via the equivalent symmetric matrix display. Their rectangle argument needs the actual forbidden zeros. In (6) the choice of leaf can remove a zero. The [crossed-zero ceiling](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns groups of **positive target** probes and separating readings. Here the switch target loss at the starting price is zero. A triangular negative subtable with positive diagonal would itself have size at most $`D+1`$ by ordinary affine rank. Pairwise crossed zeros alone fit the classical squared-rank bound in [Friesen et al., v3, equation (2)](https://arxiv.org/pdf/1208.2920v3#page=1), which requires a nonzero diagonal and a zero in every opposite pair. The dense case fails that hypothesis.

The [changing-partner argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` precludes assuming a single stochastic allocation across two prices. We require just one simultaneous list of per-comparison splits. [Ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` may precede (2), at total cost at most $`a+2b+8n(n-1)`$, recalculating the widths. The [earlier common addition](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at the historical revision above forces changes for a different first control and specific representatives. The present obstruction uses the full register prices on unaltered banks after addition, for all choices on the resulting bodies. No claim is made for a prior coded face restriction or elimination of the common summand.

[Exact replay](crosses.py) covers the all-ones, identity, uniform small crosses and directed cycle controls, 36,864 coordinate evaluations on the $`n=24`$ layout, 87,616 small two-switch tables (65,712 dense) and 233 disjoint lists. [Lean](Crosses.lean) checks the strict segment sign, bit mismatch cost, normalized inequality (5), interval endpoint exclusion and local unit witness implication. Lean 4.19.0 reports only standard axioms. The geometry, common choices, asymptotic application and example assembly are by hand. No independent review of this extension or priority claim. I compared the program index, semantic search (stale local history), and academic graph under register experiment, common addition, fooling set and nonnegative rank. I checked references and citations under arXiv 1307.3543 and 1208.2920 and both journal identifiers. Local coverage includes arXiv updates through December 29, S2AG CS of November 10 and Crossref to arXiv of July 2026. Earlier links and editions are incomplete.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
python3 -B "$d/crosses.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Crosses.lean")
node graph/github_math.cjs "$d/crosses.md"
```
