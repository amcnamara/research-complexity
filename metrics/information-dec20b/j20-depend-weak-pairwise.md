# Pairwise independent triples with linear weak dependence cost

DEPEND · j20-depend-weak-pairwise · 21 December 2026 · start `d58ec6455`. Direct reduction using the [Markov parity calculation](j20-depend-markov-parity.md). Hand proof and partial checks. No priority claim.

## Statement

There is a strictly stationary ergodic process of uniform binary triples for each $`0\lt \rho\lt 1`$ such that every pair of distinct triples is independent. Its entropy deficit rate from uniform is $`\Theta(\rho^2)`$, while simulating a long window at whole-word TV $`1/8`$ costs $`\Theta(\rho)`$ private bits per triple. Length goes to infinity first. The same holds at any fixed TV tolerance strictly between zero and one.

The window law is known to both parties. A private sender samples one label from $M$ choices, and a private decoder given only the label samples a component in the closure of visible quadratic Gibbs laws on all $`3n`$ bits. The components allow arbitrary fields and cross edges, with no hidden vertices. There are no samples, side information or common randomness. Computation and description lengths are free. This is equivalent to mixing $M$ such laws with the sender's weights. Charge $`\lceil\log_2 M\rceil`$ fixed bits.

With $`L(\rho),B(\rho)`$ the lower and upper limits in length of optimal bits per triple, we have $`L(\rho)\gt 0`$ and

```math
\frac{1}{8\ln2}\le\liminf_{\rho\downarrow0}\frac{L(\rho)}{\rho} \le\limsup_{\rho\downarrow0}\frac{B(\rho)}{\rho} \le\frac13\log_2(512/126).
```

The initial prediction used the assigned phase construction and the preceding Markov example. Failures would include a sublinear rate in the weak parameter or a failure of stationarity, ergodicity, independence or the entropy requirement. Independent lists multiply in size with at most additive TV losses. Mixing phases adds list sizes and averages the error bounds.

## Process and entropy

Use a uniform offset $U$ in $`\{0,1,2\}`$ on the two-sided integer line. Conditional on the offset split the sites into blocks of three consecutive triples starting at $`U+3j`$ for integers $j$. Draw these blocks independently with nine-bit law

```math
p_\rho(x)=2^{-9}(1+\rho\,s_1 s_2 s_3),
```

where $`s_i`$ is the parity sign of the corresponding triple, positive on even words. Every proper bit marginal in a block is uniform by cancellation. In every phase two distinct triples thus have the same uniform joint law, whether in the same block or different blocks. Averaging preserves this statement. Three consecutive signs have expected product $`\rho/3`$, since exactly one phase aligns them.

Shifting by one permutes the phases and preserves their mixture. Under each phase, shifting by three is the iid block shift. It is ergodic by independence of sufficiently separated cylinder events and approximation by cylinders. A one-step invariant event is also invariant under the third power in each phase, even for invariance modulo null sets since each phase law is dominated by three times the mixture. Its three zero-or-one probabilities coincide by cycling, proving ergodicity. Strong mixing does fail. Two products of three consecutive signs at starts separated by a sufficiently large multiple of three have covariance $`2\rho^2/9`$ by conditioning on the phase.

Let $`g(t)=((1+t)\ln(1+t)+(1-t)\ln(1-t))/2`$. The deficit in nats per complete block is $`g(\rho)`$ by direct substitution. Conditional on any phase the window has $`r=n/3+O(1)`$ complete blocks, with the partial boundary blocks uniform and independent. Forgetting the phase increases entropy by at most $`\ln 3`$. Hence deficit per triple tends to $`g(\rho)/3=\rho^2/6+O(\rho^4)`$. The parameter is the aligned parity mean, three times the consecutive three-sign expectation.

## Conditional converse

Write $`P_u`$ for the window law given phase $u$ and $Q$ for an arbitrary quadratic mixture. If the overlap with the window mixture is $`\omega`$, then

```math
\omega=\sum_x\min\left(\tfrac13\sum_u P_u(x), Q(x)\right) \le\sum_u\sum_x\min(P_u(x),Q(x)).
```

Thus some phase has overlap at least $`\omega/3`$ with this same $Q$. No information about the phase is supplied to the decoder.

Pin the boundary triples and the first two triples in each complete block. As in [the alternating section argument](j20-depend-markov-parity.md#alternating-conditioning), for each positive common record the overlap contribution is bounded by the geometric mean of record probabilities times the conditional affinity. These geometric means sum to at most one. Zero sections contribute zero. Some record therefore has conditional affinity at least $`\omega/3`$, giving conditional overlap at least $`\omega^2/18`$ by Cauchy on minimum and maximum densities. Pinning preserves quadratic closure for each surviving component. Flip one bit of each remaining triple where the two pinned signs multiply to minus one. The conditional target becomes exactly the iid biased triples of sign mean $`\rho`$.

If $`\ln(1/\omega)=o(n)`$, the section overlap has sublinear negative log as well. The [product posterior argument](j20-depend-markov-parity.md#alternating-conditioning) now applies with $`m=\rho`$ and $`r=n/3+O(1)`$. It uses the [three-eighths entropy inequality](../information-dec20/i20-check-positive.md), [small-divergence transfer](../information-dec20/i20-mix-weak.md) and [product affinity theorem](../information-dec20/i20-mix-order.md#product-lemma). Thus

```math
\ln M\ \ge\ r\max\{3\rho/8-g(\rho),\,2\kappa(\rho)\}+o(n),\qquad \kappa(t)=\frac{1-t}{128} \left(1-\frac{1}{\cosh(2\ln((1+t)/(1-t)))}\right)\gt 0 .
```

This proves positivity and the stated lower slope. A fixed gap below the resulting bound implies exponentially small overlap by the same subsequence argument as in `d58ec6455`.

## Short lists

In one complete block choose the uniform component with probability $`1-\rho`$. Otherwise choose a uniform even translation by bitwise exclusive or of the uniform law on the $`126`$ words of weight four. This law belongs to quadratic closure by a negative squared count penalty, as in the [parity face calculation](j20-depend-linear-support.md). The translated average is uniform on even words, giving exactly $`p_\rho`$ after mixing. For random component $q$ and its draw $X$ the mean of $`\ln(q(X)/p_\rho(X))`$ is $`\rho\ln(512/126)-g(\rho)`$ by subtracting conditional entropy from output entropy.

Apply [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) to the iid channel from component to sample over the complete blocks. The law of large numbers gives vanishing TV at any log list rate per block strictly above this mean, using the upper tail in equation (106). A deterministic list exists by averaging. Attach uniform independent boundary bits. Use a separate list for each of the three phases and privately choose the phase uniformly. The combined list has at most three times the largest length, so the phase costs at most two additional fixed bits. Therefore $`B(\rho)\ln2\le(\rho\ln(512/126)-g(\rho))/3`$, giving the upper slope. The random phase has now been accounted for in both directions.

## Prior scope and checks

Stationary independence examples are classical. For instance [Bradley, Theorem 1](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-37/issue-1/On-a-Stationary-Triple-Wise-Independent-Absolutely-Regular-Counterexample-to/10.1216/rmjm/1181069318.pdf#page=2) concerns a three-valued, triple-wise independent, absolutely regular process and a central limit obstruction. Here a periodic phase suffices, and the resource is visible quadratic mixture size at fixed whole-word TV. Cuff gives the general upper conversion once the channel is specified. The comparison with `d58ec6455` is the loss of all two-triple signals despite the same linear order of price. No exact coefficient, simultaneous limit, strongly mixing example or priority conclusion is claimed.

The [exact replay](j20-depend-weak-pairwise.py) checks face averaging, block conditioning, stationarity of finite laws, pair probabilities and the long-lag covariance. The [Lean replay](j20-depend-weak-pairwise.lean) checks phase overlap, covariance arithmetic and the lower coefficient at trust zero with Lean 4.19.0. Ergodicity, entropy and rate arguments remain by hand. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-weak-pairwise.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-weak-pairwise.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
