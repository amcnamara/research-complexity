# Sharp rectangular menu size for complete matching

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

**Conclusion.** On one fixed table for perfect matching, every rectangular rule of small mixed dimension for a polynomial positive lift covers at most $O(1/n)$ of all entries and $`O(1/n^2)`$ of the winning entries. This holds at any fixed total absolute error and allows overlapping rectangles and arbitrary redesign. A menu of $`\binom n2`$ additive rules suffices after polynomial redesign, given a polynomial starting pair. Each rule must work throughout its rectangle, **including the losing cells**. The menu can be required to cover just the winning cells. A requirement only on the winning cells *inside* each rectangle is a different problem.

The lower bound needs no hypothesis on the negative lift. The conversion giving the upper bound uses the [redesign lemma](redesign.md#case-1--a-retained-winner-on-every-row). Existence of a polynomial starting pair here uses [V3, Kolman, Koreček and Tiwary, v1, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) as a preprint premise and the [signed graph to pair conversion](../joint-feature/prices.md#what-a-scalar-graph-does-imply). The lower bound is independent of V3.

## A rank statement with a fixed positive shift

Use even $n$, the largest odd $`t\le n/3`$, all $t$-sets $U$ and all perfect matchings $M$ of the complete graph. Use [the notation and comparison (1)](mixing.md), in particular $`h=|\delta(U)\cap M|`$. On any rectangle $E$ let $r$ be the nonnegative rank of the restriction of

```math
S(U,M)=(h-1+1/4)/2.
```

There are absolute constants $`c,C_0\gt0`$ such that, for sufficiently large $n$,

```math
\log_2 r\le cn\quad\Longrightarrow\quad
\rho\le C_0/n,\qquad p_1\le C_0/n^2. \qquad (1)
```

Empty rectangles are harmless. The proof needs a lower bound for **common information**. A rank theorem on the full table alone would not justify restricting both sides. For zero shift an independent route including the size reduction is in [the three-layer calculation](mixing.md#an-exact-rank-consequence-using-the-three-layer-witness).

### External input and its conditioning

Let $N=12s+6$ be the largest such integer at most $n/4$. Let $X=(V,L)$ range over **all odd sets** and perfect matchings of $`K_N`$, with probability proportional to $S(V,L)$ at the same shift. We use [Braun and Pokutta, v6, Definitions 2.9–2.10](https://arxiv.org/pdf/1403.6710v6#page=10) and [their Section 3.1 and Proposition 3.2](https://arxiv.org/pdf/1403.6710v6#page=11) with parameter $k=9$ and shift $`1/4\lt1-4/9`$. Specifically, there are side data $Z$, an event $A$ and an absolute $`\beta\gt0`$ such that every seed $`\Pi`$ with

```math
V\perp L\mid\Pi,\qquad \Pi\perp(Z,A)\mid X
```

satisfies $`I(X;\Pi\mid Z,A=1)\ge\beta N`$ in bits for large $N$. The first independence is for the original law, **before** conditioning on the side event. Given $A=1$ the crossing count is three. Moreover given $Z$ on this event the matching uses only a known list of at most $6N$ possible edges. Indeed the data specify the three distinguished edges and blocks of twelve vertices within each of which the remaining edges must lie. These last two properties follow directly from the defining event, equations for $`E_0,E`$ on page 12.

For the size convention use six distinguished vertices, $s$ blocks and no remainder. This is Section 3.1's construction. In the printed proposition's formula the same number uses $l=3$, not the actual remainder. See the [size erratum](https://lemmata.iol.berlin/matching-relaxation-schemes/) for the discrepancy. We import the quantitative common-information result for this construction. No formal or independent verification of its proof is claimed here.

### A seed from a retained rectangle

Pad every $L$ by one fixed pairing of the $n-N$ extra vertices. Pad $V$ to size $t$ by the first $`(t-|V|)/2`$ whole dummy pairs. These are separate maps, since $V$ alone determines which pairs to add. There are enough pairs and $`t\ge N`$ for large $n$. Padding preserves the crossing count. Under a uniform simultaneous permutation $`\sigma`$ of the $n$ vertices each padded pair is uniform in its layer, by transitivity. The rectangle's factorization of width $r$, extended by zero, therefore pulls back to a nonnegative factorization on the smaller graph. Its value on $X$ is $S(X)$ if the permuted pair belongs to $E$, zero otherwise.

Use a constant $`0\lt\alpha\lt1/20`$ to be chosen small. Set $`b=\lfloor\alpha N\rfloor`$. Retain a uniformly sampled $b$-subset $J$ of the edges of $L$ only when it avoids the cut of $V$. The fraction retained at crossing count $h$ is

```math
q_h=\binom{N/2-h}{b}\Big/\binom{N/2}{b}
\le e^{-\alpha h},\qquad q_3\ge1-6\alpha .
```

The upper bound follows by sampling without replacement and $`2b/N\ge\alpha`$ for large $N$. The lower bound is the union bound over three edges. The mask for each fixed $J$ factors as $`1_{J\subseteq L}`$ times $`1_{J\cap\delta(V)=\varnothing}`$.

Put $`D_0=C\sqrt{\rho/n^3}`$ from the [crossing comparison](mixing.md). For every needed layer,

```math
p_h q_h\le(p_3+D_0|h-3|)e^{-\alpha h}
\le B_0:=p_3+3D_0/\alpha.
```

Assume for now $`p_3\ge n^{-2}`$ and $`p_3\ge D_0/\alpha^2`$. Average the permuted factorizations over $`\sigma`$, multiply each by the separate masks summed over all $J$ with denominator $`\binom{N/2}b`$, and divide by $`B_0`$. The resulting sum of rank-one terms gives

```math
S(X)\,p_h q_h/B_0\le S(X).
```

Complete the nonnegative residual exactly by one term per row. At three crossings the residual fraction is at most $`1-(1-6\alpha)/(1+3\alpha)\le9\alpha`$.

Given $X$, select a term with probability its value divided by $S(X)$, independently of all side data given $X$. This seed is either a residual flag and the row, or a success flag and $`(\sigma,J,i)`$ with $i$ one of the $r$ factor indices. Each term is a product function, so the seed induces independence of $V,L$ for the original law. It satisfies both required independence conditions. A large alphabet of permutations is allowed here. The information it reveals is what counts.

### Information cost

Under the side event, the flag costs at most one bit, and the residual contributes at most $`9\alpha N`$ bits in expectation. For success, reveal $`\sigma`$ first. Given the pair and success, it is uniform over the $`p_3 n!`$ permutations that hit $E$. Indeed summing over $i$ gives exactly the same slack for each hit, and the number of successful edge subsets does not depend on the permutation. The conditional entropy before revealing the pair is at most $`\log_2(n!)`$ even given the side data. Thus the permutation contributes at most $`\log_2(1/p_3)`$ bits. Next, $J$ costs at most $`\log_2\binom{6N}{b}`$ under those data. The factor index costs at most $`\log_2 r`$. By the chain rule,

```math
\beta N\le1+9\alpha N+\log_2(1/p_3)+
\log_2\binom{6N}b+\log_2 r .
```

Choose $`\alpha`$ small enough that $`9\alpha+\alpha\log_2(6e/\alpha)\lt\beta/2`$. The assumption $`p_3\ge n^{-2}`$ makes the permutation term logarithmic. Thus $`\log_2 r=\Omega(n)`$. Averaging over all permutations as a bound on the **number of factors** would instead have incurred a factorial loss.

Take $c$ small enough in (1). Its premise now forces $`p_3\le n^{-2}+D_0/\alpha^2`$. Since $`\rho\le p_3+C\sqrt{\rho/n}`$, the quantity $`\sqrt{n\rho}`$ satisfies a quadratic inequality with bounded coefficients and is bounded. Then $`D_0=O(n^{-2})`$ and $`p_1\le p_3+2D_0=O(n^{-2})`$. This proves (1).

## Applying the test to a positive lift

Use the [simultaneous columns and error model](../joint-feature/prices.md#prices-of-norm-at-most-one) at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3`. Use fixed nonnegative projected sum error $`\epsilon`$ and negative defect $`\eta`$. Take $`d=\max(1,\lceil8(11\epsilon+\eta)\rceil)`$. On a complete graph with $d$ blocks of $n$ vertices, row $U$ prices edges inside its copy in each block at one and all other edges at zero. The column repeats $M$ in every block. Any even leftover vertices can be paired off. Each block contributes at most $(t-1)/2$, attained simultaneously. This preserves the actual support even when arbitrary interblock matches are allowed. The repeated columns have slack $d(h-1)/2$ and win exactly when $h=1$.

Fix the pair and any positive lift with $m$ inequalities. Choose a rectangle after seeing them, with one negative point per retained row and one positive preimage per retained cell across all objectives. The [shifted cone bound](../joint-feature/span.md#a-fixed-total-error) factors the target slack plus $`11\epsilon+\eta`$ throughout the rectangle, using at most

```math
1+\sum_{s=1}^{g+1}\binom ms+\sum_{s=1}^{g}10^s\binom ms+2D+2
```

terms, for visible dimension $D$ and mixed dimension $g$. Divide by $d$ and add a nonnegative constant at cost one to reach $S$. With polynomial $m$, $`g=o(n/\log n)`$ gives $`\log_2 r=o(n)`$ and hence (1). The result is uniform over the choices, in particular over all preimages and all ties. More explicitly, either bound on rectangle mass can fail only if $`g=\Omega(n/\log n)`$, with constants depending on the polynomial size bound. The exact case only needs the exact cone count.

Consequently any menu of such low-dimensional rules whose rectangles cover all winners needs $`\Omega(n^2)`$ rules. The conclusion allows an arbitrary guard, overlaps, and even different sections on different rectangles. It uses a feasibility and error requirement on **each whole product**. Merely returning winners without serving its cross products would invalidate the use of a rectangular factorization.

## An attaining menu

For each edge $e$ of $`K_n`$ take all rows cutting $e$ and all columns containing $e$. Their independent product mass is

```math
\frac{2t(n-t)}{n(n-1)}\,\frac1{n-1}=\Theta(1/n).
```

The one-crossing mass is $`1/\binom n2`$ since the unique crossing edge is uniform. Each rectangle contains a winning column for every one of its rows, using $e$ and pairing the remainders internally. On it the exact slack is

```math
\frac d2\sum_{f\ne e}1_{f\in\delta(U)}1_{f\in M}.
```

In particular its target nonnegative rank is at most $`\binom n2-1`$. A direct relaxation uses nonnegative edge weights of degree one with weight one on $e$, repeated in the blocks. The weight across each tested cut is at least one, so every tested upper support is valid.

Use [Case 1 for several rectangles](redesign.md#several-rectangles-on-the-same-pair) with this relaxation for every edge. Both terms gain $`O(n^4)`$ inequalities in total on top of any supplied lifts, with no need for a negative budget if only the positive size matters. The same redesigned lift works everywhere and one negative optimizer per price works across the menu. The rectangles cover **all** pairs by odd parity. The winning cells have exactly one applicable rule. On other cells any crossing edge in the matching suffices. Each rule returns a full additive section on its own rectangle. At an overlap different rules can give different preimages. All selected preimages are feasible independently of any subsequent objective. This proves the stated order of menu size, conditional only on polynomial starting size for the polynomial upper bound.

## Disjoint exposed copies under every polynomial redesign

One can also keep all these tests inside a single complete matching family. For the exact test use $`K_{2n}`$ with a selector half and a core half. For each perfect matching $F$ on the selector half, the face containing $F$ has the full $`K_n`$ matching polytope on the core. Expose it by pricing its prescribed edges at one. The faces are disjoint. Add those prices to the core test, and use columns $`F\cup M`$. The upper bounds on the two summands of each score are attained simultaneously, so the core slack is unchanged. All prices and all columns of different blocks are distinct.

For every polynomial positive lift of **any** pair, even after postselecting within each block a rectangle above the thresholds in (1), each block needs $`\Omega(n/\log n)`$ mixed directions. Yet all these exact differences project to zero. Remove lineality by the [affine slack section](rigidity.md#the-exact-answer-for-the-ordinary-cube) once. Then a simultaneous choice of negative points and preimages, even on all the off-block cells, uses a total space of dimension at most $m$. There are $(n-1)!!$ blocks. Under V3 this comparison is nonvacuous at polynomial size. It precludes a general polynomial bound on reuse inferred just from disjoint exposed tests, even if the pair can first be replaced. Here the visible tangent spaces coincide. [The selector joins](blocks.md) give the complementary example with independent visible spaces inside a specified lift.

Neither comparison gives a cost beyond $`D\log D`$ for one unrestricted positive lift. The rectangular menu counts rules for returning witnesses. It is not a count of physical maxima for a scalar support difference.
