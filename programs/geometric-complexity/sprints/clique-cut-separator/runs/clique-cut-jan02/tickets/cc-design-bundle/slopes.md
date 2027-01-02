# A lower bound that survives arbitrary constant subtractions

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [local probes](toggles.py) · [two inequalities](Slope.lean)

A shared list can lose information even when every profile in the list has an arbitrary real intercept and arbitrary real outside coefficients. The hypothesis here is that each record retains the **outside pair terms** and is safe on nearby tests. We do not require [a common tight completion](views.md), conditional laws, particular representatives, interpolation on a column or fixed comparison weights.

## Test and conclusion

Fix one genuine input. A record specifies any group $G$ of labels and a function of the outside choice $U$ of the form

```math
          f(U)=b+\sum_{y\in U}\alpha_y+z(E(U)).                    \qquad (1)
```

The outside singleton term can be absorbed in $`\alpha`$. For a cut $S$ its reading is at $`U=S\setminus G`$. All data in the record, including the group, can depend on the entire encoded input. Count each distinct record once. For a record to cover $S$, require its reading at most $`\eta`$, and nonnegative readings after any one outside option flip in the test family specified below. Only the flips explicitly used in the proof matter. Global safety suffices.

For every sufficiently large integer $d$ there is an explicit genuine input on $k=3s$ labels, with $`s=3^d`$ options, and a distribution of test cuts of mean between $7/5$ and $8/5$. There are two versions, exact ties and a strictly positive perturbation. Let

```math
 W=2s^5+s(s-1)/6,\qquad \eta=1/(8W),\qquad
 V_j=\sum_{i=0}^{\min(j,d)}\binom di 2^i .
```

For any $`1\le g\le 2^{d-1}`$, suppose each used group contains between $g$ and $`2^{d-1}`$ options. Markers and fillers can be on either side. Covering probability $`\lambda`$ of the tests requires at least

```math
       \lambda\exp\left(\frac{g}{48d^2 V_3 V_6}\right)             \qquad (2)
```

distinct records. The partition, active list and all weights may change **per test**. For example with $`g=2^{d-2}`$ the exponent is $`\Omega(s^{\log_3 2}/(\log s)^{11})`$. Even after screens, inverse-polynomial remaining probability suffices for superquasipolynomial width.

Indeed, at a true zero a nonnegative weighted lower comparison with any positive total weight needs at least one zero reading. On the perturbed input each designated true loss is at most $`s^{-14}`$. If the weighted sum on the relevant safe records is at most this loss and the total weight there is at least $`s^{-6}`$, one reading is less than $`\eta`$ for large $s$. Other nonnegative terms can be dropped. The same applies with additive error as long as the total bill stays below the charged weight times $`\eta`$. See `light` in [Slope.lean](Slope.lean).

## Realizing the tests with clique mixtures

Index the options by words in $`\{0,1,2\}^d`$. A line varies one coordinate. Give each line in direction $`j=0,\ldots,d-1`$ mass $`3^j`$ on its three options. Add $s$ markers and $s$ fillers. Give mass $`s^4`$ to each single marker and to each consecutive marker pair around a cycle. Complete every pattern uniformly with fillers to size $s$. The total mass is $W$. Each option appears with mean $(s-1)/(2W)$. No fixed cell gives exactly one member of every mask. The marker completions alone force all fillers either in the cell or out by swaps. They cannot all be in, and without fillers the singles demand all markers while the pairs forbid this.

Select all markers and no fillers. Require one or two selected points on every line. These are true ties by the mask loss formula. Their means lie in the stated window from the two dominant equal masses. The positive variant mixes in $`\rho=s^{-16}`$ of the uniform $s$-subset law on all labels. The mean stays in the window and the loss is at most $`\rho s^2`$. Every pair is then positive and every cut loss is positive. For the latter, uniform masks can avoid a cut when its complement has size at least $s$, and otherwise can lie entirely inside it. The genuine input still has no forced single hit.

Here and below $`z^0,h^0`$ denote the original normalized data. All pattern weights and pairs, and the smoothed pairs, are generated in polynomial bit work by counting through specified labels. Even atom clearing uses only the three filler binomials, $`\binom{3s}s`$, $W$ and $`s^{16}`$ as common factors, within $O(s)$ bits. This fits [the registered fields](../../../../MODEL.md#the-registered-test). All conclusions concern decoded differences, allowing arbitrary legal cancellation.

## One coordinate can expose an inside choice

Fix a group and a line with exactly one option $i$ inside. Color the words by their digit sum modulo three, calling the colors $A,B,C$. Write this line as $(a,b,c)$ in that order. Start with just the $A$ options selected. We give two local configurations, one for each value of the bit at $i$. In each there is an **outside** option $y$ that can be independently off or on. Only points within distance one of $a$ change, using Hamming distance.

* For $i=a$ or $i=b$, take $y=c$. Set $a,b$ to opposite bits to give the requested inside value. On all other lines through $a$ set the $C$ point to the complement of the bit at $a$. Leave all other bits at baseline, apart from $y$ itself.
* For $i=c$, take $y=a$. Set $c$ to the requested bit and $b$ to its complement. On all other lines through $a$ set the $C$ point to one. Leave everything else at baseline apart from $y$.

Every line through $a$ now has one or two hits for either toggle. Other lines through $b$ have their $A$ point on and $C$ point off, since a neighbor of both $a$ and $b$ must lie on their common line. Remaining lines retain their opposite $A,B$ bits. In particular these are genuine ties before smoothing. Centers at mutual distance at least four can be used simultaneously. No line meets two of their radius-one balls.

Write $`T=S\cap G`$ and $`U^-,U^+`$ for the outside sets with $y$ off and on. The original two ties imply

```math
            h_y^0=z^0(y,U^-)+c_T,\qquad c_T=z^0(y,T).
```

At the two inside values, $`Wc_T`$ is an integer with one ternary digit per direction. It counts selected inside neighbors on the line through $y$ in that direction. No other options interact with $y$, no fillers are selected and markers do not interact with options in the original. The digit for the chosen line changes from zero to one. All digits are between zero and two, so the two values differ by at least $1/W$. The values depend only on the chosen local configuration and the group. Indeed all neighbors of $y$ are within distance two of $a$, outside any other active ball.

For the fixed record (1) the difference after insertion equals

```math
    f(U^+)-f(U^-)=\alpha_y+h_y^0-c_T+e,\qquad
    |e|\le 3s\rho\le\eta.                                          \qquad (3)
```

Use $`\rho=0`$ in the original version. The error bound follows entrywise on the outside pairs. Call the two original crossing values high and low. On the high one, covering the absent toggle with safe present neighbor forces $`\alpha_y+h_y^0\ge c_{\rm high}-2\eta`$. On the low one, covering the present toggle with safe absent neighbor forces $`\alpha_y+h_y^0\le c_{\rm low}+2\eta`$. They differ by at least $`8\eta`$. Thus one of these two settings is impossible for this record, uniformly over the other balls. No relation between its charges on different cuts is needed. This is `opposite` in [Slope.lean](Slope.lean).

## Enough exposed coordinates for any group

Let $m$ be the number of inside options. At a uniform inside point $X$, let $`n_j(X)`$ count the inside points on its line in direction $j$. In bits,

```math
  \sum_j\Pr[n_j(X)\ge2]\le \sum_j\mathbb E\log_2 n_j(X)
    =\sum_j H(X_j\mid X_{-j})\le H(X)=\log_2 m.
```

The conditional distribution on each nonempty line is uniform. The last inequality follows by conditioning on just the preceding coordinates and summing the chain rule. Since $`m\le 2^{d-1}`$, at least $m$ lines meet the inside once, by counting point-direction incidences. There is no expansion assumption on the input partition. For context [Krotov and Potapov](https://arxiv.org/abs/1812.00419) study sets with zero or two points on every line. Here all line sizes are allowed and a quantitative bound on the single intersections is needed.

Greedily pack those lines with $A$ centers at mutual distance greater than six. One choice deletes at most $`d V_6`$ lines. At least $`m/(d V_6)`$ remain. The packing is used only to bound the mass covered by one record.

## One law of tests for all groups

Independently mark every $A$ point with probability $`1/(2V_3)`$. Use it only if it is marked and no other marked point is within distance three. The union bound gives probability at least $`1/(4V_3)`$ of usage. At each used point choose one of the $d$ lines uniformly, one of the three inside roles uniformly and both local bits by independent fair coins. This sampling uses no actual partition. The configurations above are defined based only on the sampled role. All other options keep the baseline.

For each packed line the probability of forcing the impossible setting of (3) for the given record is at least $`1/(48d V_3)`$. The relevant events are independent since the radius-three balls of packed centers are disjoint. A record can therefore cover at most $`\exp(-m/(48d^2 V_3 V_6))`$ of the common distribution. Sum over the records to obtain (2), even for a union of different partitions. The experiment is a proof measure. There is no free random advice to a separator.

## What this closes

For the [forest comparison](tree.md) at any node the raw outside terms in (1) are exactly those in the bound after normalizing by mass. A successful run forces safety on every outside set at that node, by substitution up to the final all-tuples test. Conversely the node invariant puts a convex combination of its readings below the true loss of each designated cut. Thus the node must obey (2) with $`\lambda=1`$. This reasoning also applies to arbitrary stored affine profiles obeying these two conclusions, even when they have spurious zeros.

A sufficiently large binary tree must contain such a node. If there are at most polylogarithmically many roots, one contains more than $`2^{d-1}`$ options for large $d$. Descend through a larger child until the first node with at most $`2^{d-1}`$ options. That node has at least $`2^{d-2}`$ options. The total number of records there is at most $C(k+1)$ in the proposed forest. Consequently **no** choice of such a forest at quasipolynomial width certifies the whole genuine family, even with free selection of a different tree for every input. Trying many such trees and requiring one success cannot help. With more roots use the same argument whenever some root is large enough.

For comparisons outside this model, identity (3) can fail if the record changes the outside quadratic terms. A test permitted to be unsafe on the very flip used to bound its slope can escape, as can a screen certifying almost all these cuts before reaching any such group. The count concerns explicitly distinct records. A formula generating profiles from a still symbolic inside assignment could use fewer gates. It gives no lower bound for unrestricted lifts.
