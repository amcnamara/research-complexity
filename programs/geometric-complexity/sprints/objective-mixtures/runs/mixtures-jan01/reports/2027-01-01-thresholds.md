# The price when negative winners depend only on label frequencies

**Supervisor · mixtures-jan01 · [faces and slack](../../../../../OBLIGATIONS.md) · 1 January 2027.** In the [direct common-winner model](../../../MODEL.md), write $`B_1`$ for the minimum total cost with the additional restriction that the set of maximizing negative vertices depends only on the singleton frequencies. The negative readings themselves can still involve pairs. Put $`r=\lfloor n/12\rfloor\ge 2`$, $k=3r$, $`g(j)=(j-1)(j-2)/2`$ and

```math
 R_m=\mathrm{rank}_+\big[(g(|A\cap W|))_{A,W\subseteq[m]}\big].
```

For an absolute $`c\gt0`$ the two comparisons are

```math
 c R_{2r}\le B_1(n)\le \mathrm{poly}(k)R_{2r},\qquad
 B(n)\le B_1(n)\le\mathrm{poly}(k)\,7^{2r/3}.                    \qquad (1)
```

One physical negative polytope with **$`O(k\log k)`$ inequalities in a lift** and a single nonnegative factorization attain the upper estimate simultaneously over the entire simplex. The actual losses at all its vertices enter that factorization. The exponential cost in this example is in the joint width. The lower comparison applies only to the restricted winner rule. It implies $`B_1(n)=\Omega((3/2)^{2r})`$ by the [disjoint-pair bound](../tickets/om-check-lists/review.md). There is no such deduction here for $B$.

[SWITCH's list bound](../tickets/om-switch-outer/all.md) at `7aca51992` prompted this test of physical completion. Its [new triple identity](../tickets/om-switch-outer/blocks.md) at `d0495a8b756101a5a251933baa667f2bf8fa0bd7` gives the final base in (1). That investigation puts the exponential budget in an intermediate polytope and uses the external zero-function comparison premise for its outer lift. **The proof here is independent of that premise.** It uses the triple identity alone from the new proof. It changes the negative body and pays for a common dictionary by inequalities on an auxiliary polyhedron. The direct row-indicator price with a point would be $`\binom{3r}r=(27/4)^{r+o(r)}`$. Equation (1) lowers this upper estimate to $`(7^{2/3})^{r+o(r)}`$. No unrestricted order gain, polynomial joint bound, full sum lift or general signed objective claim follows.

## 1. Loss coordinates and a deletion identity

Write $w$ for the actual pair frequencies and $`p_i=\sum_{j\ne i} w_{ij}/(r-1)`$ for singleton frequencies. The total pair mass divided by $`\binom r2`$ is one. A word with bits $s,t$ and selected labels $V$ has loss equal to the expectation of

```math
 t(1-s)+(s-t)j+\binom j2,\qquad j=|A\cap V|.
```

This is nonnegative for every integer hit count. The zero word always wins. Only mode $01$ requires a new argument. There its loss is

```math
 F_V(y)=1-\mu(V)+\sum_{\{i,j\}\subseteq V}y_{ij},
 \qquad \mu(V)=\sum_{i\in V}p_i .
```

We also use this affine notation on auxiliary arrays $y$ of the same total pair mass, defining $`p_i`$ by the same formula and requiring $`0\le y_{ij},p_i\le1`$. In particular $`\sum_i p_i=r`$. These arrays are only for proving inequalities. The table uses just $y=w$.

For $`l=|V|`$ each singleton survives $l-1$ deletions and each internal pair survives $l-2$. Hence

```math
 \sum_{i\in V}F_{V\setminus\{i\}}=(l-2)F_V+2-\mu(V).              \qquad (2)
```

Suppose $`F_S\ge-E`$ whenever $`\mu(S)\le2`$, with $`E\ge0`$. Every set of size at most two qualifies. For $`l\ge2`$ induction gives $`F_V\ge-\binom l2 E`$. Indeed for larger mass use (2), dividing the sum of the lower estimates by $l-2$. The identity $`l\binom{l-1}2=(l-2)\binom l2`$ gives the exact factor. Every word therefore has loss at least $`-\binom k2 E`$ on this array. The other three modes use only nonnegative entries.

## 2. A fixed polynomial list of threshold vectors

Use $`m=\min(k,2r+4)`$. There is a list of $`O(k^5\log k)`$ vectors $`q\in\{0,\ldots,k+1\}^k`$ with the following property. At **every** marginal vector as above and for every set $S$ of mass at most two, some vector on the list has

```math
 b_i^*=(q_i-kp_i)_+-(q_i-1-kp_i)_+ \in\{0,1\},\qquad
 S\subseteq\{i:b_i^*=1\},\qquad \sum_i b_i^*\le m .                \qquad (3)
```

Set $`j_i=\min(k-1,\lfloor kp_i\rfloor)`$. Then $`\sum j_i\ge k(r-1)`$ and $`\sum_{i\in S}j_i\le2k`$. A uniform independent choice of the coordinates of $q$ avoids $`q_i=j_i+1`$ for every $i$ with probability $`((k+1)/(k+2))^k\ge1/3`$. Conditional on this, all flags are binary throughout the closed grid box. The ones have independent probabilities

```math
 \rho_i=\frac{k-j_i}{k+1}\ \ge\ \frac{k}{k+1}\,k^{-j_i/(k-1)} .
```

The inequality is the chord bound for $`\log(k-j)`$ on $[0,k-1]$. Thus the probability of including $S$ is at least $`1/(3k^3)`$. Given inclusion as well, the expected count of ones is

```math
 \sum_i\rho_i+\sum_{i\in S}(1-\rho_i)
 \le\frac{k^2-k(r-1)+k+2k}{k+1}\le2r+4 .
```

If $m=k$ the cap holds automatically. Otherwise the probability of meeting the cap is at least $`1/(m+1)\ge1/k`$, by the integer tail bound. Thus success has probability at least $`1/(9k^4)`$. There are at most $`(2k)^k`$ pairs of grid box and set. A list of $`\lceil9k^4(1+k\log(2k))\rceil`$ independent samples has expected missed count below one, using natural logarithms. Fix such a covering list once. No sampling of the actual laws or positive gap between prices is required.

## 3. Paying the negative body

Let $M$ denote the total pair mass divided by $`\binom r2`$ as a linear form. First consider the zonotope with support function

```math
 H(y)=\sum_{i=1}^k\sum_{h=1}^k (hM(y)-kp_i(y))_+.               \qquad (4)
```

Each term is the support of a segment from zero to the indicated coefficient vector. Embed their sum by using the reversed label-pair coordinates of [the model](../../../MODEL.md) to realize positive pair readings. This is a single fixed physical body. We will scale it once. Its winners depend only on the singleton frequencies on the actual simplex.

Even the cost in (4) can be reduced. On $M=1$ the sum for label $i$ is the maximum over $`0\le j\le k`$ integral of $`j(2k+1-j)M/2-jkp_i`$, by taking the largest $j$ terms. **Use the sum of these smaller polygons as the actual $P$**, so its support need only agree with (4) on $M=1$. Each polygon is a linear image of the convex hull of $`(j,j^2)`$. From the hull through $`\lfloor k/2\rfloor`$, take a point $(a,b)$ and impose $`0\le u\le k-2a`$, with image $`(a+u,b+ku)`$. Its two endpoints are the original point and its affine reflection, sending index $a$ to $k-a$ on the parabola. Convexity and inclusion of every index prove the recursion. This costs two inequalities per halving. Compare [GLUE's single-frequency realization](../tickets/om-glue/cells.md). Keeping the entire segment sum instead also works at $`O(k^2)`$ negative cost.

## 4. A single lifted set for the width

Use the normalized array restrictions of Section 1. Introduce heights $`R_{ih}\ge0,\ R_{ih}\ge h-kp_i`$ for $`1\le h\le k`$ and set $`t'=\sum_{ih}R_{ih}`$. The two extra endpoints $`R_{i0}=0`$ and $`R_{i,k+1}=k+1-kp_i`$ are exact by definition. Write $`\delta=t'-H(y)\ge0`$. For each fixed threshold vector on the list take flags

```math
 b_i=R_{i,q_i}-R_{i,q_i-1}\quad(q_i\ge1),\qquad b_i=0\quad(q_i=0),
 \qquad 0\le b_i\le1 .
```

Then $`\sum_i|b_i-b_i^*|\le\delta`$ since each difference uses at most two excess heights at that label.

**Positions.** For this vector take one unit of nonnegative flow on $k$ successive layers. Start at count zero. At label $i$ a zero arc keeps the count, a one arc increases it up to the cap $m$. At the cap both choices stay there. End at any count. Require total flow on the one arcs at layer $i$ equal to $`b_i`$. Let $`c_{ia}`$ be the flow assigning label $i$ to position $a$, namely the one arc from count $a-1$ to $a$, for $`1\le a\le m`$. Each path thus records its first $m$ selected labels. Unfilled positions represent no label. The cost is $O(km)$ inequalities.

Use variables $`0\le u_{ia}\le p_i,c_{ia}`$, $`u_{ia}\ge p_i+c_{ia}-1`$. For $`i\lt j`$ and distinct positions $a,b$ take $`v_{ia,jb}\ge0`$ with

```math
 \sum_{a,b:\ a\ne b}v_{ia,jb}\le y_{ij},\qquad
 \sum_{b\ne a}v_{ia,jb}\le c_{ia},\qquad
 \sum_{a\ne b}v_{ia,jb}\le c_{jb}\quad\text{in the last sum with }b\text{ fixed}.
```

Here the first sum ranges over all ordered distinct pairs, the second holds for each $a$, the third for each $b$.

**One block of factors per threshold vector.** Fix nonnegative column functions $`f_e(W)`$ witnessing $`R_m`$. With new variables $`\lambda_e\ge0`$ for this vector impose the free equations

```math
 1-\sum_{i=1}^k\sum_{a\in W}u_{ia}
 +\sum_{i\lt j}\sum_{\substack{a,b\in W\\ a\ne b}}v_{ia,jb}
 =\sum_{e=1}^{R_m}\lambda_e f_e(W)
 \qquad (W\subseteq[m]).                                             \qquad (5)
```

The same weights serve every $W$. There is no need to charge a separate inequality per equation. A basis with right sides would suffice.

**Every true row lifts at exact height.** Take $y=w$ and the lower-envelope values of the heights. For every vector, use any distribution of paths with the prescribed one probabilities, for example independent bits. As witnesses take $`u_{ia}=p_i c_{ia}`$ and take $`v_{ia,jb}`$ equal to the pair frequency times the probability of both assignments on the same path. These values satisfy all the bounds. Independently sample a mask from the given law. The positions assigned to labels present in this mask form a random subset of $[m]$. The left side of (5) is the expected $g$ of its overlap with $W$. The average of the corresponding factor rows gives the weights. This includes fractional flags, coinciding thresholds and zero frequencies.

**All lifted points pay every word.** For a set $S$ of mass at most two use (3). At least $`1-\delta`$ of the flow follows the specified binary string, by path decomposition and the union bound on mismatches. Let $W$ be the positions occupied by $S$ in that string. Each $`i\in S`$ then has $`u_{ia}\ge p_i-\delta`$ at its designated position. Every $`i\notin S`$ has total assignment in $W$ at most $`\delta`$. The pair terms inside $S$ contribute at most their actual pair entries. Each other pair contributes at most $`\delta`$ by the marginal caps on $v$. The left side of (5) is nonnegative and at most

```math
        F_S(y)+\left(k+\binom k2\right)\delta .
```

Thus (2) makes every word loss at least $`-\gamma\delta`$, for $`\gamma=\binom k2(k+\binom k2)`$. For every vertex $z$ of $P$ the following affine form is consequently nonnegative throughout the lift,

```math
   \text{word loss at }y+\gamma(t'-y^\top z).
```

By the affine Farkas lemma it is a nonnegative linear combination of the inequality slacks and one constant, modulo equations. Fix such coefficients once for each word and vertex. At the actual height these give exactly the joint columns for $`\gamma P`$ on one common row of slacks, even for strict losers. The lift can have unbounded fibers. There is no bound required on kernel freedom. This proves width $`O(k^5\log k)(R_m+O(k^4))`$ plus a constant.

## 5. Why $2r$ positions are also necessary in rank

Here we compare **costs** with the full $2r$-position table. Adding one position to any $`G_h=(g(|A\cap W|))`$ costs

```math
 R_{h+1}\le 2R_h+\binom h2 .
```

If the added position is present on both sides, $`g(j+1)=\binom j2`$ uses the shared pair indicators. Otherwise use the old factors on two disjoint rectangles. This absorbs the four extra positions in Section 4.

Conversely use $h=2r-2$ free labels, two pins and $r$ fillers. Use words with mode $01$, both pins and any set $W$ of free labels. Call masks tight when they contain one pin and at most one free label, or two pins and no free label. All these masks cost zero on every displayed word. Their incidence vectors affinely span the entire sum-$r$ hyperplane. Starting with the first pin and $r-1$ fillers, one exchange can replace any present filler by the omitted filler, the second pin or any free label. Also exchange the first pin for the second. These differences connect all labels.

Take a positive base law on the tight masks. For each $`A\subseteq[h]`$ with $`|A|\le r`$, take that set and fill its mask with fillers. Its incidence is a signed affine combination of the tight incidences. Add a common small positive multiple of the difference of its point mass and this combination to the base law. By finiteness all resulting laws are genuine and have identical singleton frequencies. This adapts [GLUE's observation fiber](../tickets/om-glue/fiber.md#putting-a-cube-on-one-fiber) with a larger display and a restricted row list.

Under the winner premise there is one common maximizing vertex. On it the joint columns restrict, up to the common scale, to $`G_h`$ on all rows of size at most $r$. Thus width $b$ pays this part. Its transpose pays the remaining rows at columns of size at most $r$, by restricting and padding by zeros. On the last rectangle both sizes exceed $r$. There

```math
 |A\cap W|=q+s,\qquad q=|A|+|W|-h\ge1,\qquad s=|A^c\cap W^c|.
```

Use $`g(q+s)=g(q)+(q-1)s+\binom s2`$. On each size pair, the last two terms use singleton and pair indicators of the complements. The size classes are rectangles, so this takes at most $`O(k^4)`$ products. Therefore $`R_{2r-2}\le2b+O(k^4)`$, and two one-position extensions finish the comparison since $`R_h\ge(3/2)^h`$ absorbs the polynomial. This controls every such winning rule, including arbitrary other changes of the negative body.

For the numerical upper bound, [SWITCH's section 1](../tickets/om-switch-outer/blocks.md#1-exact-table-on-a-block) gives seven products on a triple. With $j$ its hits and $s$ the remaining hits, $`g(j+s)=g(j)g(s)+(1-g(j))\binom s2+\binom j2 s`$. Here $g(j)$ is zero or one. Tensoring just the first term and separating the low-degree terms gives $`R_h\le7R_{h-3}+O(h^2)`$, proving (1).

## 6. Limits and checks

The threshold two in (2) cannot be reduced by any fixed amount using only the normalized array conditions. Take $r=5$, three special labels with singleton $`a=(2-\eta)/3`$ and twelve others with $`b=(3+\eta)/12`$. Within the first part take pair entries $c=2a-1$, across parts $d=(4a-2c)/12$ and within the last part $f=(4b-3d)/11$. At zero the array comes from independent uniform selections of two and three labels respectively. The only zero mode $01$ words select two or three special labels alone. Indeed any outside selection of at least three can receive three hits. With one or two outside labels selected there can be zero hits if at most one special label is selected, and at least three otherwise. For sufficiently small positive $`\eta`$ all entries stay positive, the special pairs remain tight and the special triple alone has loss $`-\eta`$. Its mass tends to two from below. This is an auxiliary point outside the true mixture domain.

[Exact controls](mixture_thresholds.py) check 8,608 grid and cover cases including nontrivial truncation, 18,688 deletion identities, 52 fractional ramps, 23 grid ties, 15,360 position entries, 4,368 fiber comparisons and 98,304 boundary words by symmetry. [Lean](MixtureThresholds.lean) checks nine steps including both threshold endpoints, deletion and quantitative propagation. I also replayed the [seven-term control](../tickets/om-switch-outer/blocks.py) at the revision above on 349,525 subset entries and 43,008 positional expansions, with four [Lean declarations](../tickets/om-switch-outer/Blocks.lean). Lean used trust zero and only standard axioms. The list existence, lifts, incidence argument, global count and asymptotics are hand proofs. Independent review of this result and priority are open.

The direct transfer $`B\le V(C_n)`$ takes fixed preimages and supporting multipliers for every sum column. The [old layout](../../../MODEL.md#comparing-the-two-layouts) transfers by the same quadratic reading space only at one specified order. Neither comparison transfers a full-price lower bound into $B$. The first missing step for the restricted lower comparison is a common vertex or a substitute after allowing arbitrary pair-dependent winners. The example in (1) remains exponential.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/mixture_thresholds.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixtureThresholds.lean")
node graph/github_math.cjs "$d/2027-01-01-thresholds.md"
```
