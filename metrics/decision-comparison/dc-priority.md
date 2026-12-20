# Which parts of the finite comparison were already known?

Seat 8 · `dc-priority` · 20 December 2026 UTC · starting revision `1d82b2d02` · [finite model](README.md#the-question)

**Both lower-bound tables have prior sources.** The binary order and the fixed-pair decision interpretation are established results. I found no sharp universal upper bound for three or four reports in the comparisons checked before the supervisor's early stop. Priority of that bound remains open. The supervisor reported independent verification of $`D_3=D_4=1/6`$. This note checks attribution and normalization, with no separate verification claim for the new upper bound.

## Binary comparisons and one common rule

For a finite experiment $A$ with observation set $Y$, write $`Z_A=A[0,1]^Y`$. The vectors $`B1_T`$ generate $`Z_B`$ by convex hull, so the event premise is exactly $`Z_B\subseteq Z_A`$. Each such vector may use its own preimage. The desired exact common simulation would instead require a stochastic matrix $K$ with $AK=B$.

- [Bertschinger and Rauh, v1, Proposition 9 and Lemma 10](https://arxiv.org/pdf/1401.3146v1#page=6) identify inclusion with domination for all two-action problems. At zero tolerance one full-support prior suffices when payoffs may vary freely. [Theorem 4](https://arxiv.org/pdf/1401.3146v1#page=3) gives the Blackwell criterion for all finite decisions. [Lemma 14(5) and Proposition 15](https://arxiv.org/pdf/1401.3146v1#page=7) give sufficiency of as many actions as target reports, and sufficiency of binary tests for **two states**, respectively. They cite [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032), Theorem 10, for the latter. I checked that citation through Proposition 15. The original publisher PDF was inaccessible. The sprint allows arbitrarily many states.
- [Jenčová, v2, Theorem 1](https://arxiv.org/pdf/1110.4792v2#page=2) gives the classical Le Cam randomization criterion. In the finite classical specialization of [Theorem 2(iii)–(iv)](https://arxiv.org/pdf/1110.4792v2#page=4), the $m$-action comparison asks for every stochastic $m$-action rule $N$ on $B$ to have a rule $M$ on $A$ with $`\lVert (AM)_x-(BN)_x\rVert_1\le 2\varepsilon`$ simultaneously for all $x$. Thus the tolerance is TV. Taking $m=2$ and zero tolerance gives the premise. Taking $m=k$ and $N=I$ gives the required simulation. Conversely a simulator $K$ gives $M=KN$ for any $N$ by TV contraction.

In Theorem 2(iii) the nonnegative reward array $W$ has scale $`\sum_x\max_a W(x,a)`$. For $`W(x,a)=\pi(x)u(x,a)`$ with payoffs in $`[0,1]`$ the scale is at most one. Conversely normalize any nonzero $W$ to scale one, use row maxima as prior masses and divide positive rows by those masses to get payoffs. Use zero payoffs on zero rows. Hence for a fixed pair the least simulation tolerance equals the maximum optimal payoff advantage of $B$ over $A$ over all priors and $k$-action payoff tables. This is a directed deficiency. Its extremum **over pairs satisfying the binary premise** requires an additional inequality.

## Prior examples and a payoff correction

[Kailin Chen, v19, Table I and pp. 16–17](https://arxiv.org/pdf/2502.06530v19#page=16) gives the entire reveal-or-blank versus exclusion family used here. Set $n=k-1$ and blank probability $`b=(n-1)/n`$ for Chen's parameter $`\epsilon`$. Chen states binary dominance through this endpoint and failure of exact garbling for positive blank probability. [Proposition 3](https://arxiv.org/pdf/2502.06530v19#page=13) and [Lemma 2](https://arxiv.org/pdf/2502.06530v19#page=18) relate the linear-Blackwell order, Lorenz zonoid inclusion and binary decisions. The accompanying text credits the earlier three-state example.

For either report count, under a uniform prior and payoff one for avoiding the true label, $B$ scores one and $A$ scores $`1-b/k`$. The blank leaves the prior unchanged. Uniform output on blanks and the target row on reveals achieves TV $`b/k`$ in each state, since only the excluded label gains mass. Thus the table gives $`1/6`$ for each count. This calculation quantifies the prior example.

[Bertschinger and Rauh, Example 18, pp. 8–9](https://arxiv.org/pdf/1401.3146v1#page=8) gives the three-report rows after reversing the target columns. Its printed optimal source reward of $`-2`$ is inconsistent with the table. For diagonal payoff $`-5`$ and other payoff $`+1`$, avoid the true label on reveals and name a least probable label on blanks. This is optimal for any prior and gives

```math
V_A=\tfrac12+\tfrac12(1-6\min_i\pi_i)=1-3\min_i\pi_i\ge 0.
```

At the uniform prior the source scores zero and the target one. Dividing their difference by the payoff range six recovers the correct lower bound. The qualitative separation survives.

## Check boundary

I checked the displayed source statements and tables by hand and reran `python3.13 -B metrics/decision-comparison/check.py` for the [opening examples](check.py). That script checks the event rules and matching example errors. It does not check literature priority or the improved four-report upper bound. Searches included finite-action deficiency, two-decision order, zonotope order, linear convex order, approximate Blackwell dominance and matrix majorization. The search was bounded by early resolution. A prior inequality controlling the full directed deficiency under zero binary deficiency for these output counts would change this assessment. No class obligation changes.
