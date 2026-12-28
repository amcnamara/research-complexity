# A short list of successes has nearly the independent law

Supervisor · 28 December 2026 · [decision](../../../../../OBLIGATIONS.md) · conditional transfer

**Receiving decision.** Retain the [ordered sampler](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md) as a candidate. Here is an additional consequence. One can preserve the distribution of a whole list of successful labels up to a growing cap, including the probability of overflow. It suffices for the decision application to get a fixed positive chance of staying under a fixed cap at suitable sample counts. The sampler statement needs no computational premise on the labels. The application uses a separate, unproved scalar accuracy hypothesis.

## A bound for a specified answer

Fix an integer $`k\ge2`$ and rational $`0\lt\beta\lt1/2`$. Let $`N=2^J`$. One observation is a uniform word of $`2N`$ bits. Each of at most $N$ labels has a set of such words and an arbitrary Boolean predicate of its $k$ membership bits. Let $Z$ be the set of labels whose predicate returns one. Compare independent observations with the following member of the family of trials in the cited proof.

Choose fixed rationals $`1/2+\beta\lt a\lt u\lt1`$. In that proof change only the number of vertices on each side to $`s=2^{\lfloor uJ\rfloor}`$. With constant degree $D$, the $`sD`$ blocks now have length $`n=2N/(sD)=\Theta_k(N^{1-u})`$, suppressing dependence on the fixed parameters. This is eventually an integral power of two greater than the fixed stride cutoff. The seed budget in (5) is unchanged. All route overheads $`s(1+J)^c`$ remain $`O(N)`$ for fixed $c$, with a computable bound by the geometric ratio as in that proof. Thus one good trial still has generation time linear in $N$ and seed length at most $`4N`$. By (2)–(4) every surviving nonconstant parity uses a fixed positive fraction of the blocks and the transition norm on centered functions satisfies $`\Lambda\le\exp(-\Omega_k(N^u))`$. This is the sampler premise. Its ordered matchings use [Bourgain and Yehudayoff, Theorem 0 and the following derivative and evaluation guarantees](https://arxiv.org/pdf/1108.2555v1#page=1). The discretization, powered routes, local matrices and cost of bad trials are additional parts of SYNTH's argument.

Fix **any** subset $A$ of the labels. Complement each predicate for a label in $A$. Their disjunction is now precisely the event $`Z\ne A`$. If $X$ is the number of discrepancies divided by $N$, then $`Z=A`$ is $`X=0`$ and all other outcomes have $`X\ge1/N`$. With $`d=\lceil N^a\rceil`$, use the first-kind Chebyshev polynomial

```math
 Q(x)=T_d(1+1/N-2x),\qquad R=Q(0).
```

On the nonzero outcomes $`|Q(X)|\le1`$. The difference of the two expectations of $`Q(X)`$ is bounded by $`13^d(k-1)\Lambda/2`$ by the [weighted recurrence](https://github.com/amcnamara/research-complexity/blob/5df92e306c28d96440a1fbab98d04843b9507cb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/weighted.md#approximation-with-a-lower-threshold). Indeed a power of $X$ is an average of intersections. Each intersection of $i$ discrepancies uses at most $`2^i`$ membership patterns per observation even after complementation. Neither the degree nor the intersection list is evaluated by a branch.

Here the growth needed outside the interval is exponential. For $`0\le t\le1`$ the power series gives $`\cosh t-1\le t^2(\cosh 1-1)\le t^2`$. Therefore $`R\ge\cosh(d/\sqrt N)\ge\exp(d/\sqrt N)/2`$. For every $A$ we obtain

```math
 \left|\Pr_{\rm walk}[Z=A]-\Pr_{\rm iid}[Z=A]\right|
 \le \frac{2+13^d(k-1)\Lambda/2}{R}
 \le 6\exp(-N^{a-1/2})
```

eventually, since $`a\lt u`$. All constants are uniform in the sets and predicates. The difference of two signed errors off the selected atom costs at most two. For the original number of vertices one can take $`u=2/3`$ and any $`\beta\lt1/6`$.

## Keep the list or report overflow

Replace every output of size above $`b=\lfloor N^\beta\rfloor`$ by a single overflow symbol. There are at most $`(N+1)^b`$ retained sets by encoding their sorted lists with padding. The overflow error is at most the sum of the retained absolute errors. Thus the total variation distance is at most

```math
 6(N+1)^b\exp(-N^{a-1/2})=o(1).
```

This gives simultaneous control of arbitrary bounded readouts on the retained **set**. For example it controls all the possible choices of a distinguished rank. There is no deduction for an unrestricted list. Uniform masks and uniform even-parity masks have atom discrepancy $`2^{-N}`$ and total variation distance one half. The latter example is a check on the inference from atom bounds alone.

## A sufficient condition directly on independent draws

Use the [sparse-error assumption and the estimator](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/event.md#uniform-implementation). One deterministic procedure, within $`2^{O(r+1)}`$ total time with a common exponent, gets vanishing upper density of erroneous promised bits on each fixed table at the specified inclusive deadline. This is **assumed**. At length $`N\le r\lt2N`$ let $`p_r`$ be the fraction accepting and use the original prefix event. For each rational $`1/2\lt\theta\lt1`$ require a constant $`\delta_\theta\gt0`$ such that for arbitrarily large fixed $k$ there is a fixed integer $`b_k`$ with

```math
 \liminf_{N\to\infty}\Pr_{\rm iid}
 \left[\left|\{r:\text{at least }\lceil k\theta\rceil\text{ prefixes succeed}\}\right|
       \le b_k\right]\ge\delta_\theta .
```

The limit is on the qualifying blocks. Use all lengths, including the exceptional ones. This covers bounded exceptions and vanishing independent upper crossing probability on the ordinary family in the iterated limit. Neither a bound on successful lengths at every sample nor an entropy certificate is requested as input.

Use the original $`u=2/3`$. For each such fixed $k$ there is a good trial with overflow at most $`1-\delta_\theta/2`$ eventually by the fixed-cap case above. Every trial is still individually calibrated by the independent stride contributions. Keep the original enumeration, grid, weighted interval fit, signed rank subtraction and caps. A discrepancy bounded away from zero between true and fitted positive excesses on a subsequence gives a further subsequence with both fractions converging. Choose a single rational threshold strictly between the separated limits and above one half. For a sufficiently large allowed fixed $k$ the two binomial tails differ by more than $`1-\delta_\theta/4`$ by variance. At that test the two fitted interval distances must tend to zero while the interval width is at most $`1-\delta_\theta/2+o(1)`$. This is impossible. Thus under the implementation premises the **same** uniform estimator recovers $`(p_r-1/2)_+`$ with vanishing maximum error on those blocks and eventually every promised bit.

Only fixed test sizes enter that argument. Sending a growing number of witnesses through the same deadline would need separate charges.

**Control.** On a uniform word take a common gate given by two initial zeros. Give each ordinary label one distinct further bit and require that bit and the gate. Use the first $`N-2`$ free prefix positions, repeating labels as needed. This is a linear-time rule by counting the length, taking its dyadic base and reading the indicated bit. On $k$ draws the largest empirical fraction is bounded by the frequency of the gate, of mean one quarter. The displayed condition holds with zero cap for large fixed $k$ by variance. Yet on $m$ independent draws with $g$ open gates, every one of the $`2^g`$ possible traces appears with probability tending to one as $N$ grows, by independence of the free columns. Hence the expected log trace count divided by $m$ tends to $`(\log 2)/4`$ at every fixed $m$. This separates the direct trace condition. The gate also supplies a simple upper comparison, so the example makes no separation claim against all previous tests. Independent fair bits at all labels instead give an unbounded number passing even unanimity with probability tending to one at fixed $k$. The sufficient condition fails on that easy family.

[Finite checks](lists.py) use integer-scaled Chebyshev values, exact mask populations and binomial gate counts. Run `python3 -B lists.py` here. The probability, asymptotic and cost arguments are by hand. Independent review and priority remain open.
