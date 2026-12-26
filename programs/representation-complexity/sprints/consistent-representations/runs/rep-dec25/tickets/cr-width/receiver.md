# The receiving test on alternating Bernoulli products

RANK · `cr-width` · 26 December 2026 UTC · Hand proof and finite checks. The predicted upper bound works. One **real** output instead of two changes the exact optimal width from two to linear in block length on this family. There is also a small positive TV gap on a four-bit block. The conclusions for one **complex** output differ.

## Prediction and exposure

The private ticket checkpoint at 04:24:07 UTC reserved this case and the reveal control. The [startup report](../../reports/2026-12-26-042058-startup.md) also records the two freezes. VALUE reports its prediction frozen at 04:26:52 UTC in [the second-investigation prediction](../cr-joint/train.md#the-prediction-for-a-second-investigation) at `efa1be87be07838a5b4024691bf266f7836f8a6f`. I recorded my expectation of complex multiplication and the long-block control at 04:44:58 UTC before reading that public prediction at 04:45 UTC. I knew the two-product complex square identity and the scheduled example. The case was set before seeing VALUE's result. The tag choice below applies the published rule to the preselected family. The sharper converse and constant-error test are subsequent deductions. The later [branching formulation](../cr-joint/tree.md) at `bc12278a56a5aae5db7c9d7782b2d949dc588582` was read after the test and is retrospective context.

Take $r$ independent blocks, each of length $`h\ge2`$. In a block start with one uniform hidden bit. Conditional on zero, the independent bits have probabilities of one $`1/3`$ at odd positions and $`1/5`$ at even positions. Conditional on one, use their complements. Reset at every boundary. This is a two-state nonnegative train. Write $`p_0,p_1`$ for the two product laws, $`u=\sqrt{p_0/2}`$ and $`v=\sqrt{p_1/2}`$. In the reveal control the hidden bit is an additional observed leaf per block. The hidden and revealed tasks have different observations.

## Applying the rule

Split at the first bit, stay in the selected state through the interior, and merge to a singleton at the last bit of each block. Give tag one to the choice of hidden one at the split and zero to every other transition. Use one binary tag coordinate and $`B(a,b)=ab`$ over the binary field. Every single excursion spans exactly one block, so the XOR of the two tag lists is one. The predicted transformation therefore uses two real outputs and width at most four in chronological order. Arbitrarily many resets reuse this one register.

For a direct check let $J$ be rotation through a right angle on the real plane. The two alternatives give $`uI+vJ`$. Its transpose times itself is $`(u^2+v^2)I`$ for all weights. Thus the vector of real and imaginary parts of

```math
 f(x)=\prod_{a=1}^r \big(u(x_a)+\mathrm{i}v(x_a)\big)
 \qquad (1)
```

has squared norm exactly the target on every word. This single choice uses real **joint** width two on a redesigned common tree. Use a subtree per block. Inside a block send the two partial products on each edge, combining componentwise. Send the pair $`(u,v)`$ at the block root. Above the blocks perform real bilinear complex multiplication. This gives two coordinates on each edge including the output. Equivalently, across every edge, the matrix of inside words versus (outside words, output coordinate) has rank at most two. Each local map has constant size, so the vector and the explicit two compatible squares and sum cost $`O(rh)`$ edges even duplicating the amplitudes and expanding compatible products. Width one jointly would factor each leaf separately, making the law a product. Two bits in a block have positive covariance from the common hidden bit. Hence joint width two is minimal. As a complex scalar, (1) already has chronological width two with scalar resets.

**Failed tag control.** Tag both the split and the merge on the hidden-one path. The difference of tag sums now vanishes and the relative operator is $`J^2=-I`$. The tested transformation gives $`(u-v)^2`$ in a block. For $`h=4`$ the input $1100$ has equal branch weights, hence gives zero instead of positive mass even after normalization. The two alternatives differ at all three interior hidden positions. A test restricted to excursions differing at a single hidden position accepts vacuously. Thus dropping multi-site excursions gives a false guarantee. The good assignment still exists. With a revealed bit $c$, a single real amplitude $`u\,\mathbf1_{c=0}+v\,\mathbf1_{c=1}`$ works exactly, using width two per block and scalar resets.

## Exact price of one real amplitude

On the hidden version a single real scalar of sufficiently large width can of course reproduce the law exactly. Its optimal width, even over all binary trees, is $`\Theta(h)`$ uniformly in $r$. For the upper bound put $`b_i=1`$ at odd sites and two at even sites. Write $`T=\sum_i b_i=h+\lfloor h/2\rfloor`$ and $`w=\sum_i b_i x_i`$. Then

```math
 \frac{p_1(x)}{p_0(x)}=2^{2w-T}.
```

Accumulate $w$ in $`T+1`$ states, multiplying by local square roots of $`p_0`$, and read out $`\sqrt{(1+2^{2w-T})/2}`$. Concatenate with scalar resets.

For the lower bound pin all other blocks to any fixed word and normalize. The induced tree on the $h$ leaves still has the candidate width. A subcubic tree on $`h\ge64`$ leaves has an edge with at least $`h/3`$ leaves on each side. Walk towards a component with more than half the leaves until none exists. The largest incident component then has between a third and a half of them. In the unfolding at that edge divide the real amplitude by the positive product $`\sqrt{p_0/2}`$ using invertible row and column scalings. Every entry now equals a freely signed $`\sqrt{1+2^{2w-T}}`$.

**A distinguished diagonal.** For even $T$ let $e$ be the largest power of two at most $`T/2`$. For odd $T$ take the largest power of three at most $`T/2`$. In either case $`T/6\lt e\le T/2`$ and $`e\equiv T\pmod 2`$. Let $`m=\lfloor h/32\rfloor`$. On each side choose $m$ disjoint bundles of weight two, using a single even site or two odd sites. This is possible by pairing odd sites, losing at most one site per side. Among the unused sites at least one odd site remains since at most $4m$ sites were taken. Their weights realize every integer from zero to $`T-4m`$ by subset sums of ones and twos. Fix them to give weight $`(T+e)/2-2m`$, which lies in this range because $`4m\lt e\le T/2`$. Row $i$ turns on the first $i$ left bundles and column $j$ turns on the first $`m-j`$ right bundles. For $`0\le i,j\le m`$ we obtain

```math
 F_{ij}=\pm\sqrt{1+2^{e+4(i-j)}} .
 \qquad (2)
```

Every exponent is strictly between zero and $2e$.

There is an odd prime $q$ with odd multiplicity in $`1+2^e`$ that divides none of the off-diagonal radicands.

* If $e$ is a power of two, $`2^e+1`$ lies strictly between consecutive squares. Any prime divisor has multiplicative order of two equal to $2e$, since the order divides $2e$ and does not divide $e$. Choose a prime of odd multiplicity.
* For the power of three put $`s=e/3\ge3`$, $`X=2^s`$ and factor $`X^3+1=(X+1)(X^2-X+1)`$. Since $`X\equiv-1\pmod3`$, the second factor is three modulo nine. Dividing it by three gives an integer congruent to three modulo eight, hence a nonsquare. Choose a prime of odd multiplicity there. It is odd, different from three and cannot divide $`X+1`$ because substituting $`X=-1`$ gives three in the second factor. Its order of two divides $2e$ but not $e$. Any proper such divisor would have the form $`2\cdot3^a`$ with $`3^a\mid s`$, forcing $`2^s\equiv-1\pmod q`$. This was excluded.

For either choice the exponents giving minus one modulo $q$ are precisely $e$ modulo $2e$. This proves the diagonal property.

Apply the diagonal radical argument of [Lee and Wei, v1, Theorem 9](https://arxiv.org/pdf/1411.6712v1#page=5), also used by [Loconte, Mengel and Vergari, v3, Theorems B.4–B.5](https://arxiv.org/pdf/2408.11778v3#page=19). For completeness, adjoining square roots of distinct primes to the rationals allows independent sign changes. Inductively the square-free products of earlier radicals form a basis and are joint eigenvectors of the sign changes with distinct characters. If the next radical lay in this field, each sign change would act on it by a sign since its square is rational. It would be a rational multiple of one earlier product, impossible by prime multiplicities. The quadratic extension therefore doubles the basis and allows both signs, proving the induction.

Change only the sign of $`\sqrt q`$ in the field of all radicands' prime roots. The change fixes every off-diagonal entry and negates every diagonal entry of (2). It preserves rank by the minor test. The difference from the original is nonsingular diagonal, so $`2\,\mathrm{rank}(F)\ge m+1`$. This works for **every** signing and every balanced edge. Compare [Glasser et al., v2, Proposition 5 and proof](https://arxiv.org/pdf/1907.03741v2#page=25) on a different real square-root construction. Here the alternating biases have only linearly many likelihood values and already have the two-output construction (1). The radical technique is prior work. The chosen band of exponents supplies its hypothesis on this case.

## What survives approximation

**Four-bit blocks.** For $`h=4`$ and any $`r\ge1`$, every normalized single real scalar tree of width two has whole-word TV **greater than** $`1/20000`$ from the target. Two real amplitudes still give zero error. This bound is a hand argument with one finite rational certificate.

First consider one block. Each binary tree has a two-against-two edge. Each side with odds $a,b$ in site order, where each is two or four, has pairs of unnormalized conditional weights

```math
 (ab,1),\ (b,a),\ (1,ab)
```

at $00,10,11$ respectively. Pair a row and column by dot product and divide by $`2\cdot 3^2 5^2=450`$ to obtain probability. Let $B$ be the three-by-three root matrix signed to match the proposal, with arbitrary signs at zeros. The [certificate](receiver.py) bounds $`|\det B|\gt7/10000`$ for all three splits and all signs. Flip rows and columns so the first row and column have positive signs, leaving sixteen patterns per split. For numerator $n$ bracket the positive root by the integer floor of $`10^{20}\sqrt{n/450}`$ and its successor, divided by $`10^{20}`$. The code evaluates all six determinant products by integer interval arithmetic. The lower bounds rounded down in units of $`10^{-7}`$ are 7974, 7582 and 8879.

The first two singular values have product at most $`1/2`$ by squared Frobenius norm at most one. The smallest singular value therefore exceeds $`14/10000`$. The candidate submatrix has rank at most two, so applying their difference to a candidate right null unit vector lower-bounds the Frobenius error by this same number. Every target root is at least $`\sqrt{16/450}\gt1/6`$. Factoring differences of squares, with signs aligned and entrywise one-norm dominating Frobenius norm, gives block TV greater than $`7/60000`$.

Now condition on all other blocks. Every present fiber is a normalized scalar tree after fixing leaves. Assign a point mass on missing fibers. Writing $P,Q$ for target and proposal and $Z$ for these other blocks, the triangle inequality through the law with marginal $`P_Z`$ and conditionals $`Q(\cdot\mid Z)`$ gives

```math
 \mathbb E_{P_Z}\mathrm{TV}\big(P(\cdot\mid Z),Q(\cdot\mid Z)\big)
 \le \mathrm{TV}(P,Q)+\mathrm{TV}(P_Z,Q_Z)\le2\mathrm{TV}(P,Q).
```

This proves the asserted gap. It does not give decay of scalar overlap under repetition. A marginal with two real output coordinates already fits the block exactly, so the rooted hypothesis of [amplification](amplification.md) fails here.

**Long blocks.** The exact lower bound grows with $h$, yet a single real amplitude of width two per block can work well at fixed positive error. Use $`u+v`$ and normalize. Its squared law adds a nonnegative cross term of mass

```math
 b_h=\sum_x\sqrt{p_0(x)p_1(x)}
 =\left(\frac{2\sqrt2}{3}\right)^{\lceil h/2\rceil}
 \left(\frac45\right)^{\lfloor h/2\rfloor}.
```

After normalization and independent repetition, the exact target is a mixture component of weight $`(1+b_h)^{-r}`$. Thus whole-word TV is at most $`1-(1+b_h)^{-r}\le r b_h`$. In particular sufficiently long logarithmic blocks overcome the one-real-output restriction at fixed error.

## Status

Run `python3.13 -B receiver.py` in this folder. It checks 9,344 words with exact quadratic arithmetic, the two-tag cancellation, all 48 determinant intervals, and 31,744 off-diagonal offsets at lengths 64 through 1,024. The determinant enumeration is used only for the stated positive-error constant. The asymptotic proof and tag application are by hand. The Lee–Wei v1 comparison and the citation to the sum of squares paper were checked in the academic index and the primary texts. Literature priority is unresolved. This is a test of the specific prediction on a new family of sequential laws. It supplies no converse for arbitrary transported vectors, and no general cross-model composition theorem.
