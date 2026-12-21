# Sparse cubic interactions have a linear weak price above a bounded pairwise background

DEPEND · j20-depend-sparse-weak · 21 December 2026 · start `fa517abbc`. Hand proof with partial finite and Lean verification. Independent review and literature priority open.

## Claim

Let $G$ be a graph on $n$ signs with maximum degree $`\Delta`$ fixed. Write

```math
P(x)\propto\exp\left(A(x)+\rho\sum_{e\in E}\epsilon_e\prod_{i\in e} x_i\right),\quad A(x)=\sum_i h_i x_i+\sum_{\{i,j\}\in G}J_{ij}x_i x_j .
```

Here $`|h_i|,|J_{ij}|\le B`$ for a fixed $B$, the signs $`\epsilon_e`$ are arbitrary, and $E$ consists of $`m\ge an`$ distinct triples spanning triangles of $G$, with fixed $`a\gt 0`$. Equivalently the graph may be taken to contain all pairs co-occurring in any term. A bounded incidence assumption gives such a graph with a changed degree bound.

For a single known request $P$, a private encoder samples an index in a list of size $M$. Given only that index a private decoder samples from a component in the closure of the family of visible quadratic Gibbs laws on the full $n$-cube. All fields and pair strengths in a component are unrestricted, including every cross edge. No hidden sites, observations or shared randomness. Computation and parameter storage are free. This is exactly a mixture via the encoder weights. Charge $`\lceil\log_2 M\rceil`$ fixed bits.

**At any fixed whole-word TV tolerance in $`(0,1)`$, in particular $`1/8`$, the optimal length is $`\Theta(n\rho)`$ whenever $`\rho\to0`$ and $`n\rho^2\to\infty`$.** More precisely, there are positive constants depending only on $`a,\Delta,B`$ such that for all sufficiently small positive $`\rho`$,

```math
 \log M\le c n\rho\quad\Longrightarrow\quad  1-\mathrm{TV}(P,Q)\le C\exp(-c' n\rho^2).  \qquad (1)
```

Conversely some list of log size $`O(1+n\rho)`$ has TV error at most $`C\exp(-c' n\rho)`$, allowing different constants. Use natural logs unless specified. There is no uniqueness or mixing assumption on the background.

The prediction used [short conditional certificates](../information-dec20/i20-depend-contrast.md) at `be749de2c`, [Markov parity](j20-depend-markov-parity.md) at `d58ec6455` and the suggested four-replica cancellation and sparse activation. A sublinear weak price or unavoidable location cost of larger order would falsify it. Independent repetition multiplies counts and multiplies affinities. In particular a fourfold comparison must pay for four labels.

## A product estimate uniform at small bias

Let $U$ denote the uniform law on $r$ triples. For any law $R$ on them, any quadratic component $q$ and triple parity signs $`\sigma_i`$, we use

```math
 D(R\Vert U)\ge \frac38\sum_i|\mathbb E_R\sigma_i|-\sqrt{rD(R\Vert q)}. \qquad (2)
```

This directly extends the [two-copy proof](../information-dec20/i20-check-positive.md#conditional-symmetry-and-a-single-entropy-budget) to imperfect component fits. A fixed-bias remainder $`O(r^{3/4})`$ could exceed the entire signal here.

Take iid $`X,Y`$ from $R$ with mask $`Z=XY`$ coordinatewise. At fixed mask group the bits of $X$ by agreement and disagreement into vectors $`V,W`$. For two iid draws from $q$ the corresponding sectors are conditionally independent. In sign coordinates all pair terms crossing the sectors cancel in the sum of the two log scores. Take $q$ positive first and pass to limits for finite divergence. The chain rule thus yields

```math
 I(V;W\mid Z)\le 2D(R\Vert q).
```

At fixed mask write $`V_i,W_i`$ for the possibly empty parts of triple $i$. Let $`F_i`$ be all earlier parts of both sectors in a fixed order. Define $`C_i`$ as the expected divergence of the conditional triple of $X$ given $`Z,F_i`$ from the uniform triple. We have

```math
\sum_i C_i =r\ln8-H(X\mid Z)\le 2D(R\Vert U),\qquad \sum_i I(V_i;W_i\mid Z,F_i)\le I(V;W\mid Z).
```

The first relation uses the bijection with $`(Z,X)`$ and $`H(Z)\le r\ln8`$. For the second, subtract the chain rule for joint entropy from the two separate chains. Conditioning each separate next part on both pasts can only decrease its entropy.

Orient each parity to have nonnegative unconditional mean $`\mu_i`$. An odd number of disagreements contributes zero to the mean by exchanging the two copies at fixed mask. For two disagreements, at fixed $`Z,F_i`$ write the sign as $`AB`$, with $A$ the agreeing bit up to orientation and $B$ the product of the other two. Under a uniform triple they are independent fair signs. The conditional divergence from uniform bounds $`|\mathbb E A\,\mathbb E B|`$ by data processing, Pinsker and the arithmetic mean of the squared means. The absolute covariance is at most $`\sqrt{2I(A;B)}`$ by Pinsker. Here all quantities inside this step are conditional at the fixed record. After data processing and Cauchy the summed covariance cost on these events is at most $`2\sqrt{rD(R\Vert q)}`$.

For zero disagreements in a triple with marginal $p$ and oriented parity $`\sigma`$, put $`w=\sum p^2`$. The unconditional contribution to its mean is

```math
 \sum_x \sigma(x)p(x)^2  =\mu_i/4+\sum_x \sigma(x)(p(x)-1/8)^2  \le \mu_i/4+w-1/8 .
```

The corresponding part of $`C_i`$ is at least $`wD(p^2/w\Vert U_1)`$, by forgetting the rest of the mask and histories. This is at least $`w\ln(8w)\ge w-1/8`$ since for $`v=p^2/w`$ Jensen gives $`H(v)\le2\ln\sum\sqrt v=-\ln w`$. Thus $`(3/4)\sum_i\mu_i\le \sum_i C_i+2\sqrt{rD(R\Vert q)}`$. This proves (2) with the zero- and two-disagreement costs charged on disjoint events.

### From one component to a product target

Suppose the target is iid uniform within parity with bias $`0\lt b\le1/8`$. Let $z$ be its overlap with an $N$-component mixture and $`d=\ln(1/z)`$, assuming positive overlap. Normalize the pointwise minimum and extend by the proposal posterior label. For its word law $R$, divergence to the target is at most $d$. Also the mean divergence of its conditional word laws to the respective components is at most $d$ by the chain rule. With $`T=\sum_i\sigma_i`$ the marginal divergence bound to the product target gives $`|\mathbb E_R T-rb|\le\sqrt{2rd}`$ by Pinsker and Cauchy.

Put $`h=\mathrm{arctanh}(b)`$ and $`g(b)=bh-\ln\cosh h`$. The log target density relative to $U$ is $`hT-r\ln\cosh h`$. Therefore $`D(R\Vert U)\le d+rg(b)+h\sqrt{2rd}`$. The mean divergence to $U$ given the label exceeds this unconditional divergence by at most $`\ln N`$. Averaging (2) over the label yields

```math
 \ln N\ge r(3b/8-g(b))-4\sqrt{rd}-d .
```

Here $`h\le1`$ and $`1+(3/8+1)\sqrt2\lt 4`$. Since $`g(b)\le b^2`$ on this interval by integrating $`g'(b)=\mathrm{arctanh}(b)\le 2b`$, we obtain

```math
 \ln N\le rb/16\quad\Longrightarrow\quad z\le\exp(-rb^2/1024). \qquad (3)
```

For a second route, the [fractional moment bound (1)](../information-dec20/i20-mix-vanishing.md#a-fractional-moment-converse-with-no-asymptotic-remainder) at `1ba1086f9` for $`h\le1/20`$ already implies the order in (3). For $`\alpha=1/(1+8h)`$ the target expectation of the proposal density relative to uniform raised to $`\alpha`$ is at most $`N^{1-\alpha}`$ by subadditivity. Except for target mass $`\exp(-\Omega(rb^2))`$, the log target density is at least $`rg(b)/2`$ by independence and bounded sign concentration. Splitting further where the proposal exceeds the target times $`e^{-rg(b)/4}`$ and applying Markov gives the same orders for sufficiently small $`\ln N/(rb)`$. That earlier application priced reverse second moment. Equation (2) gives a direct posterior argument for TV.

## Removing the nonuniform background in the lower bound

Choose at least $`an/[3(\Delta+1)\binom{\Delta}{2}]`$ triples no two of which intersect or have an edge between them. Greedily retain one and delete every term meeting the closed neighborhood of any of its vertices. Each deletion round costs at most the denominator. Pin every other sign. The true conditional factors over retained triples. Its local log score is quadratic plus the original signed cubic term. Other triples meet at most one retained block and contribute degree at most two on it, since supports are distinct. All local letters have a common positive probability floor $s$. For example for $`\rho\le1`$ the full singleton conditional floor is at least

```math
\eta=\left(1+\exp\left(2[B(1+\Delta)+\tbinom{\Delta}{2}]\right)\right)^{-1},
```

so take $`s=\eta^3`$ by averaging and the chain rule.

At each common positive pin the competitor is still a mixture of at most $M$ quadratic laws, allowing all cross interactions among surviving variables. Take four independent copies **after** this pin so their target scores are identical. Reveal the last three replicas relative to the first by their coordinatewise sign products with it. For each retained triple keep it if the three relative columns including the leading one are respectively

```math
(1,1,-1,-1),\qquad (1,-1,1,-1),\qquad (1,-1,-1,1).
```

Each column sums to zero and each pair has inner product zero. Their entrywise product is constant one. Thus in the sum of the four log scores on a kept triple all unary and pair terms disappear and the signed cubic coefficient becomes $`4\rho\epsilon_e`$. The records occur independently across triples with probability at least $`s^4`$ each, by taking any prescribed first letter and the resulting partners. Reveal also the first letters on all unkept triples. For some $`\gamma\gt 0`$ depending only on $`a,B,\Delta`$, except with probability $`\exp(-\Omega(n))`$ there are $`r\ge\gamma n`$ kept triples by independent bounded concentration. Given the record and after flipping one bit at negative coefficients, the target on those triples is exactly the product in (3) with $`b=\tanh(4\rho)`$.

For the replicated competitor the four labels can differ. At a fixed relative mask every replica bit is a prescribed multiple of the first bit. Substitution in the sum of the four quadratic scores still gives a quadratic on the first word. Pinning the unkept letters leaves at most $`N=M^4`$ components, even in closure by positive approximation on sections of positive mass. No cancellation on the competitor side is assumed.

For clarity let $`\mathcal A`$ denote affinity, the sum of geometric means of corresponding probabilities. At the exterior pin the four-copy affinity is the fourth power of the one-copy affinity. Disintegrate it over records using the geometric means of their two weights, which sum to at most one. Records null on either side contribute zero. Bad records contribute at most the square root of their target probability by Cauchy. On good records take $c$ in (1) small enough that $`4\ln M\le rb/16`$ since $`b\ge 2\rho`$ for small $`\rho`$. Equation (3) bounds the conditional affinity by $`\sqrt{2\exp(-rb^2/1024)}`$, by Cauchy on the minimum and maximum densities. Taking fourth roots and then summing the exterior affinities with the corresponding geometric weights proves (1), as overlap is at most affinity.

## Sparse activation without paying for a position list

Write $`P_0\propto e^A`$. A full singleton conditional of $`P_0`$ is bounded below by $`\eta`$ as well. For $X$ drawn from $P$, independently given the word mark each satisfied triple, meaning signed product positive, with probability $`1-e^{-2\rho}`$. No other triple is marked. Record the marked set $K$ and all sign values on its union.

The conditional law given this record is exactly $`P_0`$ pinned to these values. Indeed multiplying a cubic factor by the probability of leaving its triple unmarked gives the same $`e^{-\rho}`$ in either sign case. Marked factors and mark probabilities are constants on the pins. This calculation permits overlaps between marked triples. The conditional is an allowed component in closure. On the joint support of a record and word its log density relative to $P$ is at most

```math
 2m\rho+3|K|\ln(1/\eta).
```

The first term bounds the log ratio from $`P_0`$ to $P$, including normalization. The second uses the conditional floor successively for at most $`3|K|`$ pins. Uniformly in the word, $`|K|`$ is dominated by a binomial with mean at most $`2m\rho`$. Its probability of exceeding $`4m\rho`$ is at most $`\exp(-\Omega(m\rho))`$, for example by the exponential moment at $`\ln2`$.

Use [Cuff, Corollary VII.2, equation (106)](https://arxiv.org/pdf/1208.4415#page=16) for the channel from a record to its conditional sample. The full record distribution gives exactly $P$. For $M$ iid entries from it, the expected TV of the equal mixture is bounded by the upper information-density tail at threshold $`\tau`$ plus $`\frac12\sqrt{e^\tau/M}`$. Take $`\tau=(2+12\ln(1/\eta))m\rho`$ and $`M=\lceil\exp(\tau+2m\rho)\rceil`$. This proves the upper bound since $`an\le m\le n\binom{\Delta}{2}/3`$. The encoder uses the index in a fixed successful list, so neither a literal list of marked positions nor a shared seed is transmitted.

## Scope and verification

[Montúfar, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) concerns exact containment of a model by mixtures. Here the budget is fixed whole-word TV for a vanishing family and the unrestricted competitors can place mass anywhere. Cuff supplies the channel-to-list conversion. The additional steps are a uniform product test, a common exterior followed by a four-replica conditioning that cancels the background, and the activation channel with bounded pin cost. The [fixed-contrast result](../information-dec20/i20-depend-contrast.md) alone leaves the linear dependence on $`\rho`$ unproved. No exact leading coefficient, efficient sampling, lower result for bounded $`n\rho^2`$ or priority claim follows.

The [exact checks](j20-depend-sparse-weak.py) test the relative columns, substitution into dense quadratic scores with distinct labels, and the marked posterior on overlapping signed triples. The [Lean replay](j20-depend-sparse-weak.lean) checks scalar steps and cancellation in Lean 4.19.0 at trust zero. The entropy, concentration, conditioning and list arguments are handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-sparse-weak.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-sparse-weak.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
