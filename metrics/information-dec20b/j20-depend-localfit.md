# Local probability fits can certify exponential mixture cost

DEPEND · Family 442 · j20-depend-localfit · 20 December 2026 · start `478d15366`. Uses [the odd-order argument](j20-depend-odd.md) `aa963e486` and [its independent review](j20-check-odd.md) `e1dcbf525`, plus [the energy extension](j20-depend-energy.md) `0b3f4b620` and [independent energy check](j20-check-energy.md) `ede694c3d`. Author proof. Independent review of this transfer and priority open. No class obligation changes.

## A fixed error tolerance suffices

Fix an integer $`d\ge3`$ and positive constants $`\alpha,b,C,a_0`$, and also $`C_1`$ in the even case. Let $P$ be **any positive law** on $n$ visible bits. Put $`p_j(x_{-j})=P(X_j=1\mid X_{-j}=x_{-j})`$. Assume

```math
\frac1n\sum_j\mathbb E_P|\mathrm{logit}(p_j)|\le C,\qquad \mathrm{logit}(p)=\log\frac p{1-p}. \qquad (1)
```

Let $F$ be a fixed multilinear score of degree at most $d$ on zero-one bits, with coefficients $`T_A`$. It may depend on the dimension and on $P$, and is fixed before the test word is drawn. Suppose

* On $`r\ge\alpha n`$ disjoint $d$-sets $`B_i`$ we have $`|T_{B_i}|\ge b`$.
* If $d$ is even, $`\sum_{|A|=d}T_A^2\le C_1 n`$. If $d$ is odd no such bound is required.

Use the one-probabilities of the fitted law proportional to $`e^F`$, writing $`\sigma(t)=(1+e^{-t})^{-1}`$. Its error is evaluated at **target exteriors**,

```math
e=\frac1n\sum_j\mathbb E_P |p_j-\sigma(\partial_j F)|. \qquad (2)
```

There exist $`\eta,c\gt 0`$ and $`n_0`$, depending only on the fixed parameters, such that for $`n\ge n_0`$ and any mixture $Q$ of $K$ visible Gibbs laws of degree at most $`d-1`$,

```math
e\le\eta,\quad 1-\mathrm{TV}(P,Q)\ge a_0 \quad\Longrightarrow\quad \log K\ge c n. \qquad (3)
```

The competitor's only hidden variable is the component label. We allow all strengths, graphs and cross interactions, and free computation, random sampling and precision. Limits follow by positive approximation with half the overlap. A sufficiently accurate fit in probability at a random site suffices since absolute errors are bounded by one. No closeness between the two full laws is assumed or implied. This is a population criterion, without a sample bound for learning the fit.

It suffices to exclude a sequence with $`n\to\infty`$, $`e\to0`$, overlap at least $`a_0`$ and $`\log K=o(n)`$. If (3) fails, choose successively larger violating instances with both candidate constants $`\eta,c`$ tending to zero.

## From a random bit to its whole matched row

For a uniform matched block $i$ and any fixed position $k$ inside it, $`j=B_i(k)`$ has expected absolute true logit at most $`C/\alpha`$ and expected conditional error at most $`e/\alpha`$. For this random bit let $`q_j=\sigma(\partial_j F)`$. On $`p_j\in[\delta,1-\delta]`$ and $`|q_j-p_j|\le u\le\delta/2`$,

```math
\left|\frac{q_j(1-p_j)}{p_j(1-q_j)}-1\right|\le\frac{2u}{\delta^2}. \qquad (4)
```

Choose $`\delta`$ small to exclude arbitrarily little mass by (1). At fixed $`\delta`$ the conditional error goes to zero in probability by (2). Taking logs near one shows that the fitted and actual logits differ by $`o_{\Pr}(1)`$. This use of probabilities does not require a moment bound on the fitted logits.

We need this accuracy also at the exteriors encountered in changing the block letter. For each fixed starting letter and target letter, choose a path of at most $d$ single flips. If all earlier actual absolute logits were below chosen thresholds with sum $D$, the probability of a starting word is at most $`e^D`$ times that of its intermediate word. At a fixed index and start the map there is injective. Thus the probability at the start of a first excessive absolute logit above $L$ at the next step is at most $`e^D C/(\alpha L)`$, averaging over the query. Choose thresholds successively to make their total loss arbitrarily small. With these thresholds fixed the same transfer bounds the probability of a first large prediction error in logits by a fixed multiple of a vanishing probability. There are only finitely many paths and starts to sum over. This gives, for a true word $X$ and an independent uniform matched index,

```math
\Delta_i(X)=\max_t\left| \log\frac{P(X^{i:t})}{P(X^{i:0})} -\left(F(X^{i:t})-F(X^{i:0})\right) \right|\longrightarrow0\quad\text{in probability}. \qquad (5)
```

Here $`X^{i:t}`$ sets the entire block to $t$. To compare arbitrary endpoints one may subtract two comparisons made from the actual starting letter. All actual row log ratios are also tight. We need neither the largest error over all sites simultaneously nor small mean absolute logit error.

## Keep the errors in the high entropy section

Apply [the section selection of the odd proof](j20-depend-odd.md#a-high-entropy-section), adding the nonnegative loss $`\min(1,\Delta_i)`$ averaged over free indices. The proof up to uniform activation makes no use of the polynomial structure of the true law.

1. Always pin outside the matching and leave a uniform subset of $m$ blocks free. The harmonic entropy identity gives $`m=o(n)`$ dominating $`1+\log K`$ by a diverging factor with expected total correlation $`o(m)`$. For each mask, sampling the pins and then a true completion restores the true word. Averaging also over masks, the new loss has mean $`o(1)`$ by (5).
2. Sample pins from the normalized common part $`\min(P,Q)/(1-\mathrm{TV}(P,Q))`$. This increases the expected conditional loss under true completions by at most $`1/a_0`$. The conditional rows on free blocks are the original rows at the pinned exterior. Thus Markov selection can impose this loss bound together with $`O(m)`$ summed expected true absolute logits, $`o(m)`$ true total correlation, and $`o(m)`$ divergences of the common conditional law to the product of true block marginals and to the conditioned rival. The last two follow by the binary splitting and domination bounds of the parent. In the even case also retain $`o(m)`$ summed squared crossing coefficients at degree $d$ of **the fitted score**, since each surviving crossing term needs two particular blocks, with probability at most $`m(m-1)/(r(r-1))`$.
3. The two divergences and the [product comparison](../information-dec20/i20-mix-order.md#product-lemma) yield a fixed positive fraction of letters with common marginal floor $s$ and marginal log contrast $`o(1)`$, using the mean logit bound for the floor. At each of these letters activate with probability $`s/u_i(t)`$ at value $t$, where $`u_i`$ is its marginal. As in the parent keep a fixed linear number $N$ of active letters, conditioning on success, the mask and unused letters. This has probability of success tending to one by true total correlation $`o(m)`$ and the exponentially small reference failure. Conditional on the environment the true free law $`p_Z`$ is positive and has entropy deficit $`o(N)`$ from independent uniform letters in mean. Row log ratios at a random kept index are tight since the acceptance correction has bounded log ratios and the retained fraction is positive.
4. Correct the restricted fitted score by subtracting $`\sum_i\log u_i(X_i)`$ on the kept letters. Exactly the same correction applies to the true log density up to normalization. Hence the discrepancies (5) are unchanged on kept letters. Their mean capped loss increases by at most the inverse retained fraction divided by the probability of success. The corrected fitted score has internal top coefficients $`T_i^*`$ with magnitude at least $`b/2`$ eventually and in the even case crossing energy still $`o(N)`$.

## Use the true likelihood and the fitted polynomial separately

Let $`f_t`$ be the corrected **fitted** row log ratio of $t$ to zero, and put $`f'_S=\sum_{t\subseteq S}(-1)^{|S|-|t|} f_t`$ in subset notation. All these fields are tight by (5) and the previous step. Thus they represent the corresponding true fields modulo vanishing absolute error in probability. For proper nonempty $S$, $`f'_S`$ has degree at most $`d-|S|`$ and for the full set $`f'_{[d]}=T_i^*`$, known given environment and query.

In the even case [the centered mask calculation](j20-depend-energy.md#lower-the-polynomial-degree-by-one), independently verified by [selecting a fixed mask](j20-check-energy.md#one-mask-chosen-before-seeing-the-word), replaces each proper $`f'_S`$ by a polynomial of degree at most $`d-|S|-1`$ modulo vanishing error. The calculation bounds the mean square of its correction at a fixed word by summing squared top coefficients after grouping by distinct exterior block support. It uses neither independence of the input word nor a global Gibbs representation for $P$. The separate fit error in (5) needs only convergence in probability. The two errors add. All later independent thinnings preserve them at a uniform retained query.

Now apply [the substitution lemma (6)](j20-depend-odd.md#substitution-lemma) through length $`2d+6`$. Physical overwrites $`R_t`$ in the **true** system preserve equality in probability by tight true log ratios. Virtual readings $`V_t`$ preserve that equality by the entropy estimate for common records and displayed letters. Thus the algebra of fitted fields acts also on their true equivalents. In particular there is no accumulation over a number of changes depending on $n$.

For clarity define the reversible moves on a formal height $`H_0`$ and recorded fields $g$ by

```math
A_t H_0=H_0+V_0 f_t,\qquad A_t g=V_0 R_t g,\qquad A_t^{-1}H_0=H_0-V_t f_t,\qquad A_t^{-1}g=V_t R_0 g .
```

On a fixed word of these moves let the increment be $Y$. For any fixed cap $`M\ge1`$ the parent comparison still gives

```math
\limsup\mathbb E\min(e^Y,M)\le1. \qquad (6)
```

Indeed prepend a move $`v\to w`$ from zero to a letter or back. At $`X_i=v`$ the new increment equals the true log ratio $`\log r`$ for that move plus the old increment after physical overwrite, up to $`o_{\Pr}(1)`$ by (5). Replace this **before** the likelihood change, inside the bounded Lipschitz function $`y\mapsto\min(e^y,M)`$. By the record estimate one may insert $`|\mathcal A|\mathbf1_{\{X_i=v\}}`$ at the start, for alphabet $`\mathcal A=\{0,1\}^d`$. On $`r\ge1/L`$ the true change of variables leaves cap at most $`ML`$ at the end. The discarded contribution is at most $`M|\mathcal A|\Pr(X_i=v,r\lt 1/L)`$, small as $L$ grows by true tightness. Apply the record estimate at the end and induct with each larger cap fixed before taking the size limit. This establishes (6) without transporting any fitted-model probabilities.

The contradictions are now exactly the algebraic conclusions of the parents.

* For odd $d$, alternating differences of total cost above $d$ kill the height. [Ordered group products and odd dilation](j20-depend-odd.md#odd-dilation-without-commutation) using (6) force their full single difference $`V_0 f'_{[d]}`$ to vanish in probability. In particular the large integer powers in that argument are fixed before the size limit.
* For even $d$ the one-degree saving kills every product of at least two differences with total cost at least $d$. [The full group move](j20-depend-energy.md#only-one-move-survives-at-full-order) has increment $`T_i^*`$, fixed under every move. Apply (6) to its powers $`\pm k`$ for fixed $k$ with $`M=e^{kb/2}\gt 2`$. The two clipped variables sum to at least $M$ pointwise.

Both contradict $`|T_i^*|\ge b/2`$, proving (3).

## Separate regressions also suffice

One can replace $`\partial_j F`$ by separate polynomials $`L_j(x_{-j})`$ of degree at most $`d-1`$, even without joint consistency. On each tested block order the coordinates $`1,\ldots,d`$. Define the fitted row score using a path from zero,

```math
f_i(t,x_{-i})=\sum_{k=1}^d t_k L_{B_i(k)} \big(t_1,\ldots,t_{k-1},0,\ldots,0\,;\,x_{-i}\big). \qquad (7)
```

The semicolon inside the argument separates the other bits of the block from its exterior. Here $`x_{-i}`$ omits the entire block. Require the coefficient of the first $`d-1`$ block bits in the last regression to have magnitude at least $b$. In the even case require the sum of squared coefficients of degree $`d-1`$ over all regressions to be $`O(n)`$. Each summand in (7) has degree at most $d$, and only the last one can give the full coefficient. To apply (5), first walk from the sampled letter to zero, then follow the prescribed path to $t$. Transfer along at most $`2d`$ true edges and use the fitted values only for the latter path. This requires no consistency between regressions. A term of total degree $d$ in (7) specifies its regression by the last block bit present. Thus the crossing coefficient budget summed over queried blocks is at most the assumed regression budget, and each crossing still needs two free blocks. The activation correction is applied to each fitted row. All subsequent arguments use only these individual fields. For a single common score, summing the squared top coefficients of all derivatives counts each original term $d$ times.

## Adverse controls

* **Opposite modes.** Take $`n=dr+1`$ bits, separating the last bit $c$. On the others let $S$ sum the $r$ disjoint full block monomials. In base-two scores use
```math
H(x,c)=S(x)+c(-n+(-1)^{\sum x_j}),\qquad F(x,c)=S(x)+n^2 c .
```
Multiply by $`\log2`$ for natural logs. The true mass of $`c=1`$ is at most $`2^{1-n}`$, whereas the fit gives it probability $`2^{n^2}/(1+2^{n^2})`$. The full TV distance tends to one. The mean absolute logit error grows at least linearly from the gate alone, but (2) is at most $`1/n+2^{1-n}`$ since all ordinary conditionals match when the gate is zero. The actual absolute logits are bounded by $`3\log2`$ at ordinary sites and $`(n+1)\log2`$ at the gate. This positive target has a term of degree $n$ and no fixed simultaneous smoothness bound even at radius one.
* **Without control of the true logits.** On $`n=dr`$ bits take a true product score $`-n\sum_j x_j`$ and fit it by adding $S$, in base two. Conditional errors are uniformly below $`2^{1-n}`$ yet the true law already costs one component. Its mean absolute singleton logit grows like $n$. Thus arbitrarily accurate local probabilities alone cannot impose the conclusion in the presence of saturation.
* [Chandrasekaran and Klivans, v1 Lemma 4.3](https://arxiv.org/pdf/2411.11174v1#page=13) uses a simultaneous smoothness assumption to detect a maximal coefficient of a polynomial on signed bits. [SYNTH](j20-synth-restrict.md#what-a-smooth-neighborhood-cannot-supply) at `c38b91760` distinguishes such detection from prediction under pinning. Here the transfer uses the random matched block and finitely many true likelihood comparisons. There is no requirement that every bit of one sampled word admit bounded changes.

[Lean](j20-depend-localfit.lean) checks (4) and the finite injection bound used in (5), under Lean 4.19.0 at trust zero with standard axioms. [Exact Python](j20-depend-localfit.py) checks 6,784 single-site changes in the opposite-mode examples, 960 coefficients of incompatible path scores and 16 saturation controls. The uniform threshold argument, section selection and substitution transfer are handwritten. Independent review should test the measure of each prediction error before and after the moves.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-localfit.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-localfit.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
