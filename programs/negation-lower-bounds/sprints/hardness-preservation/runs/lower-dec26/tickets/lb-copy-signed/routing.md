# Simultaneous paths in the actual torus

Write $`G_R`$ for the [eight directed moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L92-L108) on $`(\mathbb Z/R)^2`$. They add one coordinate to the other, optionally adding one more, and include the four inverses. This graph is already available before port splitting in the [fixed witness](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). Append eight inverse pairs to any move to make a permitted length-seventeen walk. The blueprint also allows staying put.

**Placement lemma.** For $`t\ge1`$ and a sufficiently large absolute constant $K$, set

```math
\ell=\left\lceil K\sqrt{t\,\log_2^{17/16}(t+2)}\right\rceil,\qquad
r=\lfloor R/\ell\rfloor .
\qquad (1)
```

When $`R\ge\ell`$, place $t$ labelled copies of $`G_r`$ in $`G_R`$ as follows. Each logical point gets a physical point. Each directed nonloop move gets a path between its two chosen points. Count a singleton request for each logical point and one request for each such move. At most **544 requests** visit any physical point. Multiple requests for one physical point are allowed. Each path is simple and uses $`O(\log(t+2))`$ moves. All choices can be fixed before any edge inputs are supplied. There is no divisibility hypothesis on $R$.

## Short translations

Use column vectors, the linear shears $`S,T`$ with off-diagonal one above and below the diagonal respectively, and $`A=ST`$. A unit translation on either axis is a linear inverse shear followed by the corresponding shifted shear. All words below can be taken over the integers and then reduced modulo $R$.

```math
A=\begin{pmatrix}2&1\\1&1\end{pmatrix},\quad
A^j+A^{-j}=\tau_j I,\quad \tau_0=2,\quad \tau_1=3,\quad
\tau_{j+2}=3\tau_{j+1}-\tau_j .
\qquad (2)
```

Indeed $`A+A^{-1}=3I`$ gives the recurrence. The sequence $`1,3,7,18,\ldots`$ using one in place of $`\tau_0`$ has successive ratios between two and three by induction. Greedy subtraction therefore writes any nonnegative integer at most $`5\ell`$ using digits at most two and $`O(\log(\ell+2))`$ places. Negate the digits to encode a negative integer.

For an axis vector $e$, handle the units digit directly. For each sign use translations by the sum of the other digit vectors $`c_j A^{\pm j}e`$. A word for the sum can be built from high to low. Conjugate the current translation by $`A^{\pm1}`$, then add the next digit times $e$, finishing with digit zero at the units place. Each step adds only a constant number of letters since the current word occurs once. Add the two resulting translations and use (2). Doing this on both axes gives a fixed word of length $`O(\log(\ell+2))`$ for each integral displacement of sup norm at most $`5\ell`$. Every prefix is a permutation of the entire physical torus.

## Random representatives and the seam

Set $`\lambda=R/r`$, so $`\ell\le\lambda\lt2\ell`$. For each logical point $u$ of **each copy** independently choose

```math
X_u=\lfloor\lambda u\rfloor+a_u,\qquad
a_u\ \text{uniform on }\{0,\ldots,\ell-1\}^2 .
```

Use representatives between zero and $`r-1`$ and coordinatewise floors. Distinct cells in a copy are disjoint, including at the last interval since $`\lfloor\lambda r\rfloor=R`$. For a nonloop edge take the logical move $`v=Mu+c-rk`$, where $M$ is a linear shear or inverse and $c$ is zero or a signed unit. Route from $`X_u`$ by $M$ and then by the short translation for

```math
\Delta=X_v-MX_u+Rk
=\lambda c+(X_v-\lambda v)-M(X_u-\lambda u).
\qquad (3)
```

The right side has sup norm at most $`5\ell`$ because the absolute row sums of $M$ are at most two. The left side proves integrality, even at a wrap. The endpoints are distinct by disjointness of the cells. Take a common upper bound $`P=O(\log(\ell+2))`$ on the number of visited positions, including both endpoints. Keep repeated visits for the next estimate.

## Summing the load before avoiding collisions

For a physical point $z$ and a request $e$, let $`p_e(z)`$ be the probability of at least one visit. Uniformly in $z$,

```math
\sum_e p_e(z)\le \mu:=C_0\,tP/\ell^2 .
\qquad (4)
```

Singletons contribute at most $`t/\ell^2`$. For the paths fix the move type, the **integer** displacement and the step index. There is at most one physical starting point that can give $z$ then, since the prefix is a fixed permutation. In each copy at most one logical source cell contains this starting point. The move determines the other logical cell, and the displacement fixes the physical endpoint modulo $R$. Each such pair of specified representatives has probability $`\ell^{-4}`$ by independence of the two cells. This is an unconditional joint probability. Conditioning on the displacement could invalidate the estimate. Summing over eight types, $`(10\ell+1)^2`$ displacements and at most $P$ steps proves (4), for example with $`C_0=1000`$.

Forbid each event that a given set of 17 requests with pairwise disjoint logical endpoint sets all visit a given $z$. The endpoints include the copy label. Such an event has probability $`\prod_e p_e(z)`$ by independence. For one fixed request $e$, the sum of probabilities of the forbidden events containing it is bounded by

```math
\sum_z p_e(z)\left(\sum_f p_f(z)\right)^{16}
\le P\mu^{16}.
\qquad (5)
```

Indeed $`\sum_z p_e(z)\le P`$. Each endpoint variable occurs in at most 17 requests, counting eight in, eight out and the singleton. One event uses at most 34 endpoint variables. Join events that share a variable. For each event, the sum of probabilities over its closed neighborhood is at most $`34\cdot17P\mu^{16}`$. By (1) this can be made at most $`1/4`$ simultaneously for every $t$. In detail $`P\le C_1(1+\log_2 K)\log_2(t+2)`$ for $`K\ge2`$, so the bound is at most $`C_2(1+\log_2 K)^{17}/K^{32}`$.

Apply the [asymmetric Lovász local lemma](https://arxiv.org/pdf/0903.0544#page=1) with event parameters twice their probabilities, omitting null events. The product of the neighbors' complementary parameters is at least one minus their sum, hence at least $`1/2`$. Joint independence from all nonneighbors follows from disjoint variables. Consequently some placement avoids all the forbidden events.

At each point take a maximal collection of visiting requests with disjoint endpoints. Its size is at most 16. Each remaining visitor has an endpoint among at most 32 covered logical points, so there are at most $`32\cdot17=544`$ visitors in total. Erasing cycles in each path only decreases these counts. This proves the lemma. The [matching construction](projection.md) pays for the simultaneous visitors with distinct old indices at their common physical point.
