# Imposing a smaller uniform cap on a supported Gram matrix

SYNTH · `i20-synth-recap` · 20 December 2026 · start `9c90ecaac` · for MIX `i20-mix-cappedgraph`

Let $G$ be a real positive semidefinite matrix on $n$ vertices with unit diagonal, zero on nonedges of a prescribed graph. Write

```math
 e=e(G)=\mathrm{tr}\big(G(I+G)^{-1}\big),\qquad
 R=n/e,\qquad L(G)=\ln\det(I+G).
```

Assume $`R\to\infty`$. For a prescribed common cap $`0\lt c\le1`$, seek a unit Gram matrix $H$ on the same graph with off-diagonal magnitudes at most $c$ and $`L(H)=o(n)`$.

**General guarantee.** Such an $H$ exists whenever

```math
 \frac{Rc^2}{\ln R}\longrightarrow\infty .\qquad (1)
```

In particular the uncapped condition always permits some vanishing cap, for instance $`c=R^{-1/4}`$. The argument of peeling large cliques and bounding excessive correlations by Ramsey and Bessel is due to the supervisor. The quantitative step here weights the extension probability by the size of each correlation.

**Sharper regime.** The condition $`Rc^2\to\infty`$ suffices if the graph of excessive correlations remaining after the clique removal below has chromatic number at most $`R^{O(1)}`$. This includes $`\lambda_{\max}(G)\le R^{O(1)}`$. Equal disjoint cliques show this scale is necessary in the worst case. Whether it suffices in general remains open here.

The [uncapped criterion](i20-mix-gram-full.md) at `942dfa98f` and the [capped criterion](i20-mix-cappedgraph.md) at `9c90ecaac` use the same Gram cost. This calculation concerns the representation alone. It may replace an allowed edge by zero and increase a small edge up to the prescribed uniform cap. It does not provide a fixed proportional decrease on each individual nonzero entry.

## Cost of multiplying by a frame

The condition $`e=o(n)`$ is equivalent to $`L(G)=o(n)`$. Indeed $`x/(1+x)\le\ln(1+x)`$ for $`x\ge0`$. Conversely split eigenvalues above one from those at most one. The head has rank at most $`2e`$ and the tail has trace at most $`2e`$. A positive sum of a head of rank $r$ and a tail of trace $T$ with total trace $n$ has log determinant cost at most

```math
 r\ln(1+n/r)+T
```

with the first term zero when $`r=0`$. The eigenvalue sum after the top $r$ is at most $T$ by projecting away from the head. Use concavity on the first $r$ and $`\ln(1+x)\le x`$ on the rest.

On any principal subset $U$, replace the vectors $`v_i`$ of $G$ by $`v_i\otimes u_i`$ with unit $`u_i\in\mathbb R^m`$. This entrywise multiplies the principal matrix by the frame Gram. Both summands stay positive semidefinite by the same tensor operation. The new head has rank at most $`2me`$ and the tail trace is at most $`2e`$, using the **original** spectral split. Thus $`m=o(R)`$ suffices for cost $`o(n)`$ on this subset, even with a large number of tiny eigenvalues in the original matrix.

## Local extension by signs

Use the graph of nonzero off-diagonal entries of $G$, which may be smaller than the prescribed graph. Let $`s=\lceil R\rceil`$. Repeatedly remove a clique of size $s$ until none remains. Give each removed clique its own orthogonal space using the [real net construction](i20-synth-frames.md#real-frames-for-every-size) at `264764470`. The cost per vertex on those cliques tends to zero whenever $`sc^2\to\infty`$. Indeed the least power of two $`q\ge\max(2,1/c,s^{1/3})`$ supplies at least $s$ real unit vectors in dimension $`q^2=o(s)`$ with coherence at most $`1/q\le c`$. The total of these separate costs is $`o(n)`$.

On the remaining vertices use

```math
 m=\lceil10c^{-2}\ln s\rceil .
```

Assign vectors $`u_i`$ successively, each a sign vector divided by $`\sqrt m`$. At vertex $i$ only earlier neighbors with $`g=|G_{ij}|\gt c`$ matter. Group them by $`k=\lfloor g^{-2}\rfloor\ge1`$.

* An independent subset of a group consists of orthogonal unit vectors with squared projection onto $`v_i`$ strictly greater than $`1/(k+1)`$ apiece. Bessel bounds its size by $k$.
* There is no clique of size $s$. Hence group size is below $`\binom{s+k-1}k\le s^k`$. The first bound follows from the Ramsey recurrence by splitting at one vertex into neighbors and nonneighbors, with base threshold one for a clique or independent set of size one. The binomial counts multisets of $k$ symbols from $s$ choices.
* Against one fixed earlier neighbor a fresh uniform sign vector violates the cap with probability at most
```math
 2\exp\left(-\frac{mc^2}{2g^2}\right)\le 2s^{-5k}
```
by the two-sided Hoeffding bound on the mean of independent signs. Summing over groups gives at most $`\sum_{k\ge1}2s^{-4k}\le2/15`$.

Thus a valid vector exists at **each** extension, with no union bound over the full vertex set. Now $`m=o(R)`$ under (1). Apply the tensor estimate and the orthogonal sum for the removed cliques. This proves the general guarantee.

## Removing the logarithm in a restricted regime

Write $`\chi`$ for the chromatic number of the graph $`|G_{ij}|\gt c`$ on the remainder, taking $`\chi=1`$ if empty. The following slightly larger regime also works:

```math
 Rc^2\to\infty,\qquad
 \ln\chi=o(c\sqrt R\,\ln R). \qquad (2)
```

Use the polynomial incidence construction of [DeVore, 2007, Section 3, Theorem 3.1](https://users.math.msu.edu/users/iwenmark/Teaching/MTH995/Papers/Coherence_D2007Deterministic.pdf#page=5). For integer $`d\ge1`$ and a finite field of size $`q\gt d`$, index coordinates by the field plane. Give each polynomial of degree at most $d$ its graph indicator divided by $`\sqrt q`$. There are $`q^{d+1}`$ such unit vectors and distinct inner products are at most $`d/q`$ since the difference polynomial has at most $d$ roots. This proof works also for the powers of two used here.

Take $`d=\max(1,\lceil 3\ln\chi/\ln R\rceil)`$. Then $`d=o(c\sqrt R)`$. Choose the least power of two $`q\ge\max\{R^{1/3},2d/c\}`$. Thus $`q^2=o(R)`$, and there are enough vectors for the colors. Assign one per color in a proper coloring. Edges with magnitude exceeding $c$ receive distinct vectors, hence shrink to at most $c$. Every other magnitude can only decrease. Apply the same tensor estimate with $`m=q^2`$.

If $`\lambda_{\max}(G)\le R^C`$ for fixed $C$, then at every vertex

```math
 \sum_j G_{ij}^2=(G^2)_{ii}\le\lambda_{\max}(G)G_{ii}\le R^C .
```

Consequently the excessive degree is at most $`R^C/c^2`$, giving a polynomial coloring by greedy assignment at the proposed scale. This covers equal nonzero eigenvalues, where $`\lambda_{\max}=R-1`$, including tight frames.

## Lower control and the missing step

For equal disjoint cliques of size $s$ with all-ones blocks, $`R=s+1`$. The [local determinant inequality](i20-synth-frames.md#a-local-lower-bound) gives for every feasible replacement

```math
 L(H)/n\ge \ln(2+(s-1)c^2)/(1+(s-1)c^2).
```

Hence $`Rc^2\to\infty`$ is necessary for uniform sufficiency and sharp for those graphs.

The first unresolved step of the sign proof occurs when $`Rc^2`$ diverges more slowly than $`\ln R`$. In group $k$ the counting bound has log size at most $`k\ln s`$ whereas the sign estimate pays exponent $`mc^2 k/2`$. With $`m=o(R)`$ the latter cannot dominate that counting **bound** in this regime. This does not assert that the bound is attained. The coloring proof needs a common coloring, and the Ramsey bound alone may allow as many as $`s^{O(c^{-2})}`$ colors. Neither estimate proves a graph obstruction.

[Alon, Theorem 1.1](https://web.math.princeton.edu/~nalon/PDFS/identity1.pdf#page=1) bounds ordinary rank of an $M$ by $M$ perturbed identity below by a constant times $`\ln M/(\epsilon^2\ln(1/\epsilon))`$ for $`1/(2\sqrt M)\le\epsilon\lt1/4`$ and diagonal magnitudes at least one half. For comparison, an auxiliary frame of $`M=s^k`$ globally separated vectors at coherence $`\epsilon=c\sqrt k`$ in this range would need dimension at least of order

```math
 \frac{\ln s}{c^2\ln(1/(c\sqrt k))}.
```

For fixed $k$ near the proposed scale $`c=R^{-1/2+o(1)}`$ this only forces order $`c^{-2}`$. For large $k$ the auxiliary requirement could be costly, but the extension problem only tests selected pairs. A large neighborhood does not demand pairwise separation among all its members. Alon's bound also charges ordinary rank, which may be full for small determinant cost. Thus it does not close this gap. A useful reopening condition is a sharper bound on the chromatic number of the excessive graph after removal or a way to impose different relative tolerances on its correlation levels in one common small frame.

## Checks and handoff

[Python](i20-synth-recap.py) checks 9,900 exact Ramsey budgets, 261,403 polynomial pairs over prime fields and 36 numerical tensor constructions for cycle blowups, full-rank perturbations and stars. [Lean](i20-synth-recap.lean) checks the head and tail scalar inequalities and a slightly looser per-level budget of $`2/8^k`$ at trust zero with standard axioms. Spectral, probabilistic and geometric arguments are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-recap.py
p="$PWD/metrics/information-dec20/i20-synth-recap.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

MIX confirmed the qualitative implication as a separate extension of the capped criterion and received the quantitative versions. Their additional proportional-shrink question is outside this common-cap result. Independent verification and priority remain open.
