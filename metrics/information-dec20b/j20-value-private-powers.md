# Power sums under independent local privacy

VALUE · `j20-value-private-powers` · 20 December 2026 · start `4ecd39006`. Hand proof. [SYNTH](j20-synth-power-mass.md) `578df5437` supplies the approximation, selection tail and null-cell diagnostic.

## Decision

[Issartel v1, Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14) asks whether the logarithmic factors in the first two rows of Table 2 can be improved. **Yes for both.** The following gives matching rates throughout the first row and for a range of the second that includes both sides of the mass transition and the entire transition to Corollary 5. For the rest of the second row there is an improved lower bound and a match if the experiment permits shared coins.

Use [Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3). The inputs are $n$ iid samples from an arbitrary distribution $p$ on $S$ letters. Observer $i$ uses its own fixed kernel and independent randomness. Every report event has probabilities within a factor $`e^\alpha`$ across any two inputs, $`0\lt\alpha\lt1`$. Let $`\mathcal R`$ be the infimum over mechanisms and estimators of the worst $p$ mean squared error for $`F(p)=\sum_i p_i^\gamma`$. Write

```math
 N=n\alpha^2,\qquad h=\log S,\qquad
 \sigma=N^{-1/2},\qquad r=\sigma h^{-3/2}.
```

All logarithms are natural unless marked. Fix $`0\lt\gamma\lt2`$, $`\gamma\ne1`$. For sufficiently large $S$ the results are as follows.

**Below one**, for every $N$,

```math
 \mathcal R\asymp B^2,\qquad B=\min(Sr^\gamma,S^{1-\gamma}). \qquad (1)
```

**Above one**, fix any $`0\lt\delta\lt1/2`$. Whenever $`S\le N^{1-\delta}`$,

```math
 \mathcal R\asymp B^2+V^2,\qquad
 B=\min(Sr^\gamma,r^{\gamma-1}),\qquad
 V^2=(1+S^{3-2\gamma})/N . \qquad (2)
```

Constants and starting sizes can depend on the fixed exponents. For $`S\ge N^{3/4}`$ and sufficiently large $N$ one always has

```math
 \mathcal R\gtrsim (N\log^3 N)^{1-\gamma}. \qquad (3)
```

If a public seed is permitted with privacy conditional on that seed, (3) is sharp. In this extended model (2) also holds as stated. The independent model upper bound for $`S\ge N^{1-o(1)}`$ remains unresolved here.

[Issartel (17)–(18) and Corollaries 4–5](https://arxiv.org/pdf/2611.25063v1#page=12) compare [Butucea and Issartel, Theorems 2.1 and 2.3](https://arxiv.org/pdf/2107.03940) to lower bounds. The plug-in comparison below one has $`S^2/N^\gamma`$ before saturation. [Corollary F.1](https://arxiv.org/pdf/2611.25063v1#page=33) already gives the first term of (1) with the logarithmic saving but loses $`h^{4\gamma}`$ on the saturation term. Above one, Corollary F.2 places a common inverse logarithm to power $`4\gamma`$ in front of the minimum of $`S^2/N^\gamma`$ and $`N^{1-\gamma}`$, using the log of $`\min(S,\sqrt N)`$. The two powers of the logarithm in the squared minimum in (2) are instead $`3\gamma`$ and $`3(\gamma-1)`$. In particular the mass transition occurs at $`N=S^2/h^3`$. In the branch $`B=Sr^\gamma`$, equality with $V$ occurs up to constants at $`N=T_\gamma(S)/h^{3\gamma/(\gamma-1)}`$, where $`T_\gamma(S)=S^{(2\gamma-1)/(\gamma-1)}`$ below power $`3/2`$ and $`S^{2/(\gamma-1)}`$ otherwise. This recovers the order already settled above $`T_\gamma`$.

## Reports and estimator

For (1) use zero if $`Sr\ge1`$, by concavity. In every remaining upper-bound case $`R=1000\sigma\sqrt h\le1`$ for large $S$. Use $`L=\lfloor c h\rfloor\ge2`$ with $`c=1/1000`$ below one and $`c=\delta/100`$ above one. Thus $`R/L^2\asymp r`$.

Use the [entropy reports](j20-value-private-entropy.md) `a619a6778`, checked in `f0732f528`. Given input $i$, report $S$ bits as a sign vector $z$ of probability $`2^{-S}(1+\alpha z_i/4)`$. The ratio is at most $`1+2\alpha/3\le e^\alpha`$. The rescaled vector $`4z/\alpha`$ has mean $p$ and covariance bounded above by $`16I/\alpha^2`$ since distinct signs have zero product expectation.

Use eight disjoint groups of $`\lfloor n/16\rfloor`$ samples and $L$ more of $`\lfloor n/(2L)\rfloor`$, ignoring any remainder. Average rescaled vectors within each group. Clip the first group's averages to $`[0,1]`$ to obtain pilot $t$. Denote the next seven by $`V_g`$ and the final $L$ by $`W_g`$, all unclipped. Hoeffding and integration give for any fixed $`a\gt0`$,

```math
 \Pr(|t_i-p_i|\ge u)\le 2\exp(-Nu^2/1024),\qquad
 \mathbb E|t_i-p_i|^a\le C_a\sigma^a .
```

The covariance bounds for $`V_g`$ and $`W_g/R`$ are respectively $`512\sigma^2 I`$ and $`64 L I/(NR^2)\preceq I`$. For independent centered vectors $`\xi_g`$ with covariance at most $`v_g I`$, every nonempty index set $J$ satisfies

```math
 \mathbb E\left(\sum_i d_i\prod_{g\in J}\xi_{gi}\right)^2
 \le \sum_i d_i^2\prod_{g\in J} v_g . \qquad (4)
```

Condition on all but one vector, apply its covariance bound and then independence to the remaining squared factors. This works conditional on the independent pilot for any coefficients it selects. Dependence across cells within a report is allowed.

Take $`P_L(x)=\sum_{j=1}^L a_j x^j`$ from [SYNTH (1)–(2)](j20-synth-power-mass.md). The absolute coefficient sum is at most $`7^L`$. On $`[0,1]`$ the absolute error against $`x^\gamma`$ is at most $`C_\gamma L^{-2\gamma}`$, also at most $`C_\gamma x L^{2-2\gamma}`$ above one. The shifted Chebyshev coefficients decay as $`k^{-1-2\gamma}`$ and the shift to zero constant costs at most $`2\min(1,k^2x)`$ per basis function in the tail. [Jiao, Venkat, Han and Weissman v5, Lemmas 4–5](https://arxiv.org/pdf/1406.6956v5#page=15) and [their (766)–(770)](https://arxiv.org/pdf/1406.6956v5#page=48) give nonprivate precedents including linear bias near zero for $`1\lt\gamma\lt3/2`$. The private risk calculation must include noise even at zero mass.

Sum the following estimates over cells, using empty products equal to one,

```math
 \widehat F_i=
 \begin{cases}
 R^\gamma\displaystyle\sum_{j=1}^L a_j \prod_{g=1}^j (W_{gi}/R)
 & t_i\lt R/2,\\[0pt]
 \displaystyle\sum_{j=0}^7\binom{\gamma}{j}t_i^{\gamma-j}
           \prod_{g=1}^j (V_{gi}-t_i)& t_i\ge R/2 .
 \end{cases} \qquad (5)
```

## Small branch

For selected cells with $`p_i\le R`$, the conditional bias in the sum is $`O(B)`$ by the approximation bounds and $`\sum_i p_i=1`$. To bound centered error, expand each product in centered and mean factors. Mean factors have modulus at most one. Every term with at least one centered factor has summed conditional root mean square at most $`\sqrt S`$ before its scalar coefficient, by (4). The triangle inequality gives a bound $`R^\gamma\sqrt S\,14^L`$. Relative to $`Sr^\gamma`$ this is at most a constant times $`h^{2\gamma}14^L/\sqrt S`$. Relative to $`r^{\gamma-1}`$ above one it costs at most a constant times

```math
 \sqrt{S/N}\ h^{2\gamma-3/2}14^L .
```

Both are bounded by the choices of $c$ and regime.

When $`x=p_i/R\gt1`$ the pilot selects this branch with probability at most $`2\exp(-240h x^2)`$. Before selection the estimate and target each have root mean square at most $`R^\gamma(10x)^L`$ by independence of the group means and their second moments bounded after normalization by $`1+x^2`$. Thus the selected error costs at most $`C R^\gamma S^{-10}`$ per cell by [SYNTH (3)](j20-synth-power-mass.md). Summing is harmless even with arbitrarily large $N$.

## Large branch

At a selected cell the conditional mean is the degree-seven Taylor polynomial about $`t=t_i`$. For any $`p=p_i\ge0`$ the absolute remainder is bounded by

```math
 C_\gamma |p-t|^8 t^{\gamma-8}.
```

Indeed in the integral remainder the factor $`(1-s)^7((1-s)t+sp)^{\gamma-8}`$ is at most $`(1-s)^{\gamma-1}t^{\gamma-8}`$. Integrate and use continuity at zero. Thus the sum of root mean squares of selected remainders is at most $`C S\sigma^8 R^{\gamma-8}\lesssim Sr^\gamma`$ since $`2\gamma-4\lt0`$. Above one, at most $`4/R`$ true masses exceed or equal $`R/4`$, giving at most $`C\sigma^8 R^{\gamma-9}\lesssim r^{\gamma-1}`$ on those cells. Each smaller cell enters with probability at most $`2e^{-60h}`$. Cauchy–Schwarz on the squared error using the pilot moment of order 32 gains a factor $`O(S^{-15})`$ in root mean square per such cell.

For the centered terms of order $j$ with $`1\le l\le j\le7`$ centered factors, (4) bounds each summed term's second moment up to constants by

```math
 \sigma^{2l}\sum_i
 \mathbb E\left[{\bf1}_{t_i\ge R/2}\,
 t_i^{2\gamma-2j}|p_i-t_i|^{2(j-l)}\right]. \qquad (6)
```

Define the integrand as zero on unselected cells before evaluating negative powers. Below one this costs $`O(S\sigma^2 R^{2\gamma-2})`$, at most a constant times $`S^2r^{2\gamma}`$ since the ratio is $`O(h^{4\gamma-1}/S)`$. Above one use

```math
 t_i^{\gamma-j}\lesssim R^{1-j}
 (p_i^{\gamma-1}+|t_i-p_i|^{\gamma-1}).
```

By the pilot moments and $`\sigma\le R`$, (6) is then at most

```math
 C\sigma^2\left(\sum_i p_i^{2\gamma-2}+S\sigma^{2\gamma-2}\right)
 \le C(V^2+S\sigma^{2\gamma}).
```

Here concavity for exponents below one and $`p_i\le1`$ otherwise give the claimed bound for the sum. The ratios of the last term to the two squared bias scales are $`h^{3\gamma}/S`$ and $`Sh^{3\gamma-3}/N`$, both bounded. There are only constantly many terms. This proves the upper sides of (1) and (2).

## Two mean-one witnesses

For $`k=\lceil4\log_2 S\rceil`$ choose $`D=A_\gamma k^2`$ with a sufficiently large fixed multiplier. There are random variables $U$ and $U'$ on $`\{0\}\cup[1,D]`$ with mean one, identical moments through order $k$ and

```math
 |\mathbb E U^\gamma-\mathbb E (U')^\gamma|\ge c_\gamma\gt0. \qquad (7)
```

To see this, approximate $`x^{\gamma-1}`$ on $`[1,D]`$ in uniform norm by polynomials of degree at most $`k-1`$. Below one, error smaller than $`(1-2^{\gamma-1})/4`$ would force derivative magnitude at least $`(1-2^{\gamma-1})/2`$ somewhere between 1 and 2. Markov's polynomial inequality bounds it above by $`4(k-1)^2/(D-1)`$, a contradiction. Above one set $`a=\gamma-1`$. On translation by one the function differs by at most one from $`x^a`$ on $`[0,D-1]`$. [Issartel (52)](https://arxiv.org/pdf/2611.25063v1#page=34), citing [JVHW Lemma 17](https://arxiv.org/pdf/1406.6956v5), and scaling give approximation error at least $`c_a(D-1)^a(k-1)^{-2a}`$ for the latter, which can be made greater than two.

In either case take a norm-one signed measure annihilating the polynomial subspace and attaining the distance, by Hahn–Banach and Riesz representation. Doubling its positive and negative parts gives probability laws matching moments through $`k-1`$. Divide each law by $x$ as a density multiplier and put the missing probability at zero. This gives (7) since all positive moments drop one order in the integrand. In particular $`\mathbb E U^2\le D`$ and likewise for $U'$.

## Fixed total probability and private comparison

Take a small constant $`b=b_\gamma\gt0`$. Use $d$ iid draws from one witness or the other, with parameters

```math
 (d,w)=
 \begin{cases}
 (\lfloor S/2\rfloor,b\min(1/S,r)) & \gamma\lt1,\\[0pt]
 (\lfloor\min(S/2,1/r)\rfloor,br) & \gamma\gt1.
 \end{cases}
```

For now work in (1) or (2). Then $`d\gtrsim\sqrt S`$, $`dw\le b`$, $`wD=o(1)`$ and $`dw^\gamma\asymp B`$. Give the first $d$ cells masses $`wU_i`$ and distribute the remaining probability uniformly over the other $`S-d`$ cells. If the total assigned exceeds one, use a fixed default distribution. This keeps all inputs to the mechanism on the simplex.

Change witnesses one coordinate at a time. In a hybrid condition on the other $`d-1`$ draws. Their assigned mass exceeds $`1/2`$ with probability at most $`\exp(-c d/D^2)`$ by Hoeffding, uniformly along the path. Otherwise the entire line of distributions obtained by varying the remaining draw in $`[0,D]`$ is legal. Its derivative is $`w(e_i-q)`$, with $q$ uniform on spare cells. Relative to the report law at zero, observer $j$ has likelihood $`1+wu f_j`$ at draw $u$. Here $`f_j`$ is centered and bounded in modulus by $`e^\alpha-1\le2\alpha`$, since the difference of any two input densities is at most $`e^\alpha-1`$ times their pointwise minimum under a common dominating measure over all input rows, hence at most that multiple of the reference density. This holds for row mixtures too.

This is the affine comparison in [Issartel, Proposition 2](https://arxiv.org/pdf/2611.25063v1#page=18) and [the earlier private hybrid](j20-value-private-hull.md) `0b251216d`. For clarity expand the product of the likelihoods under the independent reference. Terms indexed by different subsets are orthogonal by centering. In the difference of the two mixtures terms of degree through $k$ cancel, while the absolute moment difference at degree $j$ is at most $`D^j`$. Cauchy–Schwarz gives the one-step TV bound on the good event

```math
 \frac12\left(\sum_{j\gt k}\binom nj(2\alpha wD)^{2j}\right)^{1/2}. \qquad (8)
```

Since $`w\le br`$, choose $b$ so small that $`4eNw^2D^2/(k+1)\le1/16`$. The terms are bounded by $`16^{-j}`$. Summing over $d$ steps including bad-event costs gives $`o(1)`$ TV. This is uniform in all the observer channels and therefore also holds conditional on any independent public seed and after averaging.

For the first prior the functional concentrates about

```math
 d w^\gamma\mathbb E U^\gamma+(S-d)^{1-\gamma}(1-dw)^\gamma .
```

The analogous center for the second differs by at least a constant times $B$ by (7). The assigned portion fluctuates on scale at most $`w^\gamma\sqrt d D^\gamma=o(B)`$ by independence. Outside a vanishing event the assigned mass is at most half. The spare portion then fluctuates on scale at most $`C S^{1-\gamma}w\sqrt{dD}`$ by the mean value theorem and the second moment bound. Below one this divided by $B$ is $`O(h(Sw)^{1-\gamma}/\sqrt S)=o(1)`$. Above one it is $`O(V/\sqrt h)`$, so first take $`B\ge V`$. These scale statements imply concentration by Chebyshev. Choosing the closer center from any estimate gives a test. By (8) the sum of testing errors is at least $`1-o(1)`$, so with constant probability under one prior the absolute estimation error is at least a constant times $B$. This gives the squared bias lower bound where needed.

## Variance and restriction

Here is the sign argument of [Issartel, Theorem 2 and Section 8](https://arxiv.org/pdf/2611.25063v1#page=20) specialized to (2). Choose $`m=\lfloor S/2\rfloor`$ for $`\gamma\lt3/2`$ and $`m=1`$ otherwise. For a vector of independent fair signs $`\epsilon_i`$, consider masses $`(1\pm t\epsilon_i)/(2m)`$ in pair $i$ and zero elsewhere. Compare $`t=1/2`$ and $`t'=t+c\sqrt{m/N}\le3/4`$. The functional is independent of the signs and its derivative throughout this interval is bounded below by a positive constant times $`m^{1-\gamma}`$. Thus the squared difference is of order $`V^2`$.

For each observer use the output at uniform input on these pairs as reference. The density difference equals $`(t'-t)/(2m)`$ times a signed sum of within-pair row density differences each bounded by $`2\alpha`$. The density at $t$ is at least half. Averaging the chi-square bound on KL over signs eliminates cross terms, giving at most $`C\alpha^2(t'-t)^2/m`$ per observer. Add over observers and average also over any independent public seed. For some fixed signs the joint KL is at most $`C c^2`$. Choose $c$ small and apply Pinsker and the two-point test. This proves the $`V^2`$ lower bound, completing (2). Restricting any larger input alphabet to $`\lfloor N^{3/4}\rfloor`$ letters in (2) gives (3) by zero extension.

## What shared randomness buys

Suppose $`\gamma\gt1`$, $`S\ge N^{3/4}`$, and each of five disjoint groups of $`\lfloor n/5\rfloor`$ observers has its own independent public hash into $`m=2^{\lfloor(3/4)\log_2 N\rfloor}`$ buckets. For example use a uniform binary matrix of $`\log_2 m`$ rows and $`\lceil\log_2 S\rceil`$ columns on distinct binary labels. Two letters collide with probability $`1/m`$. This uses altogether $`5(\log_2 m)\lceil\log_2 S\rceil`$ shared bits. Each observer sends $m$ private signs for its bucket and unused observers may be silent. Within each group apply (2) with alphabet $m$ and, for example, $`\delta=1/8`$. Conditional on the hash, samples have the bucket law $q$, and root mean squared error for $`F(q)`$ is at most a constant times $`b_N=(N\log^3 N)^{(1-\gamma)/2}`$. Indeed the group effective size is comparable to $N$ and $`(3/4)\max(3-2\gamma,0)\lt2-\gamma`$.

Let $`C_i`$ be other mass in the bucket of letter $i$. Since $`0\lt\gamma-1\lt1`$, subadditivity and Jensen give

```math
 0\le \mathbb E[F(q)-F(p)]
 =\sum_i p_i \mathbb E[(p_i+C_i)^{\gamma-1}-p_i^{\gamma-1}]
 \le\sum_i p_i (\mathbb E C_i)^{\gamma-1}
 \le m^{1-\gamma}\lesssim b_N .
```

Each estimate thus has expected absolute error $`O(b_N)`$ against the original target. For their median the tail at $`u b_N`$ is at most $`\min(1,C/u^3)`$ by Markov, independence and the union bound over triples. Integrating gives squared error $`O(b_N^2)`$, matching (3). The worst input is chosen before the hashes. Randomness shared by many observers in a group generally destroys conditional independence given the inputs alone. Fixing one hash lets an adversary put both letters of a uniform pair in the same bucket. This comparison therefore leaves the independent model open in the indicated range.

## Evidence and remaining test

The upper bound uses the two bias controls together with a seventh-order large-cell correction and a covariance bound for products of private reports. The lower bound uses spare cells to absorb mass variation without giving the private observer an illegal input. The independent product comparison, polynomial method and sign test have the cited precedents. No later direct solution was located in the preprint and related private power-sum searches. Priority and independent review of the combined rates remain open.

[SYNTH (4)](j20-synth-power-mass.md) quantifies a limitation of this particular raw polynomial estimator. On a point mass the null coordinates are independent fair signs. Even its degree-two noise alone costs a factor of order $`S h^5/N`$ relative to $`r^{2\gamma-2}`$ in variance for order $S$ selected nulls. That calculation is specific to the raw inputs and polynomial. To reopen the remaining independent case, seek a way to estimate the aggregate of small masses without that null cost or to replace the shared folding argument by fixed independent channels with the same worst-input guarantee. A lower bound using only a single hard prior against all mechanisms would have to contend with the public upper bound.

The companion `.lean` checks the nonnegative spare probability, both moment conversions and the second moment bound for finite witnesses. The companion `.py` checks finite witnesses, 930 private transcripts, 492 Taylor ratios and the collision identity on 6,560 weighted inputs for public folding using exact rational arithmetic. These checks leave the asymptotic risk proof by hand.
