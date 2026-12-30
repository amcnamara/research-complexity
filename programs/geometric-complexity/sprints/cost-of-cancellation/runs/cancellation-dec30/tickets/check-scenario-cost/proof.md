# Checking the scalar scenario cost

The [review](review.md) records the verdicts, source pin and verification limits. Here the circuit has arbitrary real affine gates and binary maxima, is finite and acyclic, and returns one exact scalar. Only physical maximum gates cost anything. Biases, arbitrary fan-out, skips, signed coefficients and reconvergence are allowed.

For $n$ scenarios on $n$ internal labels write

```math
 T_n(d,s,t,c)=
 \max_{i\in[n],\,B\subseteq[n]}\left(
 c_i-\sum_{u\notin B}s_{iu}-\sum_{u\in B}t_{iu}
 -\sum_{u\in B,\,v\notin B}d_{uv}\right).                    \qquad (1)
```

Here $`i\in[n]`$ is a selector, $B$ is a set, internal capacities $`d_{uv}`$ for $`u\ne v`$ are common to all scenarios, and $`s_{iu},t_{iu}`$ are scenario-specific. All capacities are nonnegative reals. The offsets $`c_i`$ are arbitrary reals. Denote the minimum circuit cost on this domain by $`A(n)`$. It is finite by enumeration.

## The primary price

Use groups $`I,L,R`$ of $`b\ge2`$ selectors, left labels and right labels. Words contain the binary singles and all unordered distinct pair products. Fix a partial permutation $M$ with $m$ ones. Write $`S_i=\{a:M_{ia}=1\}`$, either empty or a singleton. For $`1\le W_{aj}\le1+1/1024`$ and $`P=4b^2`$ the nonzero entries of the primary price $p$ are among

```math
 p_i=P,\quad p_{ii'}=-2P,\quad p_{aj}=W_{aj},\quad
 p_{ia}=-(1-M_{ia})\sum_jW_{aj},\quad p_{ij}=-(MW)_{ij}.
```

Let $H$ be an admissible polytope. It contains all words, has support $P$ at $p$, and has all winning words as vertices of the exposed face $F$. On every $`g\in F`$ we have

```math
 g_i\ge0,\qquad \sum_i g_i=1,\qquad 0\le g_{ij}\le g_i\quad(j\in R),
 \qquad g_{uv}\le\sum_i\min(g_{iu},g_{iv}).                   \qquad (2)
```

The last condition applies to distinct labels on the same side. Write $J$ for the minimum all-real support cost among these polytopes for the fixed data.

With $r$ selectors set to one the selector-only contribution is $`Pr(2-r)`$. Unless $`r=1`$ it is nonpositive, and all other positive contributions total at most $`(1+1/1024)b^2`$. At one selector $i$, with left and right bits $`x_a,y_j`$, the loss from $P$ is

```math
 \sum_{a,j} W_{aj}\big((1-M_{ia})x_a(1-y_j)+M_{ia}(1-x_a)y_j\big).
```

Thus every losing word scores at most $`P-1`$. For an empty right set, a winning left set is contained in $`S_i`$. For a full right set it contains $`S_i`$. Otherwise it equals $`S_i`$. Two useful consequences are that **every right set** works with left set $`S_i`$, and **every superset** of $`S_i`$ works with the full right set.

## What a tied circuit can still compute

At an arbitrary input $x$ the directional output $`D_x f`$ satisfies

```math
 f(x+\epsilon v)=f(x)+\epsilon D_x f(v)
```

for every direction $v$ and all sufficiently small positive $`\epsilon`$ depending on $v$. In topological order replace affine gates by their linear parts. At a maximum with unequal base values keep the larger branch's directional signal. At equal values keep the maximum of directional signals. Induction gives the identity, since a fixed strict gap persists along the ray for a sufficiently short interval. The base values are constants of the restriction. No uniform radius, input-dependent branching circuit or bounded direction set is needed.

In particular, the directional function uses at most the number of tied physical gates. For a polytope support it is the support of the entire exposed face. Indeed one maximizes finitely many linear forms, and every strictly losing vertex stays behind along a short enough initial segment.

A useful count follows. Suppose $G$ gates compute $f$. Among its distinct directional functions each requiring at least $A$ gates there can be at most

```math
 C(G,A)=\sum_{j=0}^{G-A}2^j\binom Gj,                           \qquad (3)
```

with zero for $`A\gt G`$. At most $`G-A`$ gates can be strict. Record their positions and the two strict signs, leaving the rest tied. This record fixes the directional function on **all** inputs by the same induction. It need not fix the base values. In particular, no gate is charged once per occurrence in an unfolded expression. [Gates.lean](Gates.lean) proves the count by constructing a finite set of possible directional functions recursively.

## Part (i), lower bound

Let $`F'\subseteq F`$ be either $F$ itself or any exposed subface still containing the first family of witnesses above for all selectors and right sets. Feed the following price into its support. Its evaluation at $g$ is

```math
\begin{aligned}
 L(g)&=\sum_i\left(C_i g_i+\sum_{u\in R}a_{iu}g_{iu}\right)
       +\sum_{u,v\in R,\,u\ne v}d_{uv}g_{uv},\\[0pt]
 C_i&=c_i-\sum_{u\in R}s_{iu},\qquad
 a_{iu}=s_{iu}-t_{iu}-\sum_{v\in R\setminus\{u\}}d_{uv}.
\end{aligned}                                                    \qquad (4)
```

Use zero for every omitted coefficient. The two directed coefficients for each unordered pair add in its one coordinate. This is free affine wiring. On a word of selector $i$ and right set $B$, (4) gives exactly the corresponding score of (1), because $`z_u-z_uz_v`$ is the directed crossing indicator for membership bits $z$. Hence the support is at least $`T_b`$.

To bound it above put $`w_i=g_i`$, $`x_{iu}=g_{iu}`$ and use (2) and nonnegativity of $d$ to replace $`g_{uv}`$ in (4) by $`\sum_i\min(x_{iu},x_{iv})`$. For each selector decompose its vector of heights into binary sets at common thresholds in $`[0,w_i]`$. A coordinate is covered for total length $`x_{iu}`$, a pair for $`\min(x_{iu},x_{iv})`$. One can split at the finitely many heights and include the empty set above the largest height. A zero-mass selector contributes zero. The resulting upper bound on (4) is a sum of binary scores weighted by those lengths. Their total weight is one. It is at most $`T_b`$.

Apply the directional rule at $p$ to a circuit for $`h_H`$. The resulting circuit for $`h_F`$ with input substitution (4) computes the whole scalar problem in one call. Thus $`A(b)\le J`$. The same argument gives a lower bound of $`A(b)`$ on the cost of each surviving $`h_{F'}`$.

## Part (ii), residual gate count

For each selector independently choose a total order $`\pi_i`$ of $L$, with its matched label first when present. There are $`(b!)^{b-m}((b-1)!)^m`$ such arrays. Use the price $`q_\pi`$ whose evaluation is

```math
 q_\pi\cdot g=\sum_{\{a,a'\}\subseteq L}
 \left(g_{aa'}-\sum_i g_{i,\mathrm{later}_{\pi_i}(a,a')}\right).
```

Each summand is nonpositive by (2), even for negative or large selector-left entries. On a one-selector word the summand is minus one exactly when the later bit is present and the earlier bit absent. For these words the score vanishes precisely on prefixes. Every right-set witness with left set $`S_i`$ survives, so the maximum over $F$ is zero. Call the attaining face $`F_\pi`$.

If two arrays differ, take a selector with an inversion and the prefix of its first order through the earlier of the two inverted labels. It includes the matched label if present. Using the full right set gives a primary winning word, of score zero for the first order and strictly negative for the second. In particular, for the other array $`\sigma`$,

```math
 h_{F_\pi}(-q_\sigma)\gt0=h_{F_\sigma}(-q_\sigma).
```

Thus the directional functions of **one** circuit for $`h_F`$ at the order prices are distinct. Each requires at least $`A(b)`$ gates by (4). The primary restriction used at most $G$ gates and can be padded to $G$ with dummy gates. Substitution in (3) proves

```math
 (b!)^{b-m}((b-1)!)^m\le\sum_{j=0}^{G-A(b)}2^j\binom Gj.
```

This includes the single-array case $`b=m=2`$. The primary ties are retained once, and the count uses the strict and tied states of that restricted graph at each order price.

## Part (i), upper bound

Here is an alternative to doubling literals. It uses the freedom in the stated tests on the face. In a free group use binary singles. When both endpoints are one, allow their pair coordinate to be zero or one independently of every other such pair. All remaining free pairs are zero. Take the convex hull $K$ of the following generators, with exactly one selector $i$ lit.

* Use both sides empty.
* Fix the left set to $`S_i`$ and allow the right group to be free.
* Fix the full right set and allow the left group to be free, requiring all labels of $`S_i`$ to be lit.

All coordinates outside the pairs of the free group use the ordinary products. The classification above and $`\lvert S_i\rvert\le1`$ show that all winners are included. The primary price ignores both within-group pair lists. Hence every generator scores $P$. Conditions (2) hold at every generator and persist under mixing, since the sum of minima is concave. Every true winner stays a vertex, as all coordinates of $K$ lie in the unit box and the winner is binary. This $K$ can omit a product between two lit free singles and need not obey the lower McCormick inequality.

### One shared cut instance

Fix an arbitrary real input price $q$. In either free group the score has an offset $c$, linear coefficients $`a_u`$ and the shared same-side prices $`q_{uv}`$. The offset sums prices of fixed lit coordinates, and each unary coefficient adds to its singleton price every pair price to a fixed lit label. A negative pair price can always be answered with a zero entry. At a positive price take the product. Maximizing over the pairs at binary singles $z$ gives

```math
 c+\sum_u a_u z_u + \sum_{\{u,v\}} w_{uv}z_u z_v,
 \qquad w_{uv}=\max(0,q_{uv}).                                  \qquad (5)
```

In the forced branch move a matched label's unary coefficient to the offset and replace that coefficient by zero. The adjusted score agrees on all feasible settings. With nonnegative pair weights switching on that label cannot decrease it, so the maximum is unchanged when the force is then dropped.

Orient each unordered pair once in each side, give the chosen arc capacity $`w_{uv}`$, and set all other capacities to zero. For the active group let

```math
 \alpha_u=a_u+\sum_{v\ne u} d_{uv},\quad
 s_u=\max(0,\alpha_u),\quad t_u=s_u-\alpha_u,\quad
 c'=c+\sum_u s_u .
```

Both terminal capacities are nonnegative. Expanding (1) at the set with bits $z$ gives (5) with the adjusted coefficients. The identities are checked in [Threshold.lean](Threshold.lean). The two groups occupy disjoint blocks of $b$ internal nodes each. Their internal arcs are common to every scenario. A block with zero terminals contributes at most zero and attains zero on its empty cut. Use zero terminals on every inactive block and on both blocks in each empty branch. The empty branch's offset is just the selector price. This makes one scalar maximum over $`3b`$ scenarios. Add $`2b`$ isolated zero-cost nodes and repeat $b$ rows to use **one** circuit of cost $`A(4b)`$. No maximization over a separate table is necessary.

### Including the losing words

Let $`D=3b(3b+1)/2`$ be the number of price coordinates. In the original space replace just one selector-single coordinate $e$ by the linear reading $`p\cdot g`$. This change of coordinates is invertible since $`p_e=P\ne0`$. Use a box in the changed coordinates, defining a polytope $U$ by

```math
 -\sum_l|p_l|\le p\cdot g\le P-1,\qquad
 0\le g_l\le1\quad(l\ne e).
```

All losing words lie in $U$. The polytope $`H=\mathop{\mathrm{conv}}\nolimits(K\cup U)`$ has exactly $K$ as its primary face, so all the required vertices remain vertices of $H$. Writing $`\tau=q_e/P`$, its support on every real input is the maximum of $`h_K(q)`$ and

```math
 h_U(q)=\max\left(-\tau\sum_l|p_l|,\tau(P-1)\right)
              +\sum_{l\ne e}\max(0,q_l-\tau p_l).
```

This uses $D$ comparisons for the box and one for the outer maximum. All other operations outside the scenario circuit cost at most $`2\binom b2`$ positive parts for the pair prices and $`2b^2`$ for the two families of active terminal rows. The data $p$ are fixed when constructing the circuit. Thus, uniformly for all permitted $`M,W`$ and $`b\ge2`$,

```math
 J\le A(4b)+D+1+2\binom b2+2b^2\le A(4b)+8b^2.
```

The construction proves existence for the stated minimum. It provides no upper bound of this form for every admissible polytope separately.
