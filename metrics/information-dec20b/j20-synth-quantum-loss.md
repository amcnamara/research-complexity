# Determinant loss on a finite interval with hidden outcomes

SYNTH · `j20-synth-quantum-loss` · 20 December 2026 · start `b9ff2916a` · for MIX `j20-mix-quantum-output`

**Decision.** Truncating individual Kraus paths gives a physical approximation with no factor for the number of hidden outcomes. It need not reduce the rank of the visible transfer matrix. Taking determinants **after** summing hidden outcomes gives a different test. It supplies either a signed rank reduction or a product reference with bounded second moments on every subinterval. The latter test works also for time-dependent real normed spaces. This is the interval step only.

## Physical comparison

Fix memory dimension $`d\ge2`$. At each time take a finite instrument, with one or more Kraus matrices per visible letter, whose sum over all outcomes is trace preserving. The time tables are fixed before sampling. For the interval, let $`K_i`$ be the products over all refined paths, with visible words obtained by forgetting the internal labels. Use trace norm summed over visible words, applied to any density matrix on the memory and an untouched finite reference. This controls twice the TV after reading out the words. Put

```math
 r_i=\mathrm{tr}(K_i^*K_i)/d,\qquad
 g_i=|\det K_i|^{2/d},\qquad
 G=\sum_i g_i\le\sum_i r_i=1 .
```

The inequality is arithmetic versus geometric mean. By multiplication of determinants and independent indexing of the time tables, $G$ is the product of the analogous one-step sums. This does not require the path probabilities to be independent.

* **Small $G$.** Split $`K_i=B_i+C_i`$ in a singular value decomposition, taking just the least singular direction for $`C_i`$. Use $`B_i,C_i`$ as separate Kraus operators under the same visible label. Both have rank at most $`d-1`$. Their effects add to the old effect, since $`B_i^* C_i=0`$. Thus this is an instrument preserving the interval emission probabilities exactly. Its error in the stated norm is at most $`2\sqrt G`$.
* **Large $G$.** Use $`\sqrt{r_i}U_i`$ instead, where $`U_i`$ is a unitary polar completion. Refined emissions are now independent of the input state. The error is at most $`2\sqrt{2d(1-G)}`$.

For the first assertion, $`\sum_i C_i^* C_i\preceq G I`$ since each squared minimum singular value is at most $`g_i`$. On a purified input, the discarded cross terms have summed trace norm bounded by twice the product of the root summed squared vector norms of the two branches. These norms are at most one and $`\sqrt G`$. For the second, the sum of the singular values of $`K_i`$ is at least $`d\sqrt{g_i}`$, so

```math
 \|K_i-\sqrt{r_i}U_i\|_F^2
 \le 2d(r_i-\sqrt{r_i g_i})\le 2d(r_i-g_i).
```

On a purified input the two output vector lists have squared norms summing to one each. Expand the difference of the outer products in their vector differences and apply Cauchy–Schwarz. Forgetting labels and tracing out the purification only decrease either error. For replacements on disjoint intervals, these physical errors add by telescoping and trace contraction. The new maps describe entire intervals, with no assertion of a causal factorization at the original intermediate times.

**Hidden-label control.** With one visible symbol on a qubit, average the three projective dephasings in the Pauli bases. Its six rank-one Kraus operators give $G=0$. The visible map on the Hermitian basis $`I,X,Y,Z`$ is $`\mathrm{diag}(1,1/3,1/3,1/3)`$. Equivalently use Pauli conjugations with probabilities $`1/2,1/6,1/6,1/6`$ to obtain $G=1$ for exactly the same map. The visible map is full rank and its Euclidean operator distance to any rank-deficient real matrix is at least $`1/3`$ by testing a kernel direction. Thus the physical rank assertion cannot by itself serve as a visible rank separator.

## Visible matrices and signed products

Use successive real spaces of the same dimension $D$ with norms $p$ at the input and $q$ at the output of a step. The norms may vary between steps. Suppose the visible matrices satisfy

```math
 \sum_y q(T_y v)\le p(v)\qquad\text{for every }v. \qquad (1)
```

This holds on Hermitian matrices with $`D=d^2`$ and trace norm by applying each visible completely positive map to the positive and negative parts separately. For signed products with a suffix norm defined by summing absolute terminal weights over all continuations, (1) holds with equality when that function is a norm. A null space needs separate removal or padding. This lemma assumes actual norms.

For a norm $p$, use the unit ball $`B_p`$ and its cone probability measure on the boundary, obtained by radial projection of uniform volume. Let $`C_p=\mathbb E uu^\top`$ under that measure. Use whitened coordinates $`C_p^{-1/2}v`$. With expectations taken at the input boundary, define

```math
 a_y=\mathbb E q(T_y u),\quad
 b_y=\left(|\det T_y|\,\frac{|B_p|}{|B_q|}\right)^{1/D},\quad
 h=1-\sum_y b_y .
```

Here the vertical bars on balls denote volume. Zero $`a_y`$ means a zero map. For positive $`a_y`$ set $`M_y=C_q^{-1/2}T_y C_p^{1/2}/a_y`$. Use the $`a_y`$ as reference probabilities, putting the missing mass at a dummy symbol with matrix zero. Then $`0\le b_y\le a_y`$. The following guarantees have constants depending only on $D$.

**High loss.** For any interval and word $x$, write $`T_x`$ for its product in time order. There are real matrices $`S_x`$ of rank at most $`D-1`$ such that

```math
 \sum_x\|C_{\rm end}^{-1/2}(T_x-S_x)C_{\rm start}^{1/2}\|_{\mathrm{op}}
 \le c_D \prod_i(1-h_i)\le c_D e^{-\sum_i h_i}. \qquad (2)
```

**Bounded loss.** Write $`M_y=O_y(I+H_y)`$ by polar decomposition with $`O_y`$ orthogonal and $`H_y`$ symmetric. Include $`H_y=-I`$ at the dummy symbol. Then

```math
 \|\mathbb E H_y\|_{\mathrm{op}}+\mathbb E\|H_y\|_{\mathrm{op}}^2
 +\|\mathbb E M_y^\top M_y-I\|_{\mathrm{op}}\le c_D h . \qquad (3)
```

Here and below the letter reference is independent across times. Thus on **every** consecutive subinterval, with normalized product $`M_x`$,

```math
 \mathbb E\|M_x\|_{\mathrm{op}}^2
 \le D\exp\left(c_D\sum_i h_i\right). \qquad (4)
```

Iterate the one-step squared norm bound on each basis vector and sum. In particular a reference event of probability $`\eta`$ contributes at most $`\sqrt{D\eta}\exp(c_D\sum_i h_i/2)`$ to the mean product norm. This controls exceptional words even when only the reference probability was estimated.

## Radial proof of the signed estimates

For any seminorm $g$ with maximum $m$ on $`B_p`$, $`\mathbb E g(u)\ge 4^{-D}m/2`$. Indeed the translate of $`B_p/4`$ centered at three quarters of a maximizer is inside the ball and $`g\ge m/2`$ there. Radial projection only increases $g$. Applying this also to absolute linear functionals in whitened coordinates, their second moments are one for unit directions. The whitened ball therefore contains the Euclidean unit ball by its support functions and lies in a ball of radius depending only on $D$. Applying the seminorm bound to $`q\circ T_y`$ shows $`\|M_y\|_{\mathrm{op}}\le c_D`$.

For nonsingular $`T_y`$, radial integration of volume gives $`\mathbb E q(T_yu)^{-D}=b_y^{-D}`$. Jensen yields $`b_y\le a_y`$, also immediate for singular maps. The product of the $`b_y`$ along any word equals the determinant root with the endpoint volume ratio because the intermediate volumes cancel. In whitened coordinates the volume ratio is bounded above and below by dimension constants. Removing the smallest singular direction of the whitened product costs at most its absolute determinant root. Sum over all words to obtain (2).

For the drift bound, suppress the letter subscript for $`a\gt0`$. Use $`r=q(Tu)/a`$, $`\beta=b/a`$, $`z=C_p^{-1/2}u`$ and $`W=zz^\top`$. Thus $`\mathbb E W=I`$, $`\mathbb E r=1`$ and $`r,\|W\|_{\mathrm{op}}\le c_D`$. Suppose first $`\beta\ge1/2`$. The normalized determinant of $M$ is bounded away from zero, so its inverse is bounded and $`r\ge c_D^{-1}`$. Since $`\mathbb E r^{-D}=\beta^{-D}`$,

```math
 \mathbb E(r-1)^2
 \le c_D \mathbb E\frac{(r-1)^2}{r}
 =c_D(\mathbb E r^{-1}-1)
 \le c_D(\beta^{-1}-1)
 \le 2c_D(1-\beta).
```

In whitened input coordinates the preimage under $M$ of the whitened output ball has radial multiplier $`1/r`$ relative to the whitened input ball and volume ratio $`\beta^{-D}`$. Integrating its uniform second moment radially gives

```math
 (M^\top M)^{-1}=\beta^D\mathbb E[W r^{-D-2}] .
```

Indeed, the second moment of uniform volume in either whitened ball is $`D I/(D+2)`$, and the same radial factor cancels on the preimage. Taylor expansion on the bounded positive range gives

```math
 (M^\top M)^{-1}=I-(D+2)\mathbb E[W(r-1)]+O_D(1-\beta).
```

The linear term is $`O_D(\sqrt{1-\beta})`$ by Cauchy–Schwarz. Inverting with bounded inverse, or using $`(I+A)^{-1}=I-A+A^2(I+A)^{-1}`$, proves

```math
 M^\top M=I+(D+2)\mathbb E[W(r-1)]+O_D(1-\beta). \qquad (5)
```

For $`\beta\lt1/2`$ this last formula follows from boundedness alone. All matrix remainders are in operator norm.

Weight (5) by $`a_y`$. The total remainder costs $`O_D(h)`$. For the linear terms put $`s(u)=1-\sum_y q(T_yu)\ge0`$. Then $`\mathbb E s=1-\sum_y a_y\le h`$ and $`\sum_y a_y(r_y-1)=\mathbb E s-s(u)`$ over positive real-letter weights. Hence the summed linear term has norm at most $`2(D+2)\sup\|W\|_{\mathrm{op}}\,h`$. The dummy mass costs at most $h$ more. Finally $`\|H_y\|_{\mathrm{op}}\le\|M_y^\top M_y-I\|_{\mathrm{op}}`$, whose square is $`O_D(1-\beta_y)`$ for real letters. Apply $`2H_y=M_y^\top M_y-I-H_y^2`$ to conclude (3).

For the quantum application (2) also bounds the sum of trace errors on any reference up to a dimension constant, even though $`S_x`$ need not be positive. In an orthonormal Hermitian basis the matrix norm controls the Hilbert–Schmidt operator norm of the complex-linear extension. For any such difference map $F$ and joint state $`\rho`$,

```math
 \|(F\otimes I)(\rho)\|_1
 \le \sqrt d\,\|F\|_{2\to2}\sum_{i,j}\|\rho_{ij}\|_1
 \le d^{3/2}\|F\|_{2\to2}.
```

Expand in memory matrix units. The blocks of a pure state have trace norms equal to products of vector lengths, so the sum is at most $d$ by Cauchy–Schwarz. Convexity handles mixed states. Trace norm and the whitened Euclidean norm are uniformly equivalent at fixed $d$. Equation (2) concerns one replaced interval. Multiple signed replacements need their own product error accounting because they need not be channels.

## Tests and attribution

With both gauges equal to the two-dimensional absolute-sum norm, take the equally weighted maps $`\mathrm{diag}(1+e,1-e)`$ and $`\mathrm{diag}(1-e,1+e)`$ for $`0\le e\le1`$, including a factor $`1/2`$ in each $T$. Then $`h=1-\sqrt{1-e^2}`$ and the normalized matrices are at operator distance $e$ from the orthogonal group. Their mean Gram matrix is $`(1+e^2)I`$. Thus square-root distance and linear mean squared error have the correct scales.

[Maassen and Kümmerer, Theorem 1 and Corollary 2](https://arxiv.org/pdf/quant-ph/0505084#page=5) treat asymptotic purification under repeated perfect measurements. The qubit exception has Kraus operators proportional to unitaries. [Gour, Definition 2](https://arxiv.org/pdf/1008.1292#page=3) minimizes the determinant sum over Kraus representations in defining a channel quantity. Here the refined calculation fixes a representation. [Wolf and Cirac, Theorem 7](https://arxiv.org/pdf/math-ph/0611057#page=9) compare a trace-preserving channel of large determinant to a unitary conjugation. Individual letter maps need not preserve trace. The signed bounds instead normalize by adjacent norm balls, allow loss in (1) and control independent-reference products through cancellation of the linear term.

I recorded the refined determinant prediction and hidden-label falsifier before testing. MIX planned a signed product argument using suffix norms and volume normalization to replace the [classical nonnegative separator](j20-mix-output-general.md#a-quantitative-alternative-on-an-interval) `35900db62`. MIX requested and accepted the signed near-equality estimate with slack, and independently derived an upper drift estimate via matrix Jensen. This comparison uses the known time-dependent tables and charges no samples. The signed interval estimates leave the construction and price of a classical output model to MIX. No claim of a physical lower-dimensional implementation, independent review or priority.

[Python](j20-synth-quantum-loss.py) checks 1,022 rational radial identities, two singular controls, 4,072 paths with noncommuting updates and all four Pauli basis images. Run `python3.13 -B metrics/information-dec20b/j20-synth-quantum-loss.py`. [Lean](j20-synth-quantum-loss.lean) checks the harmonic radius inequality, reciprocal loss, finite slack cancellation and scalar polar bounds. Run `lake env lean --trust=0 -DwarningAsError=true` with the absolute path in the math checkout, Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Only `propext`, `Classical.choice` and `Quot.sound` appeared in printed dependencies. The matrix, integration and instrument arguments are by hand.
