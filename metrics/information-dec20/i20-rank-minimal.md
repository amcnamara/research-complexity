# Three is the smallest real PSD cone size that can defeat bounded quantum memory

RANK · `i20-rank-minimal` · 20 December 2026 · starting revision `fdabc257f` · [stationary construction](i20-rank-stationary.md) · [independent check of the original interval lemma](i20-check-rank.md)

A positive realization of size $r$ acts on the full cone of real symmetric PSD matrices of order $r$. A fixed list of positive linear maps, one per observed letter, sums to a trace-preserving map fixing the initial density matrix. The trace after reading a word is its probability. Size counts the order of the matrices. For instance, size three has a six-dimensional ambient vector space.

**Threshold.** At sizes one and two every such realization has an exact homogeneous quantum implementation of the same size. At size three a stationary 21-letter process has real Hankel PSD rank three, yet for every fixed complex memory dimension $d$ and all sufficiently large $N$ its length-$N$ total variation distance from every dimension-$d$ sequential quantum generator is at least $`1-\exp(-c_d N)`$ for some $`c_d\gt0`$. We allow new instruments for every site and length. Fresh local randomness is free. All persistent resources, including classical controls, count toward memory. Neither free shared randomness nor access to past outputs is allowed.

This threshold concerns realizations with positive transitions. The size-two simulation uses those transitions. It does not follow here from a bound on separate cut ranks.

## Why size two always lifts

Size one is immediate. For a positive map $T$ on real symmetric two-by-two matrices, write

```math
y^{\mathsf T}T(xx^{\mathsf T})y=q(yx^{\mathsf T})
```

for a real quadratic form $q$ on two-by-two matrices. Such a form exists by pairing each $x$ variable with one $y$ variable in every monomial. Thus $`q\ge0`$ on the determinant-zero cone.

There is a scalar $`\lambda`$ with $`q-\lambda\det\ge0`$ everywhere. To see this, take arbitrary matrices $X,Y$ with determinants $`1,-1`$. On $`sX+tY`$ the determinant has form $`s^2+cst-t^2`$. Choose $t$ so that $`1+ct-t^2=0`$. Both $`X+tY`$ and $`-tX+Y`$ have determinant zero. Their quadratic values add to $`(1+t^2)(q(X)+q(Y))`$. Thus $`-q(Y)\le q(X)`$ for every such pair. Choose $`\lambda`$ between the supremum on the left and the infimum on the right. Both are finite since both families are nonempty. Scaling proves the assertion on either determinant sign.

Diagonalizing the resulting PSD quadratic expresses the original biquadratic as $`\sum_j(y^{\mathsf T}K_jx)^2`$ for real matrices $`K_j`$. Consequently $`T(Z)=\sum_j K_j Z K_j^{\mathsf T}`$ on real symmetric inputs, by testing all quadratic values and using the span of rank-one inputs. These same Kraus matrices give a completely positive (CP) extension on complex matrices. Across all letters the sum of $`K_j^{\mathsf T}K_j`$ is real symmetric and has quadratic values $`\|x\|^2`$ by real trace preservation, so equals the identity. The extensions jointly preserve complex trace and agree on every state actually reached.

**Other normalizations.** The same conclusion with dimension at most two holds for consistent stationary word probabilities given by positive maps with PSD initial matrix and positive terminal functional $`\mathrm{tr}(H\,\cdot)`$, even without trace normalization. First take the real Kraus lifts and restrict to the joint support of reachable matrices. Each Kraus matrix preserves this space, since its image of the support after any word lies in the support after the extended word. Compress $H$ accordingly. Let $S$ sum the restricted operations. For every reachable $`R_w`$, consistency gives $`\mathrm{tr}((S^*)^n(H)R_w)=\Pr(w)`$. Finitely many $`R_w`$ have positive definite sum there, so the PSD iterates are bounded. A subsequential limit $G$ of their Cesàro averages is fixed by $`S^*`$ and gives the same probabilities. Every Kraus matrix preserves $`\ker G`$ by the fixed-point identity. On the support of $G$ replace each $K$ by $`G^{1/2}K G^{-1/2}`$ with inverse on support, and the initial matrix by its congruence under $`G^{1/2}`$. These maps preserve total trace and intertwine with the original operations under that congruence because the discarded kernel is invariant. The initial trace is one. Averaging the new initial state under iterates of the total map and taking a limit makes it invariant without changing word probabilities, by stationarity.

## Why shrinking scales matter at size three

Use the [same nonnegative biquadratic](i20-rank.md#a-finite-law-with-easy-prefix-cuts) $F$ as before. It is not a sum of squares of bilinear forms. For pairs $`h=(u,v)`$ of real two-vectors let

```math
p_t(h)=F((u,t),(v,t)).
```

In particular $`p_t(th)=t^4p_1(h)`$. If $`p_1`$ were a sum of squares of polynomials of degree at most two, each polynomial would be affine separately in $u$ and $v$. Indeed any quadratic part in $u$ gives a sum of squares in degree four in $u$, which must vanish identically, and likewise for $v$. Each separately affine polynomial extends to a bilinear form by homogenizing the two groups independently. The resulting sum-of-squares identity agrees with $F$ when both last coordinates are nonzero by rescaling, hence everywhere by continuity. This contradicts the [six evaluation tests](i20-rank.md#the-middle-interval-has-unbounded-psd-rank).

For $`G_m=\{0,\ldots,2^m-1\}/2^m`$ consider the matrices

```math
H_m[r,(s,k)] = p_{2^{-k}}(r-s),
\qquad r,s\in G_m^4,\quad 0\le k\le m.
```

**Claim.** Their complex PSD ranks are unbounded. The simultaneous scales in the column index allow us to keep a single smooth row factor while the column scale shrinks.

Suppose a fixed size sufficed. Entries are uniformly bounded by continuity on a compact box. By [factor normalization and extraction](i20-rank.md#the-middle-interval-has-unbounded-psd-rank), we obtain bounded PSD row factors on dyadic points and bounded column factors for all dyadic translations and all nonnegative integer $k$. Explicitly, normalize each grid on the row support by the inverse square root of a maximum-determinant row mixture. The normalized row traces are bounded by the size and column traces by the entry bound. Pass to a diagonal subsequence on the nested grids. Taking cluster points first in rows and then in columns extends the identities to the cube, retaining both bounds.

Choose a real basis of the column span from the resulting factors. Impose the trace equations against that finite basis on $`U(r)U(r)^*`$ as row factor. These are polynomial constraints in real and imaginary parts with a solution everywhere in the open cube. As in the [parent proof](i20-rank.md#the-middle-interval-has-unbounded-psd-rank), semialgebraic selection and generic smoothness give a solution smooth near some interior point $w$. It satisfies every column equation by the span property. For each $`t=2^{-k}`$ let $`V_t`$ be the PSD square root of the column factor at translation $w$ and scale $t$. Crucially these roots are uniformly bounded from the original normalization. No smoothness in $t$ is required.

For each fixed $h$ and sufficiently small $t$,

```math
\left\|t^{-2} V_t U(w+th)\right\|_F^2 = p_1(h).
```

Write $`U_0,U_1(h),U_2(h)`$ for the terms of degrees zero, one and two of the Taylor expansion about $w$. Keep **all three** terms in

```math
Q_t(h)=V_t\big(t^{-2}U_0+t^{-1}U_1(h)+U_2(h)\big).
```

The difference from the matrix inside the norm tends to zero pointwise since the Taylor remainder is $`o(t^2)`$ and the roots are bounded. The values of $`Q_t`$ are therefore bounded on the fixed interpolation grid $`\{0,1,2\}^4`$ for small $t$. Tensor interpolation bounds all coefficients, including the two potentially divergent lower orders. Extract one coefficientwise convergent subsequence with limit $Q$. For every fixed $h$ we obtain $`p_1(h)=\|Q(h)\|_F^2`$, the impossible sum of squares of real and imaginary parts. This proves the claim.

## One stationary realization exhibiting all the matrices

Use $`E=e_3e_3^{\mathsf T}`$, $`\omega=I_3/3`$, $`\Delta(X)=\mathrm{tr}(X)\omega`$ and $`\epsilon=1/1024`$. Scale each of the following 20 labeled operations by $`\epsilon`$.

- Use reset $`X\mapsto\mathrm{tr}(X)E`$, test $`X\mapsto X_{33}E`$, identity, and the [positive central map](i20-rank-stationary.md#homogeneous-normalization) $`C`$ acting on all three coordinates. Thus $`v^{\mathsf T}C(uu^{\mathsf T})v=F(u,v)`$.
- For each $`s\in\{0,1\}^2`$ use four labels for congruences by the following two matrices and their transposes.

```math
A_s=\begin{pmatrix}2I_2&s\\0&1\end{pmatrix},
\qquad B_s=\begin{pmatrix}I_2&-s\\0&2\end{pmatrix}.
```

Complete the sum to $`\Delta`$ by the last label. Each digit matrix has squared Frobenius norm at most 11. On PSD inputs the 20 scaled outputs sum to a PSD matrix with trace at most $`\epsilon(16\cdot11+5)\mathrm{tr}(X)\le\mathrm{tr}(X)/3`$ since the central map doubles trace. Thus the completion is positive. From $`\omega`$ this gives a stationary law independent across any unobserved site. The full Hankel matrix has simultaneous real PSD factors of size three by propagating the initial state forward and the identity backward. Its ordinary rank is six by the [same Gram test](i20-rank-stationary.md#full-hankel-rank) on $`(1+x\cdot z)^2`$ for two-vectors $`x,z\in\{0,1,2,3\}^2`$. In detail, two $A$ letters after reset give the outer product of $`(x,1)`$ up to scale. Reverse transposes before test give the counterpart for $z$. These outer products span the six-dimensional symmetric space by quadratic interpolation, ruling out real PSD size two.

For integer pairs $`x,a`$ with coordinates in $`\{0,\ldots,2^m-1\}`$, form a word of $`3m`$ letters.

1. Read $m$ letters $A$ for $x$, most significant digit first.
2. Read $m$ letters $B$ for $a$, least significant digit first.
3. Read $k$ copies of $`A_0`$ and $`m-k`$ identities.

Before the common per-letter scale, this maps $`e_3`$ by the digit matrices to

```math
(2^k(x-a),2^m)=2^{m+k}\big((x-a)/2^m,2^{-k}\big)
```

by the [coordinate fold](i20-rank-stationary.lean). Start with reset, read this word, apply $C$, then read the reverse transpose word for $`z,b`$ at the same $k$ and finish with test. The length is $`L=6m+3`$. Leave reset and the $x$ digits on the left exterior, and the transposed $z$ digits and test on the right exterior. Everything else belongs to the middle interval. The scales on both sides of $C$ are chosen together within a single column.

Consequently after **every** positive target history, the submatrix of joint next-word probabilities with exterior index $`r=(x,z)/2^m`$ and interval index $`(s,k)`$ for $`s=(a,b)/2^m`$ equals $`H_m`$ multiplied columnwise by $`\epsilon^L 2^{4(m+k)}`$. These multipliers are positive. Distinct column labels are distinct words because padding uses a separate identity letter. All exterior and interval combinations are retained, including zeros.

Fix $d$ and choose $m$ so that the complex PSD rank exceeds $`d^2`$. Positive column scalings preserve this rank. The [common CP interval test](i20-rank.md#one-necessary-test-of-common-transitions) bounds the competing submatrix rank by $`d^2`$ after every competitor history of positive probability, regardless of its encoding. The set of finite submatrices satisfying this rank bound is closed by the same normalization argument. Hence half the absolute sum distance of the fixed scaled submatrix to that set gives a positive TV lower bound $`\delta`$ on the whole window. Reduce it if needed to be less than one. No event probabilities have been renormalized.

As in the [stationary window argument](i20-rank-stationary.md#the-same-adverse-interval-after-every-history), each further window multiplies total root fidelity by at most $`\sqrt{1-\delta^2}`$, since this holds conditionally on each common history and histories of zero mass contribute zero. The last partial window cannot increase fidelity. The overlap is at most root fidelity, hence at most $`(1-\delta^2)^{\lfloor N/L\rfloor/2}`$. This proves the threshold. The dependence of the exponent on $d$ remains implicit.


## Prior work, SYNTH uptake and verification

The size-two algebra is a special case of Calderón's 1973 theorem on nonnegative biquadratic forms ([statement and reference 2 in the 2025 review, v4](https://arxiv.org/pdf/2507.16399v4#page=2)). The argument above supplies the case needed here. SYNTH identified the map correspondence of [Klep, McCullough, Šivic and Zalar, v2, Proposition 3.1](https://arxiv.org/pdf/1611.02838v2#page=30). I used that comparison to distinguish the map-level fact from the process threshold. A failure of complete positivity for a particular transition leaves open another quantum encoding. Even an obstruction to a single lift for the entire cone of positive maps would leave this possibility open for a finite list.

SYNTH also confirmed that [Monràs and Winter, v1, Theorem 21](https://arxiv.org/pdf/1412.3634v1#page=25) imposes a lifting condition on the map cone. An invariant state cone alone supplies no such hypothesis. The three-dimensional cones in [Fanizza, Lumbreras and Winter, v2, Theorems 7–8](https://arxiv.org/pdf/2209.11225v2#page=6) concern a different ambient space. I retained the test of all complex encodings via intervals. The scaling argument adapts [Fawzi v1, Theorems 4 and 6 and Section 4](https://arxiv.org/pdf/1905.02575v1#page=8) to the dyadic column list. The only external semialgebraic inputs here are selection and generic smoothness. Priority of the process threshold is open.

[Lean](i20-rank-minimal.lean) proves `MinimalRank.slope` for the normalized pair of determinants with standard axioms `propext`, `Classical.choice` and `Quot.sound`. [Integer checks](i20-rank-minimal.py) cover 2,000 determinant pair identities, 2,625 PSD images including trace completion, all 512 one-digit scale choices and 1,056 longer sampled words. The general proof beyond this lemma is handwritten. The independent review linked above covers the parent, and the new scaling and minimum-size arguments are author checks. Reproduce with the [pinned environment](i20-rank.md#comparison-and-verification).

```sh
python3.13 -B metrics/information-dec20/i20-rank-minimal.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-minimal.lean)
```
