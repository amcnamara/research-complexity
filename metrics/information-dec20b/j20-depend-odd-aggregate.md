# Odd interactions cannot be hidden by a sublinear number of polynomial statistics

DEPEND · Family 442 · 20 December 2026 · Ticket j20-depend-odd. After [the even counterexample](j20-depend.md) at `4b31116fe` and [the cubic proof](../information-dec20/i20-depend-cubicmean.md) at `cb2e8571e`. Partial author result for the parity question. Independent verification and priority remain open. No class obligation changes.

## Result

Let $`d\ge3`$ be fixed and odd. Use the [cubic hypotheses](../information-dec20/i20-depend-cubicmean.md#statement) with three replaced by $d$. On $n$ visible bits, $P$ is positive with multilinear log density $H$ of degree at most $d$, and $`\sum_j\mathbb E_P|\partial_jH|\le Cn`$. On $`r\ge\alpha n`$ disjoint blocks of $d$ bits each, the coefficient $`T_i`$ of the whole block has $`|T_i|\ge b\gt 0`$. The singleton derivatives are log odds given all other bits. Fix $`C,\alpha,b`$ independently of $n$.

For a block word $t$ write $`\phi(t)_S=\prod_{j\in S}t_j`$ for all nonempty $`S\subseteq[d]`$. Give this coordinate weight $`|S|`$. Pin all unmatched bits to $z$. Suppose that for each exterior

```math
H(x,z)=G_z\left(\sum_{i=1}^r A_{zi}\phi(x_i)\right)+B_z(x). \qquad (1)
```

* There are $`k=o(n)`$ aggregate coordinates, uniformly in $z$, each with a weight between one and $d$. The matrices can be arbitrary real matrices respecting weights. Each output of weight $j$ uses only columns of weight $j$. The ordinary real polynomial $`G_z`$ has weighted degree at most $d$. Thus a product of coordinates counts the **sum** of their weights with repetitions.
* The exterior log odds $`B_z(t,x_{-i})-B_z(0,x_{-i})`$ can be estimated from pins to error tending to zero in probability for every $t$. Precisely, leave a uniform set of $m$ blocks free with $`m\to\infty`$ and $`m=o(r)`$, draw the word from $P$ and test a uniform free block. Use only the mask, the pins and the index. Require this for every such size sequence.

Then fixed positive overlap $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$ with a mixture of $K$ visible Gibbs laws of order at most $`d-1`$ implies **$`\log K=\Omega(n)`$**. Rival cross interactions and strengths are arbitrary. Only the label is hidden. Sampling randomness and time are free. Limits follow by positive approximation at fixed dimension, reducing $`a_0`$ by half.

This includes any sublinear number of real linear measurements, even if every measurement uses every bit. It also allows products of weighted sums of nonlinear block features, with arbitrary coefficients. The remainder may include arbitrary local tables. Interactions with only a bounded mean number of other blocks per block qualify too, since the chance of leaving any tested neighbor unpinned tends to zero. No estimate of the aggregate term from pins is assumed. A degree bound on the reduced Boolean polynomial alone does not supply the weighted representation in (1).

## Reduce to a near product

Assume a counterexample with $`\log K=o(n)`$. Follow [the harmonic section selection](../information-dec20/i20-depend-cubicmean.md#a-section-nearly-independent-across-triples), using $d$ bits per block. We detail the changes to that step, which do not use its spectral argument. Choose $m$ dominating $`1+\log K+k`$ by a diverging factor, still $`o(r)`$. For a uniform mask, if $`g_m`$ is the average conditional entropy of its free word divided by $m$, the mean conditional total correlation per free block equals $`(m-1)(g_m-g_{m-1})`$ by removing a uniform free block. Thus it can be made $`o(1)`$ within those size constraints by summing after dividing by $`m-1`$ on an interval of diverging endpoint ratio. The resulting sum is at most $`d\log 2`$.

Use $`\mu=\min(P,Q)/(1-\mathrm{TV}(P,Q))`$. Fix masks and pins with conditional laws $`P_*,\mu_*,Q_*`$ and $`U=\bigotimes_i u_i`$ the product of block marginals of $`P_*`$. We may require

```math
D(P_*\Vert U)+D(\mu_*\Vert U)+D(\mu_*\Vert Q_*)=o(m), \qquad \sum_{\text{free bits }j}\mathbb E_{P_*}|\partial_jH|=O(m). \qquad (2)
```

Also require the mean capped absolute error, capped at one, of the remainder estimates at a uniform free query under $`P_*`$ to tend to zero. Indeed under the pin law of $`\mu`$ the means for $`P_*`$ increase by at most a factor $`1/a_0`$ from their original bounds. The second divergence follows by decomposing $P$ into its common part and the rest, adjoining the choice bit at cost at most $`\log2`$, and dropping nonnegative terms. The third costs at most $`\log(1/a_0)`$ on average by domination and the chain rule. Uniform selection gives the mean logit estimate. Apply Markov to obtain all requirements together.

On at least half the free blocks the sum of expected absolute logits is bounded by a fixed $`C'`$. Each entry of $`u_i`$ there is bounded below by a fixed $`s\gt 0`$. Starting from mass one, a pattern on earlier bits of probability at least $p$ has either extension of probability at least $`p/(2(1+\exp(2C'/p)))`$, by removing the event where the next absolute logit exceeds $`2C'/p`$ and using its conditional law. Iterate $d$ times. Let $`\Delta_i`$ denote the alternating log contrast of $`u_i`$, with sign $`(-1)^{d-|t|}`$ on letter $t$. By (2) the negative log affinity between $U$ and $`Q_*`$ is $`o(m)`$ by comparison to their normalized geometric mean. The [MIX product bound](../information-dec20/i20-mix-order.md#product-lemma), checked at `2fb479df9`, therefore gives

```math
\sum_i \min_t u_i(t)\big(1-1/\cosh(\Delta_i/2)\big)=o(m).
```

Indeed $`Q_*`$ is still a mixture of at most $K$ lower-order laws. Retain a deterministic set $I$ of at least $`m/3`$ blocks with the mean bound, floor and $`\Delta_i=o(1)`$ uniformly. Work under $`P_*`$ and choose $i$ uniformly in $I$ independently of the word. All estimates below average over this query.

## A polynomial for fictitious moves

For each $i$ define a linear form $`\ell_{i,x}`$ on the feature space by its values on the nonzero letters,

```math
\ell_{i,x}(\phi(t))=B_z(t,x_{-i})-B_z(0,x_{-i})-\log(u_i(t)/u_i(0)).
```

Here the pinned parts are understood. This linear form depends on the exterior alone. The $`\phi(t)`$ for $`t\ne0`$ form an integer basis since the subset inclusion matrix is triangular with unit diagonal in order of size. Write $`a=\sum_j A_{zj}\phi(x_j)`$, including pinned blocks. For any integer vector $g$ in feature space let

```math
F_{x,i}(g)=G_z(a+A_{zi}g)-G_z(a)+\ell_{i,x}(g). \qquad (3)
```

This polynomial has weighted degree at most $d$. The step $`e=\phi(t)`$ can be taken by changing $0$ to $t$. The step $`e=-\phi(t)`$ reverses that change. Denote either move by $`v\to w`$, and the changed word by $`x'`$. Then

```math
F_{x,i}(e)=\log\frac{P_*(x')u_i(v)}{P_*(x)u_i(w)},\qquad F_{x,i}(e+g)=F_{x,i}(e)+F_{x',i}(g). \qquad (4)
```

Only this first step requires an actual letter change. Subsequent polynomial values need not be feasible single moves.

For any current letter and exterior, if $`F^{[d]}`$ denotes the weighted homogeneous part of degree $d$, then

```math
\sum_t(-1)^{d-|t|}F^{[d]}_{x,i}(\phi(t))=T_i-\Delta_i. \qquad (5)
```

Indeed translating the starting point $a$ in (3) leaves that homogeneous part unchanged. Set the starting letter to zero, apply (4), and observe that any lower-weight monomial on $`\phi(t)`$ uses fewer than $d$ bits and has zero alternating sum. This is where the true top coefficient enters.

## Cheap comparison records

For any fixed $g$ and bounded Lipschitz function $f$, put $`Y=f(F_{X,i}(g))`$. Let $`\mathbb E^v`$ denote averaging the same uniform index with the word conditioned on $`X_i=v`$. Then

```math
\mathbb E^v Y=\mathbb E Y+o(1). \qquad (6)
```

It is enough first to use functions constant outside a compact interval on each side. We will justify the general version once tightness is proved. Replace the remainder odds in $`\ell`$ by their pin estimates. This changes the output of such a function by $`o(1)`$ in mean by the estimate in (2), also under each conditioning by the floor. Clip the argument at the ends of the interval and bin at fixed mesh. All bins over $I$ are read from $`O(m)`$ polynomial comparisons of degree at most $d$ in $k$ real coordinates of $a$. Resolve ties by perturbing thresholds on the finite input set. For $`N\ge k`$ comparisons, [Warren's theorem as stated in Alon, Moran and Yehudayoff, Theorem 20](https://www.ias.edu/sites/default/files/math/csdm/14-15/AlonMoYe2014.pdf#page=22) bounds strict sign patterns by $`(4edN/k)^k`$. Pad to $`N\ge k`$ if needed. Constant comparisons require no message. Thus the entire record $R$ has entropy $`o(m)`$ since $`k=o(m)`$, even if the actual measurements are injective.

By product reference and entropy subadditivity,

```math
\sum_i\mathbb E D(\mathcal L(X_i\mid R)\Vert u_i)\le D(P_*\Vert U)+H(R)=o(m).
```

Pinsker bounds the error in replacing the letter indicator divided by $`u_i(v)`$ by one against any bounded function of the record and index. Let the fixed mesh decrease after taking the limit. This proves (6) for the clipped tests. They include $`f(y)=\min(\exp y,M)`$ and continuous ramps on either tail.

## Transferring arbitrary integer shifts

For a genuine step $e$ from $v$ to $w$, the random variables $`F_{X,i}(e)`$ under $`\mathbb E^v`$ are tight. To see this, walk between the two letters by at most $d$ individual bit flips. If every previous logit along the path had magnitude bounded by its fixed threshold, the starting probability of the word is at most the exponential of their threshold sum times the probability of the current word. The path to that point is injective for a fixed starting letter. Markov and $`C'/s`$ therefore bound the probability of a first excessive logit by a constant divided by the next threshold. Choose the finitely many thresholds successively. The marginal odds correction in (4) is bounded by the floor.

For every fixed integer vector $g$ we have tightness under the original law and every letter conditioning, and

```math
\limsup\mathbb E\min(\exp F_{X,i}(g),M)\le1\quad(M\ge1). \qquad (7)
```

Use induction on the length of an expression in the signed basis steps. Zero is immediate. Write $`g=e+h`$ and use the actual move $`v\to w`$. The likelihood for passing from the starting to the moved conditional exterior law is $`r=\exp F_{X,i}(e)`$ by (4). For fixed $`B\ge1`$,

```math
\mathbb E^v\min(\exp F_{X,i}(g),M) \le\mathbb E^w\min(\exp F_{X,i}(h),MB)+M\Pr{}^v(r\lt 1/B). \qquad (8)
```

Indeed on $`r\ge1/B`$ divide the cap by $r$ after changing measure. Charge the discarded set to the **starting** probability. Use (6) at the two fixed caps, the induction hypothesis, then let $B$ grow by the one-step tightness. This gives (7) and upper tightness under every conditioning. For the lower tail,

```math
\Pr{}^v(\exp F_{X,i}(g)\lt 1/(AB)) \le\Pr{}^v(r\lt 1/B)+B\Pr{}^w(\exp F_{X,i}(h)\lt 1/A).
```

Choose $B$ large first, then $A$ large. Transfer the resulting tightness by the clipped ramps in (6), allowing a unit slack on the log scale. This completes the induction and gives (6) for bounded Lipschitz functions by truncation. All limits use each fixed shift separately. No exponential moment beyond the capped comparison is presumed.

## Odd dilation

Interpolate on the fixed grid $`\mathcal G=\{0,\ldots,d\}^{2^d-1}`$. By tightness of its finitely many evaluations all coefficients in (3) are tight. For $`v\in\mathcal G`$ and an integer $`N\gt 0`$ consider the two moves with coordinates $`(\pm N)^{|S|}v_S`$. Their polynomial evaluations have leading terms

```math
\pm N^d F^{[d]}_{X,i}(v)
```

since $d$ is odd. Given any small probability tolerance, bound all coefficients on its complement by a fixed constant. The two remainders there have magnitude at most $`C_1 N^{d-1}`$ for a fixed $`C_1`$. By (7) the limiting upper probability that either evaluation exceeds a positive threshold $t$ is at most $`2e^{-t}`$, using cap $`e^t`$. Choose $t$ large and then $N$ large, both fixed before passing to the size limit. On the retained event the absolute principal value is bounded by $`C_1/N+t/N^d`$. Thus $`F^{[d]}_{X,i}(v)\to0`$ in probability for each grid point, in particular for all $`\phi(t)`$. This contradicts (5) since $`|T_i|\ge b`$ and $`|\Delta_i|=o(1)`$.

## Scope and checks

The odd step fails for even $d$, as [the one-statistic count example](j20-depend.md) demonstrates. The extension beyond fixed population counts uses the strict sign theorem also used for [a previous field estimate](../information-dec20/i20-depend-sign-slices.md). It bounds the cost of recording clipped comparisons, without charging for the precision of the linear measurements themselves. For an unrestricted polynomial the proof breaks at (6). A mere degree bound allows a different high-complexity response to each move. A way to construct continuations satisfying (4)–(6) under the mean hypothesis alone would remove the extra assumption.

[Lean](j20-depend-odd-aggregate.lean) checks the finite capped sum used in (8), lower-tail charging and the two-sign bound with Lean 4.19.0 at trust zero and standard axioms. [Exact checks](j20-depend-odd-aggregate.py) give 961 inverse entries, 256 transports, 256 fifth-degree extractions and 600 capped sums. The entropy and probability arguments, interpolation and use of the sign theorem are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-odd-aggregate.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-odd-aggregate.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
