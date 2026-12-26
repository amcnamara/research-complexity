# A single sweep of all data edges suffices for the game comparison

The [degree sweep](https://github.com/amcnamara/research-complexity/blob/c7f41f6e189f457f70f0576a3a6a701c4ef1c274/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/degree-sweep.md) charges the deviation at one histogram index at most once on each side, hence one range in total. This argument transfers to the [batches in (32)](game.md#many-forward-pairs-between-control-changes). The appropriate indexed objects here are **laws of arrays**. The order of insertion matters. We get an average criterion allowing a growing charge per index.

## The reference laws

Fix $`p\gt4`$ integral and use the same $`b=m^4,\ q=m^{p-4},\ M=qb,\ V=2048M,\ N=\binom V2`$ for every essential $m$-flag host. Fix the incidence choices, encoding and parity parts once. Let $`r`$ be a [common rank](rank.md) at price $P$ with $L$ available values. For a fixed full array $X$ define
```math
D(X)=\max_c\bar r(G_c(X))-\min_c\bar r(G_c(X)) ,
```
using all legal prescriptions $c$ of selector and injections in (32). Here $`\bar r`$ averages over vertex labels. Every pair in this range is equivalent for the stated linear number of pebbles by [the control proof](controls.md). One can use the larger range on the whole equivalence class if desired. We need no game predicate computed by a circuit.

From the empty array to the full array add one edge at a time, row after row. Within a row cycle through the $q$ sections in order, putting down the edges of each section in independent uniform random order. Write $`X_z`$ for the array after $z$ insertions. All other edges are pins of a **fixed** reference prescription $`c_*`$. Set
```math
u_z=\mathbb E\bar r(G_{c_*}(X_z)),\qquad D_z=\mathbb E D(X_z),\qquad 0\le z\le M^2 .
```
The sequence $u$ is nondecreasing in $`[0,L-1]`$. The prescription does not have to make the reference graphs answer matching on these arrays. A law on prescriptions jointly with an array of marginal law $`X_z`$ gives an expected orbit mean in the interval from the expected minimum to the expected maximum in the definition of $`D_z`$. This remains true for arbitrary dependence on the array. The reference value belongs to this interval.

## Finite sufficient test

Take integer $`1\le e\le m`$ and let
```math
A=M\big(q(b-2m-2)+1\big).
```
A sufficient condition for polynomial positive circuits on all intervals of $e$ consecutive matching weights, when $P$ is polynomial and $p$ fixed, is
```math
qe(L-1)+\sum_{z=0}^{M^2}D_z\ \le\ \tfrac34 Aq. \qquad (34)
```
In particular, for $`L\le C N/\log_2 N`$, it suffices that the average $`D_z`$ be at most $`q/2`$ for all large $m$ and all the hosts. Indeed $`A/M^2\to1`$, $`N\le2^{21}M^2`$ and $`\log_2 N\ge2p\log_2 m`$. Take $`e=\lfloor c\log_2 m\rfloor`$ with $c$ sufficiently small. This recovers (31) by choosing $`p\gt4/\delta`$ but also allows exceptions. Only one fixed choice of $p$ and one family of encodings satisfying (34) is needed.

To prove the test fix $`a,a+d`$ with $`0\le d\lt e`$. Suppose a pair of yes and no laws at those weights has directed gap at most $`1/(8L)`$ at absolute price $`3P+2`$. At each of the following $A$ starts take one batch of $q$ forward pairs built from those laws. Use zero-based row index $i$, and take every integer $t$ in the indicated interval,
```math
z=iM+t,\quad 0\le i\lt M,\qquad q(m+1)\le t\le q(b-m-1) .
```
Set the preceding rows full and later rows empty. In the active row let $`w_j(t)`$ be the number of visits to section $`1\le j\le q`$ after $t$ insertions. These counts differ by at most one and $`w_j(t+q(d+1))=w_j(t)+d+1`$.

Use independent uniform injections per section as in (32). At the initial yes use $`w_j(t)-a-[j=1]`$ uniform extra ones per section outside the injection. These numbers lie between zero and $`b-m-1`$ since $`m+1\le w_j(t)\le b-m-1`$. Thus the initial array has exactly law $`X_z`$. Every forward pair costs the assumed error on each component. The $`q-1`$ internal links each raise one enable edge. At the final no the first section has gained $d$ and the rest have gained $`d+1`$. For the sole purpose of an **upper bound** on this final rank, turn one additional uniformly chosen zero of the first section to one. There is room since $`w_1(t)+d+1\le b`$. This leaves the prescription intact and increases rank weakly. It gives array law $`X_{z+q(d+1)}`$ by symmetry, including independence among sections. No changed law is used in a forward comparison or inserted between two tested steps.

Use a common uniform relabelling. Summing [(25)](rank.md#ranks-exclude-lists-at-the-same-length) across cuts, each forward pair contributes at least $`7/8`$ in mean rank increase. Monotonicity pays for all other steps. Sum over starts. The reference differences sum to at most $`q(d+1)(L-1)`$ since the integer starts are distinct and any one rise in $u$ is crossed at most $`q(d+1)`$ times. The upward endpoint errors and downward start errors cost together at most $`\sum D_z`$. Indeed each index is used at most once as start and once as endpoint. The two one-sided deviations add to at most the **same interval width** even if the two conditional prescription laws differ. Thus
```math
\tfrac78 Aq \le q(d+1)(L-1)+\sum_z D_z ,
```
contradicting (34). The [two-set vote](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators) at inverse tolerance $`8L`$ now gives a polynomial positive separator. Combine across weights and extend to inessential flags as there. This proves the test.

This is an averaging proof over many separate legal batches. It does not concatenate those batches by assuming unrestricted positive gaps at their boundaries. The [one-list proof](game.md#how-much-the-common-rank-must-change) gives the distinct necessary loss on a sequence of actual coupled endpoints.

## Difference from the degree test

The degree proof uses $`V=12m`$, a chain of degree multisets and one active comparison per start with a direct vote for all point pairs. Here $`V=2048m^p`$. We permit mean range of order $`q=m^{p-4}`$ inside specific families of game-equivalent configurations, and use minimax because the other sections of a batch may depend on the two source laws. The full array marginal at an index is independent of those laws. Equal degree histograms alone would not justify replacing the narrower ranges by zero. Ranks determined by labelled degrees have zero range in both arguments. See [the two controls](contrast.md) for a distinction between the hypotheses on cheap cuts taken alone.
