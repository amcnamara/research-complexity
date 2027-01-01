# Independent left and right restrictions still have rank at most one

SQUARE · [Boolean receiving test](../../../../SPRINT.md#two-independent-receiving-tests) · transfer · 1 January 2027 · candidate

The real plane test uses the same subspace twice. A field comparison could use two different maps, even over the complex numbers. In the following the pairing $`u\cdot v`$ is bilinear with **no conjugation**. With $`f(a,d)=P(a)D(d)\gt0`$ across a product cut, require two complex subspaces $`U,V`$ of the complexified joint row span to satisfy

```math
 u_d\cdot v_d=\frac{D(d)}{\sum_e D(e)}\,u\cdot v
 \quad\text{for every }u\in U,\ v\in V,\ d .
 \qquad (1)
```

Measure the rank of the pairing between $U$ and $V$. By restricting both arguments this is equivalent to seeking equally large spaces with nondegenerate cross pairing. Allowing complex conjugation on the second input instead is equivalent by conjugating its whole space, as the original rows are real.

**Claim.** For any positive table with a compatible real solution of size $S$, there is one compatible real solution of polynomial cost in $`n+S+2`$ on an allowed tree for which this rank is at most one on **all but one block of every product partition**. On a table with a large multiplicative component as in [the synthesis](synthesis.md#2-choosing-the-exterior-bits), the very same vector as in that theorem can be chosen to have this bound, on the original tree and retaining all three properties. On arbitrary positive tables one can retain all three properties and the original tree with **at most three exceptional blocks** for (1). The exceptions need not be asserted to pass the test.

**Price relevance.** A fully polarized extension through a block must preserve (1) if the outside blocks can still take all the observed inputs in both slots. For instance suppose the mixed pairings vanish on the polarizations of **all** vanishing quadrics on that block. This lets a homogeneous quadratic identity extend to mixed pairs by polarizing its two sides. Iterating across the blocks gives the symmetrization over swaps of the two copies, just as in [the same-space argument](lines.md#which-comparison-fails). Choose dual bases on each nondegenerate restriction. The desired tensor is again the product of equality wires. Each orientation still costs at most the actual output count in cut rank. The two independent local maps preserve rank upper bounds across that cut. Thus the [G379 comparison](probes.md#consequence-for-varying-cuts) applies with exactly the same slot, alphabet and term counts, conditional on that preprint. No field price premise is needed below.

## Mixed lemma for one factor

Use the full tagged feature $`h(x)=w(x)\otimes \tau(x)`$ from [the normalized list](lines.md#proof-of-the-change-of-representation), including any additional exposed gates. Absorb the fixed normalization into a scalar and write the tag with reference one, bit signs, then coordinates of degree at most two in earlier coordinates. Ensure the amplitudes $`w_i(x)`$ are nonzero on every word by the initial rotation. All $`w_i`$ are linear readouts of the tag. An empty factor can just use a scalar.

Let complex spaces of arrays $u,v$ annihilate, in mixed evaluation, all polarizations of real homogeneous quadrics vanishing on $h$. A mixed evaluation means that a product of linear forms $`A B`$ contributes $`A(u)B(v)+A(v)B(u)`$, omitting the common factor two in the denominator. We prove that their cross pairing has rank at most one. Otherwise restrict to two spaces of dimension two with nondegenerate pairing.

Write $`u_k`$ for the vector over all amplitude indices at tag coordinate $k$, and similarly for $v$. The tag has constant squared length $c$. The vanishing length quadric gives

```math
 u\cdot v=c\,u_0\cdot v_0 .
```

Thus both projections to reference columns are injective on the respective spaces. This argument avoids any positivity claim over complex inputs.

1. For each bit-sign column $k$ put $`u_+=(u_0+u_k)/2`$ and $`u_-=(u_0-u_k)/2`$, likewise for $v$. Products between opposite selectors vanish on observed vectors, even across any two amplitude indices. Hence

```math
 u_+\otimes v_-+v_+\otimes u_-=0 .
 \qquad (2)
```

If both parts of one $u$ are nonzero, (2) forces $`v_+=t u_+`$ and $`v_-=-t u_-`$ for a scalar $t$ depending on $v$. This would place all $`v_0`$ on one line. Thus every nonzero $u$ has one sign, and (2) forces every nonzero $v$ to have that same sign. The two spaces recover one common word $x$.

2. Suppose all earlier tag columns are the corresponding tag values at $x$ times their reference columns. For a tag definition with value $s$ at $x$, homogenize the defining equation to degree two. In each product place the first factor in amplitude row $i$ and the second in row $j$, for **arbitrary** $i,j$. The identity is valid because every term acquires the same $`w_i w_j`$ on observations. In particular place the new column in row $i$ and its reference multiplier in row $j$. Mixed evaluation gives

```math
 (u_k-s u_0)\otimes v_0+(v_k-s v_0)\otimes u_0=0 .
 \qquad (3)
```

For each nonzero $u$ choose $v$ with independent reference column, possible in dimension two. Both residuals in (3) vanish. Exchange roles to cover all $v$. This completes the induction.

3. Every array is now its reference column times the tag at $x$. For the final comparison abbreviate the two reference columns by $a,b$ and set $`w=w(x)`$. Since the tag exposes each amplitude, reading $`w_j`$ from row $i$ of the feature on observations gives $`w_i w_j`$. Multiply this readout by reference $i$ and compare with the readout of $`w_i`$ in that same row times reference $j$. The polarized relation is

```math
 2 a_i b_i w_j=(a_i b_j+b_i a_j)w_i .
 \qquad (4)
```

Choose an index $i$ and a $b$ with $`b_i\ne0`$. Choose nonzero $a$ with $`a_i=0`$, possible in dimension two. Since $`w_i\ne0`$, (4) forces $`a_j=0`$ for every $j$, a contradiction.

This proves the mixed lemma over the complex field. The bit selectors in (2) are essential to this proof. Knowing that a real zero set is a union of lines would not alone imply its mixed rank bound.

## Applying the lemma to exterior lengths

In [the one-factor construction](controllers.md#a-single-exterior-fiber-suffices) replace all norm evaluations by mixed pairings. The same polynomial interpolation at $`p+1`$ words gives $`(Ju)\cdot(Jv)=\rho\,u\cdot v`$ and $`(Ju)^\top Q_j (Jv)=0`$ for each basis quadric. The first equality preserves the pairing rank under restriction to this fiber, and the others allow the mixed lemma. Thus the [largest-component argument](controllers.md#simultaneous-choice-before-the-partition) already proves the first claim, using scalar tabulation on a grouped tree when the largest component is short. It also proves that the bound is attained on a single observed row whenever the table is positive.

For the stronger statement with nonvanishing tests and the given tree, use the notation, size bounds and final angles of [the synthesis](synthesis.md). Avoid a compactness argument for complex dual pairs. A pairing of given nonzero rank can lose rank in a limit. Instead maintain a full set of equations by nonzero determinants.

### Large component

At each $b$ the rotated branch $Z$ is linear in the feature $h$ with matrix $`M_b`$, by the separation (1) in the synthesis. Since it preserves the observed lengths, $`M_b^\top M_b/G(b)-I`$ belongs to the span of the $`Q_j`$. At angle zero the corresponding coefficient vectors of the main branch in the basis $`(I,Q_1,\ldots,Q_p)`$ are

```math
 (1,\delta s(b),\ldots,\delta s(b)^p),
 \qquad \delta=\frac{\epsilon}{2(p+1)}\ne0 .
```

Their first entries remain one at every angle. On any $`p+1`$ distinct words the determinant is nonzero at zero by Vandermonde, and remains so near zero. The concatenation interpolates Gram matrices with weights $`\cos^2\theta`$ and $`\sin^2\theta`$. Thus (1) still forces mixed annihilation of all the quadrics and the matching scaled pairing on one exterior fiber. This proves the rank bound on every block avoiding the large component, without changing the other conclusions.

### Short set with a split

Use the short case of the synthesis, with $B$ carrying word indicators. Allow a further arbitrarily small real symmetric perturbation of the entire positive definite Gram matrix in (5) there. Require each diagonal label block of this further perturbation to be in the span of the $`Q_j`$, leaving the off-diagonal blocks arbitrary subject to symmetry. The observed norms are unchanged. Positive definiteness and the original **real** no-plane assertions persist near the original matrix by the same fixed-space compactness argument, now with the matrix entries among the parameters. The positive square root gives a real injective output map. The rotated branch and final positions of the output coordinates stay fixed.

Fix one split $`B=J\sqcup E`$ with $`|E|\ge3|B|/4`$. For each exterior word $`\eta`$ consider the principal restriction to labels $`(\gamma,\eta)`$ as $`\gamma`$ varies on $J$. Relative to identity these matrices belong to the linear space $`\mathcal W`$ of symmetric block matrices on the tuple of $`2^{|J|}`$ payload vectors, with each diagonal block in the span of the $`Q_j`$ and off-diagonal blocks unrestricted. Put $`d=r2^{|J|}`$. There are enough exterior samples to span all differences. Indeed in the ordinary short case take the polynomial $P$ in the synthesis large enough to bound $`r^2`$ as well. Then

```math
 |E|-2|J|\ge |B|/4\ge L,\qquad
 2^{|E|}\ge (P+1)2^{2|J|}\ge d^2+1\gt\dim\mathcal W .
```

In the tiny case $`r=1`$ and $`|E|-2|J|\ge1`$ for nonempty $B$, which also suffices. When there is no nontrivial product partition the conclusion is vacuous.

These principal restrictions for different $`\eta`$ lie on disjoint sets of coordinates. For this split one can independently assign each perturbation restriction an arbitrary value in $`\mathcal W`$. Thus an appropriate determinant certifying that the differences span $`\mathcal W`$ is a nonzero polynomial in the free entries, as witnessed by one base point and a translated basis. This check of nonidentity need not respect positive definiteness. Take a product of the determinants over the finitely many eligible splits and choose a point arbitrarily close to the starting Gram matrix where the product is nonzero. This choice does respect positive definiteness. At a small angle the differences still span the same space. Indeed the Gram of $Z$ in the full feature coordinates also differs from identity by an allowed perturbation, since for each fixed word $b$ its diagonal restriction has the correct norms on every $h(x)$ after dividing out $`G(b)`$. Nonzero determinants persist.

Apply (1) to two tuples $`(u_\gamma),(v_\gamma)`$ from row combinations as in the synthesis. After dividing by the exterior factor, their mixed evaluation is constant across $`\eta`$. It therefore annihilates all differences, hence all of $`\mathcal W`$. The unperturbed identity pairing of the tuples equals the prescribed positive scalar times the original joint pairing. Put $`u_*=\sum_\gamma u_\gamma`$, similarly for $`v_*`$. Two choices from $`\mathcal W`$ suffice.

* Put identity in all off-diagonal blocks and zero on the diagonal. Then $`u_*\cdot v_*=\sum_\gamma u_\gamma\cdot v_\gamma`$, preserving the pairing rank.
* Put $`Q_j`$ in **every** block. Then $`u_*^\top Q_j v_*=0`$.

The mixed lemma applies to the aggregate spaces. Thus a block can be exceptional only when it contains **more than one quarter** of $B$. There are at most three such blocks. The final angles and output map can still meet all the prescribed polynomial tests by Section 4 of the synthesis.

## Escape by changing the output map

There is a concrete reason to distinguish the statement from a lower bound on the **best** representation. In [the original example](controllers.md#a-construction-for-any-chosen-factor) take $`g=1`$ and $h$ the indicator vector of $r$ distinct words, one coordinate per word. With enough exterior words, even mixed restriction on the first factor has rank at most one. Here the vanishing quadrics are the off-diagonal products. To see the bound directly, mixed annihilation gives $`u_i v_j+u_j v_i=0`$ for distinct $i,j$. Fix $v$ with $`v_i\ne0`$, and all coordinates of $u$ are determined by $`u_i`$. Now undo $H$, keep just the reference block and restore the fixed normalization. This single linear output change gives $h$ on every exterior word, still with the correct length everywhere. The whole row span of dimension $r$ now satisfies (1) in both slots. A fully paid output projection is cheap, even though it need only preserve lengths on observed words. In particular the preceding results do not justify imposing the obstruction on an output-minimal representation.

[Lean](Mixed.lean) checks the opposite-selector implication, the residual step of (3) and the last ratio contradiction. Reports use only `propext`, `Classical.choice` and `Quot.sound`. The extension to arbitrary gates, perturbation, determinant and cost arguments are hand proofs. No independent review or priority is claimed.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Mixed.lean")
node graph/github_math.cjs "$ticket/mixed.md"
```
