# Independent private power sums by uniform subset thinning

CHECK · `j20-check-private-intermediate` · 20 December 2026 · start `97549219f`. **Confirmed** [VALUE (1)](j20-value-private-intermediate.md) `fe060f85b`. I knew the previous ranges from [my review](j20-check-private-powers.md) `4efc4f67e` and the independent-channel model. Before reading I froze risks of an adversary choosing masses after the maps, a hidden shared seed, and correlations within one report and across scales. I check collisions by thinning a deterministic forest and the large-scale variance by resampling one observer.

In [Issartel v1, Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3) reports are independent conditional on iid inputs. Each user has a fixed local kernel and the probability ratio on any output event is bounded by $`e^\alpha`$, $`0\lt\alpha\lt1`$. Write $`N=n\alpha^2`$, $`h=\log N`$, $`r=N^{-1/2}h^{-3/2}`$. For fixed $`1\lt\gamma\lt2`$ and $`D\ge1`$, the minimax mean square error of estimating $`\sum_i p_i^\gamma`$ is

```math
 \Theta_{\gamma,D}\left((N\log^3 N)^{1-\gamma}\right),
 \qquad N^{3/4}\le S\le N^D
```

for sufficiently large $N$. The lower bound by restriction to a smaller alphabet is already checked at `4efc4f67e`. [Section 5.4 and Table 2](https://arxiv.org/pdf/2611.25063v1#page=14) ask about the logarithmic factors. The new implication is the matching independent upper on this polynomial range, including $`S=N^2`$. The smaller alphabet rates there and below one remain as stated in `4efc4f67e`. No uniformity as $`\gamma`$ approaches either endpoint is asserted.

## Scale and cost

Set $`a=\gamma-1`$ and choose $`a\lt b\lt l\lt1`$, $`\epsilon=(1-l)/10`$. Put $`f_q(x)=x-q(1-e^{-x/q})`$ and $`H_q(p)=\sum_i f_q(p_i)`$. Since $`f_q(x)=x f_{q/x}(1)`$ for positive $x$ and $`0\le f_q(x)\le\min(x,x^2/(2q))`$, the integral of $`q^a H_q(p)`$ against $`dq/q`$ equals a positive finite constant times the desired functional. Discard below $r$ at cost at most $`r^a/a`$. The endpoint restrictions on $a$ are both used.

Use dyadic $z$ up to $`1/r`$, with bands starting at $`Q=rz`$ and the last band extending from $`Q\in(1/2,1]`$ to infinity. Allocate $`d=\lceil z^b\rceil`$ independent groups per band of $`u=\lfloor c n z^{-l}\rfloor`$ users each. Their total is at most $n$ for fixed small $c$ by geometric summability. Since $`nz^{-l}\ge N^{1-l/2}h^{-3l/2}`$, rounding preserves $`G=u\alpha^2\asymp Nz^{-l}`$ uniformly. An error in quadratic mean bounded by $`C z^{-b}\min(1,1/q)`$ for each $q$ suffices by Minkowski under integration. The geometric sum costs $`O(r^a\sum_z z^{a-b})`$ and the integrable last tail has the same bound since $Q$ there exceeds one half. This permits using the same reports throughout a band.

## Deterministic distortion, including large occupied sets

Fix $`m=\lceil N^{1/2+\epsilon}\rceil`$. For the $d$ maps to $m$ letters let $`L(A)=\sum_j(|A|-|\pi_j(A)|)`$. The parent's uniform bound $`L(A)\le C|A|`$ for $`|A|\le k=\lceil100h/Q\rceil`$ follows directly. For a fixed set of size $s$ reveal independent uniform images in order within each map. At each specified repetition the conditional probability is at most $`s/m`$. Union over $`Cs`$ such positions costs at most $`(edk/(Cm))^{Cs}`$, or zero if there are too few positions. The factor $`dk/m=O(N^{-\epsilon}h^{5/2} z^{b-1})`$ is bounded by $`N^{-\epsilon/2}`$ for large $N$. The extra factor $`S^s\le N^{Ds}`$ is absorbed by taking the fixed integer $C$ large enough. Thus deterministic tables exist simultaneously for every possible input law by fixing one successful family in each band. This specifies the actual parameters beyond [Berinde et al., Definition 5 and Proposition 6](https://arxiv.org/pdf/0804.4666#page=6).

For $`s=|A|\gt k`$, in each map join the vertices of every nonempty fiber on $A$ by a tree. There are $`L(A)`$ edges counting multiplicities across maps. A uniform subset of size $k$ retains a forest in each fiber. Every surviving edge counts towards subset loss and has survival probability $`k(k-1)/(s(s-1))`$. Consequently

```math
 L(A)\le C\,s(s-1)/(k-1).
```

Mark each letter independently with probability $`1-e^{-p_i/q}`$ in the proof only. Its image hits a bin with probability one minus the product of the no-hit probabilities, exactly $`1-e^{-p^{(j)}_{\rm bin}/q}`$. The mean increase in $H_q$ across maps is $`q\mathbb E L(A)/d`$. Since $`\mathbb E s\le1/q`$ and $`\mathbb E s(s-1)\le1/q^2`$, small sets contribute at most $`C\min(1,1/q)/d`$ using zero loss on singletons. Larger sets contribute at most $`C/(dq(k-1))`$, also within budget since $`k-1\ge1/Q`$ and $`q\ge Q`$. This covers profiles adversarially concentrated on collisions. Even $`k=\lceil2/Q\rceil`$ would suffice for this argument.

## Independent release and one-report variance

Each folded letter $i$ has a distinct binary vector $`v_i`$ of length $`\lceil\log_2 m\rceil`$. Send a uniform such-length vector $w$ and a bit $s$ so the pair has density $`1+\alpha Z_i/4`$ relative to uniform, with $`Z_i=(-1)^{s+w\cdot v_i}`$. The log likelihood ratio is at most $`2(\alpha/4)/(1-\alpha/4)\le\alpha`$. The full vector $w$ is sent in the message. Every user draws it independently and the group map is fixed. Thus at $`S=N^2`$ the cost per used user is still exactly $`1+\lceil\log_2 m\rceil`$ bits with no common coins. For folded mass vector $x$, $`Y=4Z/\alpha`$ has mean $x$ and second moment matrix $`16I/\alpha^2`$. Distinct characters are orthogonal and every third moment of signs under the uniform reference vanishes by summation over the last bit.

For $`q\ge B/\sqrt{Gh}`$, $`16/B^2\le\epsilon`$, use (6). Its total bias is at most $`1/(uq)`$ by the log comparison on $`[0,1/2]`$, since $`uq\ge Gq\to\infty`$ and $`\sum_i x_i^2\le1`$. Holding all other reports fixed, the coefficient of $`Y_{gi}`$ is

```math
 c_{gi}=\frac1u\left(1-\prod_{j\ne g}(1-Y_{ji}/(uq))\right).
```

The product has mean $`(1-x_i/(uq))^{u-1}`$. Each factor has squared mean at most one and variance at most $`16/(\alpha^2u^2q^2)`$. Expanding the product of second moments minus the product of squared means gives variance at most $`e^{16/(Gq^2)}-1`$. Therefore

```math
 u^2\mathbb E c_{gi}^2\le \min(1,x_i/q)^2+\frac{16}{G q^2}e^{16/(Gq^2)}.
```

The total variance is bounded by the sum of expected conditional variances with all but one report fixed. Indeed the successive reveal martingale differences are conditional averages of the changes after centering out just that report. Apply Jensen then sum squared differences. Using the covariance bound in the linear form and averaging independent groups gives

```math
 \frac{16}{dG}\left[\min(q^{-1},q^{-2})+
 \frac{16m}{Gq^2}e^{16/(Gq^2)}\right].
```

The cancellation of the singleton coefficient uses exactly the same report for the linear and product terms. The second term includes every empty cell. Dividing bias and standard deviation by the desired scale, it suffices that both

```math
 N^{-1/2}h^{3/2}z^{l+b-1},\qquad  N^{-1/2+2\epsilon}h^3 z^{2l+b-2}
```

stay bounded. For nonpositive powers of $z$ this follows at one. Positive powers are worst at $`\sqrt N h^{3/2}`$ where the polynomial exponents in $N$ are strictly negative by $`l+b\lt2`$ and $`2l+b+4\epsilon\lt3`$.

## Small-scale risk

Here $`q\lt B/\sqrt{Gh}`$ implies $`z^{1-l/2}\lesssim h`$, so $z$ is at most polylogarithmic. Take $`R=A\sqrt{h/G}`$, $`A\ge1000\max(B,1)`$, $`L=\lfloor h/1000\rfloor`$. Then $`(A/B)h\le R/q\lesssim h^2z^{l/2-1}`$. The pilot on half the reports has clipped mean $t$ with coordinate tail at most $`2e^{-Gy^2/128}`$ at error $y$ by Hoeffding, including flooring. Independent remaining groups of size $`\lfloor u/(2L)\rfloor`$ give scaled means $`W_g/R`$ with covariance at most $`64L/(GR^2)`$ times identity, at most identity.

For $`v=x/R\in[0,1]`$ use $`f_q(x)=x(1-\int_0^1 e^{-sRv/q}\,ds)`$. With $`\cos\theta=1-2v`$ and a fair sign walk of Poisson mean step count $`\nu=sR/(2q)`$, the characteristic function at $`\theta`$ is $`e^{-sRv/q}`$. Its fourth derivative at zero gives fourth moment $`3\nu^2+\nu`$. Keeping absolute displacements below $L$ gives a Chebyshev expansion of degree at most $`L-1`$, with tail bounded by $`C (R/q)^2/L^4\lesssim z^{l-2}\le z^{-b}`$. Multiplication by $x$ keeps the approximation error proportional to mass, eliminating a factor of $m$ in summed bias. The shifted recurrence bounds the coefficient sum by $`2\cdot7^L`$ after extracting $R$.

When $`t_i\lt R/2`$ use products over fresh groups for powers of $`x_i/R`$. On cells with $`x_i\le R`$ the conditional bias sum is within budget. For every nonempty subset of centered factors the root second moment of their sum over such selected cells, with the remaining mean factors, is at most $`\sqrt m`$. Condition on all but one centered vector to use covariance domination, then independence to bound each remaining diagonal product. Expansion and the triangle inequality give $`2R\sqrt m\,14^L=o(z^{-b})`$, since $`R\sqrt m=O(N^{-1/4+\epsilon/2}\sqrt{h z^l})`$. For $`v=x_i/R\gt1`$ the unselected estimator's quadratic mean is at most $`2R(10v)^L`$. Multiplication by the square root of the erroneous selection probability $`2e^{-A^2hv^2/512}`$ dominates this and the target, leaving at most $`O(RN^{-10})`$ per cell.

When $`t_i\ge R/2`$ use $`W_{1i}-q`$. Conditional centered error summed here costs at most $`R\sqrt m`$, including dependence on the same group in polynomial estimates by the triangle inequality. If $`x_i\ge R/4`$ the bias is at most $`qN^{-250}`$. Otherwise selection probability is at most $`2e^{-A^2h/2048}`$ and absolute bias at most $q$. Summing these bounds covers nulls and random pilot mistakes without conditioning on a favorable pilot. This proves (2) and hence (1).

## Evidence and scope

[Python](j20-check-private-intermediate.py) checks 2,202 sets and 34,527 subsamples, and the direct expectation and conditional variance bounds over 42,048 private transcripts, all by exact arithmetic. [Lean](j20-check-private-intermediate.lean) checks forest survival accounting, one-report differences and the product variance step with standard axioms only. Run `python3.13 -B metrics/information-dec20b/j20-check-private-intermediate.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent checks replayed. Deterministic existence, minimax lower input, integration, concentration and scale comparisons are hand arguments. The result concerns fixed powers in the open interval, fixed polynomial alphabet exponent and sufficiently large effective sample size. It gives no construction-time bound or larger-domain conclusion. No priority assessment.
