# The cost of finding a certificate by literal queries

**Comparison model.** Fix the planted word, the allowed chunk names, and all row weights. Interpret an unknown compatible mask as the only remaining input. A deterministic decision tree can ask for any actual entry and choose the next entry adaptively. It can use the free data and unlimited computation, must be sound on every compatible word, and gives one verdict. This is a lower comparison for a machine whose only additional observations are literal probes. A decision tree upper bound here measures queries alone.

Write $`e_i=\log\binom Q{h_i}`$ and $`E=\sum_i e_i`$. Use the two budgets $`d_{-},d_{+}`$ of [the certificate comparison](profiles.md#uniform-and-typical-conclusions). For any fixed $`\eta\gt0`$ suppose $`E\ge d_{+}+\eta D`$. Define

```math
G(t)=\max_{\sum_i t_i\le t,\ 0\le t_i\le Q}
\sum_i t_i e_i/Q,\qquad R_G(d)=\min\{t:G(t)\ge d\},
```

using integral counts. The maximizing order fills the rows with **largest** $`e_i`$ first. Under uniform arrangements at this profile,

* any fixed correct tree takes at least $`R_G(d_{-})-O_\eta(S\ell)`$ distinct probes except with probability $`2^{-\Omega(Q^{1/3})}`$,
* a tree exists taking at most $`R_G(d_{+})+O_\eta(S)`$ probes except with probability $`2^{-\Omega(S)}`$.

These are tail bounds under the given mask law. The good set in the first bound can depend on the tree. In particular on half-full rows for typical uniform seeds, the query threshold is $`D-T+O(S\ell)`$, whereas [the shortest certificate](profiles.md#high-entropy-examples) on almost every mask has length $`(D-T)/2+O(S\ell)`$. For a fixed positive minority fraction $p$ in every row, at a typical base the two leading expressions are $`d_{+}/H_2(p)`$ and $`p\,d_{+}/H_2(p)`$, respectively, with the same high-entropy premise.

## Why adaptive choice cannot find rare entries for free

For the balanced conclusion alone there is a short argument. On every rejecting leaf the cylinder of compatible masks has uniform mass less than $`2^{-d_{-}+25S\ell}`$ by [the completion theorem](volume.md). Repeated probes can be answered from the trace. There are at most $`2^t`$ leaves of depth at most $t$. Thus rejection within $t$ distinct probes has probability at most $`2^{t-d_{-}+25S\ell}`$. A positive answer has probability at most $`Y_P 2^{-E}`$ by the bound on all nearby positives. No placement of the tests is assumed.

For the general result, imagine an independent uniform permutation of the prescribed bits of each row. On a **new** location queried there use the next letter of that row's permutation. Keep answers to repeated queries. This simulates the exact leaf law because unobserved positions in each row are exchangeable given the history. The imagined permutations are used only to analyze the distribution.

In a row with $b$ minority entries and $p=b/Q$, let $a$ be the number of minority entries among the first $s$ simulated letters. Except with probability $`2^{-\Omega(Q^{1/3})}`$, simultaneously for all rows and all $s$ we have $`|a-sp|\le Q^{2/3}`$. To see this, a feasible count for $`0\lt s\lt Q`$ has mass

```math
\frac{\binom sa\binom{Q-s}{b-a}}{\binom Qb}
\le (Q+1)\,2^{-2(a-sp)^2/Q}.
```

Use the binomial entropy estimates and concavity of $`H_2(z)+2z^2`$, by its second derivative and continuity at the ends. The gap in the weighted entropy sum is at least $`2(a-sp)^2(1/s+1/(Q-s))`$. A union over at most $`k(Q+1)^2`$ cases suffices. This event includes every stopping choice in each simulated stream.

At any transcript set $m=Q-s$. The remaining log count in that row differs from $`mH_2(p)`$ by at most $`O((Q^{2/3}+1)\log Q)`$. Indeed $`b-a`$ differs from $mp$ by at most $`Q^{2/3}`$. Moving one integer weight changes a log binomial by at most $`\log Q`$. At the two integers bracketing $mp$, the entropy estimate also has error $`O(\log Q)`$ by continuity, since the change of $`m H_2(z)`$ on any interval of width $1/m$ is at most $`mH_2(1/m)`$ for $`m\ge2`$. The cases $m=0,1$ are immediate.

Consequently the actual price $I$ of the transcript, including all adaptive observations, differs from $`\sum_i t_i e_i/Q`$ by at most $`O(k Q^{2/3}\log Q)=o(S)`$. Any negative answer needs $`I\gt d_{-}-25S\ell`$. Positive inputs have exponentially small mass here. To translate the price into probes, all slopes of $G$ up to a target at most $`d_{+}+o(D)`$ are bounded below by a positive constant depending on $`\eta`$. The remaining log count is at least $`\eta D/2`$ on at most $M$ positions, and the next slope is at least their mean. This proves the lower bound.

## A matching query comparison

Choose the shortest initial segment of **whole rows**, in decreasing $`e_i`$, whose sum is at least $`d_{+}+(c+2)S`$, where $c$ is the nearby-catalogue constant in [profiles.md](profiles.md). The overshoot in probes is at most $Q$ beyond the inverse at that target. Query those rows. If no positive agrees, end in rejection. Otherwise the tree can query all remaining bits and use the full truth value. This is an existence comparison with uncharged computation at nodes. It needs no assumption of an efficient rejection test.

The probability that one given positive matches the revealed rows is at most two to the negative sum of their log counts. Union over at most $`2^{d_{+}+cS}`$ positives gives an escape probability at most $`2^{-2S}`$. The same slope estimate, and $Q=o(S)$, give the asserted query count.

**Limit.** On the actual pair law only the pointwise certificate bound follows without assumptions on the distribution of arrangements. In particular a procedure designed for one prescribed negative might know where its useful probes are. The decision tree comparison also does not apply to a work tape with arbitrary information already computed from the mask. [profiles.py](profiles.py) verified 26,156 leaf sizes against the residual products for 1,280 adaptive interleavings on two small rows. The tail bounds and quantifiers are hand arguments.
