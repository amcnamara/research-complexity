# Simultaneous violations on prescribed patterns

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** There is a quantitative upgrade of the [separate mask test, (4)](../mf-red/masks.md#1-the-test-and-bounds) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. A subcubic lift at balance must allow violations approaching half a unit **at one common point** on almost every random copy of any fixed compatible pattern, including independent masks on a matching. Conversely, at both active radii in [the density calculation](saturation.md) this behavior is possible at quadratic **additional** cost. It persists after intersection with any independently lifted subcubic system retaining the atoms, even if the starting body was expensive and enforced all masks exactly. The proof uses no hypothesis on how multipliers for different objectives are chosen.

## 1. Pattern test

Use the [one-selector experiment](../../../../SPRINT.md) with $p$ labels, two banks of $m$ bits, and coordinates and conditional means as in [Saturation, §1](saturation.md#1-statements-and-scope). Write $h$ for the **negative** of the violation in (2) there, with the subset consisting of labels where $`u_j=0`$, for a mask $u$. Thus at an atom $(j,x,y)$, $h$ is the indicator

```math
 M=[(x_a,y_b)=(u_j,u_j\mathbin{\mathrm{xor}}e)] .
```

Let $K$ be any polytope containing all the atoms with a real lift of $B$ inequalities. Equations and affine outputs are free and fibers can be unbounded. No face or radius hypothesis yet. Fix a nonempty bipartite graph on $r$ left and $s$ right vertices, $`r,s\le m`$. Draw a pattern $P$ as follows.

1. Inject the two vertex sets independently and uniformly into the two banks. Give each vertex a fresh independent fair bit $`b_v`$.
2. In each connected component $H$ choose an independent uniform word $`w_H`$ of $p$ bits. On edge $v t$ of $H$, with $v$ on the left, use parity $`e=b_v\mathbin{\mathrm{xor}} b_t`$ and mask $`u_j=1\mathbin{\mathrm{xor}} b_v\mathbin{\mathrm{xor}}w_{Hj}`$.

This is the compatibility required by exact saturation with all labels present. The bits complementary to the requested pair at a given label agree along each incident line. For a matching the masks and parities are mutually independent. A connected square uses one word, with complements determined by the vertex bits.

Define the joint deficit

```math
 \beta_P(K)=\left(\frac12+\min_{z\in K}\max_{i\in P} h_i(z)\right)_+,
 \qquad (v)_+=\max(0,v).
```

Here $i$ runs through the edges with their specified tests. When the four pooled product bounds are present, each $`h_i\ge-1/2`$ by [Saturation, §2](saturation.md#2-rounding-at-a-large-violation). The deficit is then exactly the smallest possible **largest shortfall** from a half-unit violation at a common point.

**Joint bound.** For every such graph,

```math
 \mathbb E_P\,\beta_P(K)^2\ \le\ \frac{3B r s}{2 p m^2}.                    \qquad (1)
```

Thus if a fraction $`\gamma`$ of the patterns each forbid simultaneous violations within $`\eta`$ of half a unit, the lift costs at least $`2\gamma\eta^2pm^2/(3rs)`$. Conversely $`Brs=o(pm^2)`$ forces a common point with all deficits $o(1)$ with probability tending to one. The point may depend on the sampled pattern and works for every edge of it. For one edge this recovers the constant from the earlier separate test.

## 2. A signed average on atoms

Use uniform probability for labels and both complete binary bank words. For functions on atoms all norms below are in this probability. To draw the words $`w_H`$, first draw independent uniform words $`d_H`$, then xor **the same** independent uniform word $l$ into every $`d_H`$. This still gives independent uniform $`w_H`$. Write $R$ for the injections, vertex bits and words $`d_H`$, leaving just $l$ to draw.

At label $j$ form the template of selected bits $`b_v\mathbin{\mathrm{xor}} d_{Hj}`$ on both banks. Write $`T_{00}`$ for its distribution with the unused bits independent and fair. Let $`T_{ab}`$ in this paragraph flip the selected left bits if $a=1$ and the selected right bits if $b=1$. Define the two probability measures

```math
 V=(T_{00}+T_{11})/2,\qquad U=(T_{01}+T_{10})/2.
```

Our signed measure $`\mu_P`$ first takes label $j$ uniformly and then uses $`T_{l_j l_j}+U-V`$. Its mass is one. On **each** of the selected edges $`T_{l_j l_j}`$ gives the pair complementary to the requested cell, $U$ has the wrong parity and $V$ hits with probability $1/2$. Consequently $`\mu_P M_i=-1/2`$ for every edge. This measure is used only to test an array of values on atoms.

For $`f(P)\ge0`$ and $`g(j,x,y)\ge0`$ we claim

```math
 -\mathbb E_P[f(P)\,\mu_P g]\ \le\space
     \sqrt{\frac{2rs}{p m^2}}\,\|f\|_2\,\|g\|_2 .                         \qquad (2)
```

At fixed $R,j$, let $`F_a`$ be the conditional mean of $f$ when $`l_j=a`$. Write $`g_j`$ for the function at label $j$ and $`D_j=(V-U)g_j`$. On replacing both $`F_a`$ by their minimum, the conditional signed integral of the product becomes that minimum times $`U g_j\ge0`$. The remaining part has mass $`|F_0-F_1|/2`$ on one choice, on which $`T_{aa}g_j\ge0`$. The negative integral is therefore at most

```math
 |(F_0-F_1)/2|\,(D_j)_+ .
```

For fixed $R$ the first factors before absolute value are the coefficients of $f$ on the orthonormal signs $`(-1)^{l_j}`$. Their squared sum is at most $`\mathbb E_l f^2`$.

For the second factors expand $`g_j`$ in the orthonormal products of the bit signs on the two full banks. Averaging unused bits leaves just supports contained in the selected sets. On such a character the difference $V-U$ gives twice its template value if **both** support sizes are odd, and zero otherwise. At fixed injections and words $`d_H`$ the template is uniform by the independent vertex bits. Thus squaring and averaging adds just the squared surviving coefficients times four. Each surviving support must include a specified left and right position, so its chance of inclusion is at most $`rs/m^2`$. Flipping every right vertex bit preserves the law and negates $`D_j`$. Hence

```math
 \mathbb E_R (D_j)_+^2=\tfrac12\mathbb E_R D_j^2
            \le \frac{2rs}{m^2}\|g_j\|_2^2 .
```

Cauchy–Schwarz over $R$ and uniform $j$ proves (2), with the factor $1/p$ inside the square root coming from the first squared sum. There is no factor exponential in the number of connected components.

## 3. From separate optima to one point

At each $P$ put $`\tau_P=\min_K\max_i h_i`$. By finite minimax applied to the vertices of $K$, there are nonnegative edge weights adding to one whose weighted row $`h_P`$ has $`\min_K h_P=\tau_P`$. On atom columns this row gives a convex combination $`M_P`$ of the cell indicators. Its mean is $1/4$, it takes values in $[0,1]$ and $`\mu_P M_P=-1/2`$. In particular $`\tau_P\le1/4`$.

Use the nonnegative array $`S_P=M_P-\tau_P`$ on atoms. Fix one lift of each atom for all patterns. LP duality at the true optimum expresses $S$ as a sum of at most $B$ nonnegative rank-one arrays, with row factors given by dual multipliers and column factors by the fixed inequality slacks. Feasibility and finite optimum suffice. The equations cost nothing and the true shift leaves no constant. This is only a factorization for the chosen rows.

Put $`W_P=\beta_P S_P`$ and $`b=\mathbb E_P\beta_P^2`$. The negative signed average of $W$ is exactly $b$. On rows with positive weight, $`-1/2\lt\tau_P\le 1/4`$, hence the ordinary second moment of $`S_P`$ is at most $`1/4-\tau_P/2+\tau_P^2\le3/4`$. Apply (2) to each scaled rank-one term and Cauchy–Schwarz to their norms. Their squared norms sum to at most the squared norm of $W$ by nonnegative cross terms. This gives

```math
 b\le\sqrt{\frac{2B rs}{p m^2}}\,\|W\|_2
       \le \sqrt{\frac{2B rs}{p m^2}\frac{3b}{4}} ,
```

which proves (1). In particular the combination chosen by minimax can depend arbitrarily on the injections and masks.

## 4. A quadratic addition that admits whole squares at either radius

Reinstate $C=cm$, $c=1,2$, and the requirement $`\|A\|_1\le CL`$ pointwise for every test. Impose the four pooled bounds at cost $`4m^2`$ if absent. Choose a positive integer $n$ satisfying

```math
 n^2+mn\le(2C-m)(m-n),\qquad
 \frac{n}{m}\le\sqrt{c^2+2c-1}-c .                                      \qquad (3)
```

These are equivalent conditions. The limiting side fractions are $`\sqrt{2}-1`$ at $1/m$ and $`\sqrt{7}-2`$ at $1/(2m)$.

Use one auxiliary polytope $J$ with the one-selector equations, scaled marginal bounds, pooled product bounds, and

```math
 \begin{aligned}
 \sum_a |x_{ja}-1/2|&\le n/2,\qquad
 \sum_b |y_{jb}-1/2|\le n/2\quad(\lambda_j\gt0),\\[0pt]
 \sum_{a,b}|Z_{ab}-(X_a+Y_b)/2+1/4|&\le n^2/4 .
 \end{aligned}
```

Multiply each conditional bound by $`\lambda_j`$ so the expressions are linear inside the absolute values and vacuous at zero weight. Ordinary variables bounding each quantity and its negative give at most $`8pm+6m^2+3p+1`$ inequalities, including nonnegativity of the weights. The choice of lines has no role in defining $J$.

To see the radius, put $x,y$ for the incident conditional means at one label, $x$ on the chosen bank, and $q$ for its prescribed bit. The contribution beyond the centered residual is

```math
 (x+y)/2-1/4-qy=(x-q)/2+(1/2-q)(y-1/2).
```

Therefore $`\|A\|_1\le n^2/4+mL/2+mn/4`$. Each positive label has at least $(m-n)/2$ loss on either side, so $`L\ge(m-n)/2`$. Now (3) gives $`\|A\|_1\le CL`$.

For **any** two sets of $n$ lines, $J$ contains the following entire smaller relaxation. Use arbitrary selector weights and conditional means on the chosen lines. Put all other means at $1/2$. On the chosen square use **any** matrix satisfying just the pooled product bounds. Elsewhere put $`Z_{ab}=(X_a+Y_b)/2-1/4`$, which equals the ordinary product there. On the square the residual has magnitude at most $1/4$ since the pooled bounds give a distribution on bit pairs and the residual is the mean of $(x-1/2)(y-1/2)$. All constraints follow. This embedding of the smaller coordinates is affine. It sends a smaller atom to a mixture of full atoms by filling in independent fair bits.

For an arbitrary admissible starting polytope $`K_0`$ after the pooled bounds, put $`K_*=\mathrm{conv}(K_0\cup J)`$. Scale the two lifts by nonnegative weights adding to one and add their outputs. At weight zero the recession directions of the lifts project to zero by boundedness. The new cost beyond $`K_0`$ is at most the displayed cost for $J$ plus two. This construction preserves the radius by convexity. It preserves the complete winning faces since $J$ has strictly positive loss for every test. In particular the [paired example and four-cell endpoint](../mf-red/radius.md) at `a43f110fe3779b652994747a04c86a705a589c6f` give starting costs $`2pm^2+O(pm)`$ at $1/(2m)$ and $`4pm^2+O(pm)`$ at $1/m$. Neither leading count changes at balance.

**Exact joint examples.** Suppose $`r,s\le n`$. Ignore components without edges. An exact half-unit violation on every specified edge of $P$ in $`K_*`$ is possible if and only if there are common nonnegative weights summing to one such that

```math
 \sum_{j:w_{Hj}=1}\lambda_j=1/2 \qquad\text{for every component }H.          \qquad (4)
```

Necessity is [Saturation, (4)](saturation.md#2-rounding-at-a-large-violation). For sufficiency set conditional bits on selected lines to $`b_v\mathbin{\mathrm{xor}}w_{Hj}`$ and use half means elsewhere. All pooled means are $1/2$. Put $Z=e/2$ on each specified edge, $1/4$ otherwise. The smaller relaxation allows this and the requested violations are all $1/2$. In particular either parity and **every** nonconstant mask works for a single edge, and every connected compatible pattern works with any nonconstant component word.

For $k$ nontrivial components the random test fails (4) with probability at most

```math
 2^{1-p}\sum_{i=0}^{k-1}\binom{p-1}{i}.                                 \qquad (5)
```

Indeed (4) puts zero in the convex hull of the $p$ columns of component signs. Otherwise a strict homogeneous separator exists. Condition on each independent column up to sign. Of the $`2^p`$ equiprobable orientations, the number strictly separable is at most the number of regions cut by $p$ central hyperplanes in dimension $k$. Each new hyperplane adds at most the number of regions on it from earlier cuts, and a coincident cut adds none. Starting from two regions for one cut or dimension one, Pascal's recurrence gives the numerator in (5). This is the upper-bound direction of the classical [Cover count, Theorem 1, p. 327](https://isl.stanford.edu/~cover/papers/paper2.pdf#page=2), allowing degeneracy. Thus even $`k\le (1/2-\eta)p`$ components with fixed $`\eta\gt0`$ have exponentially small failure probability by the binomial tail, within the line budget (3).

## 5. Adding an arbitrary independent formulation

Choose $`K_*`$ once, **before** the following intersection. Let $Q$ be any independently described polyhedron on the visible coordinates with a lift of $b$ inequalities and containing all one-selector atoms. It can depend on $`K_*`$ and retain its own auxiliary variables. For $`r,s\le n`$,

```math
 \mathbb E_P\beta_P(K_*\cap Q)^2
 \ \le\ \frac{3rs}{2p n^2}\left(b+p+4pn+4n^2\right).                     \qquad (6)
```

To prove this, fix two $n$-sets as in §4. Take the smaller relaxation there and intersect with the inverse image of $Q$ under its affine embedding. This costs at most the count in parentheses. Every smaller atom remains because its extension is a mixture of full atoms. Its entire intersection maps into $`J\cap Q`$ and hence into $`K_*\cap Q`$. Apply (1) with bank size $n$ to this smaller polytope. The values of the pattern rows are unchanged under the embedding and allowing the larger set can only decrease the joint deficit. Randomizing the two $n$-sets independently and uniformly before drawing the injections gives precisely the original distribution on $m$ lines. This proves (6).

In particular when $p=m$ and $n$ is the largest integer allowed by (3), the right side tends to zero whenever $`rs(b+m^2)=o(m^3)`$. No term counts $`K_0`$. This includes every fixed compatible pattern and every independently lifted intersection of subcubic size. It does not cover cuts using private coordinates of the original lift, or a redesign that eliminates the added polytope.

**Decision.** The simultaneous lower test (1) would force cubic cost from a fixed gap for a positive fraction of bounded patterns. The radius, even with arbitrary inexpensive independent intersections, cannot force that premise for all designers. [The sharp density bound](saturation.md) does force a gap on sufficiently large patterns, where the factor $rs$ in (1) is already of quadratic size. A lower bound needs an argument about the cost of covering the winning fibers themselves, or a way to impose a gap on a bounded pattern using those fibers. The minimum leading cost and the unrestricted exponent remain open.

## 6. Checks and provenance

* [Exact replay](joint.py) checks the template difference and its positive part over 7,144 samples with one through four lines per bank, 123,136 signed cell evaluations for connected squares and independent matchings, and 1,314,816 tests maximizing over the pooled boxes of embedded squares. These last tests exhaust binary conditional words on the square for two equally weighted labels at $(c,m,n)=(1,3,1),(2,4,2),(1,5,2)$. They include unequal choices of prescribed sides.
* [Lean](Joint.lean) checks the two-template inequality, the character cancellation, the second moment given the optimal shift range, the centered prediction identity and its scalar budget. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Quot.sound` and `Classical.choice`. The minimax, orthogonality and polyhedral arguments are hand proofs. No independent review.
* The atom indicator is from [PAYMENT, §2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The earlier RED test cited above works row by row. The signed templates here handle arbitrary mixtures selected after a whole pattern is known. For a different signed estimate on rank-one arrays see [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4 and Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16) on shifted unique disjointness. No such disjointness estimate is used. Formula (5) is classical. Program and semantic searches included simultaneous masks and nonnegative rank. Reference and citation checks included arXiv 1204.0957, [its journal DOI](https://doi.org/10.1287/moor.2014.0694) and [Cover's paper](https://doi.org/10.1109/PGEC.1965.264137). The index has the [same limits](saturation.md#6-verification-and-attribution) with selected OpenAlex additions dated 30 December 2026. In particular the local reference list for Cover was empty. Earlier work, journal changes and priority remain open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius
python3 -B "$d/joint.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Joint.lean")
```
