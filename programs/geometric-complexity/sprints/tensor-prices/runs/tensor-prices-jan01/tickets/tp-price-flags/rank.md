# A fourth root of moment rank, including full segments

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · restricted author candidate.** Write $`k=3r`$ as in [the prescribed lift](wires.md). At a probability law on masks let $M$ be the second moment matrix of the binary mask indicator. The singleton diagonal is determined by the pair array. Fix any $`1\le h\le k`$. One simultaneous change on that lift, against **every marked row**, pays open winners whose genuine exposures cover in closure

* every law with $`\mathrm{rank}(M)\le h`$,
* every point of every segment from any such law to the uniform law.

The covered exposures also contain full-dimensional sets near these prices. I get the total price

```math
                    k^{O(1)}\exp\big(O(h^{1/4}\log(h+2))\big).         \qquad (1)
```

This includes the original lift, all signed and excess products, and the physical conversion paying every word and every vertex, with ties and strict losers. In particular the cost is polynomial when $`h=O((\log k/\log\log k)^4)`$. The [previous layer result](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md#result) at `73eda8e45` has price $`2^h k^{O(1)}`$ for these segments and considers further backgrounds. I treat just these segments and the perturbations below. I use [the full center proof](centers.md) at `273db730e` and [the perturbation argument](spans.md) at `ba1121648`. No mask list in the unknown space is needed. This result gives no polynomial bound at unrestricted rank.

## Project the word variables but keep the Boolean triples

First suppose given a rational orthogonal projector $P$ onto a space $U$ of dimension $`h'\le h`$, with polynomial bit size. Let $`\mathcal B`$ be any fixed polynomial list of masks. I give a Boolean test on a packed initial reading. It accepts any nonnegative combination of masks in $U$ and masks of $`\mathcal B`$, and accepts only readings satisfying all word signs. Here and below a mask is in a space when its **indicator** belongs to it.

Use [the center proof, (2)–(8)](centers.md#one-fixed-family-of-tests), with the same sign checks, normalized loss $F$, normalized gap $`\delta`$ and number of stages. Count masks of $`\mathcal B`$ as already paid by imposing $`L(g(J_A))\ge-b`$ for each of them, with the same allowance $b$. The remaining masks of a required law belong to $U$. Write

```math
 K=k+1,\qquad l=h'+1,\qquad E=\mathrm{diag}(1,P),\qquad
 v=E(1,x)^\top,\qquad a_A=(-3/2,\mathbf1_A)^\top .
```

For these remaining masks $`a_A^\top v=J_A-3/2`$. Keep $K$ coordinates in the matrices and measure determinant on $`\mathrm{im}(E)`$ only. Use

```math
 s=\max(64,\lceil 2+4\sqrt l\rceil),\qquad
 m=\lceil4\sqrt{s}\rceil,\qquad
 \alpha=1/(100K),\qquad \epsilon=\delta/(64K(1+C_*))
```

with $`C_*`$ as in (4) there. This ensures $`m\lt s`$ also at small ranks.

Let $z$ be the $`h'`$ linear forms on $x$ given by independent rows of $P$. They span all coordinates of $Px$. Define two spaces of word functions by the following spanning lists, reducing on the Boolean cube,

```math
 \begin{aligned}
 \mathcal V&=\mathrm{span}\{x_I z^\nu:\ |I|\le3,\ |\nu|\le m+1\},\\[0pt]
 \mathcal D&=\mathrm{span}\{z^\nu:\ |\nu|\le m\},
                  \qquad x_I=\prod_{i\in I}x_i .
 \end{aligned}                                                       \qquad (2)
```

Use sublist bases $`u,f`$ respectively. Require a normalized real functional $L$ on the span of products from $`\mathcal V`$, with

```math
 \begin{aligned}
 \Gamma&= L(uu^\top)\succeq0,\qquad L(F)\le-\delta+b,\qquad
                        0\le b\le16K^2,\\[0pt]
 L((B_j-vv^\top)\otimes(ff^\top))&\succeq-b I_K\otimes G_f
            \quad\text{for each earlier matrix},\qquad
                       G_f=\mathbb E_{\mathrm{unif}}ff^\top .
 \end{aligned}                                                       \qquad (3)
```

All $`v_i f_j`$ lie in $`\mathcal V`$. Include also $`\mathrm{Tr}(\Gamma)\le2D K^{2m+2}`$ with $D$ the length of $u$. This holds strictly at every point evaluation because each projected bit form has absolute value at most $K$. The list contains the bits and the constant in its span. Thus $`M(L)=L(vv^\top)`$ is positive semidefinite, supported on $`\mathrm{im}(E)`$, with trace at most $K$ by applying the projection to the analogous unprojected second moment.

The premises for [the capped count calculation](centers.md#what-a-retained-matrix-pays) now hold **on each remaining direction**. Indeed $`J_A`$ is a linear form in $z$. The square in passing from a quadratic bound to the cap uses $`(s-J_A)d`$ with $`d\in\mathcal D`$, in $`\mathcal V`$. The perturbation is measured in the uniform word norm because we used $`G_f`$. In [the cap proof](../tp-escape-plane/hit.md#interval-and-boolean-squares) the bases needing positivity are single bits times a polynomial in $`J_A`$ of degree at most $m$ and triples of bits times one of degree at most $`m-1`$. All are in (2). The bases multiplying the cap lie in $`\mathcal D`$. The same interpolation estimate on $`[0,k]`$ applies. Since $`\|a_A\|^2\le2K`$, whenever $`b\le\epsilon`$ and $`a_A^\top B_j a_A\le8l`$ we still have $`L(g(J_A))\ge-\delta/64`$. This explains both the compression and the three uncompressed bit positions.

## Center and bit costs in the smaller space

For $`l=1`$ all genuine masks in this claim are already on the explicit list. Use just the final zero query. Otherwise work on the $l$-dimensional range of $E$, replacing the penalty numerator in (8) of the center proof by $`K/\alpha+2`$. Round the $K$-by-$K$ second moments entrywise within $`\alpha/(4K)`$, project again on both sides by $E$, and add $`2\alpha E`$. This keeps the sandwich (9) there on the range, and the adjusted matrices vanish on its orthogonal complement. Use $`Q=(C+I-E)^{-1}E`$ for the inverse query. There is no change to the step $`1/(2l)`$ or the cutoffs $`-1,8l-1`$.

The proof of (10) there now applies to the determinant on the range. Its eigenvalues stay between $`\alpha`$ and $`K+3\alpha`$, so $`O(l\log K)`$ queries suffice. The retained bound for all actual violations is $`vv^\top\preceq B`$, with $`B\preceq8l(M(\bar L)+3\alpha E)`$ for the same-stage averaged functional. Thus the condition $`a_A^\top M(\bar L)a_A\le1/2`$ suffices to pay a mask since $`6\alpha K\le1/2`$. The [halving proof](centers.md#halving-on-genuine-inputs) applies verbatim with the list already paid. The sign implication for arbitrary inputs uses only survival of point evaluations. In particular the projector need have no relation to a false input.

Here are implementation details for **size** of the fixed tests. Both original lists have length at most

```math
                  D_0=\left(\sum_{i=0}^3\binom ki\right)
                                  \binom{h'+m+1}{m+1}.              \qquad (4)
```

All linear relations required for (3) are affordable, including the relations between entries of $`\Gamma`$. Use exact uniform inner products of products of up to four list entries. The Gram kernel gives exactly the functional identities, since the uniform measure assigns positive mass to every word. One can therefore select independent sublists and impose vanishing on every relation among the products. Conversely any assignment of values obeying those relations defines one functional on the product span. This is essential when the coordinates of $z$ have dependencies on the cube.

For an explicit operation count, uniform moments $`\mathbb E x_I z^\nu`$ up to total $z$ degree $`4(m+1)`$ and at most twelve extra bits suffice. For each such $I$, set its bits to one and include the factor $`2^{-|I|}`$. Compute moments of the remaining random sum of coordinate vectors by adding one bit at a time. Average the old moment with the translated one, using the ordinary multivariate binomial expansion over $`\beta\le\nu`$. Start with the constant translation from the fixed bits. There are at most $`\binom{h'+4(m+1)}{4(m+1)}`$ indices, with at most $`2^{4(m+1)}`$ summands per translation. A common denominator for the input linear forms raised to the maximal degree, times $`2^k`$, suffices. Thus the lists, Gram matrices, relation equations and bit sizes by minors fit (1).

For [the bit theorem, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2), use these equations and the block matrices of (3), with scalar blocks for the other constraints. The uniform expectation at $`b=8K^2`$ gives an explicit rational relative interior point. Its first block is the positive definite Gram of $u$. Each last block after moving the allowance to the left dominates $`(8K^2-K)I_K\otimes G_f`$, since pointwise $`vv^\top\preceq K I_K`$. All scalar slacks there are at least one by the trace cutoff and $`|F|\le1+r+\binom r2`$. For a rational positive definite Gram of order $`D'`$ with common denominator $H$ and trace at most $`A\ge1`$, the least eigenvalue is at least $`H^{-D'}A^{1-D'}`$ by the determinant. Thus an explicit inner radius has logarithmic reciprocal within (1). The trace cutoff bounds every $`\Gamma`$ entry, and all other entries are affine in these and $b$ with known coefficients. Summing absolute coefficient bounds gives an outer radius with logarithm within (1). As in the center proof only the fixed precision projected moments, with a common denominator for $E$, are carried into the small matrix updates. The bit cost stays polynomial in the displayed size bounds through all stages. This proves the first claim.


## Retaining the projector along uniform segments

For $`h\ge k/3`$ use the [unrestricted result](centers.md). Suppose $`h\lt k/3`$. Write $N$ for the uniform law's second moment. Its diagonal is $`r/k`$ and its off-diagonal is $`r(r-1)/(k(k-1))`$. It equals $`\nu I`$ on the orthogonal complement of the all-ones vector, with $`\nu=r(k-r)/(k(k-1))\ge2/9`$. Fix a list $`\mathcal C`$ of at most $`d+1`$ masks supporting a representation of $N$, by convex dependence elimination. Include in $`\mathcal B`$ all masks within two exchanges of a member of $`\mathcal C`$. This polynomial list is fixed at the size before seeing the two support lists' arguments. No representation coefficients are needed in the test.

Fix any genuine base law of moment rank at most $h$, and let $U$ be the span of its positive mask indicators. This is the range of its second moment by positivity. Let $W$ be the orthogonal complement of $U$ and the ones vector together, write $`w=\dim W`$ and let $`P_W`$ be its projector. Choose a mask in $`\mathcal C`$ with indicator $u$ satisfying

```math
      z=P_W u,\qquad \|z\|^2\ge\mathrm{Tr}(P_W N)=\nu w ,
```

which is possible by averaging. For any symmetric $M$ put

```math
  a(M)=\frac{\mathrm{Tr}(P_W M)}{\nu w},\qquad
  D(M)=M-a(M)N,\qquad b_*(M)=z^\top D(M) z .                         \qquad (5)
```

Then $`a(N)=1`$, and $a$ vanishes on matrices supported on $U$. Thus $`b_*`$ annihilates both types. But for every mask indicator $v$ within two exchanges of $u$,

```math
        b_*(vv^\top)
        =(z^\top v)^2-\frac{\|z\|^2}{w}\|P_W v\|^2\ge1              \qquad (6)
```

eventually. Indeed $`z^\top v\ge\|z\|^2-2\|z\|`$ since $`v-u`$ has norm at most two. The square is $`\Omega(k^2)`$ and the subtracted term at most $`k^2/w=O(k)`$.

The pair arrays in just this ball span pair space. A linear form vanishing on them vanishes at any mask by writing the disjoint exchanges from $u$ to that mask as independent switches. Its value is a multilinear polynomial of degree at most two after Boolean reduction. Vanishing on all switch sets of size at most two forces every coefficient zero. Now use [full span](../tp-check-contacts/review.md#how-one-vertex-sees-a-full-triangle).

Take the full-dimensional cone of pair arrays generated by masks in $U$, the uniform array, and the masks within two exchanges of $u$. Include every open winner with a strict genuine exposure in this cone satisfying

```math
       y^\top D(M)y\gt 2^{k^2} b_*(M)                                \qquad (7)
```

for every integral vector $y$ of maximum norm at most $`k!`$ not annihilating $U$. Here $M$ is its moment matrix. This holds strictly on every segment point with positive base coefficient. Indeed (5) removes the entire uniform part, the left side is positive there, and the right side vanishes. Hence each such point is approached by generic strict exposures in the cone still satisfying (7). Include the uniform endpoint by closure.

Neither the ball center nor the comparisons (7) have to be found by the test. At each such exposure any successful nonzero initial packed vector $`Y'`$ belongs to the cone and satisfies (7) weakly. For the short-form check, clear the denominator $`k(k-1)`$ on the **one** uniform column in any facet minor. The other columns are binary, so integral facet normals of one-norm at most $`k^2 d!`$ suffice. The projector $`P_W`$ is identity minus the projector on a binary column span, with a common denominator bounded by $`k^{2k}`$ as in [the span proof](spans.md#recovering-enough-masks-at-each-initial-block). Thus after substituting the moment diagonal and clearing denominators, (7) has integer one-norm at most $`2^{k^2+O(k\log k)}`$. Both bounds are below the prescribed $`H_0`$.

### Extraction without knowing the base coefficient

Now use $`M=M(Y')`$ on the unnormalized integer input. In the proof choose an independent conic expression as above,

```math
                       M=M_0+\theta N+M_1 ,
```

where $`M_0`$ is supported on masks in $U$ and $`M_1`$ on the two-exchange ball. Let $e$ be the total mass of $`M_1`$. The total mass is at most $`d2^{dJ}`$, and every positive coefficient is at least $`1/(k^2d!)`$ by Cramer's rule with that same one cleared column. By (6), $`b_*(M)\ge e`$.

If $`e\gt0`$, the terms of $`M_0`$ with coefficients at least $`2^{k^2/2}e`$ span $U$. Otherwise take an allowed $y$ vanishing on those terms by the minor argument in the span proof. Since $`a(M_1)\ge0`$,

```math
          y^\top D(M)y\le y^\top(M_0+M_1)y
                   \le(d\,2^{k^2/2}+1)e(k\, k!)^2\lt 2^{k^2} e ,
```

contradicting the weak (7). Thus the least eigenvalue of $`M_0`$ on $U$ is at least $`2^{k^2/3}e`$, by the binary basis estimate there. If $`e=0`$, the range of $`M_0`$ may be smaller. Each nonzero eigenvalue is then at least $`(k^2)^{-k}/(k^2d!)`$ by the same estimate.

In the test, use rational positive semidefinite comparisons to approximate from below the largest $t$ with $`M-tN\succeq0`$, by bisection to error $`2^{-k^4}`$. This takes polynomially many bit operations by rational elimination, using the mass as the upper bound by trace. Negative or malformed inputs can be discarded. On required prefixes the maximum lies between $`\theta`$ and $`\theta+ke/\nu`$, by evaluating on a unit vector orthogonal to $U$. For the returned lower approximation $`t_0`$ set $`R=M-t_0 N`$. Thus

```math
 R\succeq0,\qquad \|R-M_0\|\le ke+k(ke/\nu+2^{-k^4}) .                \qquad (8)
```

Use the [rational projector candidates](spans.md#recovering-enough-masks-at-each-initial-block) with $R$ in place of $M$, extending the dyadic scales down to $`2^{-k^4}`$. For positive $e$, choose a tested scale $`s_0`$ between $`2^{k^2/6}e`$ and twice that. The error of $`R(R+s_0 I)^{-1}`$ relative to the projector onto $U$ is at most $`\|R-M_0\|/s_0+s_0/(2^{k^2/3}e)\lt2^{-k^2/8}`$. For $`e=0`$, use $`s_0=2^{-\lfloor k^4/2\rfloor}`$ and the preceding positive eigenvalue bound. The same estimate with that bound gives the projector onto the actual range of $`M_0`$, including zero if $`M_0=0`$. Round as in the span proof. Check exact symmetry, idempotence, denominator bounds and rank at most $h$ before using any candidate. All operations have polynomial bit cost.

## One change for the union

At each initial block accept zero, and otherwise take the OR of the first test over all retained projector candidates with the one fixed $`\mathcal B`$. At the correct projector the two explicit parts $`\theta N`$ and $`M_1`$ are supported by $`\mathcal B`$, and all other positive terms belong to the recovered span. Every candidate test is sound at a forbidden terminal reading. All choices can be made by one fixed circuit within (1). Use [the guarded bit test and wire payment](wires.md) on the actual slots for every covered winner together. Each winner chooses one history for the whole marked list, and all marked facets are charged. This proves (1). In the low-rank regime it answers a different question from listing the masks in a recovered space, which might require $`2^{\Omega(h)}`$ entries.

This is an author deduction using the indicated cap and bit results and the earlier center proof. Neither the unrestricted price dichotomy nor a bound from above on $`V(C_n)`$ follows. At unrestricted rank the exponent in (1) is still of fourth-root order up to a logarithm.
