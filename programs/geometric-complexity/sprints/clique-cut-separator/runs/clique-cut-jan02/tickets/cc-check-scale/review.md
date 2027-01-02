# Fixed-scale rank comparison for the clique grid

**Confirmed** for the historical [parabola report](../../../../../tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md) at `2c97e9081444a2b8d20db1fb2552dd55402dad00`, SHA-256 `c0afea47469d8b721efbc9c738daafedc59ac5d47868e7f38b88a8ab2903c77c`. This CHECK links to `cc-parabola` under [slack](../../../../../../OBLIGATIONS.md). It covers the three questions in `cc-check-scale`. The parent's new work, the separate planar construction, later scale variants and implications for other models lie outside this verdict.

For any two disjoint nonempty sets of $N$-bit words, $`N\ge1`$, let $H$ be their Hamming table, $J$ all ones and $D$ the squared distance between their reflected positions below. Write $`r_+`$ for exact nonnegative rank over the reals, one row function times one column function per term, and $`\sigma(M)=\min_{e\gt0,\ M-eJ\ge0}r_+(M-eJ)`$. The prescribed [integer scale](scale.md) depends on $N$ alone. The following bounds hold, including a small strengthening of the last upper bound.

```math
\begin{aligned}
 \lvert\sigma(D)-\sigma(H)\rvert &\le4N,\\[0pt]
 \sigma(H)&=r_+(H-eJ)\quad\text{for some }e\ge\Gamma_N^{-2},\\[0pt]
 \sigma(H)-4N&\le r_+(\Gamma_N^2D-J)\le\sigma(H)+4N .
\end{aligned}
```

For the specified clique grid, $`Z=\Gamma_N^2D-J`$ is a strictly positive integer table of ordinary rank three and $`p-6N\le r_+(Z)\le p+4N`$. The requested upper bounds with one more term follow. One deterministic factorization must be exact on all required pairs simultaneously. Time and coefficient precision are unrestricted.

## Independence and adverse tests

I previously handled `cc-check` and had seen the optimized reflection argument in [the model](../../../../MODEL.md), sprint controls, historical links and the grid comparison. Those steps had prior exposure. I had not read the historical scale or margins proofs or the new parent evidence when freezing this test. The explicit scale was new to me in the statement. The one-file historical pin followed the freeze.

The first test was to force an isolated optimum. Rows `000000` and `111000` against `100100` and `000111` give

```math
 H=\begin{pmatrix}2&3\\3&6\end{pmatrix},\qquad
 \det(H-eJ)=3-2e .
```

The feasible interval is $`0\lt e\le2`$. Only $`e=3/2`$ gives width one, with factors $`(1,3)^\top`$ and $`(1/2,3/2)`$. Every other feasible shift gives width two by the determinant and row splitting. Hence lowering the shift inside $H$ can lose a product. Rows `0000` and `1100` against `0010` and `0001` give identical columns $`(1,3)^\top`$ and optimal width one for **every** $`0\lt e\le1`$. The scale claim is existential even when arbitrarily small shifts work.

[Exact tests](stress.py) also cover a boundary shift that kills a row, width zero for opposite single bits, zero products and reciprocal factor rescalings by $`2^{4096}`$. [The scale check](scale.md) examines singular limits and gives both a separate determinant and a deduction from a published compact-component theorem. The latter even gives $`e\ge\Gamma_N^{-1}`$. The original elementary argument suffices on its own.

## Both cost transfers

Put $`q=2^N`$, $`\ell=2q`$ and

```math
 f_{N+1}(x)=0,\qquad f_i(x)=(2x_i-1)(2^{N-i}+f_{i+1}(x)),\qquad
 D_{xy}=(f_1(x)-f_1(y))^2 .
```

At length one the positions are the two signs. Each additional bit adds a power of two to the previous range and chooses the sign, giving two disjoint halves. Thus the full words occupy the odd integers from $`1-q`$ to $`q-1`$ exactly once. Disjointness gives $`D\ge4J`$ and $`H\ge J`$. Both shift minima exist by discreteness of the ranks.

For each bit, let $`a=2(2^{N-i}+f_{i+1}(x))`$ and $`b=2(2^{N-i}+f_{i+1}(y))`$. Both lie in $`[2,\ell]`$. A matched bit preserves the squared difference of the suffix positions. Opposite bits change the squared difference by $ab$ from the difference-of-squares identity. For any $`0\le c\le1`$, split the two corrections on each directed mismatch rectangle as

```math
 ab-c=a(b-1)+(a-c)\cdot1,\qquad
 \ell^2-ab=(\ell-a)\ell+a(\ell-b).
```

Restrict each factor to its own side of that rectangle, extending by zero. Two orientations, two products each and telescoping give widths at most $`4N`$ for both $`D-cH`$ and $`\ell^2H-D`$. Adding the first at $`c=1`$ to a shifted Hamming witness keeps its shift. Adding the second to $`D-b'J`$ and dividing by $`\ell^2`$ yields Hamming shift $`b'/\ell^2`$. This proves the optimized comparison even if the minimizing shifts differ.

For the fixed table put $`g=\Gamma_N`$. Then $`Z+g^2(\ell^2H-D)=(g\ell)^2H-J`$, so division gives an admissible positive Hamming shift at cost at most $`r_+(Z)+4N`$. In the other direction the report's formula (3) adds $`(g^2e-1)J`$, a valid nonnegative product by the scale bound.

**Further deduction in this check.** Set $`c=1/(g^2e)`$ for the same optimal witness. This is at most one. The two-product splitting above gives

```math
 Z=g^2\big(c(H-eJ)+(D-cH)\big).
```

It absorbs the constant correction into the directed bit factors. The isolated example causes no problem because the original Hamming witness keeps its own shift. This accounts for the one-term improvement separately from the pinned proof.

## From the grid to a rank-three table

Use exactly the assignment's $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom{k}{2}`$ and

```math
 H_0=d!\,2^{k(d-1)},\quad U=2^{\lceil d(d+1)/4+d\log_2(8H_0)\rceil},\quad
 b=\lceil\log_2(4H_0U+2)\rceil,\quad N=2d^2 b .
```

Each edge is the difference of two unsigned $db$-bit fields. The required set $X$ contains exactly the encodings of conic combinations of the edge indicators of $r$-cliques. The forbidden set $Y$ consists of words with a negative edge or a nonnegative nonzero array giving a strictly negative test below for some $S$. For a nonzero cone point, normalization to mass $`\binom r2`$ turns the conic mixture into a probability distribution on cliques. Then $`z_{ij}`$ and $`h_i=\sum_{j\ne i} z_{ij}/(r-1)`$ are pair and vertex inclusion probabilities. For every set $S$ let $j$ count its vertices in the random clique. The test value is

```math
 1-\sum_{i\in S}h_i+\sum_{i\lt j,\,i,j\in S} z_{ij}
 =\mathbb E\big[(j-1)(j-2)/2\big]\ge0 .
```

Thus none of the required strings triggers the other forbidden condition. Zero also passes. The all-zero and all-one strings both encode zero. Three choices of equal fields on the last edge give three distinct required words. The pairs $`(i,i+1)`$, $`i=0,1,2`$, on that edge give three forbidden words. All remaining fields can be zero. In particular this uses the inclusion of every encoding.

Every entry of $Z$ is at least $`4g^2-1`$. Its row and column polynomials use only the powers zero through two. For three distinct positions on each side, the determinant equals $`2g^6`$ times the two Vandermonde products, by expansion or by factoring through

```math
 \begin{pmatrix}-1&0&g^2\\0&-2g^2&0\\g^2&0&0\end{pmatrix}.
```

The minor is nonzero, establishing ordinary rank three. Arbitrary small cuts need not have that rank.

For the lift cost, a separating polytope exists since the convex hull of required corners misses every other cube corner. Write $p$ for the minimum inequality count, allowing arbitrary real lifts, affine projections, free equations and unbounded fibers. For each forbidden $y$ the affine function

```math
 d_y(v)=\sum_{i:\,y_i=0}v_i+\sum_{i:\,y_i=1}(1-v_i)
```

has positive minimum $`\delta_y`$ on an optimal projected polytope. Indeed it vanishes on the cube only at $y$. Let $s$ be the vector of lift inequality slacks. LP duality writes $`d_y-\delta_y=\alpha_y^\top s`$ on the lift with $`\alpha_y\ge0`$. The objective factors through the compact image, so the minimum is finite and attained even with unbounded fibers. Free equation residuals vanish. The two objectives $`v_1`$ and $`1-v_1`$ both have minimum zero by the required corners. Adding their representations supplies $`1=\beta^\top s`$ with $`\beta\ge0`$.

Fix **one** preimage per required row. Taking $`e=\min_y\delta_y`$, pair its slacks with $`\alpha_y+(\delta_y-e)\beta`$. This realizes $`H-eJ`$ in $p$ products. Conversely use an optimal shifted Hamming factorization with column factors $`b_y`$ and shift $e$. Impose the cube bounds, $`\sigma(H)`$ nonnegative variables $u$ and all free equations $`d_y(v)-e=u^\top b_y`$. Every required row lifts, each forbidden corner violates its own equation, and all other corners are unconstrained by the promise. The projection is a bounded polyhedron. Hence $`\sigma(H)\le p\le\sigma(H)+2N`$, yielding the stated grid bounds.

## Attribution and coverage

The full-string comparison appears in [secants, section 2](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/secants.md#2-reflections-charge-exactly-the-live-differences). The lift calculation appears in [the grid review](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#a-common-shift-without-another-factor). At the historical pin their respective SHA-256 digests are `a207e1da013a00d11215b7d12bc200e25c2f7747c8613938809e27001f0a016a` and `04ab19775541da88143df10d86bf37f9ea25b11132ead15eca8e4090d565b617`. At `4affb93125513dbc92c6ca9140d6864814a57889` the sprint model has digest `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b` and [the later margins report](../../../../../tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-margins.md) has digest `86c61f865e5fb8a4f7c36876658d881bafc1ade174f0df1e7b36a068c57708fd`. The latter uses a width budget and different overhead. Neither later document is a premise of the historical verdict.

[Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) gives reflection for unshifted consecutive distances. The relevant total Boolean separation result is [Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8). In this version Proposition 3.1(ii), cited in the secants discussion, is an existence lower bound. The grid has free corners and requires the projected body to stay in the cube. [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) compares a polyhedral pair to its slack matrix. Here the two required opposite corners give the constant in the same slack coordinates. [Jeronimo, Perrucci and Tsigaridas, Theorem 1](https://arxiv.org/pdf/1112.0544v1#page=2) supplies the independent height argument in [the scale check](scale.md).

Searches covered the program index, historical and paper semantic matches on parabola rank, shifted Hamming and polynomial minima, academic searches on distance matrices and semialgebraic sets, and incoming and outgoing references by available preprint and journal identifiers. The local history index warned of staleness. S2AG computer science coverage through 10 November 2026, arXiv additions through 29 December 2026 and Crossref links through July 2026 leave gaps, including outgoing references for the polynomial minimum paper. The linked primary versions govern the comparisons. I used the preprint statement for the minimum bound and did not audit all journal revisions. Priority remains open.

## Replay and limits

From the repository root run

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-scale
python3 -B "$d/stress.py"
node graph/github_math.cjs "$d/scale.md" "$d/review.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Transfer Specialize Budget; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

The Python checks passed at two multipliers on all 21,844 ordered pairs through seven bits and 256 pairs with a common 253-bit prefix. For $`r=3`$ they give $`d=36`$, $`b=17209`$, $`N=44605728`$. Removing the common prefix of the six selected words preserves squared differences. The exact coefficient of $`g^6`$ in the minor has 3,717,153 bits. The tests never expand $`\Gamma_N`$.

Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound` for all eleven printed declarations. [Transfer.lean](Transfer.lean) builds factor sums with an inductive product count, indexing bits from the right. It checks both costs given least witnesses, the fixed bound given the shift floor and the expanded minor identity. [Specialize.lean](Specialize.lean) checks the limiting root step and [Budget.lean](Budget.lean) the integer budgets. Existence of minima, compactness, determinant elimination, the external theorem, grid semantics and LP duality remain hand arguments.

**Remaining decision.** The fixed positive table can be used at the stated product cost. The first missing step for a growth claim is a lower or upper bound of the required order on this particular partial cut with a single shared factorization. Ordinary rank three and the shift comparison alone give neither. A different scale, precision charge or approximate model needs a separate test.
