# Positive tests for many yes graphs

Work in the [direct hidden placement](../sim-limit-hidden/compression.md) at `98bb468c292444954106cef750795ad10545f94f`. This note constructs two positive continuations on intervals of weights, called phases. The second phase reads the blocks and their offsets in reverse order. The desired forward and reverse responses of one source add to one at matched positions. Both responses serve as **lower** bounds on yes graphs and **upper** bounds on no graphs. We also get actual graphs attaining equality.

## Why exchanging labels needs work

In the [previous dyadic construction](../sim-limit-uniform/dyadic.md) at `08cddb74b7dcd8e6c26295f29389bb1e90a058fa` the comparison yes alone, repeated any number of times, scores zero against the unrestricted comparison no mixture. Exchanging classes and complementing entries works for abstract tables. Applying circuit duality with complemented inputs would exchange the target with the dual of HALF-CLIQUE (HC). Even at the level of the joined core, any nonempty downward test on yes sources invariant under vertex permutations accepts the minimal yes orbit, by deleting edges outside a witness. Thus many disjoint yes classes cannot just be the failure sets of positive core tests.

Here we use additional information available to the **circuit**. The number of edges meeting the outside vertices can enforce an upper bound on the source count at a given weight. We need this bound over only a short block. The population test still sees just the weight.

## Construction at a fixed source count

Let $`N=\binom V2`$, $`b=\lfloor\delta V\rfloor`$ for sufficiently small fixed $`\delta\gt0`$, $`h=\lceil b/2\rceil`$, $`Q=\lceil V/2\rceil`$, $`f=Q-h`$ and $`a=f+b`$. Join the source to a clique of $`f`$ vertices. In the joined core on $`a`$ vertices test for a $`Q`$-clique. Write $`J=\binom f2+fb`$ for the fixed join count and $`z`$ for the source edge count. At weight $`w`$ the outside count is $`o=w-J-z`$.

Use the [positive core decoder](../sim-limit-support/tags.md#decoding-the-joined-core-with-positive-gates) at `dc0dd2b6f272485182054974ce1132bb8d59c48a`. A vertex passes if it has at least $`0.47V`$ common neighbors with some other vertex. All core vertices pass. The probability of any additional mark under the safe filling is $`2^{-\Omega(V)}`$ uniformly for each source and weight. The bound uses the largest prefix with the core completed. Work first with the true marks. A complement wire for a mark is obtained by testing for at least $`a`$ other marks. Count edges with both endpoints marked and separately those meeting an unmarked vertex by positive gates. Thus lower thresholds on $`z`$ are core thresholds with a fixed shift, and lower thresholds on $`o`$ use no subtraction gates. The decoder loss is paid in the original averages.

Use $`G`$ blocks indexed from zero with $`L\ge1`$ offsets each and at most $`n`$ types per block. Assume $`GL=o(b^2)`$ and $`nL=o(b)`$. Set $`c=\lfloor b/6\rfloor`$, $`e=\lfloor b/8\rfloor`$ and choose centres

```math
z_g=\binom h2+2\binom c2+\left\lfloor\frac12\binom e2\right\rfloor+12Lg,
\qquad 0\le g\lt G . \qquad (1)
```

For type $`i`$ in block $`g`$, numbered from zero, put $`r_i=32Li`$. Take mutually disjoint cliques of sizes $`h,c+r_i,c-r_i`$. On $`e`$ other vertices take any $`\lfloor\binom e2/2\rfloor+12Lg-r_i^2`$ edges. Leave unused vertices isolated. The counts fit for all sufficiently large orders since $`r_i=o(b)`$, $`h+2c+e\le b`$ and the adjustment is $`o(b^2)`$. The two variable cliques add exactly $`r_i^2`$ edges to their combined base count. This is a **yes** source of count $`z_g`$.

Sort the core degrees in decreasing order. Let $`X`$ be the sum of the first $`Q+1`$ and $`Y`$ the sum of the rest. Both are positive counts. The indicator that the degree at rank $`j`$ is at least $`d`$ tests whether at least $`j`$ vertices have degree at least $`d`$. Sum those indicators over the desired ranks and thresholds from one to $`a-1`$. On the displayed sources the first $`f`$ degrees equal $`a-1`$, the next $`h`$ equal $`Q-1`$ and the next degree is $`f+c+r_i-1`$. Thus the target sums $`x_i,y_{gi}`$ satisfy

```math
M=f(a-1)+(h+1)(Q-1),\qquad
x_i=M-h+c+r_i,\qquad y_{gi}=2(J+z_g)-x_i . \qquad (2)
```

Call a core vertex high if its core degree is at least $`Q-1`$. Let $`A`$ test for at least $`\binom Q2`$ edges between high vertices. Use two positive predicates

```math
\begin{aligned}
R_{gi}&=[X\gt x_i]\vee[Y\gt y_{gi}],\\[0pt]
C_{gi}&=A\wedge[X\ge x_i-10L]\wedge[Y\ge y_{gi}-10L] .
\end{aligned} \qquad (3)
```

In the window $`z_g-4L\le z\lt z_g+5L`$ the following hold.

* The last two inequalities in $`C_{gi}`$ follow from $`R_{gi}=0`$ since $`X+Y=x_i+y_{gi}+2(z-z_g)`$. Every yes passes $`A`$, so a yes with $`R_{gi}=0`$ passes $`C_{gi}`$.
* Those two inequalities give $`x_i-10L\le X\le x_i+20L`$. These intervals are disjoint over $`i`$. In particular at most one $`R_{gi}`$ fails, and the realized graph passes just its own certificate in its block.
* Since $`x_i+20L\lt M`$, those inequalities allow at most $`Q`$ high vertices. Indeed $`Q+1`$ high vertices, including the $`f`$ universal join vertices, would give $`X\ge M`$. Then $`A`$ under the inequalities forces all edges of a $`Q`$-clique. Every negative example therefore fails all $`C_{gi}`$ in the window.

The tests need no global certificate outside their windows. For analysis, assign a yes source to type $`(g,i)`$ precisely when

```math
z_g-3L\le z\lt z_g+2L,\qquad R_{gi}=0 . \qquad (4)
```

This assignment is unique if it exists, by spacing and (3). It is fixed over all weights and draws. It need never be computed as a circuit bit.

## Two positive orders

In block $`g`$ fix any increasing list of subsets $`S_g(t)`$ of its types, with $`0\le t\lt L`$. At the forward weight $`u_g+t`$ and matched reverse weight $`v_g+L-1-t`$, abbreviate $`S=S_g(t)`$, $`\alpha=z_g-4L+t`$, $`\gamma=z_g+4L+t`$. Use

```math
\begin{aligned}
F_g&=[z\lt\alpha]\vee
  \left([z\lt\gamma]\wedge\bigvee_{i\in S} C_{gi}\right),\\[0pt]
B_g&=[z\ge\alpha]\wedge
  \left([z\le z_g-2L-t]\vee[z\ge z_g+2L]\vee\bigwedge_{i\in S} R_{gi}\right).
\end{aligned} \qquad (5)
```

The empty OR is false and the empty AND is true. For forward and reverse outside counts $`o,o'`$ and reverse weight $`w'`$, the thresholds are positive by

```math
\begin{aligned}
z\lt\alpha &\iff o\ge u_g-J-z_g+4L+1,\\[0pt]
z\lt\gamma &\iff o\ge u_g-J-z_g-4L+1,\\[0pt]
z\ge\alpha &\iff z+w'\ge z_g-4L+v_g+L-1,\\[0pt]
z\le z_g-2L-t &\iff o'\ge v_g+L-1-J-z_g+2L .
\end{aligned} \qquad (6)
```

For $`z+w'`$ add the join shift on the right and use a repeated edge count. Each forward occurrence of $`C_{gi}`$ starts at its first weight by an AND with a lower threshold. Each reverse clause is $`R_{gi}`$ OR the threshold for the first reverse weight where the type is absent. Handle full and empty lists by constants.

The forward blocks run consecutively in increasing $`g`$ and the reverse blocks in decreasing $`g`$. Enable each block from its first weight and OR all enabled terms. Earlier terms cannot interfere. If the current centre is $`p=z_g`$ and the earlier block began $`d\ge L`$ weights earlier, its forward test still needs $`z\lt p-12d+4L+t+d\le p-4L+t`$. That forces the current forward output. An earlier reverse term needs $`z\ge p+12d-4L+t-d\ge p+2L`$ and $`z\ge p-4L+t`$, forcing the current reverse output. This is why (6) may be used after a block ends. Clip each phase to zero below and one above using weight thresholds.

## Comparisons on all sources

Use the neutral forward bit $`n_g(z,t)=[z\lt\alpha]`$. The neutral reverse bit is its complement. A source assigned to $`(g,i)`$ uses instead the bit $`[i\in S_g(t)]`$ in its own block and its complement on reversal. In all other blocks its neutral bit is zero before its assigned block and one after. Thus the specified full forward list is increasing.

* **Yes.** Both outputs in (5) dominate the specified bits. In an assigned block $`\alpha\le z\lt\gamma`$. If the assigned type belongs to $`S`$, its certificate passes. Otherwise all selected $`R_{gi}`$ pass. In a block without assignment, $`F_g`$ dominates the neutral bit directly. When $`z\ge\alpha`$, the reverse AND over types succeeds inside the range in (4). Outside that range one of the first two alternatives in parentheses in $`B_g`$ succeeds. This covers partial blocks at both boundaries. On every displayed source from (1) both comparisons are equalities, since at its centre neither extra reverse alternative fires and the tests are exact there. Outside its block the centre spacing forces the neutral pair exactly.
* **No.** The forward output equals the neutral bit, since an increment could occur only for $`\alpha\le z\lt\gamma`$, inside the certificate window. The reverse output is at most the neutral reverse bit. These neutral bounds are independent of the subset lists.

To install one comparator no, use the positive tests $`T`$ for at least $`Q-2`$ universal core vertices and $`C`$ for at least $`Q`$ high vertices. Every yes passes $`C`$. On a negative source with $`T=1`$, after removing $`Q-2`$ universals the rest must be independent. Conversely the join of $`h-2`$ source universals with an independent remainder realizes this no type. Such a source fails $`C`$ and has

```math
z_*=\binom b2-\binom{b-h+2}2\sim 3b^2/8\gt z_{G-1}+5L
```

eventually, by (1) and $`GL=o(b^2)`$. Its forward output is always zero. Gate the reverse output by $`C`$ and in **both** orientations OR in $`T`$ AND the desired comparator bit. Use increasing lists of comparator bits in each orientation, for instance the specified pair for a randomly chosen displayed yes. Apply the final phase cutoffs outside these operations. This realizes the comparator bits exactly on every such negative source. The bounds for all other sources persist. Displayed yes graphs have only $`f`$ universal vertices, so still attain equality. The minimal yes consisting of the bare $`h`$-clique with isolates, and the empty no, both have $`T=0`$ and lie below the first window. Both give exactly one forward and zero reverse. These controls hold independently of the list choices.

All counts, degree ranks, block lists and comparisons have positive polynomial binary size by elementary counting circuits, with one exponent across the indicated parameter range. The construction adds no NOTs. Thresholds on the wrong side of the possible count range are constants.

## Verification

[Blocks.lean](Blocks.lean) checks the degree sum arithmetic, (6), the implications for earlier blocks for nonnegative offsets and the local paired comparisons given the certificate implications. [Core.lean](Core.lean) uses both orientations of every edge. Given the defining upper bound on all sums of $`Q+1`$ degrees and the universal join, `countHigh` proves the high-vertex bound under $`X\lt M`$. The declarations `complete` and `sound` verify the edge certificate, and `comparator` proves that on a negative core with $`Q-2`$ universal vertices all high vertices must be among them. The realizations, threshold circuits and size bounds remain hand proofs. [blocks.py](blocks.py) checks the high-vertex and comparator implications on all 32,768 labelled six-vertex sources, 38,720 local comparisons on 605 sources of order 4,096 with a small test join, and 179,200 matched positions including stale block terms. The large tests include deleted clique edges, equal source counts, both boundary regions and controls. These finite tests concern the ideal core. The probability of correct recognition uses the earlier bound.
