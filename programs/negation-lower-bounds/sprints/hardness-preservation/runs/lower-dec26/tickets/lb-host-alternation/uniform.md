# Testing all true words at once

**HOST · family · candidate.** One can charge the [price of a quota term](price.md) even on **uniform true words** at an interior weight. Their fraction among all words on that slice might be very small. Conditioning by division alone could lose an exponent of order $k$, larger than the order $L$ at which a polynomial price is decided.

Take a uniformly random ordering of the $m$ positions, writing $`X_p`$ for its first $p$ positions as a set. Fix

```math
\delta m\le p_0\le p\le (1-\delta)m,\qquad
\mathcal T=\{h(X_{p_0})=1\}.
```

For **each** term satisfying the hypotheses in [price.md](price.md) at weight $p$, with $`R=\min(m,D^2\ell^\lambda)`$ as there,

```math
\Pr[\text{term accepts }X_p\mid\mathcal T]
\le 2^{-\Omega(R\log_2(2m/R))}. \qquad (1)
```

The constants are uniform in both weights and the individual term. Taking $`p_0=p`$ gives uniform sampling on the true slice. Taking one fixed earlier $`p_0`$ allows a whole increasing chain of true inputs with a common law. The accepted event may be further restricted to impose quotas and row sums only where credited. The result needs a witness of at most $`k=\Theta(\sqrt m)`$ ones for each true word and one existing witness. The seed has both properties by its image definition.

## Paying for truth

When $`R\ge k`$ use the unconditioned uniform law at $p$. This has the same bound before conditioning by the [fair-bit argument](price.md#a-common-distribution-of-yes-inputs). Choose the free positions and pinned ones there uniformly without a prescribed witness, which the column argument never uses. The mixture is uniform by permutation invariance. The chance that $`X_{p_0}`$ contains any particular witness is at least $`(\delta/2)^k`$ eventually. Dividing by this lower bound preserves the exponent since $`k=o(R\log_2(2m/R))`$ uniformly in this range. For example, split at $`R=m^{3/4}`$.

Suppose henceforth $`R\lt k`$. Put

```math
\eta=R/k,\qquad l=\lfloor\delta m\eta/8\rfloor,\qquad
\alpha=l/(p-k),\qquad\beta=l/(m-p).
```

Both rates are between $`c_\delta\eta`$ and $`1/4`$ at large lengths, since $`m\eta`$ diverges. From an ordering with prefix $`X_p`$, flip its ones to zero independently at rate $`\alpha`$ and its zeros to one at rate $`\beta`$. Discard any result whose weight differs from $p$, with **no** renormalization. Otherwise choose a uniformly random matching between the lost and gained positions and transpose each matched pair of names throughout the ordering.

This gives symmetric transition weights $`w(\pi,\pi')`$ on the permutations. With $j$ losses and gains, the probability of each matching and flip outcome is

```math
\alpha^j(1-\alpha)^{p-j}\beta^j(1-\beta)^{m-p-j}/j! .
```

Using the reverse matching recovers the original ordering with the same weight. In particular the rule for the flips uses no information about witnesses.

At every $`\pi\in\mathcal T`$, fix $k$ positions of $`X_p`$ containing some witness in $`X_{p_0}`$, padding inside $`X_p`$ if necessary. With probability $`(1-\alpha)^k`$ none is lost. Require exactly $l$ losses from the remaining $`p-k`$ ones and $l$ gains. The two binomials have integer means $l$, so each such event has probability at least $`1/(m+1)`$ by the mode. The surviving witness positions keep their places, hence the chain is still in $`\mathcal T`$. This proves

```math
\sum_{\pi'\in\mathcal T} w(\pi,\pi')
\ge \kappa=(1-\alpha)^k/(m+1)^2
\ge 2^{-O(R+\ell)} . \qquad (2)
```

Write $`\mathcal E`$ for the chains in $`\mathcal T`$ passing the term at $p$. By symmetry

```math
\kappa|\mathcal E|
\le \sum_{\pi\in\mathcal E,\,\pi'\in\mathcal T} w(\pi,\pi')
=\sum_{\pi'\in\mathcal T,\,\pi\in\mathcal E} w(\pi',\pi)
\le |\mathcal T|\max_{\pi'\in\mathcal T}
\Pr_{\pi'}[\text{flips give weight }p\text{ and pass the term}]. \qquad (3)
```

The last probability uses independent flips from a **fixed** input. The new early prefix need no longer be true in this upper bound. Conditioning the independent bits on balanced losses and gains here would require a different estimate.

## Biased count vectors

Use the same [sample of trimmed rows](price.md#rank-of-sampled-and-trimmed-rows) and [disjoint independent column groups](price.md#from-rank-to-price). There are $`b=\Theta(m/R)`$ groups each of $`s=\Theta(R)`$ columns, with $b$ even. One can choose an arbitrary set of $M$ positions as the free positions for that argument. Condition on all bits outside the groups. Each remaining bit is independent with probability $z$ of one satisfying $`z(1-z)=\Omega_\delta(\eta)`$.

For the probability of one vector of exact counts, use the same Hölder argument as for [the fair estimate (2)](price.md#from-rank-to-price). When integrating the absolute characteristic function of one group to power $b$, equality of the two sums of $`b/2`$ copies again requires equality of each column multiplicity separately. The factor for one column now equals

```math
\begin{aligned}
\int_{-1/2}^{1/2}
(1-4z(1-z)\sin^2(\pi t))^{b/2}\,dt
&\le\int_{\mathbb R}\exp(-8bz(1-z)t^2)\,dt\\[0pt]
&\le (2bz(1-z))^{-1/2}.
\end{aligned}
```

Here $`\pi`$ in the integral is the circle constant. The first inequality uses $`|\sin(\pi t)|\ge2|t|`$ on the integration interval. The product of the $b$ group bounds to power $`1/b`$ is at most $`(C_\delta/\sqrt{b\eta})^s`$. This proves the needed biased variant directly. The fair estimate and its prior source are identified in [price.md](price.md#from-rank-to-price).

Now $`b\eta=\Theta(m/k)=\Theta(\sqrt m)`$, so the logarithm of this bound is $`-\Omega(R\log_2(2m/R))`$. Only $`(m+1)^{D\lceil C_2D\rceil}`$ vectors are needed for the term at weight $p$, including the quota slack. Dropping the weight requirement **after** listing those vectors only increases their probability. The loss from this list is $`2^{o(R)}`$, and dividing by (2) costs $`2^{O(R+\ell)}`$. Both are absorbed since $`R\ge\ell^\lambda`$ and $`R\lt k`$. Substitution in (3) proves (1).

## Checks

[Balance.lean](Balance.lean) proves the finite exchange of transition sums and the implication from the two row bounds in (3), after clearing a common denominator. The largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. The transition, retention probability, column analysis and asymptotics are hand arguments.

Run `python3 -B uniform.py`. [The finite check](uniform.py) enumerates nested prefixes and all balanced flips and matchings at seven and eight positions. It uses affine images of three positions on seven and three fixed witnesses on eight, with unequal gain and loss rates in the latter test. It checks symmetry in 85792 nonzero transitions after grouping matchings, the retention estimate and 231 endpoint events. In 160 events dropping the requirement that the new early prefix be true strictly increases the probability. It also checks 819 biased column examples against the product of exact binomial collision probabilities.
