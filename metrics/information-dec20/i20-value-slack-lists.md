# Few possible answers per input allow compression by short lists

**VALUE · i20-value-slack · 20 December 2026 · seat 3.** Use [the announced-pair criterion](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. This checkpoint removes dependence on the total number of report labels in [the capacity bound](i20-value-slack-capacity.md) at `254092d4d`. At sufficiently high rates it removes dependence on observation capacity too.

## Result

Alice knows an arbitrary state word. Bob alone receives independent observations with rows $A$. One fixed-length message precedes an arbitrary announced pair of distinct positions. The baseline off that pair is constant. The target at those positions is the product of rows of $C$. Use worst-word, worst-pair TV after averaging observation and coins. Shared and private randomness are free. Write $R$ for the optimal wire rate at TV $`e=2/5`$, and take $`0\lt\delta\lt1/10`$.

For each full-support prior the formula permits a lottery of channels, all within arbitrarily small slack of the rate cap in cost $`I(X;U\mid Y)`$. Given the branch, the two records $`(U,Y)`$ are independent at the specified states and any joint decoder is allowed. TV is measured after mixing. Support here counts those shared branches.

Suppose each $`C_x`$ is supported on at most $d$ letters, with no limit on the size of their union. There are finite functions $`H(d,\delta),K(d,\delta)`$ with the following properties.

- For $`R\ge H(d,\delta)`$, support $`K(d,\delta)`$ suffices at rate $R$ and TV $`e+\delta`$, for **all observation channels**.
- At any rate, support depending only on $`d,\delta`$ and $`c=\max_\lambda I_\lambda(X;Y)`$ suffices with the same extra TV and arbitrarily small rate slack. This includes a constant observation, even when the state and report alphabets both grow.

The first proof permits a bounded number of extra bits per site before a final independent erasure. The second uses the first for large $R$ and a sampling argument otherwise. Neither resolves general unbounded row support.

## What a list can serve

Put $`t=\delta/100`$. Fix a work prior and a finite original lottery with TV $`e+t`$ or better and cap $`R+t`$. Write $`\theta`$ for its random index. Order each row's distinct support letters in slots from $`[d]`$, padding the probability vector $`c_x`$ by zeros. A local list consists of boundedly many proposed letters computed using the branch and one record, with optional independent coins. For purposes of analysis its available set at state $x$ consists of the slots whose letters appear in that list. No padded slot is ever available.

Let $`p_x(\theta)`$ be the probability vector on the $`D=2^d`$ possible available sets in the branch. For a set $J$ of slot pairs let

```math
W_J(F,G)=\mathbf1\{(F\times G)\cap J\ne\varnothing\}.
```

If the decoder is told the two available sets and knows their joint law, the least loss in matching the product target, allowing arbitrary output on unmatched mass, is bounded above by

```math
\max_J\big\{(c_x\otimes c_y)(J)-\Pr[(F\times G)\cap J\ne\varnothing]\big\}. \qquad (1)
```

Indeed match demand on slot pairs to supply on pairs of available sets, linking exactly when both slots are present. For a maximum partial matching by mass, start at unsatisfied demand and follow all links to supply, then positive matched edges back. No reachable supply has unused capacity, by augmentation along a path. All its mass is matched to reachable demand. Thus the shortfall equals the deficit of the reachable demand set. A stochastic rule realizes the resulting matched submeasure. The same test applies if the supply is a mixture over different branches and levels.

## A bound for independent test priors

At a fixed stage consider adding to each list up to $`B=\lceil2d/t\rceil`$ letters using its branch and record. Define $`g(x)`$ for an addition rule as the expected **number of new available slots** at $x$, averaged over branches and records. For a prior $`\lambda`$ let $`G(\lambda)=\max_g\sum_x\lambda(x)g(x)`$. Finite lists and records permit finite choices. Write $`p_\lambda=\sum_x\lambda(x)p_x`$ and $`c_\lambda=\sum_x\lambda(x)c_x`$.

For arbitrary priors $`\lambda,\mu`$ and any $J$,

```math
(c_\lambda\otimes c_\mu)(J)
-\mathbb E_\theta[p_\lambda^\top W_J p_\mu]
\le e+3t+G(\lambda)+G(\mu). \qquad (2)
```

To see this, test independent states under those priors using the original joint decoder. Its actual probability of naming a valid pair in $J$ is at least the target probability minus $`e+t`$, since row TV permits input-specific events. Given a local record and branch, list every label whose posterior probability of belonging to the current state's support is at least $t$. There are at most $`d/t`$ because these probabilities sum to at most $d$. Include both priors' lists. Define any values on null records. Conditional on the branch the other independent record cannot raise the chance of a valid label outside the corresponding frequent list above $t$. This holds for randomized joint choices too. On each side, an already valid label missed by the old list but present after addition costs at most one expected new slot in the indicated gain bound. Thus the old lists must hit $J$ with probability at least the asserted lower bound. This is only an averaged inequality for independent test states.

## Making (2) uniform over state pairs

Begin with empty lists and a one-cell partition of the old branches. At level $l$ let $P$ denote averaging on the current partition. Use that level's lists to form $p_x$. The tentative new experiment first chooses a cell with its old mass, then independently draws an old branch conditional on that cell at each site, including the index in the local record. Its mixed hit probability is

```math
\mathbb E_\theta[(Pp_x)^\top W_J(Pp_y)].
```

Group states by bins of $`c_x`$ and of $`Pp_x`$ at **each** cell, using TV diameter at most $t$. The number of groups depends only on $d,t$ and the number of cells. A level is bad for $x,y$ if for some $J$ its deficit from (1) exceeds $`e+10t`$. In that case the entire ordered pair of groups has deficit greater than $`e+6t`$ for the same $J$ by the four marginal variations. This persists under every independent pair of priors on those groups.

For each such group pair choose one witnessing $J$. We prescribe a refinement and list additions. If every first-group prior satisfies $`G(\lambda)\ge t`$, finite minimax gives one randomized addition rule with $`g(x)\ge t`$ throughout the first group. Use it locally at all states. Otherwise fix a first-group prior $`\lambda`$ with $`G(\lambda)\le t`$. Refine the branch partition so $`p_\lambda(\theta)`$ has TV diameter at most $t$ within each refined cell. Take a common refinement $`P'`$ for all group pairs before the next step.

For each second-group prior $`\mu`$, comparing (2) with the coarse deficit yields

```math
2t-G(\mu)
\le\mathbb E[p_\lambda^\top W_J p_\mu-(Pp_\lambda)^\top W_J(Pp_\mu)]
\le t+\sum_y\mu(y)j(y),
\qquad
j(y)=\mathbb E\,\mathrm{TV}(P'p_y,Pp_y). \qquad (3)
```

For the upper bound first replace $`p_\lambda`$ by its refined conditional mean at cost at most $t$. Replace the opposite factor by its refined mean exactly. Changing that mean to its old cell mean costs at most the displayed average of $j$, after which the first factor averages to its old mean exactly. Consequently $`G(\mu)+\sum_y\mu(y)j(y)\ge t`$ for every such prior. Minimax gives a single randomized addition with $`g(y)+j(y)\ge t`$ on the second group. This construction does not require Bob to know the state group.

Take the union of all prescribed additions, using independent local coins. Let $`g_l(x)`$ be the actual expected slot count gain and $`j_l(x)=j(x)`$ for the common refinement, evaluated **before** any additions. Every bad pair at this level satisfies

```math
g_l(x)+j_l(x)+g_l(y)+j_l(y)\ge t. \qquad (4)
```

No probability lower bound on a group was used. In particular an individual rare state cannot evade (4).

### Bounding the number of bad levels

For any fixed $x$, the gains sum to at most $d$ by nesting. The projection increment at level $l$ is

```math
a_l=\mathbb E\|P'p_x-Pp_x\|_2^2
=\mathbb E\|P'p_x\|_2^2-\mathbb E\|Pp_x\|_2^2 .
```

Updating the lists changes the new squared norm in expectation by at most $`4g_l(x)`$. Couple old and enlarged lists directly. Their sets differ with probability at most $`g_l(x)`$, and the squared Euclidean norms of probability vectors differ by at most twice their absolute sum distance. Thus $`\sum_l a_l\le1+4d`$. Cauchy–Schwarz gives

```math
\sum_{l=1}^L j_l(x)\le\frac12\sqrt{DL(1+4d)}.
```

Choose $L$ so large that $`2d+\sqrt{DL(1+4d)}\le t^2 L`$. By (4) at most a fraction $t$ of the levels are bad for any fixed pair. Mix uniformly over these levels, using each partition and list before its update. The deficit in (1) for the resulting mixed supply is at most $`e+11t`$ at every pair. This is the maximum over $J$ of averaged deficits.

All sizes so far are bounded by functions of $d,t$. For example, let $M$ bound the numbers of TV bins used on either simplex. From $k$ current cells there are at most $`g=M^{k+1}`$ groups. Refinement needs at most $`kM^{g^2}`$ cells, and at most $`Bg^2`$ letters are appended per list. Iterate $L$ times. The sum of the cell counts bounds the support of the shared lottery. The independently drawn old indices within a cell are local randomization.

## Implementing the slot decoder

A local record before extra information costs the average original conditional information within its cell, at most $`R+t`$. Alice samples the old auxiliary without using the observation. She can append two fields.

1. Send the support size and a quantized profile of the state, comprising its target vector and the conditional available-set probabilities in every level and cell used in the final mixture. These are computed from the given channels and state, before the observation or local list sampling. Use TV diameter $t$ for each vector. Pair decoding may use one representative state per profile. The resulting loss is at most $`4t`$, counting the target and supply changes on each side. Supply laws are products conditional on the shared level and cell. Use the matching kernel for the representatives on the actual available sets, ignoring any unmatched mass.
2. Give the colors of the state's actual support letters in slot order, under a random coloring of the full answer alphabet with independent uniform colors. Choose a fresh coloring per site, independent of every record and list coin. Include the coloring itself in the auxiliary. It carries zero information before the colors are reported. With $`J_*`$ a bound on list length, use more than $`d(J_*+d)/t`$ colors. At either site the probability of any support label colliding with a different list or support label is at most $t$ by a union bound. Otherwise Bob recovers the available slots and their exact letters. On ambiguity or an unmatched output he can return arbitrary values.

The list procedure ignores the appended fields until slot lookup. The profile and reported colors together cost at most some finite $`h(d,t)`$ bits per site. Although the coloring can be very long, conditioning first on the original auxiliary and coloring leaves an added conditional information bounded by these field lengths. Total error is now at most $`e+17t`$. Independently erase the entire auxiliary with probability $t$, using arbitrary answers when needed. This adds at most $`2t`$ error and multiplies the conditional information by $`1-t`$ in every shared branch. Hence $`H(d,\delta)=(h(d,t)+1)/t`$ suffices for the first claim.

## Low rates with bounded observation capacity

When $`R\lt H(d,\delta)`$ apply [the mixed-prior estimate](i20-value-slack-capacity.md) with the present $t$ and with $`H(d,\delta)`$ replacing $`\log q`$ in its relative entropy bound. This gives a record density cutoff $B'$ depending only on $`d,t,c`$, with pair loss at most $`2t`$, still valid after the nested branch coarsening of [`f28e9354e`](i20-value-slack-games.md). To see why the report alphabet no longer enters the sampling step, zero each dual reward outside the product of the two target supports. This keeps the target score and can only reduce the optimized decoder score. Each state pair now uses at most $`d^2`$ actions. A sample of $k$ state pairs defines a test of rank at most $`kd`$, since each occupied block has at most $d$ nonzero rows.

At a fixed record pair and branch, take an independent second sample of size $k$. The expected increase of the empirical maximum over the population maximum is at most the expected maximum difference of the two empirical action means by convexity. Swap the two samples independently at each corresponding pair with fair signs. The law is unchanged and, conditionally on the samples before swapping, only $`2kd^2`$ actions can contribute to the differences. For a fixed action the difference has the form $`k^{-1}\sum_i \sigma_i a_i`$ with independent signs and $`|a_i|\le (B')^2`$. Its fourth moment is at most $`3(B')^8/k^2`$ by expansion. Bound the expected maximum absolute difference by the fourth root of the sum of fourth moments to get

```math
(B')^2(6d^2/k)^{1/4}.
```

Choose $k$ making this at most $t$. The rest of the sampling and minimax argument at `254092d4d` now applies with rank $`kd`$. The TV loss there is at most $`7t`$ and the per-branch rate slack is arbitrarily small. Combining the two regimes proves the second claim.

## Checks and limits

- [Rational controls](i20-value-slack-lists.py) via `python3.13 -B metrics/information-dec20/i20-value-slack-lists.py` compare 5,376 cut and matching values, posterior lists with dependent output choices (worst missed mass $`47/576`$), 256 nested updates and fourth moments on ternary coefficients.
- [Lean](i20-value-slack-lists.lean) with pinned Mathlib, trust zero and warnings as errors checks the scalar inference in (3), the potential increment and the sum of charges from (4). The three declarations print only `propext`, `Classical.choice` and `Quot.sound`. The construction, statistical and minimax steps remain mathematical. Author checks only.

This argument pays for identifying a bounded number of possible true answers. It leaves open the unrestricted question, including low rates with unbounded observation capacity and rows of growing support. There is no assertion about optimal shared seed length.
