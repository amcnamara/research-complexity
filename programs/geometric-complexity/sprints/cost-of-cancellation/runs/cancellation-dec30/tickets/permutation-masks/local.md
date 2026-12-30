# Absolute slacks on the original prices

**Author control for the signed model.** The tuple-dependent switch prices of [the minimum path example](paths.md) can be removed if one relaxes the global target in a different way. Take $b$ selectors, $b$ left bits and $q=b$ right bits, $`b\ge2`$. Set $`P=4bq`$, $`\epsilon=1/512`$ and let all $bq$ weights vary independently over $`[1,1+\epsilon/2]`$. Use all partial permutation matrices $A$ simultaneously in the [repeated-order experiment](../../reports/2026-12-30-075327-hamming.md#costs-compared) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`.

There are three guarantees, each at $`O(b^2\log b)=O(D\log D)`$ physical maxima with one fixed graph.

1. In the price space omitting just the within-left and within-right pairs, a graph agrees with the support of a **binary union of cubes** on an open neighborhood of the convex hull of all test rows. This binary hull has exactly the original projected winning words throughout that neighborhood.
2. A globally convex support circuit on that space retains the neighborhood agreement. Its polytope contains **every** projected correlation word. It uses additional real vertices away from the tests.
3. On the full price space the product with independent intervals for the omitted coordinates gives a globally convex support circuit with the **true absolute slack of every original word** on the original rows. Every original winner is an actual vertex admitting incident full-dimensional executions. Extra completions of the omitted pair bits also win.

Thus the equations on selected true continuations, even with all their cross-price absolute slacks, admit this cheap control. The full set of ambient ties and the global binary target are substantive further requirements. The minimum claim of the path example is separate.

## 1. A tractable binary reference

Write $`Y_i,L_a,z_j`$ for the singleton prices and $`H_{ik},D_{ia},Z_{ij},W_{aj}`$ for the selector-selector, selector-left, selector-right and left-right prices. The subscripted $`D_{ia}`$ here is a price. At a tested $`(A,W)`$ the prices are

```math
Y_i=P,\quad H_{ik}=-2P,\quad L_a=z_j=0,\quad D_{ia}=-(1-A_{ia})\sum_j W_{aj},\quad Z_{ij}=-(AW)_{ij}.
```

Use the projected binary words with exactly one selector and left and right sets $S,T$ satisfying at least one of

```math
T=\varnothing,\qquad T=[q],\qquad |S|\le1.
```

Their hull $K$ is the hull of $`O(b^2)`$ affinely embedded cubes. After fixing the selector and one side, each remaining free bit enters additively. At a test row with selector $i$ write $`S_i=\{a:A_{ia}=1\}`$. A word ties at $P$ exactly when

* $T$ is empty and $`S\subseteq S_i`$,
* $T$ is full and $`S\supseteq S_i`$, or
* $T$ is nonempty and proper and $`S=S_i`$.

Indeed a missing matched label costs the sum of its weights in $T$, and each extra left label costs its weight outside $T$. Empty $S,T$ give a common winner.

For explicit inequalities put $`\tau=Y_1/P`$. The following cone consists of the origin and the positive rescalings of the indicated set with $`\tau=1`$. All constraints mean homogeneous linear inequalities after multiplying constants by $`\tau`$ and requiring $`\tau\ge0`$.

```math
\begin{aligned}
|Y_i-P|,\ |H_{ik}+2P|,\ |L_a|,\ |z_j|,\ |W_{aj}-1| &\le\epsilon,\\[0pt]
-1-\epsilon\le Z_{ij}\le\epsilon,\quad \max_j Z_{ij}-\min_j Z_{ij}&\le2\epsilon,\\[0pt]
-2q\le D_{ia}\le\epsilon,\quad D_{ia}+D_{ic}&\le-q/2\quad(a\ne c),\\[0pt]
D_{ia}+D_{ka}&\le-q/2\quad(i\ne k).
\end{aligned} \qquad (1)
```

Every test row satisfies all inequalities strictly with slack at least $`\epsilon/2`$ in the displayed units, since each row and column has at most one match. The same holds throughout their convex hull.

In (1) with scale one, any number $k$ of selectors contributes $`P(1-(k-1)^2)`$ up to the price errors. For $`k\ne1`$ the entire score is at most $`bq+7\epsilon bq`$, using $`D_{ia}, Z_{ij}\le\epsilon`$ and at most $`7bq`$ coordinates. It loses to $`Y_1=P`$. With one selector and at least two left labels, adding any missing right label gains at least $`1-4\epsilon\gt0`$. This proves that throughout the positive cone all projected winners lie in $K$ and characterizes their ties on the tests.

## 2. Which singleton cubes matter?

After subtracting $`Y_i`$, put $`d_{ia}=D_{ia}+L_a`$ and $`g_{ij}=Z_{ij}+z_j`$. The empty-right, full-right and empty-left maxima are

```math
\sum_a[d_{ia}]_+,\qquad \sum_j g_{ij}+\sum_a\left[d_{ia}+\sum_j W_{aj}\right]_+,\qquad \sum_j[g_{ij}]_+ .
```

Here $`[x]_+=\max(x,0)`$. These cost $`O(b^2)`$ in total. The remaining singleton-left scores are

```math
d_{ia}+\sum_j[g_{ij}+W_{aj}]_+.                                      \qquad (2)
```

If $`D_{ia}\le-q/32`$, (2) cannot improve the answer. When every gain inside the positive parts is nonnegative the full-right branch covers it. If any gain is negative, all are at most $`6\epsilon`$ by the three range bounds in (1). Thus (2) is at most $`-q/32+\epsilon+6q\epsilon\lt0`$.

Use three continuous piecewise linear functions of each charge, in normalized units,

```math
r_k(i,a)=\min(1,[2+kD_{ia}/q]_+),\qquad \gamma_{ia}=r_{32}(i,a),\quad\alpha_{ia}=r_{16}(i,a),\quad\beta_{ia}=r_8(i,a).
```

Positive $`\gamma`$ implies unit $`\alpha`$, and positive $`\alpha`$ implies unit $`\beta`$. Every (2) that can improve the answer has unit $`\gamma`$. By the two pair bounds in (1), positive $`\beta`$ entries share neither row nor column. These properties also hold on mixtures where many charges have intermediate values.

## 3. Reading all the weights continuously

For each $a$ form the key $`k_a=4\sum_i i\beta_{ia}`$, using labels $`1,\ldots,b`$. For each $j$ assign that key the length

```math
h_{aj}=\min\left(\sum_i\alpha_{ia},W_{aj}/2\right)\in[0,1].
```

A positive length starts exactly at a key $`4i`$. At most one positive interval starts there. An empty interval can have an arbitrary key, even inside a positive interval. Sorting key-value pairs with an arbitrary discrete tie choice would need justification in a continuous graph.

**Interval calculation.** Fix $j$. Take these $b$ intervals together with $b$ empty intervals at the markers $`4i+2`$. Sort all starts and all ends separately to give $`s_1,\ldots,s_{2b}`$ and $`t_1,\ldots,t_{2b}`$. Then

```math
s_r\le t_r,\qquad t_r\le s_{r+1}\quad(r\lt2b).
```

The first inequality follows from coordinatewise order before sorting. If a cut lay strictly between $`s_{r+1}`$ and a larger $`t_r`$, at least $`r+1`$ starts and at most $`r-1`$ ends would lie to its left, forcing two intervals to cross the cut. Positive intervals are disjoint.

Consequently $`f_r=\sum_{v\lt r}(t_v-s_v)`$ is the total length covered to the left of $`s_r`$. Indeed the two lists of endpoints give the same coverage counts at every cut avoiding them, before and after sorting. Also $`0\le f_{r+1}-f_r\le s_{r+1}-s_r`$. Thus all tags $`f_r`$ are values of one nondecreasing 1-Lipschitz function on the starts, including coincident starts.

Reverse the start sorting network. At a comparator with saved input keys $x,y$ and returned tags $`a\le b'`$ on the sorted outputs, return

```math
(a+v,b'-v),\qquad v=\min(b'-a,[x-y]_+).
```

If $`x\le y`$ this keeps the order. Otherwise $`b'-a\le x-y`$ forces the exchange. Equal keys have equal tags. Inductively every original marker now carries the true prefix length. Subtract successive marker values starting at zero, obtaining the length at each key $`4i`$ even with arbitrarily many intervening empty intervals. Twice this length is $`\widehat W_{ij}`$. It equals $`W_{aj}`$ whenever $`\gamma_{ia}\gt0`$, and always lies in $`[0,2]`$.

The comparator budget uses [Ajtai, Komlós and Szemerédi, Combinatorica 3 (1983), pp. 1–19, abstract](https://doi.org/10.1007/BF02579338). A sorting network of $`O(b\log b)`$ comparators with logarithmic depth suffices per list. Each comparator and its reverse cost a constant number of physical maxima. The starts are shared across $j$. All prefix sums use linear-size affine scans.

## 4. Combining the branches

With $M=4q$ define $`\gamma_i=\sum_a\gamma_{ia}`$ and

```math
v_i=-M+\sum_a\min([d_{ia}+M]_+,2M\alpha_{ia}),\qquad c_i=v_i+\sum_j[g_{ij}+\widehat W_{ij}]_+-16q(1-\gamma_i).
```

When $`\gamma_i\gt0`$ there is one corresponding $a$, with $`\alpha_{ia}=1`$. Then $`v_i=d_{ia}`$ because $`|d_{ia}|\le M`$, and the score before the penalty is exactly (2). If $`\gamma_i=0`$, at most one $`\alpha`$ term contributes, so $`v_i\le M`$ and $`c_i\le M+3q-16q\lt0`$. Thus this candidate never overestimates. Whenever a singleton improves on the three simple branches it is included without penalty. Take the maximum of the four branches, restore $`Y_i`$, then maximize over $i$.

This graph $F$ uses $`O(b^2\log b)`$ maxima and the same order of wires, counting each input occurrence. Minima use negation and maxima. Homogenize every constant term, including marker locations, by $`\tau`$. No division by a changing signal or multiplication of two signals is used. The normalized proof carries to all positive scales and the output vanishes at the origin. The support equality with $K$ on the cone follows. All choices were made before the price, including the sorting layout.

## 5. One global support retaining the tested binary vertices

Let $d$ be the projected price dimension and $`U(w)=\sum_{l=1}^d|w_l|`$. Write $`\lambda(w)`$ for the maximum of the homogeneous left-minus-right violations in (1), including $`-\tau`$. For absolute values use both signs. Take the spread as a maximum minus a minimum. For every row and column, the maximum sum on distinct indices is the sum of the two largest entries, allowing equal values at distinct indices. Computing both by a binary tournament keeping the top two for each block costs linear size per row or column. Thus the maximum of this entire list of linear forms needs just $`O(b^2)`$ maxima.

Set

```math
J(w)=U(w)+4096d(2P+2q)\lambda(w),\qquad f(w)=\max\big(J(w),\min(U(w),F(w))\big).
```

The function $J$ is the support of a cube plus a positive multiple of the hull of the violation rows. On the cone, $`F=h_K\le U`$. Everywhere else, $`J\ge U`$ dominates both the clipped circuit and every binary score. Hence $f$ is globally the support of the hull of $K$ and the polytope of $J$. The first section and exterior domination show that adding **all** projected words to this hull changes no support value, so every projected word is contained in it.

On the convex hull of the test rows, $`\lambda\le-1/1024`$ and $`U\le d(2P+2q)`$. Hence $`J\lt-U`$, strictly below every binary score. By continuity the strict inequalities $`\lambda\lt0`$ and $`J\lt-U`$ hold throughout an open neighborhood. There the entire maximizing face is the original projected face. All its binary generators are vertices since every binary point of a binary hull is extreme. The auxiliary polytope need not be binary.

Restore each omitted coordinate by a Cartesian factor $`[0,1]`$, adding its positive price part to $f$. This costs $`2\binom b2`$ maxima. Every full word is in the product. At the original prices the restored prices vanish. Thus every word has exactly its original slack and every original winner is a vertex of the exposed product face. A generic sufficiently small perturbation exposing that vertex supplies an incident full-dimensional execution. On a constant ternary patch one can fix each continuation once since strict gate comparisons persist and the tied gates see the same first-order directional circuit. All of these continuations can use the same graph.

In particular for the pair at selector $i$ at tuple $B$, take $`S=S_i(B)`$ with right sets empty and $`\{j\}`$. At row $A$ the blank word has slack $`-\sum_{a\in S}D_{ia}`$. The through word has that same slack plus $`((A-B)W)_{ij}`$. These are the original **individual** slacks, including the common zero at every row retaining that address. The two-slot and [small-orbit arguments](paths.md#the-same-gates-disagree-on-overlapping-slices) therefore apply at all these tuples. The general robustness guarantee gives order $qb$ changes per large slice against each preselected prediction system, simultaneously on the restrictions of a typical full permutation. The stronger live-gate constant fraction in the minimum path example used its particular routing.

## Limits and checks

All costs here are for deterministic exact real signed graphs. With balanced scans and tournaments the maximum depth is $`O(\log b)`$, and the constants use $`O(\log b)`$ bits. This uses the existence of a sorting layout at each size. No common positive lift or uniform bit-time claim follows. The binary agreement near the tests uses a **projection**. The full global graph allows additional vertices, for instance a winning empty-right word can be completed by setting an unrelated right-right pair bit to one. This changes its ambient normal cone. A lower bound using those missing correlations, a larger test range or additional prices remains possible.

The [earlier histogram calculation](../dense-mixtures/histogram.md#sorting-without-leakage-at-ties) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35` transports Lipschitz tags forward and uses linear witnesses for signed amounts, permitting multiple positive masses per bin. Here the subpermutation makes positive intervals disjoint. Interlacing and the inverse comparator recover actual marker readings with paid gates, including ties. The [sorting relation of Goemans, Theorem 3](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4) describes a lifted convex permutation hull. A convex combination of permutations would not justify the exact readings above.

[local.py](local.py) checks 3,078 lists with coincident empty intervals, all 34 three-label partial matches with 1,341 single-selector winners, 4,624 perturbed mixtures at four mixing ratios and 204 boundary or exterior guard tests. The small replay uses insertion comparators with exact rationals. [Gather.lean](Gather.lean) verifies the cut contradiction given the two cardinality bounds, the prefix Lipschitz inequality given interlacing, and both outputs of the reverse comparator. Each reports `propext`, `Classical.choice` and `Quot.sound`. The order-statistic application, full circuit, cone estimates and continuation argument are hand proofs.
