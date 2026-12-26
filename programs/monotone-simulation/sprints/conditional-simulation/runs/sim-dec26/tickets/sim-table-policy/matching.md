# Price sets that are matchings

Here a matching means a set of disjoint **input positions** on the native vertices. This observation uses no matching hardness hypothesis. Keep the [gate and edge conventions](alternatives.md). Assume only eventual ordinary polynomial HC size.

## The fixed list

For **every** fixed $`\beta,\gamma\gt0`$ with $`\beta+\gamma\lt1/2`$ and **all sufficiently large** native orders there is a fixed list with parameters

```math
m=\lceil N^\beta\rceil,\qquad
L=\lceil8(N+1)N^\gamma\rceil
\qquad (28)
```

Each of the $L$ entries specifies a matching $`E_j`$ of size $m$ and a signed circuit $`H_j`$ exact on the whole cube. All entries together cost one polynomial, at a degree depending only on the fixed exponents and the ordinary bound. The following estimates hold simultaneously.

* For **every** true input $Y$ of any weight the mean over $j$ of the least fraction of $`E_j`$ requested in a genuine proof of $`H_j`$ at $Y$ is at most $`N^{-\gamma}`$. This implies the same bound in (1) for the paid OR and its fixed uniform law on listed sets.
* For **every** edge the fraction of entries containing it is at most $`2m/N`$.
* Suppress all negative wires in $`E_j`$ in each respective entry. Every resulting entry rejects **every** false word. For each true $Y$ the fraction of entries losing acceptance is at most $`mN^{-\gamma}`$. Thus for $`\beta\lt\gamma`$ even these masked entries cover each true graph with inverse-power failure fraction. For example $`\beta=1/8`$ and $`\gamma=1/4`$ give at most $`2N^{-1/8}`$.

For the first estimate the proof in an entry can be chosen after seeing its set and the input. For the third, each successful entry now needs **zero** negatives on its own set, at the cost of possible incompleteness of that entry. All the wires and masks in either version are fixed before the graph. In particular replacing the common forest in [(16)](forest.md) by one forest per entry would give a premise already supplied by the ordinary assumption. This fact alone gives no conversion to a common policy.

## Sampling proof

For a uniform $m$-subset of all edges the probability of any collision of endpoints is at most $`\binom m2 2(V-2)/(N-1)`$ by the union bound. Conditioning this draw on no collisions costs a factor tending to one for $`\beta\lt1/4`$. To cover the whole range in (28), draw a uniform matching directly.

For $`4m\le V-1`$ and any prescribed $s$ distinct edges, their joint inclusion probability is zero if they meet or $`s\gt m`$. Otherwise it is

```math
\prod_{i=0}^{s-1}\frac{m-i}{\binom{V-2i}{2}}
   \le (m/N)^s .
\qquad (29)
```

Indeed after including $i$ of them the remaining matching is uniform on the remaining vertices. By symmetry each remaining edge has the displayed conditional marginal. For the bound use

```math
\frac{\binom{V-2i}{2}}{N}
=(1-2i/V)(1-2i/(V-1))
\ge1-4i/(V-1)\ge1-i/m .
```

At $`s=1`$ there is equality. The sparsity restriction holds eventually throughout (28), since $`m=o(V)`$. For $`V=4`$ and $`m=s=2`$ the disjoint pair probability is $`1/3`$ and the marginal squared is $`1/9`$.

Fix the [history](count.md) first. For each true word fix one actual clique before sampling. The first term of [(14)](weak.md) uses the single-edge marginal. The second uses (29) on subsets of unread internal edges with $`s=h+1`$. Thus the same mean bound $`o(N^{-\gamma})`$ holds. Take $L$ independent draws. By [(2)](alternatives.md) with mean budget $`N^{-\gamma}/2`$, the probability that some true word violates the first estimate for its upper bound $`X_Y`$ tends to zero. The probability of any edge violating the second estimate is at most $`N\exp(-Lm/(3N))=o(1)`$ by the binomial upper tail. Fix a list passing both tests.

Give each entry its own branches for (13) and access to the exact fallback. The history and fallback can be shared as in (15). Even duplicating them $L$ times to permit separate masks preserves polynomial cost. The upper bound $`X_Y(E_j)`$ applies to that entry itself. Masking preserves rejection by two-rail monotonicity. Each failed entry after masking had least fractional cost at least $`1/m`$ before masking. This proves all three assertions.

## What one forest sees

For this same list, for **every** star forest $F$ on the native vertices, even chosen after the list, and every $`b\ge1`$,

```math
\frac{|\{j:|E_j\cap F|\ge b\}|}{L}
 \le\frac{2m|F|}{bN}
 \le\frac{4m}{bV}.
\qquad (30)
```

Sum the second estimate over its at most $`V-1`$ edges. Even at $`b=1`$ this is a vanishing fraction. Thus retaining a constant fraction of this particular list by intersection with one forest fails. Condition (16) needs only one winning entry per graph. Equation (30) does **not** exclude that possibility for a carefully chosen sublist, new price sets or a different representation.

[Exact finite inclusion checks](matching.py)
