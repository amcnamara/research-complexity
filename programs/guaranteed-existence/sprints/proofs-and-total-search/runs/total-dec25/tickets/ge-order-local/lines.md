# Recovering a signal beyond uniform local orders

The altered [rank law (24)](../ge-order-completions/scope.md) at `e29d5c286607e916faf2558c36f03736d6a22e88` admits a source-free completion exactly uniform and transitive on every small induced tournament. A disjoint collection of small stars and a small final set cannot distinguish it from a total order. We use **one star of variable size**. Its leaves can include a positive fraction of the labels. Averaging it with probability proportional to its size measures a difference of sums of the free coefficients. The estimate below works even for some oscillating choices of those coefficients.

## Rank data

Write $`b_i=2^{k-i}b_k`$, with integer $`b_k\ge2`$, $`h=b_1`$ and $m\ge2h-1$. Take $k\ge4$. Use the [gap construction and insertion rule (1)](../ge-order-completions/deficit.md#block-and-observables) at `6b41fcf543c6435aa603ae0229508cc1fa07824c` with the following changes to its free coefficients. We recall what is required.

For $i$ marked labels in an $m$-label block use the signed law on permutations whose weight relative to uniform is $`w_i`$ at the increasing list of marked ranks. Write $`P_i`$ for the polynomial with those weights on monomials indexed by the gaps of unmarked ranks before, between and after the marks. Use $`P_0=z_0^m`$ and substitute $`z_j=\sum_{\ell=0}^j y_\ell`$ to get $`Q_i`$. In this section a **size** counts a center and its leaves. For $i$ positive sizes $`\mathbf a=(a_1,\ldots,a_i)`$ of sum $A\le m$ put

```math
\alpha=(m-A,a_1-1,\ldots,a_i-1),\qquad
d_i(\mathbf a)= [y^\alpha]Q_i\,\frac{\prod_{j=0}^i\alpha_j!}{m!}.
```

For each $`a_j\le b_i`$ prescribe $`a_j d_i`$ by merging $`a_j`$ into its left neighbor at the preceding level and subtracting the merge into the right neighbor. At the left boundary the size goes to the unobserved pool, and at the right boundary the subtracted term is zero. This is the [normalized divided difference (2)](../../reports/2026-12-26-053558-truncated-mass.md#normalized-coefficients) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`. The [split compatibility proof](../ge-order-peak/gaps.md#compatibility) at `ffb7bca10aa3c29627448797b188afc22fe01e07` uses the preceding prescriptions and $`b_{i-1}=2b_i`$, regardless of the free entries.

All other tuples, with every $`a_j\gt b_i`$, are free. Here is an explicit family. Choose a real function $f$ on $1,\ldots,m$ equal to one through $h$ and zero above $m-h+1$. Require $`|f|\le2^h`$. For each level choose a symmetric real function $`Z_i`$ on the free tuples. Impose

* $`Z_1=0`$, $`|Z_i|\le2^h`$, and $`Z_i=0`$ for $A\le h$, $`A\gt m-b_i+1`$ or $`\max_j a_j\gt m-h/2`$.
* With the other sizes $\mathbf v$ fixed, each sum along one free coordinate satisfies
```math
\left|\sum_{g=b_i+1}^{m-\sum v_j} Z_i(g,\mathbf v)\right|\le b_k .
\qquad (1)
```
The entries themselves can be much larger than this bound. For instance a product of differences of two unit point masses, one difference in each coordinate, has zero line sums. One may symmetrize and scale it on any box inside the allowed region.

On free tuples use
```math
d_i(\mathbf a)=d_i^{\rm ord}(\mathbf a)
        \big(f(A)+Z_i(\mathbf a)\big).
\qquad (2)
```
Here $`d_i^{\rm ord}`$ comes from all ordinary weights one. The special choice $`f(A)=1_{\{A\le h\}}`$, $`Z_i=0`$, gives exactly (24). No monotonicity or positivity is assumed for the general choices.

Every nonzero free entry has $`\alpha_0\ge b_i-1`$. A prescribed split decreases the preceding initial exponent by at most $`b_i`$. Thus the same initial bound holds throughout by induction from $m\ge2h-1$. Returning to the ordinary gaps preserves it, excluding rank zero for every marked label. The divided differences give gap insertion through degree $`b_i-1`$. For clarity, when all ranks but one are fixed and that rank varies over one intervening gap, summing its weights against any such polynomial gives the preceding weight times the ordinary polynomial sum. This follows by taking derivatives up to order $`b_i-1`$ at equality of the split variables.

By the [shared-row calculation](../../reports/2026-12-26-050558-row-covers.md#agreement-on-shared-comparisons) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` these laws agree on common observations. Consequently there are mass-one signed tournament completions agreeing on every comparison family covered by at most $k$ labels. Indeed assign these moments on products of comparison signs and complete the remaining basis coordinates arbitrarily. Deleting tournaments with a source preserves every marginal covered by at most $k-1$ labels. Intersecting with a possible source uses one more marked row, where the source has zero mass by rank support, and the source events are disjoint.

The prescribed coefficients with $A\le h$ are uniform by induction. Neither merge increases $A$. Thus all covered observations on at most $h$ labels agree with uniform transitive order, by the step profile argument of [the local construction](../ge-order-completions/scope.md#modify-the-covered-entries). There is also a completion preserving *all* those local laws through deletion, by [the same source correction](../ge-order-completions/scope.md#complete-and-delete). The estimates below allow **every** completion of the covered observations, including ones that break local agreement on uncovered families.

## Disjoint stars and a deletion rule

Let $\nu$ be any such completion after source deletion. Write $U(\mathbf a)$ for the conjunction of the wins by distinct centers on disjoint groups of sizes $\mathbf a$. For $i\le k-1$ put
```math
T(\mathbf a)=\left(\prod_{j=1}^i a_j\right)\nu(U(\mathbf a)),\qquad T(())=1.
```
If $`a_j\le b_i`$ then $T(\mathbf a)$ is unchanged by deleting that group. In fact hold the other marked ranks and gaps of every other label fixed, including the gap of the center to be forgotten. Its leaf placements on the required side in its gap have degree at most $`a_j-1`$ in its rank, so gap insertion forgets the marking. In the remaining law all labels of this group are exchangeable even with the other stars required. Requiring their center to win contributes $`1/a_j`$.

On a free tuple we have exactly
```math
T(\mathbf a)=f(A)+Z_i(\mathbf a).
\qquad (3)
```
For a fixed order of the centers its star probability is the corresponding $`d_i`$ by [the slot count (2)](../ge-order-completions/deficit.md#moments-of-disjoint-stars). The unrestricted labels use $`y_0`$ and each center's leaves use its coordinate. Under uniform order the sum over center orders is $`1/\prod a_j`$. The multiplier in (2) is symmetric. In particular the argument only needs (3) after summing over orders. Order-dependent changes to the free entries that preserve this sum, the initial support and the uniform entries through $h$ are allowed as well.

For a disjoint final set of $r\ge1$ labels let $F$ indicate that it has no winner. Its expansion as one minus the sum of its winner stars gives
```math
\nu(U(\mathbf a) F)=
\frac{T(\mathbf a)-T(\mathbf a,r)}{\prod a_j}
\quad (i+1\le k-1).
\qquad (4)
```
In particular this is zero if $`r\le b_{i+1}`$. We take $F$ zero for $r=0$.

## Sum over one more group

Keep one additional group of **variable** size $g$. Let $\mathbf a$ now contain just the other groups, with $`\#\mathbf a+2\le k-1`$. Define
```math
C=r+\sum a_j,\qquad G=m-C\ge1,\qquad
D=\sum_{g=1}^G\big(T(g,\mathbf a)-T(g,\mathbf a,r)\big).
\qquad (5)
```
For $r=0$ define $D=0$. For either list $\mathbf x=\mathbf a$ or $(\mathbf a,r)$ retain a subset $P(\mathbf x)$ by deleting sizes at most $`b_{1+\#\mathbf x}`$ one by one, updating the threshold with the current length. The variable group is reserved. Deletion stops at the greatest subset all of whose entries exceed its own threshold. Indeed any subset meeting that condition survives every deletion, since the threshold can only increase as the list shortens. Therefore $P(\mathbf a)\subseteq P(\mathbf a,r)$ on labeled entries.

Write $V$ and $V'$ for the total retained sizes, respectively. For $C\le h/2$,
```math
D= V'-V+\epsilon,\qquad |\epsilon|\le2b_k,\qquad
D\ge0.
\qquad (6)
```
To prove this, put $\mathbf v=P(\mathbf a)$ and $`i=1+\#\mathbf v`$. After the deletions it remains to sum $T(g,\mathbf v)$. For $`g\le b_i`$ this equals $f(g+V)=1$. Indeed if $i\ge2$ then $`b_i\le h/2`$, and if $i=1$ then $V=0$. For larger $g$ use (3). Since $G\ge m-h/2$, no nonzero perturbation lies beyond the upper limit. Also $G+V\ge m-h+1$. Consequently
```math
\sum_{g=1}^G T(g,\mathbf a)=\sum_{j=1}^m f(j)-V+e,
\qquad |e|\le b_k .
\qquad (7)
```
Apply the same calculation to the augmented list and subtract. If the retained sets agree then the values cancel term by term. Otherwise at least one additional size is retained and each such size exceeds $`b_{k-1}=2b_k`$. This proves (6).

Set $t=k-2$, $`b=b_{k-1}`$ and $B=b+1$. If $\mathbf a$ consists of $t-1$ entries $B$ and $r=B$, then $V=0$ and $V'=tB$. Before adding the final group the first threshold is $2b$, and afterwards it is $b$. Thus for sufficiently large $k$ this case has $C\le h/2$ and $D\ge1$. For (24) the exact answer is $tB$. For that law even the **individual** summands in (5) are nonnegative by the same greatest-subset argument applied without reserving $g$. At $g=h$ the old list reduces to the single uniform group and the new list has all sizes free with total above $h$. This exhibits the boundary crossed by the test.

## A bound for atypical group sizes

For every $C$ in (5) we have
```math
|D|\le 16(h+C+1)2^h.
\qquad (8)
```
It is important that the bound has no factor $m$. After the same deletions use (3) for $`g\gt b_i`$. For smaller $g$ the absolute value of $T$ is at most $`2^{h+1}`$ by iterated deletion. Thus replacing these terms by $f(g+V)$ costs at most $`3h2^h`$ per list. The sum of the perturbations in the free range is bounded by $`b_k+C2^h`$, since at most $C$ entries at the upper end are omitted from (1). Finally the two sums of $f$ over intervals of length $G$ shifted by $V,V'$ differ by at most $`2C2^h`$ by cancellation on the intersection. Combining the estimates proves (8).
