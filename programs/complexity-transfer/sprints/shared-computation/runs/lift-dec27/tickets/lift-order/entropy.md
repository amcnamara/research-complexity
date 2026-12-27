# A spread estimate with a separate singleton condition

**Claim.** Fix a constant $`C\gt0`$. For all sufficiently large integers $m$ let $S$ be a random subset of a finite ground set $G$, of size at most $m$, satisfying

```math
\Pr[i\in S]\le m^{-11/10},\qquad
\Pr[P\subseteq S]\le m^{-4|P|/5}\quad(P\subseteq G).
\qquad (1)
```

A subset obtained by including each element independently with probability one half misses **all** members of the support with probability less than $`2^{-Cm}`$. Here a hit means containing the entire member. The ground set size is unrestricted. In the ordinary spread bound the second condition alone at this scale gives an exponent of order $`m^{4/5}`$. The extra bound concerns just the singletons.

The same result holds for one arbitrarily signed Boolean pattern on each member. Indeed replacing all demands on one cell by demands for one can only shrink the union of cylinders. Fix the other bits and count admissible values at that cell. A viable term ignoring the cell still accepts both values. Otherwise the viable demands coalesce. Repeat on every cell.

## Restriction and information

All logarithms, entropies and relative entropies below use base two. Write $`\pi_b`$ for a product of Bernoulli bits of mean $b$. For a law $Y$ on these bits put $`d=D(Y\Vert\pi_b)`$. For $`A\subseteq G`$ write $`d_A`$ for the corresponding marginal divergence. It is increasing and supermodular by the chain rule and reduction of entropy under conditioning. For independent sampling of a set $R$ at rate $p$ on a fixed part of $G$, and then deleting each sampled element independently with probability $`\zeta`$ to leave $L$,

```math
\mathbb E[d_R-d_L]\le \frac{p\zeta}{1-p}d. \qquad (2)
```

Indeed the expectation of marginal divergence at rate $u$ is convex in $u$. Its derivative is a sum of expected one-coordinate increments at rate $u$ on the other elements, each increasing by supermodularity. The secant slope up to $p$ is at most the slope from $p$ to one, which is at most $`d/(1-p)`$.

Suppose $Y$ is independent of $S$, and no realization of $Y$ contains a supported demand in its ones. Let $I$ select indices independently with probability $p$, independently of everything else. Mark $`W=\{i\in I:Y_i=1\}`$. Put $`Q=W\cup S`$. Write $`h=\mathbb E|S|`$ and $`z=\mathbb E|\{i\in S:Y_i=0\}|`$. We will use

```math
I(S;Q)\le h\log(1/p)+\frac{p\zeta}{1-p}d+
 z\log(1/(\zeta b))+(h-z)\log(1/(1-\zeta)),\qquad 0\lt\zeta\lt1 .
\qquad (3)
```

To prove this, reveal **for the estimate only** the index set $`I\cup S`$ and the values on it, forced to one on $S$ and copied from $Y$ elsewhere. This determines $Q$. Bound mutual information by the average divergence of this output conditional on $S$ from the following reference, independent of $S$. Draw indices at rate $p$. On them report $Y$ after independently resampling each reported bit from the base law with probability $`\zeta`$. This uses the chain rule for divergence to a common reference.

Fix $S$. The index-set contribution is $`|S|\log(1/p)`$. Given those indices write $`R=I\setminus S`$. In the reference condition on the resampling indicators on $R$ and use convexity of divergence in its second argument to average this upper bound. Let $L$ be the unresampled part of $R$. On $R$ alone the divergence to this component is exactly $`d_R-d_L`$, since the reference law is the original marginal on $L$ times independent base bits on $`R\setminus L`$. Apply (2).

Given the reported bits on $R$, the reference probability that all cells of $S$ report one is the conditional expectation given $`Y_L`$ of

```math
(\zeta b)^{|\{i\in S:Y_i=0\}|}
(1-\zeta+\zeta b)^{|\{i\in S:Y_i=1\}|}.
```

The residual divergence is minus the logarithm of this probability. Jensen's inequality bounds it by the conditional average of minus the logarithm of the product. The planted output has the original marginal on $L$. Thus averaging removes the conditioning, giving the last two terms in (3). No pointwise lower bound on the probability of an unmodified demand was needed.

## A shorter demand

For each possible $Q$ choose a shortest supported set $`T(Q)\subseteq Q`$ with a deterministic tie rule. Define $`S'=T(Q)\setminus W`$. Then $`S'\subseteq S`$, $`|T(Q)|\le |S|`$ and $`S'\ne\varnothing`$ because $W$ can contain no demand. For each fixed $W$, the law of $S'$ still satisfies (1), since $S$ was independent of $W$.

For fixed $Q$ the posterior intersection $`P=S\cap T(Q)`$ takes at most $`2^{|T(Q)|}`$ values. Under the prior each particular intersection has probability at most $`m^{-4|P|/5}`$. Data processing at this fixed $Q$ lower bounds the divergence of posterior from prior by the cross entropy on intersections minus their posterior entropy. Averaging gives

```math
\tfrac45\log m\,\mathbb E|S'| - h\le I(S;Q). \qquad (4)
```

Indeed $`S'\subseteq P`$. Furthermore, writing $`a_i=\Pr[i\in S]`$, the one-bit divergence inequality $`|\Pr[Y_i=1]-b|^2\le d_{\{i\}}`$, superadditivity on disjoint sets and Cauchy–Schwarz give

```math
z\le (1-b)h+\sqrt{h\,m^{-11/10}d}. \qquad (5)
```

Here the sum of squared weights is at most $`h\max_i a_i`$. The one-bit inequality also follows by twice differentiating binary divergence about its minimum at $b$.

## Iterate while conditioning only on marks

Suppose the unsigned assertion fails. Start $Y$ uniform on avoiding sets, so $`d\le Cm`$ at $`b=1/2`$. Use $`J=\lceil 10\log m\rceil`$ rounds, $`p=1/(10J)`$ and $`\zeta=1/m`$. At each round condition on past marks, work on the remaining ground set, and sample the demand independently of the table in that state.

After marking $W$, remove the marked cells. Use the conditional distribution of the remaining $Y$ given **only** $W$, with the new demand law described above for that same $W$. These two are independent conditionally since the old demand was independent of the table and its marking. Any new demand contained in the remaining ones would complete its old witness $`T(Q)`$ together with $W$. Thus avoidance persists. In the base product law, given $W$, the remaining cells are independent with common parameter

```math
b'=\frac{b(1-p)}{1-bp}.
```

The expected new divergence from this product is at most the old $d$ by the chain rule applied to the joint marking experiment. The base odds are multiplied by $1-p$ per round, so $`0.47\le b\le 1/2`$ throughout by $`(1-p)^J\ge 0.9`$.

Write $H$ for mean demand size averaged over the histories before a round, and $`H'`$ for the next mean. We always have $`H\ge1`$, and the mean divergence is at most $Cm$. By (5) and Cauchy–Schwarz across histories the mean zero count is at most $`0.53H+\sqrt{CHm^{-1/10}}`$. Combining (3) and (4) yields

```math
\tfrac45 H'\log m
\le H(1+\log(1/p)+\log(1/(1-\zeta)))+
\frac{Cp}{1-p}
+(0.53H+\sqrt{CHm^{-1/10}})\log(m/0.47).
```

Dividing by $`H\log m`$ bounds the right side after division by $`0.53+o(1)`$, uniformly in the round. Consequently $`H'\le 0.8H`$ for large $m$. After $J$ rounds $`m(0.8)^J\lt1`$, contradicting nonemptiness. This proves the claim.

## Consequence for one fixed table side

Fix $B$ of density at least $`2^{-Cm}`$. For each set of at most $m$ table cells with a pattern missing on $B$, choose one such missing pattern. The linear program maximizing total nonnegative weight on these sets subject to the upper bounds (1) for every **nonempty** subset, using the stronger singleton bound, has optimum strictly below one. Otherwise normalize the weights to obtain a forbidden law. The family contains no empty member. By finite linear programming duality there are nonnegative weights $`u_P`$ on nonempty subsets covering each such set to weight at least one, with

```math
\sum_{|P|=1}u_Pm^{-11/10}+\sum_{|P|\ge2}u_Pm^{-4|P|/5}\lt1.
```

In particular, against any $`m^{9/10}`$-spread law on those sets the second part of the cover contributes at most $`m^{-1/5}`$ in expectation. This gives a **weighted** bound on exceptional cells. Replacing it by a set of $`m^{11/10}`$ cells hitting all contributing singleton terms would require a further argument. Individual positive weights may be tiny.

The initial setup of a random planted set and comparison to its observation has precedent in [Mossel, Niles-Weed, Sun and Zadik, v2](https://arxiv.org/abs/2209.11347v2). The shortening step also follows the line of [Rao, Section 4](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/Rao_2020_sunflower.pdf#page=4). The distinguishing estimate here is (3) for observations from the avoiding law itself, with only the zero count charged at the large rate. This is a hand argument. No independent verification or priority claim.
