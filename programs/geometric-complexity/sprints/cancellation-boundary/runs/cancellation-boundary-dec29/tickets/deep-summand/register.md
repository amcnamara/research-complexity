# One common addition for many exposed correlation faces

Use the [depth test](depth.md) with $`M=2^p`$ and polynomial comparison and alternative budgets in $p$. A direction that exposes a particular correlation face need not expose the same part of the added summand as another such direction. The distinctions below concern the **same input coordinates and normals** on both sides. There are no new objective variables.

* With $`2p+O(\log K)`$ inequalities, a fixed rational addition retains depth $`\Omega(p/\log p)`$ after **every** one of $`K^j`$ squared binary-sum exposures with $j$ retained bits. It works for all sizes of polynomial $K$ with $j\le p$. It also works on their translated integer boxes. A different exposure of the identical correlation face can erase it.
* With $`2p+2+3\cdot 2^\ell`$ inequalities a different addition retains this depth after **every exposing normal** with surjective terminal projection, even in chains, fixing the terminal labels in advance and deleting $\ell$ bits in total. For $`\ell=O(\log p)`$ this is polynomial. It protects a single full step of either grid proof for polynomial budgets, including arbitrary changes of normal. Even polynomially many choices of the terminal set can be protected at the cost of adding their lifts.

These are structural counterexamples to inferring shallow depth from small lifts on the displayed faces of an individual term. For any underlying pair, both terms after the addition are deep on those restrictions. This does not supply a small pair for correlation, or require either term of a minimal pair to have high depth.

## The retained prices

Use symmetric matrices for the correlation coordinates with a single $`X_{ii}`$ for each bit and one $`X_{ik}`$ for each pair. Write $`q_X(v)=v^\top Xv`$, a linear score using doubled off-diagonal coefficients. Let $`C_s=\mathrm{conv}\{xx^\top:x\in\{0,1\}^s\}`$. The projection onto $j\ge3$ retained bits keeps the specified principal block. Let $a,b$ be indicator vectors on those bits of $`\{1,2\}`$ and $`\{1,3\}`$. Set

```math
W=\mathrm{conv}\left\{(\lambda,\mu)=\left(i/M,i/M-i^2/M^2\right):0\le i\le M,\ i\in\mathbb Z\right\},\qquad H=\{\lambda aa^\top+\mu bb^\top:(\lambda,\mu)\in W\}.
```

Both weights are nonnegative, with remaining weight $`1-\lambda-\mu=(1-i/M)^2`$ at a generator. The normalized fold in [depth.md](depth.md) gives $W$ with $2p+2$ inequalities and a constant-size output map.

At integer parameter $h$ put prices $`2Mh-M^2,M^2`$ on the retained products $`12,13`$, respectively, with other prices zero. The score at index $i$ is $`2hi-i^2`$. Thus $`h_H(w_h)=h^2`$ for $0\le h\le M$. The first price actually changes sign. On the correlation generators the two patterns with bits one and three set and bit two either way tie at $h=M/2$, exchanging optimality across that sample. This depth test lives entirely on the retained products. The two prices are also read by the target. Scaling by three gives the unit-error test on a box of radius $`3M^2`$. The number of **additional** labels need not grow with $p$ in this test.

For a sum the face in any normal is the sum of the faces in that normal, since deficits are nonnegative and add. Projection preserves the sum. Hence any further summands contribute convex functions on each retained line. The argument works separately for two outputs even with shared gates. It does not apply to approximation only of their difference.

## Every squared binary sum with one short lift

Write $s=j+\ell$ with the last $\ell\ge1$ bits carrying weights $`d=(1,2,\ldots,2^{\ell-1})`$. For $`c\in\{0,\ldots,K-1\}^j`$ and $`j(K-1)\lt 2^\ell`$ the grid normal is

```math
u_c(X)=-q_X(c,-d).
```

These are the [supervisor's binary-sum restrictions](../../reports/2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073, used also in the [FACE exact projection](../face-transfer/projected.md) at d89cc794046f4455e8069670c14ac220c6a9e71b. For $C_s$ each retained binary word has one completion with zero score given by the binary total. All other completions score at most $-1$. Distinct $c$ give distinct faces by the singleton words.

Take $`D=2^r`$ with $`r=\lceil\log_2(2K)\rceil`$. For $`f\in\{a,b\}`$ put

```math
Z_f=\mathrm{conv}\{z_f(t)z_f(t)^\top: z_f(t)=(f,t,0,\ldots,0),\ t\in\{0,\ldots,D\}\}.
```

The variable $t$ occupies the weight-one register position. These matrices are real directions in the given coordinate space. They need not be binary correlations. Their varying entries are just $t,t^2$. Use the lift

```math
S=\bigcup_{(\lambda,\mu)\in W}(\lambda Z_a+\mu Z_b).
```

This union is convex. Scale each copy of the bounded polygon lift by its weight, multiplying each constant right side by the weight. This gives linear constraints and the zero output at zero weight. Convex combinations regroup by the new weights, proving exactness. Including both polygons uses $`2p+2+2(2r+2)`$ inequalities, $O(p+r)$ equations and variables, constant many output entries with $O(r)$ bits and $`O((p+r)\log(2+p+r+s))`$ sparse bits. A dense coordinate list would also charge all $`s(s+1)/2`$ positions. The matrices are printed by constant masks for $f$ and the register position. Scaling the entire output down by $`D^2`$ if a unit coordinate bound is desired just scales the test prices up by that factor.

At a ray in $`Z_f`$ the score is $`-(c\cdot f-t)^2`$. For every $c$ the unique best index is $`t=c\cdot f`$ and the value is zero. For any weights take these maximizing indices. Conversely each positive weight at a maximizing point must use its maximizing index. Zero weights contribute nothing. Thus for **every** $c$ the whole projected maximizing face of $S$ is $H$. More strongly, writing $\pi$ for the selector,

```math
h_S(T u_c+\pi^\top w)=h_H(w)\qquad(T\ge0,\ w\ \mathrm{arbitrary}).
```

Every point projects into $H$ and every point there has a zero-deficit preimage. For $T\gt0$ these and only these preimages of winning projected points win. The same identity holds for $C_s$ with $C_j$ on the right. This gives a line on the **original** box with no limit step. At integer $T$ a sufficient radius is $`3M^2+2T\max(K,2^{\ell-1})^2`$. Other terms remain convex on this affine line even when their maximizing faces change. The exact restriction requires no multiplier bound. The finite test of the full network requires the stated radius, which can exceed a particular proof's inner box.

An exact real-affine and maximum upper bound for $S$ follows by evaluating each $`h_{Z_f}`$ by the blocked support in [depth.md](depth.md), then $`h_W`$ at the two resulting values. This composition uses nonnegative weights at the outer optimization. Exact depth is $`O(1+p/\log(2p)+r/\log(2r))`$ with polynomial gates and sparse data. Only the outer normalization uses dyadic coefficients. Multiplying the output by $`M^2`$ allows the integer binary implementation by passing integer coefficients to the last polygon. A scalar output preserves values. To recover all maximizing generators keep all outer ties and all active inner ties.

**Changing only the exposing normal.** Let $`L_c(X)=(c,-d)\cdot\mathrm{diag}(X)`$. Replace $`u_c`$ by $`2u_c+L_c`$. On binary words the score becomes $`-2z^2+z`$ for integer discrepancy $z$, still zero exactly at zero and strictly negative otherwise. Yet on a ray of $`Z_f`$ it is

```math
-2(g-t)^2+g-t^2=-3(t-2g/3)^2+g-2g^2/3,\qquad g=c\cdot f .
```

This is strictly negative for $g\ge2$. When both sums are at least two the unique maximizing output of $S$ is therefore zero. A family of canonical normals and the entire cone of normals exposing the same face have different quantifiers.

## Every normal at a counted price

Fix the terminal block. For $`f\in\{a,b,0\}`$ let $`V_f`$ be the hull of the $`2^\ell`$ actual binary correlation columns with terminal word $f$. Take

```math
S^*=\bigcup_{(\lambda,\mu)\in W}\big(\lambda V_a+\mu V_b+(1-\lambda-\mu)V_0\big).
```

Use one nonnegative variable per column in each of three lists, with the three sums constrained to their weights. This gives the displayed count, $O(p+2^\ell)$ variables and $O(p)$ equations besides output wiring. Each column has $`O((\ell+2)^2)`$ nonzeros. The entries are constant bits, with sparse indices costing $`O(\log(2+s+p+2^\ell))`$ bits each. Enumeration prints the formulation in polynomial time in this output length. It does not enumerate the $`2^p+1`$ polygon vertices. Direct support uses three maxima over the column lists followed by the same outer fold on the differences from the third maximum, adding back that third value. Their arities or binary trees must be charged. This is an auxiliary example on three prescribed terminal words.

Consider a face of $C_s$ projecting onto all of $C_j$. Each of the three terminal binary columns is extreme in $C_j$ by its single entries. It therefore has a binary completion on the face. The maxima on all three lists equal the same full support value, say $m$. Since the masses sum to one, every choice of weights survives. The complete winning face consists of those combinations whose positive lists use only maximizing columns. The projection is exactly $H$. The translated score identity above holds for # One common addition for many exposed correlation faces

Use the [depth test](depth.md) with $`M=2^p`$ and polynomial comparison and alternative budgets in $p$. A direction that exposes a particular correlation face need not expose the same part of the added summand as another such direction. The distinctions below concern the **same input coordinates and normals** on both sides. There are no new objective variables.

* With $`2p+O(\log K)`$ inequalities, a fixed rational addition retains depth $`\Omega(p/\log p)`$ after **every** one of $`K^j`$ squared binary-sum exposures with $j$ retained bits. It works for all sizes of polynomial $K$ with $j\le p$. It also works on their translated integer boxes. A different exposure of the identical correlation face can erase it.
* With $`2p+2+3\cdot 2^\ell`$ inequalities a different addition retains this depth after **every exposing normal** with surjective terminal projection, even in chains, fixing the terminal labels in advance and deleting $\ell$ bits in total. For $`\ell=O(\log p)`$ this is polynomial. It protects a single full step of either grid proof for polynomial budgets, including arbitrary changes of normal. Even polynomially many choices of the terminal set can be protected at the cost of adding their lifts.

These are structural counterexamples to inferring shallow depth from small lifts on the displayed faces of an individual term. For any underlying pair, both terms after the addition are deep on those restrictions. This does not supply a small pair for correlation, or require either term of a minimal pair to have high depth.

## The retained prices

Use symmetric matrices for the correlation coordinates with a single $`X_{ii}`$ for each bit and one $`X_{ik}`$ for each pair. Write $`q_X(v)=v^\top Xv`$, a linear score using doubled off-diagonal coefficients. Let $`C_s=\mathrm{conv}\{xx^\top:x\in\{0,1\}^s\}`$. The projection onto $j\ge3$ retained bits keeps the specified principal block. Let $a,b$ be indicator vectors on those bits of $`\{1,2\}`$ and $`\{1,3\}`$. Set

```math
W=\mathrm{conv}\left\{(\lambda,\mu)=\left(i/M,i/M-i^2/M^2\right):0\le i\le M,\ i\in\mathbb Z\right\},\qquad H=\{\lambda aa^\top+\mu bb^\top:(\lambda,\mu)\in W\}.
```

Both weights are nonnegative, with remaining weight $`1-\lambda-\mu=(1-i/M)^2`$ at a generator. The normalized fold in [depth.md](depth.md) gives $W$ with $2p+2$ inequalities and a constant-size output map.

At integer parameter $h$ put prices $`2Mh-M^2,M^2`$ on the retained products $`12,13`$, respectively, with other prices zero. The score at index $i$ is $`2hi-i^2`$. Thus $`h_H(w_h)=h^2`$ for $0\le h\le M$. The first price actually changes sign. On the correlation generators the two patterns with bits one and three set and bit two either way tie at $h=M/2$, exchanging optimality across that sample. This depth test lives entirely on the retained products. The two prices are also read by the target. Scaling by three gives the unit-error test on a box of radius $`3M^2`$. The number of **additional** labels need not grow with $p$ in this test.

For a sum the face in any normal is the sum of the faces in that normal, since deficits are nonnegative and add. Projection preserves the sum. Hence any further summands contribute convex functions on each retained line. The argument works separately for two outputs even with shared gates. It does not apply to approximation only of their difference.

## Every squared binary sum with one short lift

Write $s=j+\ell$ with the last $\ell\ge1$ bits carrying weights $`d=(1,2,\ldots,2^{\ell-1})`$. For $`c\in\{0,\ldots,K-1\}^j`$ and $`j(K-1)\lt 2^\ell`$ the grid normal is

```math
u_c(X)=-q_X(c,-d).
```

These are the [supervisor's binary-sum restrictions](../../reports/2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073, used also in the [FACE exact projection](../face-transfer/projected.md) at d89cc794046f4455e8069670c14ac220c6a9e71b. For $C_s$ each retained binary word has one completion with zero score given by the binary total. All other completions score at most $-1$. Distinct $c$ give distinct faces by the singleton words.

Take $`D=2^r`$ with $`r=\lceil\log_2(2K)\rceil`$. For $`f\in\{a,b\}`$ put

```math
Z_f=\mathrm{conv}\{z_f(t)z_f(t)^\top: z_f(t)=(f,t,0,\ldots,0),\ t\in\{0,\ldots,D\}\}.
```

The variable $t$ occupies the weight-one register position. These matrices are real directions in the given coordinate space. They need not be binary correlations. Their varying entries are just $t,t^2$. Use the lift

```math
S=\bigcup_{(\lambda,\mu)\in W}(\lambda Z_a+\mu Z_b).
```

This union is convex. Scale each copy of the bounded polygon lift by its weight, multiplying each constant right side by the weight. This gives linear constraints and the zero output at zero weight. Convex combinations regroup by the new weights, proving exactness. Including both polygons uses $`2p+2+2(2r+2)`$ inequalities, $O(p+r)$ equations and variables, constant many output entries with $O(r)$ bits and $`O((p+r)\log(2+p+r+s))`$ sparse bits. A dense coordinate list would also charge all $`s(s+1)/2`$ positions. The matrices are printed by constant masks for $f$ and the register position. Scaling the entire output down by $`D^2`$ if a unit coordinate bound is desired just scales the test prices up by that factor.

At a ray in $`Z_f`$ the score is $`-(c\cdot f-t)^2`$. For every $c$ the unique best index is $`t=c\cdot f`$ and the value is zero. For any weights take these maximizing indices. Conversely each positive weight at a maximizing point must use its maximizing index. Zero weights contribute nothing. Thus for **every** $c$ the whole projected maximizing face of $S$ is $H$. More strongly, writing $\pi$ for the selector,

```math
h_S(T u_c+\pi^\top w)=h_H(w)\qquad(T\ge0,\ w\ \mathrm{arbitrary}).
```

Every point projects into $H$ and every point there has a zero-deficit preimage. For $T\gt0$ these and only these preimages of winning projected points win. The same identity holds for $C_s$ with $C_j$ on the right. This gives a line on the **original** box with no limit step. At integer $T$ a sufficient radius is $`3M^2+2T\max(K,2^{\ell-1})^2`$. Other terms remain convex on this affine line even when their maximizing faces change. The exact restriction requires no multiplier bound. The finite test of the full network requires the stated radius, which can exceed a particular proof's inner box.

An exact real-affine and maximum upper bound for $S$ follows by evaluating each $`h_{Z_f}`$ by the blocked support in [depth.md](depth.md), then $`h_W`$ at the two resulting values. This composition uses nonnegative weights at the outer optimization. Exact depth is $`O(1+p/\log(2p)+r/\log(2r))`$ with polynomial gates and sparse data. Only the outer normalization uses dyadic coefficients. Multiplying the output by $`M^2`$ allows the integer binary implementation by passing integer coefficients to the last polygon. A scalar output preserves values. To recover all maximizing generators keep all outer ties and all active inner ties.

**Changing only the exposing normal.** Let $`L_c(X)=(c,-d)\cdot\mathrm{diag}(X)`$. Replace $`u_c`$ by $`2u_c+L_c`$. On binary words the score becomes $`-2z^2+z`$ for integer discrepancy $z$, still zero exactly at zero and strictly negative otherwise. Yet on a ray of $`Z_f`$ it is

```math
-2(g-t)^2+g-t^2=-3(t-2g/3)^2+g-2g^2/3,\qquad g=c\cdot f .
```

This is strictly negative for $g\ge2$. When both sums are at least two the unique maximizing output of $S$ is therefore zero. A family of canonical normals and the entire cone of normals exposing the same face have different quantifiers.

## Every normal at a counted price

Fix the terminal block. For $`f\in\{a,b,0\}`$ let $`V_f`$ be the hull of the $`2^\ell`$ actual binary correlation columns with terminal word $f$. Take

```math
S^*=\bigcup_{(\lambda,\mu)\in W}\big(\lambda V_a+\mu V_b+(1-\lambda-\mu)V_0\big).
```

Use one nonnegative variable per column in each of three lists, with the three sums constrained to their weights. This gives the displayed count, $O(p+2^\ell)$ variables and $O(p)$ equations besides output wiring. Each column has $`O((\ell+2)^2)`$ nonzeros. The entries are constant bits, with sparse indices costing $`O(\log(2+s+p+2^\ell))`$ bits each. Enumeration prints the formulation in polynomial time in this output length. It does not enumerate the $`2^p+1`$ polygon vertices. Direct support uses three maxima over the column lists followed by the same outer fold on the differences from the third maximum, adding back that third value. Their arities or binary trees must be charged. This is an auxiliary example on three prescribed terminal words.

Consider a face of $C_s$ projecting onto all of $C_j$. Each of the three terminal binary columns is extreme in $C_j$ by its single entries. It therefore has a binary completion on the face. The maxima on all three lists equal the same full support value, say $m$. Since the masses sum to one, every choice of weights survives. The complete winning face consists of those combinations whose positive lists use only maximizing columns. The projection is exactly $H$. The translated score identity above holds for S^*`$ with $Tm$ added. No sign assumption on the normal or zero-word membership is needed.

The same argument handles successive face and coordinate-projection operations that leave the terminal block and end surjectively. Pull back each normal through all earlier selectors and maximize the resulting list lexicographically on the original vertices. This gives exactly the successive restrictions by induction, including every tie. Each terminal word still has a completion achieving that common lexicographic maximum, and the support value on each positive list is identical at each stage. Thus one addition works even for adaptively chosen chains. The exponential cost is in the **total** number of missing bits. This argument gives no small bound at a linear deletion count.

For the prescribed mixed face in [FACE](../face-transfer/paths.md) at 7cecdb211e36eaa20dd5b92ace30cbc71a817810, write its affine inverse as $`x\mapsto p_0+Jx`$, with selector $\rho$. Then $`\rho J=I`$, and every normal exposing that mixed face annihilates $J$ since $C_s$ affinely spans its space. Full span follows from zero, singleton and two-bit generators. Add $JS$ or $`JS^*`$ on the original mixed coordinates before taking the common face. The entire addition survives that step and projects to the examples above. The inverse has $`O(s^2)`$ signed copies or fixed entries in the clique construction with $`\Theta(s^4)`$ dense coordinates. Keep the output variables before copying so that no large column list needs to be multiplied through this map. Sparse wiring adds $`O(s^2\log(2s))`$ bits, and a dense score would pay for the full coordinate count. The price pullback uses the selector transpose, preserving integrality and the two retained products. This is conditional on the supplied mixed affine identification, independent of any manifold identification.

## Evidence

The standard homogenized formulation is related to [Balas's union construction as stated by Conforti, Di Summa and Faenza, Theorem 1](https://arxiv.org/pdf/1711.00891#page=1). The weight polygon here prescribes which mixtures are allowed. This record adds the two projected examples to the earlier restriction tests. The [line comparison](depth.md) gives the depth proof, sources and index dates. I also searched the program index for projected cut faces and the scholarly graph for perspective reformulations, with citation checks for arXiv 1711.00891 and DOI 10.1007/s10107-018-01358-9. Incomplete edition and citation coverage leaves priority open.

Run `python3 -B register.py` here. It checks 64 distinct projected exposures on 8192 binary columns, 192 pattern completions, 1152 moment rays, 45 predicted collapses under the changed normal and 515 shadow samples with 254 ties. These are author tests. The projection, costs and normal comparison are human proofs.
