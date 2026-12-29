# Consequences for one physical decision

**GUARD · reuse · candidate.** Retain the [fixed experiment and receiver](dimensions.md#fixed-experiment), the three lower premises and the [independent placement](crossings.md#putting-the-two-directions-in-the-reviewed-residual) with $`m=n=h=\Theta_a(P/\ell)`$. Here $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The following restrictions refer to actual sign producers or to the actual zeros of vetoes. Tests may read all raw inputs. No assumption is made about how to split the gates or the inputs between observers.

## From simultaneous changes to a strict grid of actual words

Let $C$ be any exact separator of both full closures, or just of $X,Y$, at price $`P^a`$ for fixed $`a\ge8`$ with $k$ NOTs. For the bounds below take $`k\le2\ell`$, since a larger number already exceeds the claims. Read its actual NOT **inputs** in any fixed topological order as a binary integer $T$, most significant first. Use the [word comparisons](../../reports/2026-12-29-014629-two-laws.md#what-an-imperfect-signed-circuit-would-buy) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b` for $`0\le t\lt 2^k`$,

```math
      A_t=[2T+C\ge 2t+1],\qquad B_t=[T\gt t].
```

Each comparison is positive with at most the original price. Fix complements of the guessed digits in place of NOT outputs and fold the resulting tested inputs backwards with OR on a guessed zero, AND on a guessed one. Use the cut output as tail for $`A_t`$ and zero for $`B_t`$. At a first disagreement the true input decides the comparison. At equality the tail decides it. This counts one binary gate per replaced NOT and retains shared producers. Thus the hits partition $X$ and vanish on $Y$.

For each comparison the mass of hits away from simultaneous veto drops is at most $`2P^{-8}`$ by [the two-substitution proof](crossings.md#why-both-drops-are-necessary). In fact it suffices that all substituted failures are rejected. Sum over the $`2^k`$ words and $`h^2`$ cells. Except on a set of grid draws of probability at most $`2h^2 2^k P^{-8}=O(P^{-4})`$,

```math
  T(x_{ij})\lt\min\{T(x_{i-1,j}),T(x_{i,j-1})\}
   \quad (1\le i,j\le h). \qquad (16)
```

The quantifiers matter. The law is fixed before choosing the circuit. For **each** circuit the exceptional grids can differ. No simultaneous union over circuits is asserted. Every subsequent bound using a good grid needs only one grid obeying (16) and the proposed restriction. Restrictions holding with fixed positive probability suffice.

A first consequence concerns even separately redesigned positive pairs whose hits cover $X$ and vanish on $Y$. If there are $`2^k`$ of them, and each has expected hit cover by at most $R$ products in its own zero set as in (6), then

```math
       2^k(R+2h^2P^{-8})\ge h^2. \qquad (17)
```

Thus $`R=O(P/\ell^{3/2})`$ gives $`k\ge\ell-L/2-O(1)`$, and $`R=O(P/\ell^2)`$ gives $`k\ge\ell-O(1)`$. The same holds with the mean over the list. A budget $`R=O(P/(\ell g))`$ gives $`\ell-L+\log_2 g-O(1)`$ for any $`1\le g\le\ell`$. In particular a bounded cover requires $`2\ell-2L-O(1)`$ NOTs in such a description. No overlap hypothesis is necessary for (17). The [pooling estimate](pooling.md#the-tradeoff) addresses the different setting with errors and an overlap budget.

## Signed bits on a grid

After drawing the whole grid, partition the interior into products of index sets, possibly very uneven. In part $u$ let $`d_u`$ of the $k$ actual NOT inputs be unrestricted. Each remaining bit on that part must be a function of the row alone or of the column alone. The axes and exceptions can change from part to part. They concern values after all previous negations and arbitrary signed computations. In a part with $p$ row bits and $q$ column bits, fix a column. Distinct rows require distinct words by (16), hence at most $`2^{p+d_u}`$ rows. Likewise there are at most $`2^{q+d_u}`$ columns. Thus

```math
           h^2 \le 2^k\sum_u 2^{d_u}. \qquad (18)
```

One can instead cover a constant fraction of the cells, losing only that factor. In particular the budgets on $R$ above apply to the sum in (18). This permits a growing number of unrestricted signed bits. For example on one product, $`d\le\ell-2L+O(1)`$ gives the lower endpoint and $`d\le\ell-3L/2+O(1)`$ gives the lower midpoint. No fixed cut on physical inputs is involved.

### Allowing prediction errors and a variable order of use

On a good grid let $I,J$ be independent uniform interior indices. Predict digits of $`T(x_{IJ})`$ in the given topological order. One predictor knows $I$ and the exact preceding digits. A second knows $J$ and those digits. Both may know the entire realized grid of words and fit their rules to it. Neither receives the missing index. Either can abstain separately at each step as a function of its own information. Let $D$ be the expected **sum** of attempts and suppose the expected number of errors is at most $`\eta D`$, $`0\le\eta\lt 1/2`$. Then with binary entropy $`H_2`$,

```math
       k\ge\log_2 h+\tfrac12 D(1-H_2(\eta)). \qquad (19)
```

Indeed give probability $`1-\eta`$ to each guessed digit and $\eta$ to the other, using one half on abstention. These products define a probability distribution on words for each known index. In one fixed row the $h$ realized words are distinct. Their mean assigned probability is at most $`1/h`$, so the mean negative base-two log probability is at least $`\log_2 h`$ by the arithmetic-geometric mean inequality. Do the same for columns. The sum of the mean negative log probabilities is at most $`2k-D+D H_2(\eta)`$ by the error bound. For zero errors use probability one on the guessed bit. This proves (19).

Consequently $`D(1-H_2(\eta))\ge L-O(1)`$ suffices for the lower midpoint, $`2L-O(1)`$ for the lower endpoint, and a diverging effective prediction count gives an unbounded improvement over the starting lower comparison **within the class**. Adaptive exact assignments of a digit to one axis after seeing earlier digits are allowed. This is an implication about necessary dependence in a single circuit. It does not give those predictors for arbitrary circuits. For example, if a decision admits an unbounded saving $`k\le\ell-g`$, both predictors together have budget at most $`2(L-g)+O_a(1)`$ in these units. These statements hold at every fixed polynomial degree, in particular at the literal eighth power, and along any subsequence satisfying the indicated hypotheses.

## What escapes the restrictions

**One full decision.** Use the [equalizing markers](crossings.md#diagonal-escape-on-exactly-these-laws) of the two directions, now **adding** their copies to the count of *all* raw ports. The score

```math
        J(x)=|x|+\sum_t(D_*-d_t)H_t(x)
```

has range $`O_a(P)`$. Each marker is a positive AND of active ports. On the grid, $`J(x_{ij})=J(x_{00})-D_*(i+j)`$, including when the controls and inactive counts are random, since they are fixed across the grid.

Use a prefix table for all thresholds and a padded binary tree on possible scores. At each level AND each currently active flag with its split threshold to get its right child, OR the right children, invert once and AND that complement into each parent for its left child. There is exactly one active node at every level. The actual NOT-input word is $J$ written in binary. This is the [reviewed selector](../l3-review-band/review.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. For every raw port $i$, omit its single ordinary occurrence from the prefix table, retaining **all** markers, and test the omitted sum at the selected score by OR over the active leaf and threshold pairs. This is precisely the missing input complement, at every word. Charge $`O_a(P^3)`$ for all tables, markers and selections. Use no more NOTs.

On these two rails list the binary affine hull of the enabled stars at each vertex, rejecting empty lists. Use signed binary elimination on the equations of these hulls with equal addresses across edges, paying for both orientations throughout. This is the single-vertex instance of the [affine argument](../l3-window/proof.md#model-and-consequence) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319`. Coherent witnesses persist. A covering table gives an affine equation at each vertex containing its whole hull. Summing cancels every edge term and contradicts the odd total charge. This verifies both full closures. The price is $`O_a(P^3)`$ including $`\ell+O_a(1)`$ physical NOTs. Thus the endpoint restriction is compatible with an explicit cheap decision.

On each grid the threshold for the central diagonal of $J$ has $h$ simultaneous drops. The corresponding diagonal of hits needs $h$ products, even though the signed decision uses just one computed count. This is a **per-grid** comparison. The position of that threshold can vary with the exterior. In fact the expected-cover bound (17) is sharp for this full circuit. For each fixed threshold $t$, the hits are the cells at $`J=t`$, every one of which is a simultaneous drop since $`D_*\ge1`$. Their number is exactly the minimum cover by the earlier cross-cell argument. At each cell the probability of $`J=t`$ is $`O_a(1/P)`$ by the independent right prefix, giving expected cover $`O_a(h^2/P)`$. Summed over the $`O_a(P)`$ thresholds the expectation is $`h^2`$, so the maximum expected cover is $`\Theta_a(h^2/P)`$. The estimate for a threshold fixed before the draw can therefore differ by a logarithmic factor from the maximum after the draw.

**A decision on the installation with the two active sequences.** Keep the fixed-witness controls with their arbitrary allowed extra positions and the entire active permission subcube of the two sequences. Use $`\lfloor W/w\rfloor`$ from (9) in the tree instead. This has $`O_a(P/\ell)`$ possible values. Prepare all the clipped local answers for every bin as in the diagonal calculation and select their conjunction at the active leaf. All signed local work has been priced by positive circuits on a selected bin. Every word of this subcube, including arbitrary active masks and extra prefixes, is decided correctly by the installation equivalence. The price is $`O_a(P^4)`$ with $`\ell-L+O_a(1)`$ NOTs. This circuit uses a single varying comparison per tree level and gives a concrete endpoint example on that restriction. Since the grid word now has only $`\log_2 h+O_a(1)`$ bits, (19) permits only a bounded effective number of predictable digits. This restricted guarantee leaves arbitrary placements and the full residual open.

[Crossings.lean](Crossings.lean) proves the product bound for two injective families with shared bits. The high-probability conclusion, prediction calculation and two circuit descriptions are hand deductions.
