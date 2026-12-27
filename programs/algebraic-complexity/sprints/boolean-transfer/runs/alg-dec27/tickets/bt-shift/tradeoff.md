# What a dimension budget costs on parity

The matrix uses the **same full domains** as the [uniform bound](parity.md). The yes inputs $X$ are all odd words on $N\ge3$ bits. The no inputs $Y$ are all even words. Put $`A_\epsilon(x,y)=h(x,y)-\epsilon`$ for ordinary Hamming distance $h$ and $`0\lt\epsilon\le1`$. When $x$ is real, use the affine extension $`h(x,y)=\sum_{i:y_i=0}x_i+\sum_{i:y_i=1}(1-x_i)`$.

The improved unrestricted upper bound is $4(N-2)$ at **every** positive shift, with no extra summand. In the earlier [prefix proof](parity.md#upper-bound-on-the-same-rows-and-columns) the four column indicators at $i=2$ partition $Y$. Add $1-\epsilon$ to each of the four corresponding row factors, after including the factor two. Their total contribution increases by exactly $(1-\epsilon)J$.

## Four costs with the same order

Fix a nonnegative integer $d$. All minima allow redesign. The matrix cost counts nonnegative rank-one summands over the reals. The polyhedral costs count scalar inequalities in a system with $N$ original coordinates and at most $d$ extra real coordinates. Membership in its projection means there exists one setting of all the extra coordinates satisfying all inequalities simultaneously. Equations are free. Since $X$ affinely spans, one can eliminate equations by parametrizing the extra coordinates affinely in the original coordinates and at most $d$ free variables. No equation restricting the original coordinates alone can remain.

| Cost | Requirement |
|---|---|
| $`R_d(\epsilon)`$ | Minimum width of $`A_\epsilon=UV`$ with $U,V\ge0$ and ordinary $`\mathrm{rank}(U)\le N+1+d`$. No restriction on the rank of $V$. |
| $`L_d(\epsilon)`$ | The projection $P$ contains $X$ and satisfies $h(x,y)\ge\epsilon$ for every $x\in P$ and $y\in Y$. |
| $`S_d`$ | $`P\cap\{0,1\}^N=X`$, with no constraints on other points. |
| $`H_d`$ | $P$ equals the convex hull of $X$. |

Write $`k=\min(d+1,N-2)`$, and $N-2=kq+s$ with $`0\le s\lt k`$. The following bounds are uniform in $d$ and $\epsilon$.

```math
\begin{aligned}
 S_d &\le L_d(\epsilon)=R_d(\epsilon)\le H_d,\\[0pt]
 R_d(\epsilon)&\le W=(k+s)2^{q+1},\qquad H_d\le W+2(N+k-1),\\[0pt]
 S_d&\ge N,\qquad
 S_d\ge \frac{k}{e}\,2^{(N-1)/k}\quad\text{if } k=d+1.
\end{aligned} \qquad (3)
```

Thus all four costs are $`\Theta(k\,2^{N/k})`$. Indeed $`W\le4k2^{N/k}`$, and $`k2^{N/k}\ge N`$. When $k=N-2$ the linear bound suffices. The same matrix result holds for capping the ordinary rank of $V$ instead, by transposing and flipping a fixed bit on both domains.

In particular, polynomial width requires and suffices to have $`d+1=\Omega(N/\log N)`$. Linear width requires and suffices to have $`d+1=\Omega(N)`$. At $d=0$, $`S_0=L_0(\epsilon)=R_0(\epsilon)=2^{N-1}`$. The two oriented disagreements per coordinate suffice at shift zero even at $d=0$. Unrestricted width stays linear for all positive shifts. The observed jump at a small dimension budget cannot by itself be used against arbitrary factorizations.

## Exact conversion for the shifted inequalities

Every hull lift is feasible for the shifted inequalities, and every such projection excludes the even words. For the converse comparisons in the middle of (3), let $L_X$ be the affine functions restricted to $X$. As in [the finite certificate](parity.md#a-finite-certificate), $`L_X=\mathrm{im}(A_\epsilon)\subseteq\mathrm{im}(U)`$ and $`\dim L_X=N+1`$.

**From factors to inequalities.** Complete a basis of $L_X$ to a basis of the column space of $U$ with at most $d$ functions $g_j$. Express column $i$ of $U$ as $`F_i(x,g(x))`$, with $F_i(x,t)$ affine in the original and extra coordinates. Impose $`F_i(x,t)\ge0`$ for every $i$. This admits every odd word. For each even $y$,

```math
 \sum_i V_{iy} F_i(x,t)=h(x,y)-\epsilon
 \quad\text{for every real }(x,t).
```

Indeed the equality on $`(x,g(x))`$ for $x\in X$ forces every extra coefficient to cancel by independence modulo $L_X$. The remaining affine identity holds everywhere since $X$ spans. This proves $`L_d(\epsilon)\le R_d(\epsilon)`$.

**From inequalities to factors.** Suppose $m$ affine inequalities $`F_i(x,t)\ge0`$ give an admissible projection for $`L_d(\epsilon)`$. By the affine Farkas lemma, for each $y\in Y$ there are nonnegative coefficients satisfying the identity

```math
 h(x,y)-\epsilon=\gamma_y+\sum_{i=1}^m a_{yi} F_i(x,t).
```

At an odd neighbor of $y$ take any feasible lift. It gives $`\gamma_y\le 1-\epsilon`$. The sum of the left sides over $Y$ is constant since every coordinate is balanced. Hence

```math
 \sum_i\left(\sum_y a_{yi}\right)F_i(x,t)
 = |Y|(N/2-\epsilon)-\sum_y\gamma_y
 =: C \ge |Y|(N/2-1)\gt0.
```

Use the **same** positive constant certificate for all columns. Replace $`a_{yi}`$ by $`a_{yi}+(\gamma_y/C)\sum_{z\in Y}a_{zi}`$. This absorbs the entire remainder with no extra generator, including when all the cuts are loose on $X$. Choose one feasible $t(x)$ per odd word, independent of $y$. The $m$ values $`F_i(x,t(x))`$ give row factors in the span of the affine functions and the at most $d$ coordinates of $t(x)$. This proves the opposite inequality.

An arbitrary separator may fail the shifted inequalities. Adjoin $`w=(-1,1/2,0,\ldots,0)`$ to $X$ and take the convex hull. Any combination with positive weight on $w$ has second coordinate strictly between zero and one. The Boolean trace is still $X$, yet $`h(w,0)=-1/2`$. The next argument applies even to separators of this kind.

## Lower bound for every separator

After eliminating equations, write the inequalities as $`a_i(x)+b_i\cdot t\ge0`$, for affine $a_i$ and $`b_i\in\mathbb R^d`$ (pad by zero if needed). Normalize the Farkas multipliers in

```math
 Q=\{\lambda\ge0:\ \sum_i\lambda_i=1,\quad\sum_i\lambda_i b_i=0\}.
```

For each even $y$, infeasibility of its lift gives a member of $Q$ with $`\sum_i\lambda_i a_i(y)\lt0`$. A vertex minimizes this linear functional. On every odd word the corresponding inequality is valid. No single vertex can exclude two distinct even words, by flipping a differing coordinate in both and adding their two odd neighbors as in [the witness count](parity.md#a-finite-certificate). Thus $Q$ has at least $`2^{N-1}`$ vertices.

For a vertex, the vectors $(1,b_i)$ on its positive support are independent. A dependence allows a sufficiently small perturbation of both signs within $Q$. Therefore the support has size at most $d+1$, and determines the vertex uniquely. Counting nonempty supports gives $`2^{N-1}\le 2^m-1`$, so $m\ge N$. If $k=d+1\le N-2$, set $z=k/m$. Then

```math
 2^{N-1}\le\sum_{j=1}^k\binom mj
 \le z^{-k}(1+z)^m\le(em/k)^k.
```

This proves the lower bound in (3). For $k=1$ the first sum is $m$, giving the exact endpoint.

Even without an auxiliary budget there is a useful alternative. If $Q$ has dimension $D$, it has at most $m$ facets and at least four vertices, hence $D\ge2$. By the [dual upper bound theorem](parity.md#a-finite-certificate) and the same binomial estimate with $`\varphi=(1+\sqrt5)/2`$,

```math
 2^{N-1}\le B(m,D)\le
 2(1+\varphi)^{m-D/2}\varphi^{-(m-D)}
 =2\varphi^m.
```

This gives $`m\ge (N-2)/\log_2\varphi`$ for all separators. The stronger coefficient for matrix width in [the uniform bound](parity.md) uses both factor spaces and a forced dimension that is unavailable here.

## An explicit factorization for each budget

Partition the $N-2$ middle bits into $k$ consecutive groups of lengths $q$ or $q+1$, with $s$ groups of the latter length. Append the omitted first bit to the first group and the omitted last bit to the last group, even if they coincide. Call the resulting blocks $`B_1,\ldots,B_k`$. For a word $x$, $p_j(x)$ is its parity through block $j$. Use the $k-1$ internal prefix parities as the extra functions. Write $`z_j=[p_j(x)\ne p_j(y)]`$. The endpoints are $z_0=0$ and $z_k=1$. For block $j$ define

```math
 F_{j,y}= h(x_{B_j},y_{B_j})+z_{j-1}-z_j
         +(1-\epsilon)\mathbf 1_{\{j=1\}}. \qquad (4)
```

Each term is nonnegative. A rise from zero to one requires a disagreement in this block. Each term is affine in the bits of $x$ and the chosen prefix values, since comparison to a fixed bit $a$ sends $t$ to $a+(1-2a)t$. The sum telescopes to $`h(x,y)-\epsilon`$.

For fixed $j$, group the columns by the block word of $y$ and its incoming prefix parity. The outgoing parity is determined. For each attained label take the common row function in (4) times the indicator of that column class. These are the paid summands. No row and column share a state for free. If the original middle group has length $b$, the number of labels is $`2^{b+1}`$.

* An interior block of length $b$ has either incoming bit for every block word.
* At the first or last block of length $b+1$, one endpoint is fixed, so each block word determines the label.
* With one block there are exactly $`2^{N-1}=2^{b+1}`$ even words.

Every listed choice extends to an even word by setting any missing parity on the nonempty adjacent portions. Summation gives exactly $W$ labels, including the shift correction in the first group. At $k=N-2$ this is $4(N-2)$.

## What happens to fractional points

For a separator take the common row forms in (4) as inequalities, with the internal prefix bits replaced by shared **real** variables $t_j$. For each even $y$ its $k$ selected forms sum to $-\epsilon$ at input $y$ for every lift. Some form must have violation at least $\epsilon/k$. This value is best possible in this normalization.

For $`0\lt j\lt k`$ set $`z_j=1-\epsilon+j\epsilon/k`$ and choose $t_j$ to have that disagreement with the fixed $p_j(y)$. All $t_j$ are in the unit interval. With $z_0=0,z_k=1$ the selected forms now equal $`-\epsilon/k`$ each. A different block word contributes at least one to the local distance and so gives a nonnegative form. For the same block word the only other possible label reverses both internal parity comparisons. Its difference of disagreements is $`z_j-z_{j-1}\ge0`$. This proves the exact maximum-violation minimum, even with boxes. At zero shift the excluded points can become feasible. Arbitrary rescaling of inequalities would change this margin.

**Exact hull.** At shift one add box constraints on the original and extra coordinates. In each block the local variables are the block bits and its free incoming and outgoing prefix bits. The parity of these variables must be even except at the last block where it is odd. The inequality in (4) says the local distance to a wrong-parity pattern is at least one. Indeed, retain the incoming comparison when free and complement the outgoing comparison when free, using $`-z_j=(1-z_j)-1`$. The last block already has $z_k=1$. This gives every wrong-parity word exactly once by the label count.

In the unit box these local cuts describe the local parity hull. To maximize a linear functional, choose a maximizing Boolean word of the box. If it has the wrong parity, the cut for this word forces a loss of at least the smallest absolute coefficient, attained by flipping a cheapest coordinate. Hence the support functions agree. Each local point is consequently the mean of a law on legal local words. Consecutive laws have the same marginal on their one shared bit because its mean fixes its Bernoulli law. Glue the laws in order by conditioning on that bit, ignoring null events. The resulting global law is supported on odd words with the prescribed means. Conversely every odd word has its prefix lift. This proves the hull estimate in (3).

When $k=N-2$ all local constraints have three variables. The four wrong-parity cuts alone give the tetrahedron of legal triples. Each legal vertex has slack two at its complementary cut and zero at the others, and the four slacks sum to two. The affine slack map is injective since the four images are affinely independent. Thus no boxes need be added in this case.

## Comparison

The $d=0$ matrix measure is [Gillis and Glineur, Definition 1](https://doi.org/10.1016/j.laa.2012.06.038). Their Theorems 4–6 use affine sections and face counts. See also [Dewez, Gillis and Glineur, Theorem 4.3](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=12) for the two orientations. [Ashburn, v2, Proposition 1.4(c)](https://zenodo.org/records/25365350) relates excess dimension and extra variables for unshifted full-cube Hamming distance. Tight diagonal entries remove the Farkas constants there. The positive surplus above handles loose cuts on disjoint parity classes.

The block construction uses the prefix equations of [Emdin et al., v3, (1)](https://arxiv.org/pdf/2203.01082v3#page=2), where witnesses are Boolean and cost is clauses. The separator lower bound allows arbitrary real coefficients and continuous auxiliary coordinates. A Boolean auxiliary witness can forbid fractional assignments even when the corresponding relaxation admits them, so this proof gives no lower bound for general clause encodings. [Conforti and Pashkovich, v2, Section 2.1](https://arxiv.org/pdf/1305.3782v2#page=4) describe the classical local parity hull and the iterative tetrahedron construction. [Hrubeš and Talebanfard, Proposition 4](https://arxiv.org/pdf/2105.11996v1#page=3) give the parity separation argument in the original coordinates.

The contribution proposed here is the uniform budget comparison (3), including the exact conversion and the common block certificate for all shifts. It separates a limitation on the available factor functions from an unrestricted Boolean claim. The construction and bound are hand proofs with [finite tests](blocks.py) and [selected Lean lemmas](Conversion.lean). Independent verification and priority remain open.
