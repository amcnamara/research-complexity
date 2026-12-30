# A cubic incidence requirement after arbitrary changes of basis

Use the repeated subfamily of [the variation theorem](variation.md). There are $`N=2^{tp}`$ binary matrices $A$, each repeated across all $q$ right labels. These prices already allow **independent perturbations of every edge weight** and all translations of all prefix words. Every common factorization of width $r$ gives (3). The conclusions below apply to every such realization, including after changes of the addition or factorization.

## Directions at a fixed occurrence of the test

Write $a=tp$ and assume $p,t,q\ge1$. For nonzero right directions $v,w\in\mathbb R^q$ let

```math
 \begin{aligned}
 S_A(v)&=\{\ell:\exists x\in\mathbb R^p,\ (U_A(xv^\top))_\ell\ne0\},\\[0pt]
 T_A(w)&=\{\ell:\exists y\in\mathbb R^t,\ (V_A(yw^\top))_\ell\ne0\}.
 \end{aligned}
```

These sets record which physical factors respond in the indicated direction of the **row** or **column** differences. The row map interpolates actual finite differences on a chosen basis of weights. No differentiation of arbitrary functions is assumed. One may use small steps in all coordinate directions from an interior weight matrix with a common translation, by taking an interior point of a maximizing vertex region. The column map uses differences of actual tied columns, one pair per selector and right label. The following is the only crossed calculation needed.

```math
 (V_B(yw^\top))^\top U_A(xv^\top)
      =(w^\top v)y^\top(A-B)x .                                    \qquad (6)
```

For one label $A$, the sets $S_A(v)$ and $T_A(w)$ are disjoint for **all** choices, even when the directions are perpendicular. Across distinct labels they must intersect whenever $w^\top v\ne0$, by (6) with suitable coordinate vectors.

For every label choose $v_A,w_A$ with $w_A^\top v_A\ne0$ in any way, and write $`s_A=|S_A(v_A)|`$, $`h_A=|T_A(w_A)|`$. Then

```math
 \sum_A\binom{s_A+h_A}{s_A}^{-1}\le q .                              \qquad (7)
```

To see this, order the $r$ factors uniformly at random. A label succeeds if every element of its first set precedes every element of its second. Its probability is the displayed reciprocal. Sort all successful labels by the last position of their first sets. For any earlier label $A$ and later label $B$, the first set of $A$ misses the second of $B$, also in the case of equal last positions. Hence $w_B^\top v_A=0$. The matrix of dot products on the successes is triangular with nonzero diagonal, so has rank the number of successes and at most $q$. Taking expectation proves (7). When the two directions are common across all labels the same proof gives one on the right.

This is the permutation proof of the Bollobás set-pairs inequality with a rank allowance for crossed orthogonality. Compare [Bollobás, Theorem 3.1.2 and proof](https://www.math.ucdavis.edu/%7Edeloera/MISC/LA-BIBLIO/trunk/Bollobas/Bollobas.pdf#page=21). Ordinary set pairs require all crossed intersections. Here directions may be tailored separately at each label.

## Simultaneous cost

Choose a pair at each label minimizing the sum of the two sizes subject to nonorthogonality. Let this minimum be $c_A$. A minimum exists since the possible values are a finite set of integers. By (7), at most $q2^h$ labels have $c_A\le h$. Moreover, by convexity of $`2^{-x}`$,

```math
 \frac1N\sum_A c_A\ \ge\ a-\log_2 q .
```

At **one and the same** label $A$, every basis $v_1,\ldots,v_q$ and its dual basis $w_1,\ldots,w_q$ therefore satisfy

```math
 \sum_{j=1}^q\big(|S_A(v_j)|+|T_A(w_j)|\big)
       \ge q(a-\log_2 q).                                           \qquad (8)
```

The bases may depend on the realization and on $A$. At all but a fraction $`2^{-b}`$ of labels one has the simultaneous assertion with $a-\log_2 q-b$ in place of $a-\log_2 q$. For a fixed pair of dual bases, independent of the label, averaging each individual direction using the bound one gives at least $qa$ in the mean. A single generic $x$ and $y$ suffice to witness every nonzero coordinate for the finitely many directions at a chosen label, by avoiding the finite union of proper subspaces.

**Conditional width.** Suppose at every label one can choose dual bases so each physical factor responds for at most $k$ indices on the two sides together. Then $kr\ge q(tp-\log_2 q)$. For balanced sizes this gives a gain over $D\log D$ for $k=o(n/\log n)$ and the cubic benchmark up to logarithms for polylogarithmic $k$. For example a representation keeping the $q$ payload directions in disjoint groups of factors must pay essentially the full cubic cost. This condition is imposed on the actual factor responses in (3). The unconditional cost in (8) is a number of incidences. There is no second charge in $r$ for a repeated use of a factor.

There is also a statement for each side separately. At each $A$ choose $v_A$ minimizing the first set alone. The sets $S_A(v_A)$ are all different. Indeed the first set at any other label $B$ misses every second set at $B$, whereas the first set at $A$ meets $T_B(v_A)$ by (6). The same reasoning works with sides interchanged. Thus for either side at most $`\sum_{i=0}^h\binom ri`$ labels admit any nonzero direction with at most $h$ responses. If $a$ grows, this implies that except on an exponentially small fraction in $a$, **both** sides respond on at least

```math
 \Omega\left(\frac{a}{\log_2(2r/a)}\right)
```

coordinates in **every** nonzero direction. Indeed $r\ge a$ and one can take $h=\lfloor a/(64\log_2(2r/a))\rfloor$, using $`\sum_{i\le h}\binom ri\le(\mathrm e r/h)^h`$ for $h\ge1$. With width $O(D\log D)$ this requires order $D/\log\log D$ different factors on each side for every right direction at a typical balanced label. It does not require the sets of responding factors at different directions to be disjoint.

## A different measure of reuse

Join two binary matrices when they differ in one bit. For any choices of compatible supports $I_A$ in (4), write $L_\ell$ for the expected number of the $tp$ one-bit flips changing membership of factor $\ell$ in $I_A$, at uniform $A$. Counting directed differences on each edge gives

```math
 \sum_{\ell=1}^r L_\ell\ge2qtp .                                    \qquad (9)
```

Consequently a total-influence bound per factor would give the analogous width bound. This also prices reuse under a hypothesis. A factor which tests parity can change on every single-bit flip. Even an innocuous extra summand can introduce such behavior, as the following test illustrates.

At weights in $[1,2]$, the left totals on the repeated rows are zero or the entire incident sum according to the corresponding bit. In units of the row scale, $`\max(0,1-b_{ia})`$ reads the bit. For bits $c,d$, their XOR is $`|c-d|`$. Suppose $p\ge q$. Compute the parity $h$ of all $tp$ bits by a tree, then a gate

```math
 \max\left(0,\sum_{j=1}^{q}X_{jj}-3q(1-h)\right).
```

Homogenize the constants by reading the scale from a selector single. The [exact gate lemma](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) realizes the sum of positive multiples of these gate values as the support of a polytope of cost $O(tp)$. Its slack is a sum of gate residuals times fixed nonnegative column multipliers. At the last gate the residual relative to input zero is either zero or the trace above. A feasible multiplier can put positive mass on this input. Thus a factor of the added slack has, after the basis differences, zero response on even parity and a nonzero response to **every** nonzero right direction on odd parity. Indeed $x$ can be chosen with first $q$ entries equal to $v$ in the test $xv^\top$.

This summand can be appended by keeping one decomposition of every translated point. One may index columns by both summand points, or select representatives for their sums. Its high-influence coordinate is dispensable if the summand is removed. The example prevents imposing a universal low influence or sparse direction rule on each supplied factor. It does not lower the cost of the remaining task.
