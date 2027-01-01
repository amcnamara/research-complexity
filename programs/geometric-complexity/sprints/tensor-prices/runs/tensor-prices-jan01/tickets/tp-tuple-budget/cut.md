# A large cut at the certificate itself

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author proof. This uses the [prefix count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-ranks/review.md#ordered-gaps-on-one-mask-layer) with a different record and the [two-sided test](dual.md).

**Unrestricted necessary condition at counting cost.** Fix $`K,\delta\gt0`$. Suppose the addition escapes every independent tuple of score at least $`n^{2+\delta}`$ on $`m=\lfloor n/12\rfloor`$ bits. Consider **any** lift or deficit representation with $`a\le KD\log D`$ satisfying [the pairing identity](dual.md#1-two-necessary-conditions). Keep $M,P,H$ from that statement, and let $`M_J`$ denote vectors in $M$ supported in $J$ when the subscript is a coordinate set. Use the analogous convention for $H$.

For each of $`L=M,H`$ fix any systematic coordinates before the test, writing
```math
 x_B=C x_N,\qquad L=\{x:x_N\text{ arbitrary},\ x_B=C x_N\}.
```
Here $B,N$ partition the $a$ coordinates and can differ for the two spaces. There is one mixture where **every** admissible representative with positive support $I$ and complement $J$ satisfies, for both spaces,
```math
 \mathrm{rank}\ C_{B\cap I,N\cap J}=\Omega_K(D\log D).                   \qquad (1)
```
One can prescribe $`\exp(o(D\log D))`$ choices of systematic coordinates in advance, all with this conclusion. In particular the rank across this **actual split** satisfies
```math
 \dim L-\dim L_I-\dim L_J=\Omega_K(D\log D)
```
because it equals the sum of the two off-diagonal ranks. Indeed a vector supported on $J$ leaves just the free coordinates in $`N\cap J`$ subject to the rows $`B\cap I`$. The analogous formula applies on $I$. Consequently the number of independent equations restricting the slack directions, as well as their dimension, must both have counting order.

The same mixture may be required to satisfy [both short-dependency conditions](dual.md) for the indicated representation, including the preimage qualification for the second. It can also require $`\dim(H\cap M_F)=\Omega_K(D\log D)`$ where $F$ denotes the **winning columns** and $`M_F`$ denotes their difference span. This last rank and the projected rank $`\dim\mathrm{pr}_I H`$ alone already follow by adapting [the earlier count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/prefixes.md). The new record charges interaction across the split. A fixed cut of high rank need not be a cut of an optimal branch decomposition.

## 1. How to record the visible space

For each $J$ let $`R=P(M_J)`$. Write $`d=\dim PM\le D+1`$ by the dimension of the span of actual readings. Put $`S(a,h)=\sum_{i=0}^{\min(a,h)}\binom ai`$.

In the coordinates for $M$, if the rank in (1) is at most $h$, the number of possible spaces $R$ is at most
```math
                  S(a,h)^2 S(a,d).                                         \qquad (2)
```
Choose rows and columns of a nonsingular minor of the cross matrix of its full rank, including the size-zero case. For each remaining free index in $`N\cap J`$, set it to one, set all other nonpivot free indices to zero, and solve on the chosen pivot columns to kill the indicated rows. These vectors belong to $`M_J`$ because the chosen rows span the constraints on $`N\cap J`$. They span $`M_J`$. Keep at most $d$ of their indices generating the image. Given just the pivot rows, pivot columns and kept indices, one recovers these same vectors from the original $C$ and thus the same $R$. There is no need to transmit $J$.

For $H$ the same count holds with $`S(a,h+d)^2`$ in place of the first factor. In fact extend the coordinates $`x_N`$ of $H$ to coordinates on $M$ by choosing a complement of $H$ inside $M$ **zero on $N$**, subtracting the unique member of $H$ with the specified $`x_N`$ from each vector. Write
```math
 x_B=Cx_N+T y,\qquad P x=P_0 y,\qquad y\in\mathbb R^d .
```
To obtain $R$ impose $`x_{N\cap I}=0`$ and take the kernel of the matrix on rows $`B\cap I`$ and columns $`N\cap J`$ together with all $y$ columns. Its rank is at most $`h+d`$. Record pivot rows, ordinary pivot columns and the subset of the $y$ columns used as pivots. Nonpivot $y$ directions are always available. For other nonpivots keep at most $d$ indices as above. This gives the bound
```math
                   S(a,h+d)^2\,2^d S(a,d).                                 \qquad (3)
```
The same linear equations reconstruct the retained images. A choice of coordinates **after** observing $I$ would invalidate the charge. Indeed one can first take all possible independent free coordinates from $I$, forcing the rank in (1) to vanish for that choice.

## 2. Why many different spaces are needed

Use $`u=\lfloor r/100\rfloor`$ items $`X_j`$, $u$ selectors $`A_i`$ and $`q-1`$ gaps $`Y_l`$ where $`q=\lfloor\sqrt u\rfloor`$. Lowercase letters denote membership in a variable mask. For each array $`\pi_i(j)\in[q]`$ take the $`u(q-1)`$ defining masks
```math
 \{X_j,Y_l\}\cup\{A_i:\pi_i(j)\gt l\}.
```
Include the same background label in every mask of this family and pad with zeros to size $r$. For a fixed selector $i$ and bucket $s$, its bit is $z$, all other selectors off. Earlier gaps than $s$ are $1-z$, later gaps including $s$ are one. Items in earlier buckets are one, in later buckets zero, in the current bucket individually free. Include two pins and a complementary spare pair outside these masks, leaving their own background off. Each defining mask hits once or twice. Its selector and gap contribute
```math
 1+z(\mathbf1_{l\lt\pi_i(j)}-\mathbf1_{l\lt s}).
```
A drop requires an earlier item, a rise a later one. For a current item the mixed word difference in $z$ and the item gives
```math
                   v_{jis}=x_j(a_i-\sum_{l\lt s}y_l)
```
on the entire layer. It vanishes on all tight masks of this word cube. Thus by [the exact rank bound](dual.md#2-the-tied-word-argument), for any law tight on all these probes, the indicated vectors for each selector and bucket together have image dimension at most $`E=O_\delta(\log^{64} n)`$ modulo $`P M_F`$, hence modulo $R$ for every representative. The inclusion uses $`M_F\subseteq M_J`$ by nonnegativity.

Set $`G=\mathrm{span}\{x_j y_l\}`$. Its displayed basis evaluates as the identity on the defining masks. At generic positive weights on those masks, even allowing additional masks tight for all probes, one has $`R\cap G=0`$. Indeed for each possible $J$ with nonzero intersection, avoid the zero average of one nonzero member. This excludes a proper section by the identity evaluations. Any member of $R$ must have zero average by the pairing identity on vectors supported in $J$.

If two arrays use the same $R$ at such weights, then for each selector, the two lists of mixed differences together use at most $`2qE`$ dimensions modulo $R$. Every changed item gives a nonzero interval sum of gap monomials by subtracting the two vectors. Those changes are independent for distinct items in $G$ and remain so modulo $R$. Thus the arrays differ on at most $`2qE=o(u)`$ items per selector. The logarithm of the number of arrays per such $R$ is at most
```math
                u\log(2^u q^{2qE})=o(u^2\log u).
```

There are $`q^{u^2}`$ arrays, with log $`\Theta(D\log D)`$. For $`h=\lfloor c D\log D\rfloor`$, taking $c$ sufficiently small depending on $K$, the logs of (2) and (3) are both below half this total log. Indeed $`\log S(a,d)=O_K(D\log\log D)`$ by the binomial bound $`S(a,i)\le(\mathrm e a/i)^i`$ for $`1\le i\le a`$, and the log of the other sums is at most $`O(c\log(\mathrm e(K+1)/c)D\log D)`$ for large $n$. The case of a sum taking all subsets uses $`2^a`$ directly. The binomial bound follows by weighting by $`(i/a)^j`$ in the expansion for subsets of size $j$. Hence even the union over all the prescribed bases misses some array. At that array all generic weights satisfy (1) simultaneously. In particular this rules out a subexponential menu of fixed choices of free coordinates capable of keeping the indicated rank small on every row.

## 3. Combining the probes at one mixture

Use disjoint label sets for the array above and [the encoded groups](dual.md#3-encode-masks-test-by-words), each with its own background included in every mask of its family. In each family's word probes turn on the other family's background and leave every other label of that other family off. No mask uses the word pins or spare pair. Thus the other masks contribute exactly one hit. The extra fixed ones do not affect mixed differences. Use one common padding pool and leave at least $`r+2`$ fixed zeros in each word probe. All sets fit by shrinking the constants in the group and item counts and retaining a fresh linear reserve for the final deletion. In the auxiliary cube used just to fix $PL$ no simultaneous tightness is needed.

Choose orientations as in [the record bound](dual.md#4-one-orientation-defeats-all-short-dependencies) and an array outside the exceptional sets of Section 2. Use generic positive weights on the **union** of their lists. On the group side, weights admitting each remaining support span the entire list, so evaluations on the defining group masks still have the required rank. On the array side the gap basis is still detected by the array masks. All the deductions apply at this same mixture. For the last deletion on the reserve use both backgrounds in the word and neither in the moving masks, so the old part hits once.

Finally one can require large $`\dim(H\cap M_F)`$ here even with the minimal difference span of the winning columns. Reserve another disjoint set of labels for a second array of the same sizes. Use its probes with the two old backgrounds on. Give the new defining masks neither old background. For every positive average of the new masks, mix it into the fixed mixture at a sufficiently small positive fraction. Old losers stay out, so the new winning changes lie in the old $`M_F`$. Restrict (1) of [the pairing argument](dual.md#1-two-necessary-conditions) to that old space. The old term vanishes identically and the new evaluation has a common positive scalar. Hence the proof of Section 2 applies with $M$ replaced by this fixed $`M_F`$, $P$ restricted accordingly and $H$ replaced by $`H\cap M_F`$. In particular genericity of the new weights can still exclude all possible nonzero intersections with the gap span, since the scalar is positive. The cross rank for this restricted hidden space is bounded by its dimension. The second array therefore forces the claimed dimension back at the first mixture. This is the [two-stage principle](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-ranks/review.md#retaining-rank-at-that-very-mixture) with fresh labels.

## What is still missing

[The earlier split test](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-split/cuts.md) charges widths on positions used across **two** different mixtures under a numerical hypothesis. [The connectivity review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-connect/review.md) controls cuts of marked sets on triples. Here the split is the positive support of the actual certificate at **one** mixture, with the rank forced in a specified direction for each preset basis. The support hypothesis alone suffices.

At counting cost all these ranks can be of the same order as the number of coordinates. They cannot be added over bases or different arrays. We lack an incompatibility for a dense real system with large interactions across its active sets and large nullities on restrictions without short dependencies. The counting order of the unrestricted lower bound is unchanged.
