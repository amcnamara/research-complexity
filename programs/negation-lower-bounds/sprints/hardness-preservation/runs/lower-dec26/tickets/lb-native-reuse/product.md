# What later uses of the same positions imply

Use [the native experiment](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md). There are $`N=\binom v2`$ edge inputs of HALF-CLIQUE at threshold $`\lceil v/2\rceil`$. At each of $K$ stages $`P_i,Q_i`$ are respectively native yes and no laws. Each mixture component uses a common full-cube positive projection of subcubic bipartite matching on both signs, with all flags essential. Require
```math
\mathbb E G(X)-\mathbb E G(X')\le\epsilon \qquad (1)
```
on every consecutive pair of laws in list order, individually in each forward component and on the actual native laws on intervening links. Tests $G$ use at most $s$ binary AND and OR gates with constants, wires and fan-out free, arbitrary depth, sharing and redesign. Every interior law is used unchanged. Write $`X\preceq_\eta X'`$ for the same test inequality with allowance $`\eta`$. Mixing gives (1) on every native link.

## A comparison with independent blocks

Choose **any deterministic** sets $`S_i`$ of physical positions, possibly empty. These can be designated data sets including copies. For now they need have no relation to the projections. For $`u\in S_i`$ let $`j_i(u)`$ be the next stage whose set contains $u$, or $`K+1`$ if none. Group positions by this next index.
```math
B_{ij}=\{u\in S_i:j_i(u)=j\},\qquad
R_{ij}=\bigcup_{\ell\gt j}B_{i\ell}.
```
For $`i\lt j\le K`$ suppose on input $`P_j`$ that the joint law on $`B_{ij},R_{ij}`$ is bounded above in positive tests by the product of its two marginal laws, up to $`\eta_{ij}`$. We can always take zero for an empty block. For example it suffices that at each $j$ the inputs on $`S_j`$ are independent of the outside on the **yes** side. Their dependence inside the set is unrestricted. Independence on a larger active set also suffices if $`R_{ij}`$ avoids it.

Define $`H_i`$ on $`S_i`$ by taking independent blocks with laws $`P_j|_{B_{ij}}`$ for $`i\lt j\le K`$. Set the last block $`B_{i,K+1}`$ to ones. Then
```math
P_i|_{S_i},\ Q_i|_{S_i}\ \preceq_{\delta_i}\ H_i,\qquad
\delta_i=2(K-i)\epsilon+\sum_{j=i+1}^K\eta_{ij} . \qquad (2)
```
The assertion holds unchanged on any subset of $`S_i`$. No stochastic ordering of a pair of samples is assumed.

Indeed advance to the next $`P_j`$ along the list, testing only the remaining positions. Apply the stated product comparison. Keep an independent copy of the peeled block with the indicated marginal law. For every fixed value of that block and of all previously peeled blocks the residual test is positive at the original price by substitution. Average the next comparisons against those independent values. Continue with $`R_{ij}`$. The last positions can always be raised to one for an upper bound. Each link was charged at most once. This proves (2). These products are **bounds** on single test expectations. They never replace an interior law in the experiment.

For a lower bound, reverse the list and complement every physical input. Dualizing a positive test by swapping AND with OR and the constants reverses the comparison without changing its price. This gives a product on **previous** blocks, using the no laws and zero on never previously used positions, subject to the corresponding lower product comparisons on the no side.

## The total allowance for the means

Write $`p_{iu}=\Pr_{P_i}[x_u=1]`$ and $`p_{K+1,u}=1`$. Let $`w_i`$ be the positive part of the mean difference $`\mathbb E|H_i|-\mathbb E_{P_i}\sum_{u\in S_i}x_u`$, where the second expectation counts only the indicated positions. Then
```math
\sum_i w_i\le \sum_i\sum_{u\in S_i}(p_{j_i(u),u}-p_{iu})_+
\le N+2KN\epsilon . \qquad (3)
```
For one physical position, differences telescope along its list of uses to at most one. The negative parts sum to at most $`2K\epsilon`$ since (1) holds on the wire and the intervening intervals are disjoint for that position. Sum over all $N$ positions. In particular one may use a different subset at every measured stage in (3), keeping the original next indices, by bounding with the same positive parts. Indicator pins, control edges and spare coordinates use this same budget. The final all-one substitution accounts for at most $N$ last occurrences even if every stage drops some of its old positions.

At $`K=\lfloor N/\log_2 N\rfloor`$ and $`\epsilon\le1/N`$ the average of $`w_i`$ is $`O(\log N)`$. This conclusion uses the wire comparisons only. It needs no decorrelation hypothesis.

## Small lower tail forces small variance

Here is the quantitative reason the independence in (2) can be useful. Let $T$ be a sum of independent variables each supported in an interval of length at most $b$, where $`b\ge1`$. Use natural logs in this calculation. Suppose for some $`D\ge0`$ and $`l\ge1`$ that
```math
\Pr[T\lt a]\le e^{-l},\qquad \mathbb E T\le a+D .
```
For $`l\ge 2000`$ its variance $V$ satisfies
```math
V\le 10000(b^2l+D^2/l). \qquad (4)
```
Constants here are loose. Suppose the opposite and tilt the law by density proportional to $`e^{-tT}`$ for $`0\le t\le\theta=(4D+12\sqrt V)/V`$. We have $`b\theta\le1`$ by the assumed bound. Each summand stays independent, with density ratio between $`e^{-1}`$ and $`\mathrm e`$. Using the minimum mean squared distance to a constant for each variance gives
```math
V/\mathrm e\le \mathop{\mathrm{Var}}_t(T)\le\mathrm e V .
```
Differentiation of the tilted mean gives minus this variance. At $`t=\theta`$ the mean is therefore below $`a-4\sqrt V`$. Chebyshev gives tilted mass at least one half to $`T\lt a`$. The relative entropy of this law with respect to the original is at least $`l/2-\ln 2`$, by grouping on this event and its complement and applying convexity of $`x\ln x`$. On the other hand its derivative in $t$ is $`t\mathop{\mathrm{Var}}_t(T)`$ by differentiating the log normalizer. Thus the relative entropy is at most
```math
\mathrm e\theta^2 V/2\le\mathrm e(16 D^2/V+144)\lt l/2-\ln 2 ,
```
a contradiction.

In particular suppose $`s\ge 2N^2`$ and for a stage $i$ the selected weight on $`P_i`$ is at least $a$ except with probability $`\tau`$, with mean at most $`a+L`$. Count ones by a unary prefix table. By (2) its independent upper sum has lower tail at most $`\delta_i+\tau`$, and its mean is at most $`a+L+w_i`$. With $`\delta_i+\tau\le N^{-c}`$ for fixed $`c\gt0`$, $`L+w_i=O(\log N)`$ and all nonterminal blocks of bounded size, (4) gives $`O(\log N)`$ variance. The terminal positions are constants. In the singleton case the sum of the smaller bit probabilities is at most twice this variance. The same comparison holds for a partition into independent blocks of bounded size with their integer counts in place of the bits. For a block count $C$, two independent draws differ with probability at most $`2\mathop{\mathrm{Var}}(C)`$ by squaring the integer difference. This bounds the probability of missing its mode.

The lower-tail assumption concerns the observed sum on one side. A fixed weight suffices. A bound on **mean gain** does not by itself control this tail.
