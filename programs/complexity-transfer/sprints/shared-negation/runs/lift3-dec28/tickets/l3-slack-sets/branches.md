# What a branch has to do

Use the [fixed comparison](local.md#fixed-experiment). This is a test of the [last proposed continuation](../l3-joint-lists/counts.md#first-missing-implication) at `b02adf65878d86d82004ba4f95ca16f0b53f8bdc` on the actual weight interval. The results here apply on $`Z^\dagger`$ and thus as necessary tests for the larger reviewed disagreement $Z$. The projection onto many weights in [the earlier support test](../l3-joint-lists/support.md) cannot show hardness on this promise.

## Live inputs and their physical cost

Partition the $P$ ports into $`g=Cu`$ balanced groups $`G_i`$, where $`C\ge2`$ is a fixed integer and $`u\to\infty`$. Write $`n_i=|G_i|`$. At the raw word $z$ set

```math
 r=\lfloor |z|/u\rfloor,\quad m_i=n_i-|z_{G_i}|,\quad h_r=P-ru .
```

A **live** vector $c$ has $`m_i\le c_i\le n_i`$ for every group and total $`h_r`$. Its slack is $`\sigma_i=c_i-m_i`$. Put $`S_c=\{i:\sigma_i\gt0\}`$. We have

```math
 0\le\sum_i\sigma_i=|z|-ru\le u-1.                                \qquad (5)
```

Such a vector always exists by distributing this excess. Two live vectors at the same word differ in sum of absolute differences by at most $`2u-2`$. Use [the count coloring](../l3-joint-lists/counts.md#a-count-for-each-group-without-announcing-a-vector-of-counts) with $`J=2u\,2^{g+4u+1}+1`$ colors. It separates **every** pair within distance $`2u`$ by a fixed weighted sum modulo $J$, so at a live color $`\lambda`$ the vector is unique. At a larger word of the same rank every previously live vector remains live at its color.

Here are all inputs to the computation. Count the raw and omitted-one weights in each group in unary by positive prefix recurrences. Test $`m_i\le d`$ by threshold $`n_i-d`$. Run the [positive table](../l3-joint-lists/counts.md#positive-computation-after-the-rank) for each prefix, total and color. For each candidate $d$ conjoin its threshold with the old entry and send to the updated total and color, taking OR on collisions. Rerun forcing each individual coordinate choice in turn. Pick final total $`h_r`$ by the raw rank flags. Thus we get the live bits $`L_\lambda`$ and, on each live color, one indicator $`[c_i=d]`$ for every possible choice, exactly one high per group. This costs $`O(gP^3J+P^3)`$ binary gates, including all forced tables. Choose $`u\le c_C\ell`$ with $`c_C\gt0`$ sufficiently small so $`J\le P`$ eventually. The price is $`O(P^5)`$. No choice of a particular live vector is supplied.

For $`e\in G_i`$ form by those indicators

```math
 N_{\lambda,e}=[\,|z_{G_i\setminus\{e\}}|\ge n_i-c_i\,].
```

It is $`1-z_e`$ when $`\sigma_i=0`$ and one throughout any loose group. Membership $`[i\in S_c]`$ is also positive after selection, by a threshold at $`n_i-c_i+1`$. Its complement and a verified name for the whole set have no such automatic implementation. These extra gates fit the same bound.

## Quantifiers for a sufficient construction

For each live color try every guessed set $T$ of fewer than $u$ groups. Allow one branch or an AND of tests for that guess. Each test is positive in the raw inputs and in the following auxiliary wires.

* Give both polarities of the exterior, meaning groups outside $T$.
* Give rank flags, the positive table wires above and the wires of the earlier positive computations after their flags. This includes group choices of every live color in the computed form. For the selected color even both rails of a group choice are easy on its live domain by OR of the other choices.
* Any additional positive work has its actual physical price. Do not supply complements of arbitrary table wires or records of arbitrary signed circuits.

For every positive in $`Z^\dagger`$ and every live color, **all** the tests must accept with exact exterior signs, including at guesses different from the true set. For every negative there and every live color, require a rejection with $`T=S_c`$ and exact exterior signs. A rejection at some $`T\supseteq S_c`$ also suffices. All requirements are on the two full closures intersected with this residual. A test need not impose any consistency on the free gap.

Substitute $`N_{\lambda,e}`$ for each exterior complement. For a positive, wrong guesses can only add signs, so the AND still accepts. For a negative the rejecting test gets the exact signs. With $`Q_{\lambda,T}`$ denoting the tests conjoined, use

```math
 G=\bigvee_\lambda \left(L_\lambda\land\bigwedge_T Q_{\lambda,T}\right),
 \qquad A^\dagger\lor(B_*\land G).                               \qquad (6)
```

This yields the full decision since $`A^\dagger`$ vanishes on $V$ and $`B_*`$ holds on $U$. The OR is why a negative must have a rejection **for each live color** here. An AND over live colors with only one rejecting color would need a way to ignore inactive colors. Replacing this by an unpriced negation of the live bits is a different hypothesis. A condition only for $`T=S_c`$ on positives also leaves a gap in (6).

## Count the selectors together

Include the [component and feature ranks](../l3-minimal-faces/components.md#shared-selector), using the component cutoff of order $`P/\ell`$. If desired include the [reviewed projection rank](../l3-review-projections/review.md#paying-for-the-two-outputs-together). They are $`\rho`$ and

```math
 R_0=\left\lfloor\frac{|D|+|H|}{\lfloor c_1\ell\rfloor}\right\rfloor,
 \qquad R_{\rm old}=\left\lfloor\frac{|z|}{\lfloor c_2\ell\rfloor}\right\rfloor
```

for the respective sufficiently small fixed constants. Use one selector on $`r+R_0+\rho+R_{\rm old}`$. The summands have positive thresholds. Combine two unary tables by OR over all splits for each threshold, then combine the partial sums. Decode an exact split by conjoining its two thresholds with the exact parent sum flag. This takes $`O(P^2)`$ gates for constantly many tables. The [binary selector](../l3-short-bands/band.md) at a range of $`O_C(P/u)`$ costs $`\ell-\log_2 u+O_C(1)`$ NOTs and $`O_C(P^2)`$ binary gates. At each depth the next digit is an OR of enabled threshold tests. One NOT for that digit suffices for all nodes at the depth. Every subsequent gate is positive in raw bits and these flags.

The old computations together cost $`O(P^7)`$ including the two prunings. There are at most $`J2^{Cu}=2^{O_C(u)}`$ pairs of color and guess. If $`s_{\rm all}`$ counts the physical gates in their union including any sharing and the final aggregation, the sufficient price is

```math
 s_{\rm all}+O_C(P^7)\le P^8.                                    \qquad (7)
```

For example $`O(P^{8-\epsilon})`$ gates per pair for a fixed $`\epsilon\gt0`$ suffice at $`u=\lceil\sqrt\ell\rceil`$, and also at $`u=\lfloor c_C\ell\rfloor`$ for a sufficiently small constant depending on $`\epsilon,C`$. The NOT counts are $`\ell-L/2+O(1)`$ and $`\ell-L+O(1)`$ respectively. At a different fixed supplying degree $a$ the same argument works at every degree strictly above $`\max(a,7)`$ by reducing the linear multiplier as necessary. On any subsequence with $`u\to\infty`$ the saving there would be $`\log_2 u-O_C(1)`$. This prices the sufficient hypothesis. It does not construct the missing tests.
