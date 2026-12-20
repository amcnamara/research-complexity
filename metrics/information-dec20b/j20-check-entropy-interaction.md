# Sequential private entropy checked with explicit paired priors

CHECK · `j20-check-entropy-interaction` · 20 December 2026 · start `031d836d6`. **Confirmed** [VALUE](j20-value-entropy-interaction.md) `15cc9a737`. Earlier exposure includes [the independent check](j20-check-private-entropy.md) `f0732f528` and adaptive moment comparisons. I froze normalization of the hard pair, dependence after the pilot, zero masses and the large sample limit before opening the proof.

For large $S$, $`0\lt\alpha\lt1`$ and $`N=n\alpha^2\ge S^2\log S`$ let $`h=\log S`$, $`\sigma=N^{-1/2}`$, $`U=S\sigma h^{-3/2}`$. Each of $n$ fresh users answers once from one iid observation through a channel with probability ratios bounded by $`e^\alpha`$ given every previous transcript and public tape. All logs here are natural. The minimax expected squared error over the simplex for Shannon entropy has order

```math
 U^2+\sigma^2\log^2 N .
```

One channel choice after a pilot suffices. Access to past replies is free. [Issartel v1, Section 1.1 and Corollary 3](https://arxiv.org/pdf/2611.25063v1#page=12) concern independent channels, with lower bound of order $`U^2+S\sigma^2\log^2(eN/S)`$ matched by `f0732f528`. That published lower is taken as input only for this comparison.

## Explicit matched alternatives

Take $`k=\lceil4\log_2 S\rceil`$, $`m=\lfloor S/3\rfloor`$, $`b=10^{-3}\sigma\sqrt h`$. Put masses $`b(1+t_j),b(1-t_j)`$ on each of $m$ disjoint pairs and place $`1-2mb`$ on a spare letter. Remaining cells can be zero. I allow $`-1\le t_j\le1`$. Thus all draws are valid before normalization and changing one parameter moves only that pair.

Instead of approximation duality on the half interval in [Lemma D.1](https://arxiv.org/pdf/2611.25063v1#page=30), draw a uniform angle tilted by one of two nonnegative densities

```math
 F_k(2\theta)(1\pm\cos(4k\theta)),\qquad  F_k(v)=\frac1k\left|\sum_{j=0}^{k-1}e^{ijv}\right|^2,
 \qquad t=\cos\theta.
```

Both integrate to one since the kernel frequencies have magnitude below $`2k`$. The difference of cosine moments at nonnegative frequency $j$ is zero for odd $j$ and equals $`(1-|j-4k|/(2k))_+`$ for even $j$ by expanding the square. In particular all power moments of $t$ through degree $k$ agree. For even $j$ between $`3k`$ and $`5k`$ the cosine gap is at least one half.

By the absolutely convergent shifted Chebyshev expansion checked at `f0732f528` using [Wihler et al., Proposition 3.1](https://arxiv.org/pdf/1209.2575v4#page=6), the pair entropy has cosine coefficient $`-4b/[j(j^2-1)]`$ at even $`j\ge2`$ and zero at odd frequencies. Indeed the arguments of the entropy terms after scaling by $`2b`$ are $`(1\pm\cos\theta)/2`$, and their logarithmic scale corrections sum to a constant. Every contributing coefficient has the same sign. The pair expectation gap is therefore at least $`2b/(125k^2)`$. The range width is $`2b\log2`$ even on this extended interval. Independent copies of either prior give entropy mean gap $`\gtrsim mb/k^2\asymp U`$ and standard deviation $`O(b\sqrt m)=o(U)`$.

## Arbitrary past replies

Change one pair prior at a time, conditioning on the other pair draws, whose distribution is identical in the two neighboring experiments. Fix an independent tape. At each history the conditional law of the next answer is $`P+tA`$ where $P$ is the zero-split answer law, $`A=b(Q_i-Q_j)`$ for the two input rows at that history. Privacy gives $`|A(E)|\le2\alpha b P(E)`$ by using the minimum row probability of the event $E$. Write $`\kappa=2\alpha b`$. Thus $`P\pm A/\kappa`$ are measurable probability kernels even at impossible histories. Independently generate $n$ signs of mean $`\kappa t`$ conditional on $t$. Consume one per step and use the corresponding kernel given the previous replies. Conditional on $t$ the unused signs remain independent of that history. This is a common randomized transformation of the signs for every $t$. No conditioning of the mixed prior on a realized history is needed.

For each sign word $s$ the likelihood relative to fair signs extends to $`L_s(z)=\prod_j(1+\kappa z s_j)`$. On $`|z|=2`$ the mean squared modulus under the fair law is $`(1+4\kappa^2)^n`$. Cauchy's coefficient formula and the triangle inequality therefore bound the mean absolute coefficient at degree $d$ by $`2^{-d}e^{2n\kappa^2}`$. Moment gaps are at most two and vanish through $k$. Thus each replacement costs TV at most $`2^{-k}e^{2n\kappa^2}`$. Here $`2n\kappa^2=8\cdot10^{-6}h`$, so even $m$ costs sum to $`o(1)`$. Choosing the nearer entropy mean shows that an estimator with squared risk below a sufficiently small constant times $`U^2`$ would violate this indistinguishability by concentration and Markov. This also checks the original sign argument, which uses orthogonality and moment gaps at most one on its smaller interval.

At the boundary, transfer $`1/(10\sqrt N)`$ from a point mass to a second cell. The same comparison has $`b=1`$ and the two sign means are zero and $`1/(5\sqrt n)`$. The second likelihood moment under the fair law is at most $`e^{1/25}`$, so TV is below one quarter. The entropy gap is at least $`\sigma\log N/20`$. Taking the maximum of the two squared lower bounds gives the stated order. No conditional scheme with fresh users can eliminate the boundary term.

## Checking the single adaptive query

Set $`R=1000\sigma\sqrt h`$, $`L=\lfloor h/100\rfloor`$ and $`f(x)=-x\log(x/R)`$ with $`f(0)=0`$. The deterministic correction to the sum is $`-\log R`$. The five batches of $`\lfloor n/10\rfloor`$ and $L$ batches of $`\lfloor n/(2L)\rfloor`$ fit the budget. Except the reserved fifth batch, use the sign-vector response with one biased sign of mean $`\alpha/4`$ at the user's cell. Its probability ratios are at most $`(1+\alpha/4)/(1-\alpha/4)\le e^\alpha`$. Scaling by $`4/\alpha`$ and averaging gives means $p$ and covariance caps $`320\sigma^2 I`$ and $`64L\sigma^2 I`$ respectively by the second moments and flooring. The clipped pilot $t$ from the first batch has coordinate tail at most $`2e^{-Ny^2/640}`$ at displacement $y$ and moments $`O(\sigma^j)`$ through order eight.

For $`t_i\lt R/2`$ reuse the degree $L$ product estimator from `f0732f528`. The new small-group covariance divided by $`R^2`$ is at most one in operator norm. For $`p_i\le R`$ the same conditional bias and standard deviation bounds are $`SR/L^2`$ and $`R\sqrt S\,10^L`$, both $`O(U)`$. At $`x=p_i/R\gt1`$ selection probability is at most $`2e^{-390hx^2}`$. The unselected estimate and target have quadratic mean bounded by $`R(10x)^L`$, so mistaken selections contribute at most $`O(RS^{-10})`$ each by independence. No large $`\log N`$ term occurs here.

For the other cells choose the single new channel using $`c_i=-1-\log(t_i/R)`$ on that set and zero elsewhere. Each reserved user gives one sign of mean $`\alpha c_i/(4D)`$ with $`D=2+\log(1/R)`$. Since $`t_i\in[R/2,1]`$ there, $`|c_i|\le D`$. The same conditional privacy bound holds. Rescale the average by $`4D/\alpha`$ to estimate $`\sum_i c_i p_i`$ with conditional variance at most $`320\sigma^2 D^2`$. Importantly this query sums the whole linear term before privatization.

The estimator adds the constants $`f(t_i)-c_it_i`$ and the quadratic and cubic products in (4) using fresh groups. The conditional mean equals the cubic Taylor polynomial at $`t_i`$. The resolvent remainder from `f0732f528` is bounded by $`|p_i-t_i|^4/(3t_i^3)`$, with equality at zero since the polynomial there equals $`t_i/3`$. Its sum has quadratic mean at most $`C S\sigma^4/R^3=O(U)`$.

For degree $`j=2,3`$ put $`x_i=(p_i-t_i)^2`$ and $`v=320\sigma^2`$. Applying [the fresh-group variance telescope (A)](j20-check-private-entropy.md#observations-and-independent-error-accounting) conditionally, the variance of that selected sum is at most

```math
 C R^{2-2j}\sum_i ((x_i+v)^j-x_i^j)
 \le C jv R^{2-2j}\sum_i(x_i+v)^{j-1}.
```

Averaging the pilot gives $`O(S\sigma^2(\sigma/R)^{2j-2})=O(U^2)`$. The last inequality follows from $`h^2=O(S)`$. These estimates handle shared groups by the triangle inequality in quadratic mean. They multiply no pilot or Taylor errors by $D$. Only the one fresh scalar query carries $`D=O(\log N)`$, proving the upper for arbitrarily large $N$.

At $`\log N\asymp S`$ the ratio of independent to sequential minimax risks has order $S$, while at polynomial $N$ both are dominated by the first term. [Butucea and Issartel v2, Theorem 2.4](https://arxiv.org/pdf/2107.03940v2#page=9) use pilot-dependent replies for powers greater than one. Here the entropy derivative needs a bounded pilot-selected range plus a separate treatment of singular cells. No price for sending the pilot, smaller-sample regime, repeated access or priority is assessed.

[Python](j20-check-entropy-interaction.py) verifies 1,323 exact moment cancellations, 1,280 adaptive sign comparisons including endpoints and nine log-scale arithmetic controls. [Lean](j20-check-entropy-interaction.lean) checks the central frequency band, zero-cell arithmetic and cubic variance inequality with only standard axioms. Run `python3.13 -B metrics/information-dec20b/j20-check-entropy-interaction.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent checks replayed. The series input, probabilistic comparison and minimax arguments are hand proofs.
