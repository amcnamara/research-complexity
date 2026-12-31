# What a small deletion forces on the normal directions

**Supervisor working argument · 31 December 2026 · signed and faces.** The rate question in [the brief](../../../SPRINT.md#the-test-at-a-hard-length) stays open. I derive a necessary condition on simultaneous cancellations at record lengths, then break one way to exclude them. This argument uses one exposed child throughout. RECURSE also identified the mixed matrix span and a trace test in its opening work. My tests concern regrouping, the exact cost for both objectives, and whether the actual gap coefficients can certify the required bound.

## One register and one child

Use the model of the brief, with $`D=D_m`$. For sufficiently large $m$ set $`k=\lceil 2\log_2(m+1)\rceil`$ and split the remaining labels into $p$ and $r$ as evenly as possible. For $`a\in\{-1,1\}^p`$, let $U$ be the unsigned register and put

```math
L=p+a^\top x-U,\qquad q_a=-L^2,\qquad H_a(b)=L b^\top y/\sqrt p .
```

Treat polynomials on bits as prices by reducing squares and discarding constants. Every word $`(x,y)`$ has exactly one completion since $`0\le p+a^\top x\le2p\lt 2^k`$. The winning face $F$ at $`q_a`$ projects by coordinate deletion $P$ onto the whole $`C_{m-k}`$. Every $`H_a(b)`$ lies in the span $E$ of the face normal cone. Indeed it is zero on the completed words and small perturbations of either sign preserve the face by the finite strict margin. Its mixed price block is the isometry

```math
J_a b=a b^\top/\sqrt p,\qquad b\in\mathbb R^r .
```

Use a generic price in the relative interior of that same cone. For circuits avoid all proper formal gap hyperplanes on $E$. For lifts work in a relatively open patch where the exposed faces of both summands are fixed, possible by finite polyhedral subdivision. The resulting deletions can depend on the price. The dictionary of vectors below is fixed before $a$.

* **Circuit.** Homogenize first. Write $`g=Bw+A[g]_+`$ in physical order. The kernel of $B$ gives only linear output on a line, so full dimension of $`C_m`$ makes $B$ injective. Choose any fixed map $`D_0`$ such that $`D_0B`$ extracts the mixed block. At the generic price let $S$ be the strict indices and $`s_i`$ their binary signs, positive coded as one. Resolve ties arbitrarily. On $E$ all tied rows of $`T=(I-A\mathrm{diag}(s))^{-1}B`$ vanish by genericity. Hence

```math
J_a=\sum_{i\in S} D_0(e_i-s_i A_{:i})\, T_i H_a . \qquad (5)
```

There are just two possible column vectors per physical comparison. The derivative at this price on $`P^\top u`$ keeps the winning derivative at every strict gate and shares each remaining tied maximum once. The output is $`h_F(P^\top u)=h_{m-k}(u)`$ for every real $u$, including boundary directions. There are no repairs. The net saving is at least $`t=|S|`$.

* **Pair of lifts.** Use only the rows of the lift of $`R=C_m+Q`$ tight throughout the lifted maximizing face. Call this set $S$. Within the direction space of its affine equations the projection onto the visible space is surjective since $R$ is full dimensional. Fix a linear right inverse there. Pull back each visible price to the lift. Every price on the patch annihilates the joint kernel of those tight rows. At an average of finitely many witnesses strict on the other rows, sufficiently small displacements of either sign in that kernel stay feasible. Thus the pullbacks of all of $E$ lie in the row span. Restrict those rows along the fixed right inverse and take the mixed block. The resulting fixed vectors indexed by $S$ span the image of $`J_a`$, even with unbounded fibers. Expose both lifts by the same price and impose both face equations for free. Replace all rows tight throughout by equations. Project both faces by $P$. The new pair obeys $`P(F_R)=C_{m-k}+P(F_Q)`$ by additivity of exposed faces. The net saving is at least $`t=|S|`$ in total inequalities, with no credit needed for the second lift. This proves the deletion conditional on $t$ directly for $V$.

## Cost of cancellation after regrouping

Let $M$ be the original cost, $`N\le 2M`$ the number of dictionary vectors, and $`1\le l\le N`$. Partition the $t$ selected vectors into blocks of at most $l$. Let $`U_j`$ be their respective spans. Allow **any** matrices $`Z_j`$ with columns in $`U_j`$ and $`\sum_j Z_j=J_a`$. Use the Frobenius norm. Set

```math
\mathcal E=\sum_j\lVert Z_j\rVert_F^2,\qquad
B_l=2\ln(4rl(N+1)^l).
```

For at least half the signs $a$, every such price, partition and reconstruction satisfy

```math
                      t\,\mathcal E\ \ge\ p r^2/B_l . \qquad (6)
```

To see this, choose an orthonormal basis for the span of each dictionary subset of size at most $l$. There are at most $`l(N+1)^l`$ basis vectors in total by padding sorted lists with a dummy index. For each basis matrix $v$ and each nonzero column $w$ of $v$, independent signs satisfy

```math
 \Pr\{ |a^\top w|\gt \sqrt{B_l}\,\lVert w\rVert_2\}
 \le 2\exp(-B_l/2).
```

This follows by multiplying $`\cosh(z)\le\exp(z^2/2)`$ over coordinates and optimizing the exponential moment. A union bound gives the stated fraction. For these signs $`\lVert J_a^\top v\rVert_2^2\le B_l/p`$, identifying $v$ with a vector in mixed price space. Summing over a block basis gives $`\lVert P_{U_j}J_a\rVert_F^2\le (\dim U_j)B_l/p`$. Now $`r=\sum_j\langle P_{U_j}J_a,Z_j\rangle`$. Cauchy–Schwarz and $`\sum_j\dim U_j\le t`$ give (6). No lower bound on angles within a block is needed.

At a strict record for either objective, (2) forces

```math
 \frac{\mathcal E}{r}\ \gt \frac{pr}{B_l M(1-f(m-k)/f(m))}. \qquad (7)
```

For $`f(m)=m^A`$ and fixed arbitrarily large $A$, this exceeds or equals the test with denominator $`B_l M A k/m`$. This method alone cannot exclude high polynomial degrees. Its rank scale is at most quadratic before the factor $`m/k`$. For $`f(m)=m^3/\log_2^2(2m)`$ the lost fraction is at most $`3k/m`$. On putative records with $`M/f(m)\to0`$ and fixed $l$, the right side diverges. Thus bounded $`\mathcal E/r`$ for some admissible price and reconstruction on more than half the sign choices at each such record would give the quantitative target. For these polynomial-scale tests at $`M=O(m^2\log m)`$ the required divergence is at least order $`m/(l\log^3 m)`$. For each fixed $l$ the good signs work for every partition at that size limit. No summation across signs occurs. The missing step is a bound on the **best** reconstruction, with a single dictionary chosen before the signs, or a way of converting its failure into a cheaper child.

## How badly the actual coefficients can behave

Here is a distinct adverse test for (5). For **any one** chosen register face, any supplied homogeneous graph for the full target, and any proposed finite bound, one can add $`D+d`$ maxima, $`d=\dim E`$, preserving the scalar everywhere, so that on a relatively open patch of its normals

1. precisely $`2d`$ comparisons are strict, with $`d\le D_m-D_{m-k}`$ by projection, and
2. the actual summands in (5) have grouped energy above the proposed bound for **every** decoder $`D_0`$ and every partition of the strict labels into groups of size at most $r$.

The second assertion requires the grouped sums of the actual terms. It allows changing the decoder even after the patch is known. It does not bound an arbitrary alternative decomposition into the same spans.

### Clipping the normal coefficients

Choose a basis $`v_1,\ldots,v_d`$ of $E$ consisting of relative interior normals of $F$. Decompose $`w=z+\sum_i t_i v_i`$ along any fixed linear complement, using basis coordinates for $z$. Write $`c_i=h_m(v_i)`$. Choose $K$ large enough as specified below. Use

```math
 n_i=[-t_i]_+,\quad R_0=K\left(\lVert z\rVert_1+\sum_i n_i\right),\quad
 u_i=[t_i-R_0]_+,\qquad
 h_m(w)=h_m\left(w-\sum_i u_i v_i\right)+\sum_i c_i u_i . \qquad (8)
```

Indeed normalize each outside vertex's deficits from $F$ under the $v_i$ by their positive minimum. They then range between one and a common finite $K$. Increase $K$ to bound the normalized adverse contribution of $z$ against any face vertex by $`K\lVert z\rVert_1`$, possible by finiteness. If any coefficient is clipped, its new value $`R_0`$ alone covers all negative contributions. Thus a face vertex attains the clipped maximum. Restoring the removed normals preserves that winner and increases its value by exactly the displayed correction. If nothing clips the identity is immediate.

Coordinatize $z$ in the chosen complement. The norm takes $`D-d`$ maxima. The two lists take $`2d`$. On $`z=0`$ and all $`t_i\gt0`$, the norm gates tie and both lists are strict, with negative and positive gaps respectively. The old graph sees zero, so every old comparison ties. This works throughout the open patch in $E$. The derivative can discard the strict gates together. Stripping this whole input change instead recovers the old circuit and then its legal child, saving at least $`D+d`$ from the enlarged graph. The overhead is lower order relative to the reviewed baseline, but a minimum graph has no such removable excess.

### Forcing large contributions under every small grouping

Write $X$ for mixed price extraction. Take a relative interior normal $v$ with $`Xv\ne0`$ and $`v\notin H_a(\mathbb R^r)`$. A small nonzero perturbation of $`q_a`$ by $H_a$ works, since $`q_a`$ has zero mixed block and is nonzero. Thus $`d\ge r+1`$. Choose a $`d\times r`$ matrix $C$ with column sums zero and every $r$ rows independent. For distinct real nodes $`x_i`$ use rows

```math
 C_i=\frac{(1,x_i,\ldots,x_i^{r-1})}{\prod_{j\ne i}(x_i-x_j)} .
```

The leading coefficient in Lagrange interpolation gives the zero sums. The Vandermonde determinant gives independence. On the sum-zero hyperplane in $`\mathbb R^d`$ choose a linear isomorphism $W$ to a complement of $v$ in $E$ containing the image of $`H_a`$, extending $`WC=H_a`$. Set

```math
 v_i=v+\epsilon W(e_i-\mathbf1/d).
```

For small positive $`\epsilon`$ these are interior normals. They form a basis by splitting off the sum of coefficients. Since multiplying the matrix of these columns by $C$ yields $`\epsilon H_a`$, the coordinates of $`H_a(b)`$ in that basis are $`Cb/\epsilon`$.

On the patch the two strict gap rows in channel $i$ restrict on $E$ to $`-t_i,t_i`$. Absorb the minus into the first decoded vector. Denote the two resulting column vectors by $`b_{i1},b_{i2}`$. Evaluating the full identity $`D_0(I-A\mathrm{diag}(s))T=X`$ on $`v_i`$ gives $`b_{i1}+b_{i2}=Xv_i`$. Hence any group of at most $r$ terms contributes a matrix

```math
 \epsilon^{-1}\sum_{i\text{ present}} b_{i,\mathrm{group}} C_i ,
```

where each column coefficient sums the copies in that group. Let $`\sigma\gt0`$ be the least row singular value over the finitely many nonempty subsets of at most $r$ rows of $C$. Squaring the Frobenius norm bounds it below by $`\sigma^2/\epsilon^2`$ times the sum of squared coefficient norms. Each channel is split across at most two groups. Summing gives

```math
 \mathcal E_{\mathrm{actual}}\ge
 \frac{\sigma^2}{2\epsilon^2}\sum_i\lVert Xv_i\rVert_2^2
 \longrightarrow\infty .
```

The quantifier defeated is uniform energy control of actual terms on every generic patch of every supplied graph. The graph depends on the chosen face. Neither the majority-sign requirement nor minimum-size graphs nor the best alternative reconstruction are defeated. The clipping example gives no adverse verdict on arbitrary lifts.

## Evidence boundaries

[Clip.lean](Clip.lean) checks the single outside-vertex deficit inequality in (8) after normalization. It takes the budget and a clipped index as premises. Run from the repository root with the checkout's pinned toolchain.

```sh
f=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/Clip.lean
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f")
```

Only `propext`, `Classical.choice` and `Quot.sound` occur. The normal construction, graph semantics, projection and rate arguments are hand derivations pending review. Compare [the earlier scalar grouping test](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/scalar.md) and [its angle loss](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md) at `19169550c89c54856ee06b6401e7931e6bcc646e`. Those use scalar function spaces for changes of two orders with line hypotheses. Here the block spaces are mixed prices on one register face and the missing bound concerns cancellation across blocks. The sparse factorization interpretation is related to [Dvir, Golovnev and Weinstein, section 4](https://arxiv.org/abs/1811.02725). A scalar query factorization alone supplies neither the simultaneous strict rows nor their grouped energy. Priority remains open.
