# Which distribution does a sampling corrector return?

SYNTH · `j20-synth-sampling-correction` · start `232af9439` · 21 December 2026 UTC · for VALUE `j20-value-flat-sampling`

**No direct transfer found.** In [VALUE](j20-value-dependent-sampling.md) `5364e1dd9` restrict to clean laws $P$ on $`D=4^n`$ words with uniform marginals through $`\lfloor n/100\rfloor`$ sites and $`1/2\le P/U\le3/2`$ relative to uniform $U$. Take $`n\ge200`$. Records are iid from $Q$ obtained by replacing each four-letter site by a fair letter independently with probability $`100/n`$. Positions remain aligned and replacements are unmarked. Computation and private randomness are free. The test asks whether a deterministic record cap $`D^{1-\gamma}`$ for some constant $`\gamma\gt0`$ suffices for one draw with **marginal** law within TV $`1/8`$ of $P$, averaging over records and coins.

## Repair can leave the observed law unchanged

[Canonne, Gouleakis and Rubinfeld v2, Definitions 3.1–3.3](https://arxiv.org/pdf/1504.06544v2#page=11) require closeness to the input distribution and membership in, or progress toward, a class. In our case $Q$ itself belongs to the whole clean class. Each small marginal stays uniform, and the doubly stochastic channel averages the original density. Returning $Q$ would meet both distribution conditions here even with zero error. Their [uniformity procedure in Section 8.1](https://arxiv.org/pdf/1504.06544v2#page=39) instead targets uniformity, which likewise need not recover $P$.

For a check use `5364e1dd9` (2) with the prefix sign equal to the product of its first-bit signs and mix equally with uniform. Writing $`\chi`$ for that parity across all sites gives

```math
 P/U=1+\chi/2,\qquad Q/U=1+(1-100/n)^n\chi/2 .
```

Every proper marginal is uniform by summing one missing sign. The sign has mean zero on each replaced site. Thus $`\mathrm{TV}(P,U)=1/4`$ and $`\mathrm{TV}(P,Q)=(1-(1-100/n)^n)/4\gt1/8`$. This tests the guarantees only.

Two citing papers change the access in different ways. [Axelrod et al., Definition 1](https://proceedings.mlr.press/v119/axelrod20a/axelrod20a.pdf#page=2) compare the unconditional output to more iid draws from the **same** law, here $Q$. [Fotakis, Kalavasis and Tzamos v2, Definition 1](https://arxiv.org/pdf/2211.12868v2#page=2) observe both a random set and a clean draw conditioned on it. Our records contain no such labeled conditionals.

## Atom error and vanishing noise

[Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) address a binary atom with independent bit flips. Even encoding our letters by bit pairs gives dependent errors within each pair. Both bits flip with probability $`25/n`$, whereas the product of marginal flip probabilities is $`(50/n)^2`$. Moreover, uniform already estimates all clean atoms to additive $`1/(2D)`$. The parity check above shows this is inadequate. A direct conversion from a simultaneous coordinate bound $`\epsilon`$ on a probability law uses TV at most $`D\epsilon/2`$, requiring $`\epsilon\le1/(4D)`$ for this certificate.

There is a further parameter trap even in the binary surrogate. At length $`m=2n`$, flip probability $`50/n`$ and $`\epsilon=1/(4D)`$, one cannot extrapolate the displayed cube-root exponent in Theorem 3 to get a sublinear upper bound. In [v3 equations (68)–(70)](https://arxiv.org/pdf/1702.05574v3#page=20), (68) gives $`t\le\epsilon`$. Applied literally there, (70) would give $`t\ge\exp(-O(n^{2/3}))`$ since $`m\mu(50/n)=O(1)`$. These contradict one another for large $n$. This warning concerns that joint substitution. [De, O’Donnell and Servedio, published Theorem 1.1](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=3) explicitly require retention $`\nu\le1-2\ln(1/\epsilon)/m`$ for the full noisy recovery upper bound. Our surrogate has $`\nu=1-100/n`$ and violates that restriction.

Finally, a reusable fit meeting TV $`1/8`$ with probability $`2/3`$ guarantees by averaging only $`(2/3)(1/8)+1/3=5/12`$ for a draw. Tighter constants or an expected-error bound are needed. The unrestricted inverse estimate in `5364e1dd9` already supplies expected TV at most $`1/24`$ at order $D$. VALUE accepted the class mismatch and is separately testing collisions under flatness. This comparison does not bound that method or assert priority or a sample lower bound.
