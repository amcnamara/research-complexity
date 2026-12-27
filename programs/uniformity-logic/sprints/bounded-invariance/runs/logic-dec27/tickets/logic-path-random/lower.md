# Why a bounded number of calls fails

Put $`N=2^{u^2}`$ and $`t=u!`$ for $`u\ge2`$. On each orbit $O$ of labelled digraphs with loops allowed, let $`\mu_O`$ be the mean of the signs $`(-1)^{f(G)}`$ of the source bits. Weight the orbits by $`|O|/N`$. A uniform permutation sends each fixed graph to a uniform point of its orbit, by equal stabilizer sizes. Conditional on the orbit the two graph samples are therefore independent uniforms. For a compiler outputting a bit on each labelling of one directed path, let $p$ be the positive fraction, $`\Phi=1-2p`$ and $D$ the probability of unequal bits from **two independent uniform** labellings. Thus

```math
S=\mathbb E_O\mu_O^2=1-2\Delta,\qquad
D=2p(1-p)=\frac{1-\Phi^2}{2}.
```

The worst-case relative error $\epsilon$ together with zero preservation on invariant tables gives

```math
|\Phi^2-S|\le\epsilon(1-S). \qquad (1)
```

The sign of $\Phi$ can depend on the entire table. All Boolean tables at a single size are legitimate for worst-case testing. Each extends by zero elsewhere to a fixed clocked polynomial-time source by finite lookup. The compiler's access to the table is solely by its charged calls.

## A quantitative obstruction

For a cap $`q\ge1`$ of nonadaptive calls per labelling let $`m=\min(q,\lceil\sqrt{16q\ln(2q)}\rceil)`$. Regardless of path length and computation time,

```math
\epsilon\ \ge\ \frac{1}{32m^2}-(u+1)2^{-u}-2q\sqrt{t/N}. \qquad (2)
```

In particular a cap bounded on any infinite subsequence fails. For polynomially bounded $q$ this gives $`\Omega(1/(q\log(2q)))`$. Even when the goal is just the zero equivalence, one call cannot suffice. If the common answer of all labellings on invariant tables is constant, each single-query function is constant since both possible replies occur there. Otherwise all labellings must query the same orbit, since the invariant values on distinct orbits vary independently. A change on a second nontrivial orbit goes unseen. The path and its complement already give two such orbits.

### Disjoint switches and collisions

For each orbit let $`w_O`$ be the probability of touching it on a uniform labelling, before any answers. Their sum is at most $q$. Fix to zero all orbits with $`w_O\gt\alpha=\sqrt{t/N}`$. These have total mass at most $`qt/(\alpha N)=q\alpha`$. On every remaining orbit independently switch between an all-zero table with probability $x$ and a fixed table with $`\lfloor |O|/2\rfloor`$ ones otherwise. This family includes the all-constant endpoint and disjoint mixtures at every density, down to individual switched orbits.

The resulting expectation satisfies $`\mathbb E S=x+(1-x)b`$ with $`0\le b\le q\alpha+(u+1)2^{-u}`$. Indeed, the squared mean of the balanced template is at most $`1/|O|^2`$, contributing at most $`1/N`$ per orbit. Every orbit has a representative whose loop bits are sorted, so there are at most $`(u+1)2^{u^2-u}`$ orbits.

Write $`P(x)=\mathbb E\Phi`$ over these switches. The variance of $\Phi$ is the average over two independent ranks of the covariance of their output signs under the switches. Disjoint sets of unfixed orbits give zero covariance. Each remaining covariance is at most one by Cauchy–Schwarz. Hence

```math
\mathop{\mathrm{Var}}\nolimits(\Phi)
 \le\sum_{w_O\le\alpha} w_O^2\le q\alpha,\qquad
\|P^2-x\|_{[0,1]}\le \epsilon+(u+1)2^{-u}+2q\alpha,
```

using (1) and the supremum norm. This controls possible changes of sign, including a compiler that complements many of its answers based on a frequently queried orbit. Directly taking a square root of the average in (1) would lose that control.

For a fixed traversal the sign depends on at most $q$ independent switches. Pad with ignored independent switches to $q$ and condition on the number choosing constant. The conditional distribution of their positions is uniform. Averaging the conditional signs also over traversals gives

```math
P(x)=\sum_{j=0}^q b_j\binom qj x^j(1-x)^{q-j},\qquad |b_j|\le1.
```

This identity extends to both endpoints by continuity.

### Effective degree and the negative test point

A proof using degree $q$ alone already rules out constant budgets. For the stronger bound, write $`R(\theta)=P((1-\cos\theta)/2)`$. This is an even real trigonometric polynomial of degree at most $q$ on the real line. For real $`v,w`$, the two complex arguments $`z=(1-\cos(v+iw))/2`$ and $`1-z`$ have moduli summing to $`\cosh w`$, by the half-angle identities. Hence

```math
|R(v+iw)|\le(\cosh w)^q\le\exp(qw^2/2)
```

by the series for $\cosh$. The Fourier coefficient of index $j$ on that line is the real-line coefficient times $`e^{-jw}`$, directly by the finite expansion. Take $`w=-j/q`$ to bound the real-line coefficient in modulus by $`\exp(-j^2/(2q))`$. Truncating to $`|j|\le m`$ leaves a polynomial $`B(x)`$ of degree at most $m$ in $`x=(1-\cos v)/2`$, since each cosine is a polynomial in $`\cos v`$. Its uniform error from $P$ on the interval is zero for $`m=q`$, and otherwise at most $`2q(2q)^{-8}=1/(128q^7)`$. Consequently $`\|B^2-P^2\|\le3/(128q^7)`$.

The real polynomial $`U(x)=B(x)^2-x`$ has degree at most $2m$. At $`x_*=-1/(4m^2)`$ it is at least $`1/(4m^2)`$. Under the map $`y=1-2x`$ the interval becomes $`[-1,1]`$ and the test point becomes $`y_*=1+1/(2m^2)`$. Growth from the interval to $`y_*`$ is bounded by the Chebyshev factor

```math
T_{2m}(y_*)=\cosh(2m\mathop{\mathrm{arcosh}}\nolimits y_*)\le\cosh 2\lt4,
```

since $`\cosh(1/m)\ge y_*`$. To see the growth inequality, if it failed, scale the transformed polynomial to equal $`T_{2m}`$ at $`y_*`$ while having norm strictly below one on the interval. The difference then changes sign between every successive pair of the $`2m+1`$ cosine extrema and has the additional exterior root, impossible. Thus $`\|U\|\ge1/(16m^2)`$. Subtracting the truncation error for the square and using $`m\le q`$ proves (2).

## Exact equality and sparse tables

A directed path on $u$ vertices has a free orbit of even size $t$ for every $`u\ge2`$. Make this one orbit balanced and the rest constant. Then $`S=1-t/N`$. Any rational square root of a dyadic rational with denominator dividing $`2^{u^2}`$ has reduced denominator dividing $`2^{\lfloor u^2/2\rfloor}`$. Its absolute value below one is separated from one by at least $`2^{-\lfloor u^2/2\rfloor}`$. But $`t\le2^{u(u-1)/2}`$ by multiplying $`i\le2^{i-1}`$, so even $`1-S`$ is smaller than this gap. No finite population of deterministic path bits can give exact equality $`D=\Delta`$ for that table, with any call budget. The requested equivalence of zero events is weaker.

One flip on the same free orbit gives $`\Delta=2(t-1)/(Nt)`$. In contrast, balancing all orbits as far as possible gives $`\Delta\ge(1-(u+1)2^{-u})/2`$. Simply assigning the probability $`p=\Delta`$ to a path bit gives $`D/\Delta=2(1-\Delta)`$, approaching two on the first family and one on the second. Taking $`p=\Delta/2`$ fixes the first limit but leaves the second at $`3/4`$.

## Comparison and checks

[Qian, Riedel and Rosenberg, Sections 1 and 5](https://www.cctbio.ece.umn.edu/wiki/images/a/ab/Qian_Riedel_Rosenberg_Uniform_Approximation_and_Bernstein_Polynomials_with_Coefficients_in_the_Unit_Interval.pdf) discuss bounded Bernstein coefficients for probabilistic circuits. [Vinayak et al., Section 3](https://proceedings.mlr.press/v97/vinayak19a/vinayak19a.pdf#page=4) study estimation from populations of binomial observations. The approximation and moment methods have prior uses. Here the independent inputs arise only after fixing frequently visited orbits in a lower-bound distribution. The squared **common** output mean and the cost of collisions are essential. The previous [two-call cut obstruction](../logic-path-fidelity/lower.md) concerns a prescribed pair of labellings and does not allow arbitrary functions of $q$ calls.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-random/Overlap.lean
```

[Overlap.lean](Overlap.lean) verifies the ordered-pair identity with repetitions and the collision bound after scaling covariances to integers. For rational switch probabilities take $K$ a common denominator, $c$ the largest count for a light orbit and both lists the traversal population. The covariance premise is the independence and sign bound proved above. Both Lean results use `propext` and `Quot.sound`. The probability and approximation arguments are on paper.

Run `python3 -B switches.py` in this directory. The [exact controls](switches.py) check a common sign flip, repeated queries, all 16 remaining switch settings and 17 mixing weights. The ordered overlap probability is $1/2$. Leaving the common sign switch random can give variance one. The arithmetic gap is also checked at sizes 2 through 64.
