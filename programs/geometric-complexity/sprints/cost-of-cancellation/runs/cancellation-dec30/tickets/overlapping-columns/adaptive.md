# Low conditional label cost on the common fiber

Use the single experiment in [the full-box theorem (26)](rank.md). We may give the designer the value of an arbitrary rank $cn^2$ linear observation for free. Fix the observation before constructing the test. The observation has just one value on all the tested prices. The label below may also use any nonlinear information about the entire price.

Let $A$ include the special empty indicators together with the independent subset choices at the retained selectors. The weight variable $X$ in (21) identifies the sign vector, by separation. Let $\Gamma$ be a finite deterministic label. For each label and tested pair one may pick a translation and an offset vector, with the same three-quarters condition on the actual fixed columns as in [the split model](split.md). Let $W_\ell$ be the weak order with ties of the clipped maxima over $j$ on all $i,S$. Use natural logarithms and put
```math
       H=\mathcal H(\Gamma\mid A),\qquad\space
       I=\sum_\ell\mathcal I(A;W_\ell\mid X).
```
Use $d$ for the mean residual with the positive shift at special empty choices and the clipped hit at nonspecial choices, exactly as in [the prior adaptive estimate](../common-certificates/weak.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`.

**Author refinement.** For a sufficiently small absolute $c_0\gt0$ and the block size $s$ of (21),
```math
       H\le c_0s^2\quad\Longrightarrow\quad\space
       r+I+O(r d\log^3 n)\ \ge\ c_2 n^3/\log^3 n .                    \qquad (31)
```
One may replace the special residual by the larger hit if desired. The constants in the width estimate depend only on the fixed contrast and balance.

## Proof

Use $r\le n^3$, as larger widths suffice. Width is at least of quadratic order from counting. It suffices to take $d\le s/1024$ since otherwise the residual term already suffices. Append the bit indicating that the sample mean of $`R_{ij}`$ is at most $s$. The probability of its failure is at most $d/s$. At each tuple partition the sign list $E$ by this augmented label. The mean of the cell surprise $`\ln(|E|/|\text{cell}|)`$ is at most $H+\ln 2$. Omit failed samples and cells of surprise more than $0.005s^2\ln 2$. For instance $`c_0=10^{-5}`$ makes the total omitted probability less than $1/64$ for large $n$.

Every retained cell has entropy at least $h-0.01s^2$ bits by (21), so the marginal signs of **each** selector block have entropy at least $0.99s^2$ bits. Every shift and every residual is bounded above by $Ts^2$ there. A negative shift needs no lower bound. At special empty pairs use the argument when the conditional mean residual on the cell is at most $s$. The expected number of eligible good pairs is at least
```math
            (T/2-T/64)s/4-Tsd/s=\Omega(Ts).
```
Indeed the additional exclusions for large conditional mean are bounded by Markov across pairs and cells. The calculation (29)–(30) applies within each cell, including the centered perturbation estimate. Use its common $K_0$ and mass threshold $\gamma$ from [the numerical proof](rank.md). The mean $m_\ell$ is now conditional on the cell at the tuple.

Choose the same upper level set of $W_\ell$ given there, empty on omitted cells. The expected sum of the subset masses $U_\ell$ is at least $c_3 Ts^2/K_0^3$ as before. Summing the hit masses at the nonspecial choices over all retained cells with their probabilities gives
```math
                   \sum_\ell\mathbb E J_\ell\le Tsd/(s\gamma).
```
Conditional on $X$ the symbols have their original independent law. The [adaptive upper-set inequality (21)](../common-certificates/weak.md#adaptive-upper-sets) therefore gives
```math
          \sum_\ell\mathbb E U_\ell\space
             \le8\sum_\ell\mathbb E J_\ell+8 I+8r\ln3 .
```
Only the order depends on the original label. The threshold may use the augmented bit and the full cell, so there is no added weak order charge. This proves (31). In particular a single coordinate is never charged separately in different price groups.

## What any low-width design must retain

Suppose a designer covers **each** fiber by a list of at most $M$ actual points of $Q$, at least one of which has deficit at most $B$ at each price of the fiber. No continuity of the lists between fibers is requested. On the test fiber choose the first such point, using it at all pairs, with zero offsets. Then $H\le\ln M$, $I\le r\ln M$ and $d\le B$. For $\ln M\le c_0s^2$ this gives
```math
            r(1+\ln M+B\log^3 n)\ \ge\ c_4 n^3/\log^3 n .            \qquad (32)
```
Thus a polynomial list at bounded loss still requires $\Omega(n^3/\log^6 n)$ width. For $r=O(D\log D)$ and $B=o(n/\log^7 n)$ at least one fiber needs $\ln M=\Omega(n/\log^4 n)$ for **every** such observation, including if a larger list already violates the hypothesis on $\ln M$. Constant label cost and fixed orders on the test fiber with $d=o(n/\log^7 n)$ are impossible at counting width. A polynomial label list suffices for the same contradiction. Conversely (31) allows many labels, large conditional order information or large residual.

There is a useful version allowing a separately paid addition. Suppose the columns of the given system, at fixed choices of a point in that extra summand, contain a specified list of coordinates independent of $S$ whose contribution is exactly that summand's deficit. They can be offset in full at every pair. The same conclusion holds with the list condition on the remaining addition, provided the stated independence holds for **the actual designated columns**, with one fixed vector per sum. In particular this applies to a block product where the presentations in question are used. If a product is built as an outer control, [the invisible coordinate convention](overlap.md#one-column-per-sum-including-at-intersections) guarantees consistent finite designated presentations. The split payment in [the adverse example](split.md) explains why additive structure of the visible support alone does not guarantee this coordinate property.

An unrestricted redesign may use a high-dimensional, rapidly varying added term. For instance the independent grid polygons of [the drift example](drift.md) give a support of this kind at a cost within counting. On all the fiber tests, if these polygons are put on **every** payload edge with sufficiently fine levels, the signs in (21) have opposite separated preferred index ranges at each varying coordinate. A large common scaling makes the sets of points at deficit at most one disjoint for different sign vectors. Indeed their coordinate means must be within $`\sqrt{1/4+1/M'}`$ of the tested levels by (6) at scale $M'$, while the opposite sign intervals can be separated by more than two. Even after a rank $cn^2$ observation such a sum needs exponentially many points for this tolerance on the test fiber. Its own product payment is removable. For an arbitrary factorization the first missing step is to control the part surviving all feasible removals, or to force width directly from that part.

## The same obstruction inside the inexpensive joint control

One can require the experiment to lie in **any** subfamily meeting every unit segment of $K$. In particular all conclusions (26)–(32) hold on the *same* [chord control](chords.md), with $\Delta_Q$ or the list requirement restricted to that subfamily. This is stronger than passing the guarded test alone. Here the linear observation is chosen after the representation, and no perturbation of its value is allowed.

To see this, take the fixed fraction $s/n$ in (25) small enough for $2s\le an/4$. Use only half the complementary capacity for compensation. In the remaining complementary coordinates take the subspace of displacements of sum zero on each selector. Its dimension is at least $t(m-2s-1)$, greater than $k$ in (20) after decreasing $c$ if necessary. It contains a Euclidean unit vector killed by $P_0$. For each completed sample add any multiple of this vector between $-1/2$ and $1/2$. These changes fit within the remaining $an/2$ coordinate allowance, and preserve all block totals, the matrix, the observations, the original ties and the numerical responses. The tested prices therefore include at least one point on each of these segments. Fix such a point for every sample. The rest of the proof used only those finite samples, on one unchanged fiber. No dependence of a column on the chosen completions is introduced.

In consequence, even on a family admitting $r=O(n^\nu\log^2 n)$, **every** representation within this budget, and **every** linear observation of rank at most $cn^2$, leave a common fiber with
```math
       H\le c_0s^2,\quad I/r\le n^{o(1)}\space
          \quad\Longrightarrow\quad\space
       d=\Omega(n^{3-\nu}/\log^8 n).                                 \qquad (33)
```
This follows by absorbing $r+I$ in (31). It remains true with an arbitrary negative lift budget. It is an obstruction after minimizing, unaffected by discarding the split payment, and does not assume a known upper bound on width on the full box. Its scale still leaves the interval between (12) and counting open.

For clarity, in this restricted argument the preliminary rank estimate $r=\Omega(n^2)$ needs no assumption that the subfamily retains the alternating order prices. Difference the fixed columns at one arbitrary translation against the zero word. The resulting functions span all the price coordinates since the binary singles and pairs span their ambient space by singleton and two-element words. In particular $r$ is at least the dimension of the span of the sampled matrices $X$. Those matrices lie in the infinity norm ball of radius two in their span and have pairwise distances at least $\delta/2$ there. By the same ball packing as (22), $`|E|\le (1+8/\delta)^r`$. The size of $E$ proves the estimate.
