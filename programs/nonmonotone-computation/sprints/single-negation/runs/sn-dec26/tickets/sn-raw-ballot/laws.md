# Does ordinary hardness give the needed sampling law?

[The raw inequality (2)](extraction.md#a-quantitative-implication-for-every-raw-circuit) concerns a positive cover $`C\ge f`$ of an increasing seed. An error on a rejecting word means **acceptance**. The bound would use a law on which each cheap cover accepts most intersections of $D$ independently drawn rejects. The difference between one draw and several is essential, even if the original rejects are maximal and a polynomial-size one-NOT circuit is supplied.

## What exact hardness buys

Let $f$ have $N$ inputs and both values. For $`0\lt\epsilon\lt1`$, put $`r_0=\lceil(N+1)/\epsilon\rceil`$. If

```math
S_0(f)\gt r_0(P+1),
```

some law $`\mu`$ on maximal rejecting words makes every positive cover of price at most $P$ accept with probability greater than $`1-\epsilon`$.

Indeed otherwise every law admits a cover missing at least an $`\epsilon`$ fraction, meaning the cover correctly rejects that mass. Use the uniform law on maximal rejects still accepted by all covers chosen so far. After $`r_0`$ rounds at most $`2^N(1-\epsilon)^{r_0}\lt1`$ remain. The AND of the selected covers is exact by monotonicity at price at most $`r_0(P+1)`$. This is a finite counting argument. There is no need to compute the law algorithmically.

## A fixed-law counterexample

Keep such a seed and append $N$ bits $y$. With $`N\ge2`$ put

```math
f^\star(x,y)=[|y|\ge2]\lor([|y|\ge1]\land f(x)).
```

It is increasing. The two thresholds can be maintained in a scan with three binary gates per position and constants at the start. The output combination needs two further gates. Fixing any one singleton tag recovers $f$. Every pair of a maximal rejecting $x$ and a singleton tag is a maximal rejection of the new seed.

Take $`\mu^\star`$ to be $`\mu`$ times an independent uniform singleton tag. At every price $P$ as above, **every** positive cover of $`f^\star`$ accepts with probability greater than $`1-\epsilon`$ under $`\mu^\star`$. Restrict to a fixed tag to see this. Nevertheless, for $`P\ge N-1`$ the positive cover $`[|y|\ge1]`$ accepts on the meet of $D$ independent draws with probability exactly

```math
N^{1-D}.
```

The tags have to agree. This defeats the substitution of a one-draw error estimate into (2) for the same law. One could instead fix a tag in the law. The example does not disprove the existence of a useful law on some seed.

For a quantitative instance use the [fixed-loss review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) with its sparse matching premise. For fixed $a\gt1$ take the exact one-NOT row with $`S_1(f)\le N^a`$ and $`S_0(f)\ge N^{2a-o(1)}`$ at infinitely many lengths. Put $`\eta=(a-1)/4`$, $`P=\lfloor N^{a+\eta}\rfloor`$ and $`\epsilon=N^{-\eta}`$. Then $`r_0(P+1)=O(N^{1+a+2\eta})`$ and $`1+a+2\eta\lt2a`$. So the one-draw conclusion holds even at a price whose ratio to the supplied one-NOT size tends to infinity.

## Why one cannot just keep maximal rejects on the edges

The shared labels in (2) have two jobs. Values on conflicting slots must have rejecting joins, and values on the selected packing must be independent. Suppose the values themselves are required to be maximal rejects. If the join of two maximal rejects rejects, they are equal. On a path of conflicts with three vertices the endpoint values must then agree almost surely. For nonconstant marginals this is inconsistent with independence at the endpoints, which can be apart.

The obstruction is more general for independent choices. Suppose **all** pairs of rejecting seed words have rejecting join. Their finite join rejects by induction, so there is a unique maximal rejection and $f$ is an OR of some input coordinates. Even a gadget that can put two independent copies of a hard seed into a single one-NOT output, accepting when either seed accepts and rejecting for every pair of rejects, would give the disjoint OR required by [Cruz, Lemma 1](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2). This is why the calculation uses independence only within a packing.
