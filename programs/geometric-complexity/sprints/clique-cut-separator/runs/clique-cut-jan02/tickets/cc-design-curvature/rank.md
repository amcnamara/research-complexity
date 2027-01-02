# Changing the outside pairs at low rank

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [finite lemma](sample.md) · [paired cuts](cross.py)

Low rank alone does not rescue the [weighted comparisons](../cc-design-bundle/tree.md). The following obstruction permits arbitrary real coefficients chosen after seeing the **entire input**. It needs safety on simultaneous flips. An example below explains why this matters.

## Model and conclusion

Use the signed grid at $`s=3^d`$ slots and the two [ternary inputs](../cc-design-bundle/slopes.md#realizing-the-tests-with-clique-mixtures) at `bfa4fa47513101ba876a19e953bf9f3e590945d1`. They have $s$ options indexed by ternary words, $s$ markers and $s$ fillers. Before normalization every line in direction $`j=0,\ldots,d-1`$ has mass $`3^j`$ on its three options. Every single marker and every consecutive marker pair on a cycle has mass $`s^4`$. Complete each pattern uniformly with fillers to size $s$. Put

```math
 W=2s^5+s(s-1)/6,\qquad \rho\in\{0,s^{-16}\}.
```

Mix fraction $`\rho`$ of the uniform law on all size $s$ masks into this normalized array. Denote final normalized pairs by $z$. Both inputs are genuine. In the second all masks have positive weight. Use [the same law of test cuts](../cc-design-bundle/slopes.md#one-law-of-tests-for-all-groups) in both cases. They take all markers, no fillers and one or two options per line, at mean between $7/5$ and $8/5$ for large $s$. Each has loss zero before mixing and at most $`s^{-14}`$ afterwards.

For a fixed input each record chooses a group $G$ containing between $g$ and $`2^{d-1}`$ options, and any other labels. It reads the outside selection $`U=S\setminus G`$ by

```math
      f(U)=b+\sum_{i\in U}a_i+\sum_{i\lt j\in U}(z_{ij}+C_{ij}).    \qquad (1)
```

In sums over pairs both endpoints belong to the indicated set. The symmetric correction $C$ can vary with the record. Require just that its off-diagonal entries have a real symmetric completion of rank at most $r$, with arbitrary diagonal. A positive multiple of (1) can be normalized by rescaling the weight. Measure the weight **after** this normalization. Each record is nonnegative at the tests it covers and at the simultaneous crosses used below. Nonnegativity at every outside choice suffices.

Count a test as covered if some such record reads at most $`(1-\rho)/(8W)`$. At a true tie any positive charge in a nonnegative lower comparison needs zero reading. On the smoothed tests total weight at least $`s^{-6}`$ on these records suffices to get a light reading since $`s^{-8}\lt(1-\rho)/(8W)`$ for large $s$. The comparison can have other nonnegative payments. It suffices that the payment on these records is below their total weight times the cutoff. No comparison weights are fixed across different tests.

Put

```math
 R=r+3,\qquad t=2R,\qquad B=1+\lceil 8t(s^2+1)\rceil,\qquad
 V_j=\sum_{a=0}^{\min(j,d)}\binom da 2^a .
```

**Claim.** Covering probability $`\lambda`$ requires at least

```math
          L\ \ge\ \frac{\lambda}{2B}
            \exp\left(\frac{g}{48 d^2 V_3 V_6(t+1)}\right)         \qquad (2)
```

distinct records. They can have different partitions even on the same input. In particular, for inverse-polynomial coverage and $`g=2^{d-2}`$ a quasipolynomial list requires some rank at least $`2^d/(\log s)^{O(1)}`$. If $q$ corrections of rank at most $a$ are shared and arbitrarily recombined with different scalar coefficients per record, one may take $r=qa$. This also applies to compositions in which the final correction on a surviving outside set is a sum of restrictions of those matrices. There is no charge for choosing the coefficients in this lower bound.

For example, a binary forest with polylogarithmically many roots must have a node in the stated size range, by descending from a root with more than $`2^{d-1}`$ options through a child with at least half its options. If at that node every original cut dominates a convex combination of its records and global success certifies all their outside readings, (2) applies with $`\lambda=1`$. This prices distinct records, including shared states, and allows any input-dependent choice of forest. It does not count the gates needed for an implicit family of functions of still symbolic cut bits.

## Extract paired flips

Here are the details tying the rank test to the original input. Fix one group of $m$ options. At a uniform inside option the expected number of coordinates whose line contains a second inside point is at most $`\log_2 m`$. Indeed the sum of the conditional entropies of the digits given all other digits is at most the joint entropy. Each nontrivial line through the point contributes at least one bit to this sum in expectation by uniformity within its fiber. Thus at least $m$ lines contain exactly one inside option. The point of color $A$ on each line is its center, where $A,B,C$ denote digit sums zero, one and two modulo three. Pack at least $`m/(d V_6)`$ lines with centers at mutual Hamming distance greater than six by greedy deletion.

In the original test distribution each $A$ point is independently marked with probability $`1/(2V_3)`$ and used if it has no other mark within distance three. At a used point a uniform incident line and one of its three roles are drawn. For a packed line call it active if its center is used and the line and its unique inside role are drawn. These events are independent across the packing, each with probability at least $`1/(12d V_3)`$. The packing is an analysis of a fixed distribution, never advice to the comparison.

Condition on the marks, lines, roles and all local bit choices except those on the $n$ active lines. Each such line has two independent fair bits. One chooses the environment of the inside label. The other toggles a single outside point in either environment. In detail start with just the $A$ points on. On a line $(a,b,c)$ ordered by color do the following.

* If the inside point is $a$ or $b$, set these two bits oppositely, choose the inside value, and toggle $c$. On every other line through $a$ set its color $C$ point opposite to $a$.
* If the inside point is $c$, set $c$ to the chosen value, $b$ opposite to it, and toggle $a$. On every other line through $a$ set its color $C$ point on.

These changes stay within radius one of the center. Lines through $a$ pass by construction. Other lines through $b$ retain their color $A$ point on and color $C$ point off. No other line loses its opposite pair. No line can meet two changed balls, since used centers are at distance at least four. The toggles therefore remain valid simultaneously for **every** pair of environment and toggle words, including all crosses.
## The mixed difference left after projection

Scale readings by $`W/(1-\rho)`$. Let $x$ choose the environments and $y$ the outside toggles, relabeling each environment bit if needed. Each outside indicator is constant, an individual bit or its complement. The original line terms of the outside pairs couple a toggle only to its own environment. To compute the interaction, let $`z^0,h^0`$ denote original normalized data, $v$ the toggle, $`T=S\cap G`$ and $`U^-`$ the outside selection with $v$ absent. The two original ties give

```math
          W z^0(v,U^-)=W h^0_v-W z^0(v,T).
```

The last term is an integer with ternary digits counting selected inside neighbors along each direction through $v$. In the packed direction exactly the inside bit changes. Other digits may change too, but the two integers must differ. No marker interacts with an option in the original and no filler is selected. All neighbors used here are outside the other active balls. Orient $`x_i`$ so the left side increases when $`x_i`$ changes from zero to one. Its increment $`d_i`$ then lies in $[1,(s-1)/2]$. Thus the original outside terms, up to row and column functions, give precisely

```math
                      \sum_{i=1}^n d_i x_i y_i .                    \qquad (3)
```

The outside selection vector is of the form $`u+L_x x+L_y y`$. Completing the diagonal of $C$ only changes affine terms on Boolean inputs. The remaining interaction is $`x^\top L_x^\top C L_y y`$ times the positive scale. Its value table has rank at most $r$. The uniform perturbation adds at most one more by completing its constant matrix. All purely row and purely column terms, including intercepts, contribute at most two in total. This proves that the scaled reading is (3) plus a table of rank at most $R$. It suffices in fact to bound the rank of the mixed interaction on **these** pairs of local variations, allowing unrestricted terms in each variable separately.

Use [the finite lemma](sample.md) with $`H=s^2`$ since $`n\le s`$. The conditional covered fraction is at most $`2B(3/4)^{n/(t+1)}`$. The only safety requirement beyond the light entries themselves is nonnegativity after exchanging the toggle words of two covered pairs with the same integer difference $x-y$. Average over independent activations. Since $`1-(3/4)^{1/(t+1)}\ge 1/(4(t+1))`$, the expectation is at most

```math
         2B\exp\left(-\frac{m}{48d^2 V_3 V_6(t+1)}\right).
```

Sum over all records to get (2). The additive version of the finite lemma permits a further change of at most $`(1-\rho)/(16W)`$ in absolute value on the relevant readings.

## Why individual flips alone are insufficient

Fix **one** allowed group. Even one common rank-one correction can fit the weak requirement of local safety at **all** cuts on these inputs. For radius one, write $q(U)=z(E(U))$. Include records

```math
                 q(U)-p+s^2(|U|-l)^2
```

for every possible pair of values $`p=q(U_0)`$ and $`l=|U_0|`$, or just take a grid containing these pairs. Both $p$ and $l$ have only polynomially many possibilities here. For $p$, count through any given two labels by the three possible pattern sizes. Only first and second filler hit probabilities enter, with common denominator dividing $s(s-1)$. Including the uniform mixture, a common denominator is $`W s(s-1)s^{16}\binom{3s}2`$. Each $p$ is in $`[0,\binom s2]`$. A record reads zero at its designated cut, and any one outside change gives a strictly positive reading. Only the affine part changes across the list.

For arbitrary radius $`h\ge1`$ use a sum of integer weights on $U$ in place of cardinality. Choose positive integer weights successively so that no signed sum of at most $h$ distinct weights with signs in $`\{-1,1\}`$ vanishes. Fewer than $`2(1+2k)^h`$ forbidden values at a step suffice by listing signs and earlier labels. The values of the weighted count and its generation then cost $`k^{O(h)}`$ for $`h\le k`$. The same square works on every nonempty change of at most $h$ outside bits. This is a failure of a **necessary test only**. The indexing used knowledge of the cut. No inequality proving a lower comparison on forbidden inputs or safety elsewhere follows. In particular a rank-one correction cannot pay the simultaneous version of the test at these list sizes for polylogarithmic $h$ by (2).

[The finite probe](cross.py) uses three simultaneous lines in dimension four, all 27 role triples and three group sizes per triple. It verifies (3) on all 5,184 cells, including the uniform correction. For each of the 81 partitions tested at least one designated rank-one record has a negative reading after a swap of two simultaneous toggles despite passing the individual changes. These examples explain the difference from the earlier [one-flip argument](../cc-design-bundle/slopes.md). They are not a price bound on arbitrary lifts, on changed pair terms of high rank, or on screens that discard the tested cuts.
