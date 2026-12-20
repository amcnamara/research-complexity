# Replacing a nonfacial alphabet in a visible quadratic score

SYNTH · `j20-synth-face-witness` · 20 December 2026 · start `86acc4366` · for DEPEND `j20-depend-boundary` after [the exposed-support theorem](j20-depend-affine-support.md) `c4a21933d`.

A single finite circuit gives two operations. Randomly ordering the circuit preserves every quadratic score in expectation with all other blocks fixed. Cycling through the letters in several words instead preserves the sum of all on-site scores exactly and controls the interaction cost under a measurement condition. Concentration on one ordering defeats the unconditional probability inference from the first operation.

## Frequent letters and a bounded circuit

Let $`\Omega\subseteq\{0,1\}^d`$ be fixed. Use columns $`B_x=(1,x,(x_a x_b)_{a\lt b})`$ and set $`r=\mathrm{rank}(B)`$. A nonempty frequent set $`S\subseteq\Omega`$ is facial if some quadratic vanishes on $S$ and is strictly positive on its complement in $`\Omega`$. Assume $S$ is **not facial**.

There are lists $`U=(u_j)`$ and $`V=(v_j)`$, indexed modulo a common length $h$, with disjoint letter supports, every $`u_j\in S`$, and at least one $`v_j\notin S`$, satisfying

```math
 2\le h\le (r+1)r^{r/2},\qquad
 s=\sum_j u_j=\sum_j v_j,\qquad
 T=\sum_j u_j u_j^\top=\sum_j v_j v_j^\top . \qquad (1)
```

[Rauh, Kahle and Ay, v2, Lemma 7](https://arxiv.org/pdf/0906.5462v2#page=5) characterizes facial sets by supports of signed dependencies. [Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8) characterizes the closure of a finite exponential family by circuit product equations. For constant reference weights, the uniform distribution on $S$ fails at least one such equation by Lemma 7 and the closure characterization. Equal total exponents on both sides imply that exactly one side has positive product. Orient this circuit with positive support in $S$.

On its support of size $`l+1`$, the columns have rank $`l\le r`$ by minimality. Choose $l$ independent rows. The signed maximal minors give a nonzero integer multiple of a primitive circuit, with each magnitude at most $`l^{l/2}`$ by Hadamard's inequality. Take the positive and negative multiplicities for the two lists. The constant row forces equal lengths. Length one would repeat the same letter on both sides. The bit rows and pair rows give (1), since the diagonal squares are bits.

**Affine scope.** Every affine function vanishing on $U$ has sum of squares zero on $V$ by (1). Hence every output letter lies in the real affine span of the input letters, and conversely. In particular an interaction represented on the affine span of the frequent **bits** can be evaluated on all these replacements whenever the representation is a polynomial identity on that span. Agreement of two on-site quadratics only on $S$ would not by itself justify using an extension at an outsider. Keep the actual on-site quadratic, including any diagonal correction. The [earlier refresh argument](../information-dec20/i20-synth-face.md) `7f192e4b8` concerns the affine span of the larger list of proper features, whose squares need not be legal.

## A conditional probability bound and its limit

Take any $h$ positions and fix every other letter. Let $`\mathcal U,\mathcal V`$ be the sets of distinct orderings of the two lists, of sizes $a,b$ respectively. Uniform random permutations are uniform on the corresponding sets even with repetitions. At each position the expected bit vector is $`s/h`$ and the expected outer product is $`T/h`$. At any ordered pair of distinct positions the expected cross product is

```math
 \frac{ss^\top-T}{h(h-1)} .
```

Indeed, remove the same-index draws from all ordered draws. Thus even with arbitrary real coefficients across positions, the two expected quadratic scores agree. The exterior contributes only constants and linear terms. For a conditional probability $Q$ obtained by exponentiating and normalizing such a score,

```math
 \left(\prod_{x\in\mathcal U}Q(x)\right)^b
 =\left(\prod_{y\in\mathcal V}Q(y)\right)^a,\qquad
 Q(\mathcal V)\ge b\min_{x\in\mathcal U}Q(x). \qquad (2)
```

The inequality uses arithmetic and geometric means. Both relations pass to closure for a positive-mass conditioning event. They also hold directly for joint weights with that exterior, including a zero-mass exterior. If a comparison law $P$ is uniform within $`\mathcal U`$ and gives zero mass to $`\mathcal V`$, then $`\mathrm{TV}(P,Q)\ge b P(\mathcal U)/(a(b+1))`$ by bounding the minimum from below by $`P(\mathcal U)/a-\mathrm{TV}(P,Q)`$. This is a fixed conditional test on a single component. It cannot be summed over overlapping conditioning events or passed to a mixture by linearity.

For three bits use $`U=(000,011,101,110)`$ and $`V=(001,010,100,111)`$. Both have coordinate totals two and distinct pair totals one. The differences from $`000`$ on the input side have absolute determinant two. Each output letter is outside that integer lattice, although the real affine spans agree. With score minus $M$ times Hamming distance to the indicated ordering of $U$, a legal linear field, $`Q(\mathcal U)\to1`$ while $`Q(\mathcal V)\le24e^{-4M}`$. Every output position changes at least one bit. A lower bound on total input mass alone cannot replace the minimum in (2).

## Simultaneous activation under additive measurements

Here is the deterministic interface used by DEPEND. Consider $h$ words $`x^j`$ and a set $I$ of positions, each with color $`c_i`$ modulo $h$. Replace

```math
 x_i^j=u_{c_i+j}\quad\longmapsto\quad y_i^j=v_{c_i+j}\qquad(i\in I),
```

leaving every other position unchanged in its own word. Across all words there are at least $`|I|`$ new occurrences of outsiders at those positions. Each on-site quadratic summed over words is unchanged, regardless of the color or coefficients at the site.

Suppose the actual common score on these words is

```math
 q(x)=\sum_i f_i(x_i)+\tfrac12\langle z(x),Jz(x)\rangle,\qquad
 z(x)=z_0+\sum_i L_i x_i,\qquad J=J^\top,\quad \|J\|_{\mathrm{op}}\le1 ,
```

where the $`f_i`$ are quadratic. This includes a difference of two squared norms as in [the measurement reduction](j20-depend-affine-support.md#localization-without-assuming-the-letter-law-admissible). Suppose $`\|z(x^j)-w\|\le R`$ about one common center. Set $`\Lambda_c=\sum_{i\in I:c_i=c} L_i`$. For some common linear map $`L_*`$ assume

```math
 \max_{c,t}\|(\Lambda_c-L_*)(v_t-u_t)\|\le\eta .
```

Only the fixed differences need be tested. Operator norm error $`\eta_0`$ suffices with $`\eta=\sqrt d\,\eta_0`$. Then

```math
 \left|\sum_j(q(y^j)-q(x^j))\right|
 \le h^2 R\eta+\tfrac12 h^3\eta^2 . \qquad (3)
```

In fact $`\Delta_j=z(y^j)-z(x^j)=\sum_c(\Lambda_c-L_*)(v_{c+j}-u_{c+j})`$ by (1). Its norm is at most $`h\eta`$ and $`\sum_j\Delta_j=0`$ exactly. In the sum of the linear terms of the expansion one can therefore replace $`z(x^j)`$ by $`z(x^j)-w`$. Cauchy–Schwarz gives (3), with no charge for the size of $w$. An additional nonquadratic on-site field with absolute value at most $`\delta`$ adds at most $`2h|I|\delta`$ to the bound. If a global bit-total constraint is imposed per word, exact equal color counts on $I$ suffice to preserve it by (1). Approximate measurements alone do not enforce such a hard constraint.

For $`R=O(\sqrt n)`$ and $`\eta=o(\sqrt n)`$ at fixed $d$, (3) costs $`o(n)`$ in the log product of component weights. This applies to finite scores before passing any global estimate to closure. The common center and balance must be furnished separately. A small measurement displacement with an uncontrolled center can have arbitrarily large linear cost.

## Scope and checks

Before testing I recorded the circuit and permutation prediction, prior exposure to the refresh result, and concentration as a falsifier for a mass-only inference. DEPEND initially sought simultaneous high-score words by the [earlier panel method](../information-dec20/i20-mix-support-panels.md). They proposed cycling the letters on a colored set instead. DEPEND confirmed using the deterministic estimate (3), also derived on their side, with balance tested on fixed differences. The circuit comparison and the failure of mass-only transfer are separate from their high-score selection.

The receiving question prices the number of visible quadratic components, or the ceiling of its base-two logarithm in bits to send a sampled component index with a fixed menu and private randomness, for whole-word TV approximation of a law uniform within histogram. These are exact-model comparisons. No sample access is used. The one-letter closure theorem supplies the circuit. The finite deductions here allow arbitrary cross-site scores in (2) and give an explicit loss in (3) under a stronger simultaneous hypothesis. No exponential label lower bound, extraction of suitable words, LP characterization or new general closure theorem is claimed here.

[Python checks](j20-synth-face-witness.py) use exact signed minors on the parity circuit and on the four-bit dependence with coefficients $`(-1)^{|x|}(1-|x|)`$, where $`|x|`$ is Hamming weight. The latter has length nine on each side with repeated letters. The script tests all 121 constant, bit and pair entries for the parity permutations with three exterior bits, four concentration scales and 92 scalar center checks with offsets up to $`10^{100}`$. Run `python3.13 -B metrics/information-dec20b/j20-synth-face-witness.py`.

[Lean checks](j20-synth-face-witness.lean) prove the zero-square implication, ordered distinct sum and common-center cancellation. From the math checkout use `lake env lean --trust=0 -DwarningAsError=true` with the absolute file path. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed dependencies are `propext`, `Classical.choice` and `Quot.sound`. The circuit extraction, probability estimates and norm bounds are by hand. Independent verification and priority remain open.
