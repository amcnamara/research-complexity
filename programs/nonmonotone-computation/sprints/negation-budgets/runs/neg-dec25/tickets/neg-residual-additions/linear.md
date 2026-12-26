# Joint cost of exchanges and avoiding certified cells

**Sharpening [the repair result](repair.md).** Assume $`b\le n/64`$, $`t=w/n\to\infty`$, $`t=o(n)`$ and $`L=n^2-w\gt n+b`$. Under the budget premise of (4), the same adverse continuation forces

```math
q\ge\exp((1-o(1))t).                                               \qquad (9)
```

In particular $`b=\lfloor n/64\rfloor`$ still gives log worst-case minimum total cost $`(1+o(1))t`$ for $`t=o(n^{1/16}\ln n)`$. This includes the expected budget and fixed pointwise error of the [interface](repair.md#interface). For $`t=\Theta(n)`$ the earlier exponential call bound and polynomial cutoff still apply. No optimality is claimed for the fraction $`1/64`$.

The elementary proof separates a large change probability from a few allowed hits. At a fixed linear allowance this loses a constant in the exponent. We charge each avoided cell **after** fixing where an exchange could occur on a random board. Only the affected rows and columns lose their charge. We first give the matching estimate that makes this conditioning possible.

## An edge marginal with exceptional degrees

Let $G$ be a balanced bipartite graph of side $`n-o(n)`$ with a perfect matching. Assume all degrees are at least $`a n`$ for a fixed $`a\gt0`$. For a fixed $`0\lt p\lt1`$ suppose uniformly over all pairs of vertex subsets on opposite sides that

```math
e(S,T)=p|S||T|+o(n^2).
```

If $`\rho`$ is a uniform perfect matching, for every edge $`(i,j)`$ with endpoint degrees $`d_i,d_j`$ we have uniformly

```math
\Pr[\rho(i)=j]=(1+o(1))\,\frac{pn}{d_i d_j}.                       \qquad (10)
```

For the super-regular case compare [Kim, Kühn, Osthus and Tyomkyn, Theorem 4.3](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/43085047/blowupdecomposition_16Jul2017.pdf#page=10). See also [Granet and Joos, Theorem 1.1](https://arxiv.org/pdf/2301.10131#page=1) for regular robust expanders. A forbidden set can concentrate in a few entire rows. We need (10) even after some degrees fall well below $`pn`$. The following direct calculation uses a switch on four rows. No priority claim is intended.

Write $`N(v)`$ for a neighbor set. For every fixed column set $T$, all but $`o(n)`$ rows have degree $`p|T|+o(n)`$ into $T$, and conversely for row sets. The bounds are uniform in $T$, though the exceptional vertices can depend on it. Indeed for cut discrepancy $`\lambda n^2`$, sum the deviations above $`\sqrt\lambda n`$ on their row set, then do the same with the negative deviations. In particular all but $`o(n)`$ vertices have degree $`pn+o(n)`$.

Given $`\rho`$ omitting the edge, put $`h=\rho^{-1}(j)`$ and $`c=\rho(i)`$. For distinct rows $`i,h,u,v`$ switch to

```math
\tau(i)=j,\quad \tau(h)=\rho(u),\quad
\tau(u)=\rho(v),\quad \tau(v)=c .
```

All remaining pairs stay put. Count only permitted switches. There are $`p d_h d_c+o(n^2)`$ choices. Indeed count edges from $`\rho^{-1}(N(h))`$ to $`\rho(N(c))`$ for the middle pair $`(u,\rho(v))`$, discarding $`O(n)`$ collisions.

For fixed $`\tau`$ using the edge, put $`H=N(j)`$ and $`V=\tau^{-1}(N(i))`$. The reverse switch needs $`h\in H`$, $`v\in V`$, $`(u,\tau(h))`$ and $`(v,\tau(u))`$ present. Up to $`O(n^2)`$ collisions its number of triples is

```math
\sum_u |N(u)\cap\tau(H)|\,|N(\tau(u))\cap V|
=p^2d_jd_i n+o(n^3).
```

Use the two degree estimates simultaneously outside $`o(n)`$ choices of $u$. The reverse recovers the original matching by sending $`i,h,u,v`$ to $`\tau(v),j,\tau(h),\tau(u)`$ respectively. These switch counts therefore sum to the same total in the two directions.

First, the reverse count is $`\Omega(n^3)`$ and the forward count is $`O(n^2)`$. This bounds the probability of every edge by $`O(1/n)`$. Thus with probability $`1-o(1)`$ the edge is absent and both $h$ and $c$ have degree $`pn+o(n)`$, since only $`o(n)`$ possible partners on each side are exceptional. The average forward count over **all** matchings, zero on those containing the edge, is $`p^3n^2+o(n^2)`$. Dividing by the reverse count gives (10).

## Avoidance under conditioning

Assume the same cut estimate with **all** degrees $`pn+o(n)`$. For any set of $`v=O(w)=o(n^2)`$ present cells, the probability of avoiding them all is at most

```math
\exp\big(-(1-o(1))v/(pn)\big).                                     \qquad (11)
```

To prove this, reserve each edge independently with a fixed small probability $`\alpha\gt0`$. With probability tending to one each vertex keeps at least $`\alpha pn/2`$ reserved edges by concentration. With probability at least one half at most $`2\alpha v`$ marked cells are reserved by Markov's inequality. Fix a reservation meeting both conditions. Delete the unreserved marked cells one at a time. The cut discrepancy increases by at most $v$, the maximum degree remains at most $`pn+o(n)`$, and the minimum degree stays linear. Conditional on survival we have a uniform matching of this graph. If none remain the bound is immediate. Otherwise (10) gives loss at least $`(1-o(1))/(pn)`$ per deleted edge, uniformly over these graphs for fixed $`\alpha`$. Multiply survival fractions, then let $`\alpha`$ decrease to zero after taking the asymptotic bound. This gives (11) uniformly, including $`v=0`$ by inspection.

## Charging both events in one call

Use $k$, $s$, $`D(P)`$ and $Y$ as in [the call argument](repair.md#transfer-to-the-shared-circuit). Thus $`1\le k=o(t)`$, $`s=(1-o(1))w`$, $Y$ is monotone with allowance $b$ on all boards, and the sets $`D(P)`$ are fixed before the test. Call $P$ eligible if $`|P|\le k`$ and $`|D(P)|\ge s`$. For each eligible $P$ fix any subset $`F(P)\subseteq D(P)`$ of size $`f=\lceil s\rceil`$.

We bound the probability for a uniform permutation $`\pi`$ of both conditions below.

* There exists an eligible $`P\subseteq\pi`$.
* A permutation $`\sigma\subseteq Y(\pi)`$ avoids **every** $`F(R)`$ with $`R\subseteq\pi`$ eligible.

A spurious positive representation at the call before closure, outside earlier errors, implies both conditions. For more than $`4t`$ changes the [linear tail calculation](exchanges.md#parameters-used-in-repair) with omission probability $`1/8`$ gives at most $`2^{1-4t}+e^{-n/60}`$. It remains to bound the event with exactly $m$ changes for $`0\le m\le\min(b,4t)`$.

**Planting.** Fix one such witness $`\sigma`$ on each successful $`\pi`$. Now take $`p=1/2`$ and plant $`\pi`$ in a board $X$, including every other cell independently with probability $p$. With probability $`2^{-m}`$ all $`m`$ new edges $`C=\sigma\setminus\pi`$ are omitted. As [before](exchanges.md#sample-the-board-after-choosing-the-witness), conditional on $X$ alone the permutation is uniform in it.

Except with probability $`\exp(-\omega(t))`$, $X$ has the following properties simultaneously.

1. All degrees are $`pn+o(n)`$ and the cut discrepancy is $`o(n^2)`$.
2. For **every** eligible $P$, $`|F(P)\cap X|\ge(p-o(1))w`$.

For example take $`\gamma=(t/n)^{1/8}`$. Conditional on the planted matching use Hoeffding deviations of $`\gamma n`$ on degrees, $`\gamma n^2`$ on cuts, and $`\gamma f`$ below $`pf`$ on the fixed sets. The plant changes the first two means by at most one and $n$ respectively and only helps the third bound. The exponents have orders at least $`\gamma^2 n`$, $`\gamma^2n^2`$, $`\gamma^2 f`$ respectively, dominating $t$ and the log counts of $`2n`$, $`4^n`$, $`n^{3k}`$ tests in the corresponding families. This uses only the fixed assignment of sets and does not condition on the success event.

**Pinning the changes.** Fix a good $X$. By monotonicity, when all changes are omitted we must have $`C\subseteq Y(X)\setminus X`$. Enumerate at most $`\binom bm`$ choices, ignoring nonmatchings. For a fixed such $C$ on rows $I$ and columns $J$ we need $`\pi(I)=J`$. Its conditional probability given $X$ is at most

```math
m!\left(\frac{1+o(1)}{pn}\right)^m .
```

Indeed apply (10) after fixing each preceding pair of any specified bijection. Deleting at most $`4t=o(n)`$ vertices per side preserves all degrees at $`pn+o(n)`$ and the same cut estimate. Sum over the bijections. For $`m=0`$ this step costs one.

**Revealing a label.** Condition just on $X$ and any feasible specified matching of $I$ onto $J$. We bound the probability that some eligible $`P\subseteq\pi`$ exists and that **outside** $I$ the permutation $`\pi`$ avoids every $`F(R)`$ for eligible $`R\subseteq\pi`$. These are necessary conditions because $`\sigma`$ and $`\pi`$ agree there. The conditional law still gives a uniform matching in the remaining square.

Reveal the pairs in an independent sample of $`\ell=\lceil n\sqrt{k/t}\rceil`$ rows without replacement from all $n$ rows. Include all pinned pairs in the reveal as well. Among eligible subsets of revealed pairs choose $R$ maximizing the number of cells in $`F(R)\cap X`$ off all pinned and sampled endpoints. If there is no such subset the reveal fails. Given any permutation satisfying the necessary conditions, with probability at least $`\exp(-o(t))`$ the reveal finds a set with surviving count at least

```math
(p-o(1))w-2m(p+o(1))n.                                             \qquad (12)
```

Indeed include a fixed witness $P$ in the sample at cost at most $`k\ln(n/(\ell-k+1))=o(t)`$ in negative log probability. Its endpoints cost at most $`2kn=o(w)`$ cells. The expected loss from the other sampled pairs is at most $`2\ell f/(n-k)=o(w)`$ conditional on that inclusion, with at least half the probability losing at most twice this expectation. The pinned endpoints cost at most $`2m(p+o(1))n`$ by the degree bound, giving (12).

In the other direction, condition on the reveal alone in addition to $X$ and the specified pinned matching. When (12) holds, apply (11) in the remaining graph to the selected surviving cells. Deleting $`m+\ell=o(n)`$ or fewer endpoints on each side preserves the needed estimates. The probability of avoidance is at most $`\exp(-t+2m+o(t))`$, valid trivially if (12) is negative. Any qualifying permutation must avoid the selected set outside $I$ even if the reveal picked a different witness. Comparing the two directions costs only $`\exp(o(t))`$. All errors are uniform over the choices and $`m\le4t`$.

**Summation.** Multiply the joint bound by $`2^m`$ for the omission step. The exceptional board term remains $`\exp(-\omega(t))`$. The remaining bound for this $m$ is at most

```math
2^m\binom bm m!\left(\frac{1+o(1)}{pn}\right)^m
   \exp(-t+2m+o(t))
\ \le\ \exp(-t+o(t))\left(\frac{4e^2 b}{n}\right)^m ,
```

with factor one for zero changes. Since $`4e^2/64\lt1`$, summing this geometric bound, the exceptional terms and the long tail gives $`\exp(-(1-o(1))t)`$ per call. Substitute this for $`\xi`$ in [(8)](repair.md#transfer-to-the-shared-circuit) to obtain (9). No conditional independence between a successful call and a large set of certified cells has been assumed.
