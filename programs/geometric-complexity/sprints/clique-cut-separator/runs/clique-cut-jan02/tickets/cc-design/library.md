# A length bound for random-member conditioning

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author result · [Lean checks](Exposure.lean)

On the [registered promise](../../../../MODEL.md#the-registered-test), consider a library of conditional pair states indexed by the original labels. Even with arbitrary convex reuse and choice of the whole library **after** reading the input, the probability of making $T$ random-member deletions is at most

```math
 \Pr(L\ge T)\ \le\ M\exp\left(\frac12-\frac{(r-T+1)T}{2k}\right),
 \qquad 1\le T\le r-2,\quad k=3r.                                    \qquad (1)
```

Here $M$ counts distinct label supports in the library over all levels. In particular a polynomial library must usually stop within logarithmically many deletions. This applies even to the weakest normalized one-sided comparison below. With only the proposed excess test and the two-slot base case, **exponentially many** supports are necessary on a sequence of genuine, strictly positive inputs with bounded pair weights. The obstruction is to reusing explicit conditional states. An implicit rule may describe many supports cheaply.

## What the recursion may do

Use the normalization in [the conditioning identity](../../../../MODEL.md#conditioning-and-a-terminal-cut-test). Every state has $s$ slots, nonnegative singleton and pair arrays $h,z$, degree $`(s-1)h_i`$ and $`\sum_i h_i=s`$. Write $`F(S)=1-h(S)+z(E(S))`$. At a nonterminal node use any probability distribution over edges $e$ with label $i(e)$ and child state $`(h^e,z^e)`$ of size $s-1$. The outgoing mass at label $i$ is $`q(i)=h_i/s`$. Multiple children per label, arbitrary dependence on history, additional nonnegative proof terms and all real weights are allowed. We only need

```math
 F(S)\ \ge\ \sum_{e:\,i(e)\notin S} w_e F^e(S) \qquad\text{for every } S .  \qquad (2)
```

Stop at any safe terminal, meaning $`F(S)\ge0`$ for every $S$. Thus every reachable state is safe by induction and $`h_i\le1`$ by singleton cuts. Exact conditioning satisfies (2) since the omitted hit contributions are nonnegative. The probabilities in this proof just sample a witness. They add no error to the separator.

**What one-sided loss still forces.** For an edge with label $i$, the sum of the singleton terms on the right before weighting is $`k-s+h_i^e`$. The sum on the left is $k-s$. Hence $`h_i^e=0`$ on every positive edge, and all singleton comparisons are equalities. In particular

```math
 h_j = q(j) + \sum_e w_e h_j^e,\qquad
 \sum_e w_e \frac{h_j^e}{s-1}=\frac{h_j}{s}.                            \qquad (3)
```

An absent label can never return. For each child reinsert its label $i$ by adding one at $i$ and pairs of weight $`h^e_j`$ between $i$ and every $`j\ne i`$. The reinserted loss is $`F^e(S)`$ on a miss and $`z^e(E(S\setminus\{i\}))`$ on a hit. The latter vanishes on sets of size at most two. By (2) and (3), every parent pair is therefore at least the corresponding average reinserted pair. Both totals are $`\binom{s}{2}`$. Equality holds entrywise. This proves exact average recovery even without a consistent triple array. It need not force the individual conditional singleton identities.

**What is counted.** For each fixed input, before sampling a path, allow $M$ sets $B$ of labels. At a size $s$ node, $q$ may be any convex mixture of probability vectors supported on these sets, each with point masses at most $1/s$. Each positively used set must avoid all previously revealed labels. In particular this applies to mixtures of safe size $s$ states with their actual positive supports, by (3) and nonnegativity. Values within a set may vary freely. The same set at several levels costs one here. A library of concrete states meets this condition even if all arithmetic, choice of coefficients and evaluation of transitions are granted. A relabeling producing a new support uses a new set in this count.

## Why a long path exposes a support

Fix $T$ and put $`d_*=r-T+1`$. On any path reaching $T$ let $`q_t`$ be the conditional law before draw $t+1$ and $`R_t=\sum_{j\lt t}q_j`$, starting at time zero. Let $a$ be the largest value of $`R_t(B)`$ over positively used sets at times $`t\lt T`$. For each such time the mixture rule implies $`d_*\langle R_t,q_t\rangle\le a`$. Also $`d_*\|q_t\|_2^2\le1`$. Thus

```math
 d_*\big(\|R_{t+1}\|_2^2-\|R_t\|_2^2\big)\le 2a+1,\qquad
 \frac{d_* T^2}{k}\le d_*\|R_T\|_2^2\le T(2a+1).                      \qquad (4)
```

The lower bound is Cauchy–Schwarz since the coordinates sum to $T$. Some set avoided up to its use has therefore accumulated conditional hit probabilities totaling at least $`A=d_*T/(2k)-1/2`$.

For any *fixed* $B$, start with weight one. After each draw multiply by $`\exp(q_t(B))`$ on a miss and set the weight to zero on a hit. Its conditional expected multiplier is $`(1-b)e^b\le1`$ for $`b=q_t(B)`$. Freeze on stopping, reaching weight at least $`e^A`$, or making $T$ draws, whichever comes first. Iterated expectation gives final mean at most one. Hence the chance of ever reaching this threshold is at most $`e^{-A}`$. Taking the union over the library proves (1). No independence or uniform distribution on complete histories was used.

For $`T\le r/2`$ the exponent is at most $`1/2-T/12`$. The same proof works for other reveal laws admitting the stated support cover with atom bound $`1/d_*`$ throughout. A highly concentrated choice of the next label need not satisfy this bound.

## When the recursion has to continue

Let $S$ be a fixed cut, with root singleton sum $b$ and loss $f$. Suppose every terminal before depth $T$ has loss at least $`\gamma\gt0`$ on this cut. Then

```math
               \Pr(L\ge T)\ge 1-\frac{Tb}{r}-\frac f\gamma .          \qquad (5)
```

Indeed $`q_t(S)`$, frozen after stopping, has constant mean $b/r$ by (3). The expected number of hits through the first $T$ draws, ceasing to count after stopping, is at most $Tb/r$. The expected loss, killed on the first hit and frozen at a terminal, is at most $f$ by (2). Thus early termination without a hit has probability at most $`f/\gamma`$. When $f=0$, strict positivity at every early terminal suffices without a uniform gap, since every positive miss branch must inherit the tie.

**Full-support test.** Partition the $3r$ labels into $r$ triples. With probability $`999/1000`$ choose one independent uniform representative per triple. With probability $`1/1000`$ take a uniform $r$-subset of all labels. Every mask occurs. The singletons are all $1/3$. Inside each triple the pair weight is $`u/1000`$ for $`u=(r-1)/(3(3r-1))`$, and across triples it is $`999/9000+u/1000`$. All pair entries are bounded below by $1/12000$ for $`r\ge3`$. Every nonempty cut has positive loss since some $r$-subset either misses it or hits it at least three times. For one triple $S$, we have $b=1$ and $`f=3u/1000\lt1/3000`$.

On the [excess terminal](../../../../MODEL.md#conditioning-and-a-terminal-cut-test), minimizing the stated quadratic gives, for every $`s\ge3`$,

```math
 F(S)\ge 1-\frac{(41/32)^2}{2-1/s}
       \ge 1-\frac{5043}{5120}=\frac{77}{5120}.
```

Consequently with $`T=\lfloor r/2\rfloor`$ and only this terminal or the two-slot base, (5) gives probability greater than $`0.47`$ for $`r\ge4`$. By (1),

```math
                   M\ \ge\ 0.47\exp(T/12-1/2).
```

The integer scale $`9000(3r-1)`$ clears all entries, using $`O(\log r)`$ bits per field, well inside the registered width. Any encoding of these differences works. Removing the uniform perturbation gives the same exponential conclusion for *every* strictly positive early test. The mixed example also withstands any terminal guaranteeing the displayed uniform lower bound. This example by itself is easy for other tests, for instance enumeration after a singleton threshold.

## Extent of the bound

For every fixed input the bound charges the number of explicit supports even with unrestricted input-dependent selection. Thus a polynomial or quasipolynomial **list** of safe states, including arbitrary convex recombinations as specified, cannot implement the proposed recursion with only these exits. Even an unlimited budget for designing the transitions does not reduce the list. The count is not a lower bound on inequalities in arbitrary real lifts. A formula with a varying zero set, a different terminal accepting ties, a preferential reveal, or an implicit polytope of allowed states can evade this count. No result here requires imposing constraints on the free region of the grid or claims a lower bound on the direct mixture price.

[Exposure.lean](Exposure.lean) checks the finite mixture estimate, squared norm increment, telescoping and Cauchy bound in (4), and the exponential one-step estimate. The reduction from (2), stopping argument, coverage of paths and examples are manual. The checks used Lean 4.19.0 with the project mathlib and `--trust=0`. All four declarations print only `propext`, `Classical.choice` and `Quot.sound`. This is author verification. The stopping argument is classical, as in [Ville's inequality](https://arxiv.org/abs/1808.03204). The application to support reuse and the comparison with other approaches need separate attribution review.
