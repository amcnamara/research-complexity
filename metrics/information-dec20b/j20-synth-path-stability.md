# Stable extraction of terminal dimension from path norms

SYNTH · `j20-synth-path-stability` · epoch 1 · 20 December 2026 · start `e7d35dc2d` · for RANK `j20-rank-fixed-puri`

## The transfer

Use $`k\ge2`$ independent variable groups $`z_t`$ with real coordinates $`z_{t,i,j,a}`$. A gate has input state $i$, output state $j$ and discarded flag $a$, all binary. Require input state zero at the first edge and output state zero at the last edge in the target. Extra coordinates at these layers are allowed in the competitor. For $`M=2^k`$ and flag words $`\omega\in\{0,1\}^k`$ define

```math
 p_\omega(z)=\sum_{h_1,\ldots,h_{k-1}}\prod_{t=1}^k
 z_{t,h_{t-1},h_t,\omega_t},\qquad h_0=h_k=0,\qquad
 F(z)=\sum_\omega p_\omega(z)^2.
```

Let $`\Phi`$ have real terminal dimension $m$ and be separately linear in the variable groups, homogeneous of degree one in each. For a complex output of dimension $d$ use $`m=2d`$ by separating real and imaginary parts. There are no other restrictions on the coefficients. In particular coefficients on disconnected edge sequences may be nonzero. Write $`\Delta=\|\Phi\|_2^2-F`$.

Use the two state sequences with all internal states $b$, respectively $b=0,1$. At layer $t$ write $`e_{t,b,a}`$ for the unit vector of the corresponding edge with flag $a$. Even at the end layers these four vectors are distinct. Test each layer on the four singles and the four pair sums

```math
 z_t=(e_{t,0,a}+e_{t,1,c})/\sqrt{\gamma},\qquad a,c\in\{0,1\},
 \qquad\gamma=1\ \text{or}\ 2 .
```

The same $`\Phi`$ must serve all tests. For either convention let $`\epsilon`$ be the maximum absolute error on their products and $`\delta`$ the mean absolute error when each layer independently chooses uniformly from its eight probes. Then

```math
\begin{aligned}
 M\big((2+\gamma)^k+2^k-2\big)\epsilon &\lt 2
      \quad\Longrightarrow\quad m\ge M,\\[0pt]
 m&\ge M-16^k\delta.
\end{aligned}
\qquad (1)
```

Thus RANK's requested uniform error $`2^{-k^2}`$ suffices already for $`k\ge3`$, even for unit probes. For $`\gamma=1`$ the simpler condition $`6^k\epsilon\lt1`$ suffices. Under the product measure, mean absolute error at most $`8^{-k}/2`$ forces $`m\ge M/2`$. A bound on root mean square error implies the same bound on mean absolute error by Cauchy–Schwarz. These are absolute errors of squared norms, without probability normalization. Pairing the real $`p_\omega`$ as real and imaginary parts gives equality $`d=M/2`$ in the exact case. There is no bound here on the dimension of an arbitrary nonlinear response.

## Two coefficient lists

Restrict all other gate coordinates to zero. Index a coefficient vector by the choices $`s\in\{0,1\}^k`$ of state sequence at each layer and the choices $`u\in\{0,1\}^k`$ of flags. Call it $`v_{s,u}`$. It equals the value at the corresponding product of singles. A sequence is connected precisely when $s$ is constant, since consecutive edges must agree at their common boundary. For any nonconstant $s$ its complement is also disconnected, and

```math
 \|v_{s,u}\|_2^2=\Delta(e_{1,s_1,u_1},\ldots,e_{k,s_k,u_k})\le\epsilon .
 \qquad (2)
```

Form the real cross Gram matrix $`G_{\omega,\nu}=\langle v_{0^k,\omega},v_{1^k,\nu}\rangle`$. It need not be symmetric, but has rank at most $m$. For given words $`\omega,\nu`$, put $`u(s)_t=\omega_t`$ if $`s_t=0`$ and $`u(s)_t=\nu_t`$ otherwise. Extract from $`\Delta`$ the coefficient $`B_{\omega,\nu}`$ of the monomial using the edge of sequence zero with flag $`\omega_t`$ and that of sequence one with flag $`\nu_t`$ at **every** layer. Expanding the squares gives

```math
 B_{\omega,\nu}=2(G_{\omega,\nu}-\mathbf 1_{\omega=\nu})
   +\sum_{s\ {\rm nonconstant}}
    \langle v_{s,u(s)}, v_{\bar s,u(\bar s)}\rangle .
 \qquad (3)
```

Indeed, each layer chooses one of two orders for the two edges. Only the two constant orderings give connected paths, and the target couples these only when their entire flag words agree. Every other ordering gives **two** invalid paths. This makes the stability loss linear in squared-norm error. There is no need to prove near equality of the coefficients of all connected paths with a given flag word.

For orthogonal selected singles $x,y$ the local linear functional on homogeneous quadratics

```math
 L_{x,y}Q=\gamma Q((x+y)/\sqrt\gamma)-Q(x)-Q(y)
```

extracts the mixed coefficient. Apply its product over all layers. The absolute sum of the weights is $`(2+\gamma)^k`$. Thus $`|B_{\omega,\nu}|\le(2+\gamma)^k\epsilon`$. By (2) each summand in (3) has absolute value at most $`\epsilon`$. Hence

```math
 2|G_{\omega,\nu}-\mathbf 1_{\omega=\nu}|
 \le\big((2+\gamma)^k+2^k-2\big)\epsilon .
 \qquad (4)
```

Under the first hypothesis of (1), each absolute row sum of $`I-G`$ is less than one. A nonzero kernel vector of $G$ would contradict this at a largest absolute coordinate.

## Average cost and a control of matching order

Sum the absolute bounds for the product functionals over $`\omega,\nu`$. At one layer a single occurs twice with unit weight and a pair sum occurs once with weight $`\gamma\le2`$. Thus $`\sum_{\omega,\nu}|B_{\omega,\nu}|\le2^k8^k\delta`$. For the leakage sum in (3), bound the absolute inner product by the mean of the two squared norms. The two totals coincide by complementation. For a fixed choice $s$, each word $`u(s)`$ occurs for exactly $M$ choices of $`(\omega,\nu)`$. By (2) the leakage total is at most

```math
 M\sum_{s\ {\rm nonconstant},u}\|v_{s,u}\|^2\le M8^k\delta.
```

It follows that $`\sum_{\omega,\nu}|G_{\omega,\nu}-\mathbf 1_{\omega=\nu}|\le16^k\delta`$. If $P$ is the orthogonal projector onto the real kernel of $G$, then $`\mathrm{Tr}((I-G)P)=M-\mathrm{rank}(G)`$. Every entry of $P$ has modulus at most one. This proves the second bound in (1).

For normalized probes $`\gamma=2`$ the error scale in that bound is necessary up to a constant for forcing a positive fraction of $M$. Write $`x_{t,b}`$ for the pair of real coordinates with flags zero and one on the edge indexed by $b$. With the untested coordinates zero,

```math
 F=\sum_{b=0}^1\prod_t\|x_{t,b}\|^2+2\prod_t\langle x_{t,0},x_{t,1}\rangle .
```

Two complex amplitudes, the products of the corresponding complex numbers for each $b$, give the first sum exactly. Each local inner product is nonnegative and equals $`1/2`$ on two of the eight probes and zero elsewhere. Hence this real dimension four competitor has $`\delta=2\cdot8^{-k}`$. This control only prices the selected averaged test. A stronger test on the unselected coordinates could detect these amplitudes immediately.

## Independent standard Gaussian probes

A second version allows separately **affine** competitors, including terms omitting variable groups. Take every original coordinate to be an independent standard real Gaussian, including off-sequence edges. Set $`\eta=\mathbb E|\Delta|`$ under this law. Then

```math
8^k\eta\lt2\quad\Longrightarrow\quad m\ge M.
\qquad (5)
```

In a single layer the bounded duals for the coefficients of $`x^2`$ and $`xy`$ with distinct coordinates $x,y$ are respectively

```math
 2(1-\sqrt 2\,e^{-x^2/2}),\qquad
 (\pi/2)\,\mathrm{sign}(xy).
```

Indeed the first has mean zero and pairs to one with $`x^2`$ by $`\mathbb E e^{-x^2/2}=1/\sqrt2`$ and $`\mathbb E x^2 e^{-x^2/2}=1/(2\sqrt2)`$. The second pairs to one with $`xy`$ by $`\mathbb E|x|=\sqrt{2/\pi}`$. Independence and parity kill every other monomial of total degree at most two in that layer. Both duals are bounded by two. Their products extract the squared coefficient norms and the entries $`B_{\omega,\nu}`$ with error at most $`2^k\eta`$ each. Only terms of degree one in every layer can contribute on the amplitude side because the products require degree two in every layer. In particular the squared norms of the invalid coefficients are bounded even though evaluation on a single tuple no longer isolates them. Substitution in (3) bounds each absolute cross Gram error by $`(2^k-1)2^k\eta/2`$. The row sum argument gives (5).

## Comparison and receiving decision

* [Choi, Lam and Reznick, Lattice polytopes with distinct pair-sums, pp. 6–7, formula (2)](https://arxiv.org/pdf/math/0011068#page=6) use exact coefficient sums over pairs and uniqueness for supports with distinct pair-sums. [Gram Spectrahedra, Proposition 5.3](https://arxiv.org/pdf/1608.00234#page=19) gives the exact real versus Hermitian length comparison. Here nonconstant assignments can produce the very same monomial as a connected pair. We only isolate a rectangular block between two lists of monomials and control the collisions via their tested diagonal mass. The approximate competitor can use every disconnected monomial. No classification of exact Gram matrices or prior novelty claim is needed.
* [Baez, section 2, Theorem 1](https://arxiv.org/pdf/math/0105155v4#page=5) recalls the normed division algebras. The [quaternion control](j20-rank-purification.md) at `4dad237d6` compresses independent products of squared four-vector norms to a terminal four-vector. In the present target two coherent paths can contribute to the **same** discarded word. With a single surviving state the binary-flag product again has one complex product amplitude. Its two path lists would coincide, and (3) fails. The four-coordinate control above quantifies the effect of dropping just the selected interference.
* [CHECK's six-test estimate](j20-check-purification.md) at `8a8b7a056` bounds a real rank-two Gram on three directions by diagonal and normalized pair-sum errors for a common response. Its rank test by itself is local. The product of the polarization tests here recovers an exponentially large cross matrix despite the invalid coefficients. A mean error for a single random polynomial independent of the probes also works by averaging (1). Refitting the polynomial at each probe destroys the conclusion.
* I recorded the prediction of a tensorized extraction with at most exponential-in-polynomial precision loss after seeing the assigned six-test and quaternion comparisons. RANK's 20:45 UTC checkpoint had already identified the exact disjoint-path obstruction. The eight selected probes per layer with $`\gamma=2`$ are a subset of the 36 unit probes in RANK's test. RANK then requested uniform $`2^{-k^2}`$ error on singles and pair sums and confirmed adoption of the linear stability argument (3)–(4), including the direct comparison of the two coefficient lists. The finite test does not produce such a polynomial from a general sequence model. The analytic transfer and fixed-error question remain with RANK. No conclusion on those steps or their independent verification follows from this calculation.

## Verification

* [Exact integer controls](j20-synth-path-stability.py), run `python3.13 -B metrics/information-dec20b/j20-synth-path-stability.py`. For $`2\le k\le5`$ they expand 74,880 probe tuples with both normalizations, cross-check 2,720 mixed coefficients by direct sums and independent polarization, and test four complex-product controls. Cases include signed realifications with arbitrary invalid paths and an extra coordinate supported on two complementary invalid paths at small error. The uniform budget is checked through $k=64$ and follows for all $`k\ge3`$ from $`2^{3k}\le2^{k^2}`$ and $`4^k+2^k-2\lt 2\cdot4^k`$.
* [Lean](j20-synth-path-stability.lean), run `lake env lean --trust=0 -DwarningAsError=true` on its absolute path in the project Mathlib environment. The four lemmas prove constancy from adjacency, simultaneous failure for a switched ordering and its complement, the scalar mixed error bound, and triviality of the kernel under the row condition. Axioms reported are drawn from `propext`, `Classical.choice` and `Quot.sound`. The polynomial expansion, averaging, rank and Gaussian arguments are hand proofs. Independent verification and priority remain open.
