# A repeated charge that survives changing the basis

**RESTRICT · stronger adverse test for [equation (8)](paired.md#a-cost-bound-for-disjoint-free-sets).** Even if every free set consists of a different input coordinate, the same higher-degree row space can occur in every payment. This happens in an exact real full-grid design at the known order of cost. Within its sign decoder space, even passing to a subspace that retains full linear recovery cannot make the weighted overlap small at comparable cost. Selecting a different decoder space in the *same dictionary* can remove this obstruction. The unrestricted lower bounds remain open.

## Statement on signs

Take $`h\ge8`$, $`b\ge128`$ and $`m=bh=j`$. Start with an odd decoder table on all signs with $`L_0\le m^3/128`$ columns that recovers all $j$ outputs for all real data, as in [the paired test](paired.md). Each column depends only on one block of a common partition into $b$ blocks of $h$ signs. Write $`s_0`$ for its mean number of active columns. The starting table will be obtained by tiling, even when testing an arbitrary original scheme.

There is an odd table using four copies, $`4L_0`$ columns and mean $`s_0`$. It uses the original list, padded with zeros, outside a set of sign words of probability at most $`2^{-\lfloor3m/4\rfloor}`$. At every word it uses only one copy. Let $V$ be its function span. Take **any** list $`v_1,\ldots,v_L\in V`$ whose span contains all linear maps of signs into $`\mathbb R^j`$, including dependent lists, subspaces and arbitrary dense changes of generators. Write $`p_i=\Pr[v_i(x)\ne0]`$, $`s=\sum_i p_i`$. In the Fourier row space of this new list let $K$ span the rows of degree at least three. For $`F\ne\varnothing`$ let $`K_F`$ use only those of these rows whose index meets $F$ in exactly one place. Let $`\lambda(K)`$ be the minimum sum of $`p_i`$ on pivot indices of $K$. Then

```math
 K_F=K\quad(1\le |F|\le m/8),\qquad s\le mj/128\ \Longrightarrow\ \lambda(K)\ge bj/16 . \qquad (9)
```

In particular the singleton loss in (8) is exactly $`(m-1)\lambda(K)`$. Even for **disjoint** nonempty free sets of size at most $`m/8`$, each term $`\lambda(K_F)`$ is at least $`bj/16\ge8j`$ at those costs. The corresponding data term $`j|F|/2^{|F|}`$ is at most $`j/2`$. Already two such sets suffice for their excess kernel charge to dominate the data terms. This concerns the pivot estimate (8). It is separate from the exact zero increment for coincident free sets in [equation (5)](paired.md#a-second-linearly-independent-fixing-that-pays-zero-new-indices).

## Four copies whose only common functions are linear

Write $`\mathcal H_1`$ for the linear maps, and write the original span as $`\mathcal H_1\oplus N`$ by orthogonality under uniform signs and the Euclidean output norm. All its Fourier levels are odd and at most $h$. Let $`P,Q`$ be signed permutations in the input and output, respectively. The transported functions are $`Qv(P^\top x)`$. Use stored matrices $`PD_iQ^\top`$ since the original data argument is now $`P^\top WQ`$. This preserves exact recovery, mean cost and the distribution of list sizes. Use the identity for copy zero.

Keep intersecting the spaces outside level one with fresh images of $N$. For a fixed remaining subspace $X$ and uniform independent $P,Q$, the expected dimension of this intersection is at most

```math
 \frac{\dim N}{m\binom m3}\dim X\le \frac{12}{128m}\dim X . \qquad (10)
```

Indeed the dimension is at most the trace of the product of the two orthogonal projections, by taking a basis of $X$ starting with the intersection. In the orthonormal basis of characters times output units, averaging the random projection over the signs kills every off-diagonal entry. Averaging over the permutations then gives a constant diagonal on each level. Each relevant level has at least $`m\binom m3`$ entries and the total trace is $`\dim N`$. This proves (10) without any assumption on the conditioning of the original columns. Choose a copy doing at least as well as the expectation at each step. After three choices the dimension is at most $`(m^3/128)(12/(128m))^3\lt1`$. Thus the four spaces $`V_{++},V_{+-},V_{-+},V_{--}`$ meet exactly in $`\mathcal H_1`$.

## An exponentially rare change of decoder

We choose even subsets $`D_1,\ldots,D_k,A,B`$ with $`k=\lfloor3m/4\rfloor`$ satisfying two conditions.

1. Every nonempty symmetric difference of these $`k+2`$ sets has size greater than $`2h`$.
2. Writing $`\mathcal D`$ for all symmetric differences of the first $k$ sets, including the empty one, the restrictions $`\{D\cap F:D\in\mathcal D\}`$ realize every subset of every $F of size at most $`m/8`$.

Sample independently and uniformly from all even subsets. A given nonempty symmetric difference is uniform on the $`2^{m-1}`$ even subsets. For a proper nonempty $J$, intersection parity with $J$ is fair, by toggling one coordinate inside $J$ and one outside. Failure of the second condition gives a nonempty $`J\subseteq F`$ with even intersection with each of the first $k$ sets, by linear algebra over two elements. Thus the total failure probability is at most

```math
 2^{k+3-m}\sum_{l=0}^{2h}\binom ml+2^{-k}\sum_{l\le m/8}\binom ml\le 2^{3-m/8}+2^{1-m/8}\lt1 .
```

Indeed $`\sum_{0\le l\le r}\binom ml\le(em/r)^r`$ for $`0\lt r\le m`$ by weighting the binomial expansion by $`(r/m)^l`$. Use $`2h\le m/64`$, $`64e\lt2^8`$, $`8e\lt2^5`$ and $`m\ge1024`$.

Fix successful sets. Put $`\delta=2^{-k}`$ and

```math
 I(x)=\prod_{i=1}^k\frac{1+x^{D_i}}{2} =\delta\sum_{D\in\mathcal D}x^D .
```

Use the original copy $`++`$ except when $`I(x)=1`$. On this event select the copy indexed by $`(x^A,x^B)`$. Zero all columns from unselected copies. The branch probabilities are $`1-3\delta/4`$ and $`\delta/4`$ for each of the other three. In fact the $`k+2`$ signs are independent and fair by the first condition and character orthogonality. Every branch indicator has zero coefficients on all positive levels up to $`2h`$. Consequently each branch has its unconditional probability even after specifying any $`2h`$ or fewer signs. Each transported column depends on at most $h$ signs, so summing its activity across the four versions preserves the mean cost $`s_0`$. The switched table remains odd.

Every element of $V$ is represented uniquely by a tuple of four functions $`f_\alpha\in V_\alpha`$ evaluated on the corresponding branches. Indeed the squared norm of each has degree at most $`2h`$, so its conditional mean on its own branch equals its unconditional mean. A tuple yielding zero therefore vanishes componentwise.

**Random restrictions rarely see the change.** At a uniform word $x$, consider *all* pairs obtained by freeing at most $`m/8`$ signs and fixing the rest to their values in $x$ and in $`-x`$. Their union lies in two Hamming balls. The switch event $`I=1`$ is even, so it suffices to test the ball around $x$. Its probability of hitting the event is at most $`\delta\sum_{l\le m/8}\binom ml\le2^{1-m/8}`$. Except on this event, every one of these restrictions has exactly the original decoder, with unused labels padded by zeros. This remains true with high probability for any polynomial number of uniform anchors by a union bound. In contrast, (9) takes the span over **all** frozen words.

## Why every small free set sees the full residual

Fix $`1\le |F|\le m/8`$. In a linear combination of the new list let the branch functions be $`a,b',c,d`$ in the displayed branch order. Four times the combined function is

```math
 4a+I\big(b'+c+d-3a+x^A(a+b'-c-d)+x^B(a-b'+c-d)+x^{A\triangle B}(a-b'-c+d)\big).
```

The three signed differences occupy disjoint Fourier regions, also disjoint from the remaining terms. Indeed a term of index $S$ in a difference has $`|S|\le h`$ and is shifted to $`S\triangle D`$ for each $D$ in the corresponding translate of $`\mathcal D`$ by $A$, $B$ or $`A\triangle B`$ under symmetric difference. Distinct shifts differ on more than $`2h`$ positions. Every shifted index in these three regions has degree greater than $h$, and odd degree since the shifts are even.

For each low odd index $S$ and each of the three translates choose a shift with $`(S\triangle D)\cap F`$ a singleton, by condition 2. The Fourier row there is $`\delta/4`$ times the corresponding row of the branch difference. A coefficient vector killing all of $`K_F`$ therefore makes all three differences vanish. Inverting the four sign combinations gives $`a=b'=c=d`$. This function lies in the four-way intersection and is linear. Thus the coefficient vector kills all of $K$. The reverse inclusion of annihilators is immediate, proving equality of row spaces. This argument uses every output together and commutes with taking arbitrary new generators in $V$.

## Why the repeated space cannot have cheap pivots

For $`v\in V`$ use its function on the original branch $`++`$. This is a sum of unique odd vector functions $`f_B`$ on the original blocks $B$. Uniqueness follows by taking conditional means. For a fresh sign word $z$ define the linear map

```math
 R_z v=(f_B(z_B))_{B}\in\mathbb R^q,\qquad q=bj.
```

**Activation comparison.** Put $`p=\Pr[R_zv\ne0]`$ under unconditional signs. Conditional on the antipodal classes of the original blocks, the orientations are independent fair signs. If any summand is nonzero, reversing its orientation gives a nonzero sum on at least half the orientations. The actual function agrees with that sum except possibly on $`I=1`$. If $`p\gt0`$, some odd block summand is nonzero on at least one antipodal pair, giving $`p\ge2^{1-h}\ge4\delta`$. Therefore

```math
 \Pr[R_z v\ne0]\le4\Pr[v(z)\ne0], \qquad\text{since for }p\gt0,\quad \Pr[v(z)\ne0]\ge p/2-\delta\ge p/4 . \qquad (11)
```

This charges the entire stack once. There is no multiplication of the bound by the output dimension.

**Pivot subtraction.** Choose any pivot index set $`B_*`$ of $K$. For each $`i\notin B_*`$ subtract a combination of $`v_l`$, $`l\in B_*`$, from $`v_i`$ to obtain $`g_i\in\mathcal H_1`$. Indeed the pivot columns are a basis in the matrix of all the higher odd coefficients. The $`g_i`$ span $`\mathcal H_1`$. Rewriting any linear map with these generators and the pivot columns leaves a linear combination of the latter with vanishing higher coefficients, hence zero. This holds even for redundant lists.

Assume $`s\le mj/128`$. Discard from the $`g_i`$ those whose original column had $`p_i\gt 1/32`$. This loses at most $`32s\le mj/4`$ dimensions. The remaining span has dimension at least $`3mj/4`$. On linear maps, $`R_z`$ evaluates the matrix on each input block separately and keeps all the answers. A stack of $h$ such maps separates the whole linear space, by using the same invertible sign matrix on each block, for instance the all-ones matrix minus twice the identity. Hence at some sign word the matrix of remaining $`R_zg_i`$ has rank $`k_*\ge3q/4`$. Choose $`k_*\le q`$ independent columns there, with indices $`J_*`$, and **fix them**.

**Average rank.** At uniform $z$ these same columns have mean rank at least $`k_*/2`$. For completeness a minor of order $`k_*`$ nonzero at the witness is a polynomial of degree at most $`k_*`$. At a word where the matrix has rank $r$, its vanishing order is at least $`k_*-r`$ by expanding the determinant in the columns about that word. The multiplicity bound of [Dvir, Kopparty, Saraf and Sudan, Lemma 8, p. 9](https://www.math.toronto.edu/swastik/multiplicities.pdf#page=9) bounds the average order by $`k_*/2`$ over real signs. One can see the bound by induction. In the last variable take degree $d$ and leading coefficient $P$. At a fixing of the other variables where $P$ has order $l$, choose a monomial of degree $l$ in the translated $P$ with nonzero coefficient. Its coefficient in the translated full polynomial is univariate of degree $d$. Its two root orders sum to at most $d$. The full orders average at most $`l+d/2`$, and induction bounds the average $l$ by half the remaining degree budget.

For each $z$, the selected columns are in the span of the nonzero $`R_zv_l`$ for $`l\in B_*\cup J_*`$. Using (11) gives

```math
 \frac{3q}{8}\le\frac{k_*}{2} \le4\left(\sum_{l\in B_*}p_l+\frac{q}{32}\right). \qquad (12)
```

Hence every pivot set costs at least $`q/16`$, proving (9). Bounding only the dimension of $K$ would have missed the possibility of nearly inactive pivots.

## Stress tests on the full grid

For an odd exact sign table at size $m$, store also the $m$ column sums of the data matrix. On a binary request $a$ let $`x=2a-\mathbf 1`$. Return half the sign answer and half the vector of column sums. The difference of the two complementary binary **decoder tables** is precisely the odd table, with zero columns on the new readings. This uses the same addresses for all outputs. The following counts include all storage for nonbinary requests as well.

### Actual overlap larger than the proposed milestone budget

Set $`b=2^{2h}`$ and $`m=j=bh`$. Start with the odd antipodal sign blocks in [the paired example](paired.md#a-second-linearly-independent-fixing-that-pays-zero-new-indices). They have $`s_0=q=bj`$ and $`L_0=q2^{h-1}\le m^3/128`$. Apply the four-copy construction and the binary rule above. For all other grid requests split both matrix axes in half. On each of four tiles store a copy of the [checked dictionary](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) at order $`m/2`$. Use two digits to base $`(m/2)^4`$ on each query coordinate, enough since $`m^4\le(m/2)^8`$. Linearly recombine the digit answers and sum over row tiles. The total storage is at most

```math
 4L_0+m+4(m/2)^3\le m^3 .
```

The worst common cost for every request in $`\{0,\ldots,m^4-1\}^m`$ is $`O(m^2/\log m)`$, since the binary cost is at most $`q+m`$ and the other requests need at most eight tile calls. All real data are served exactly. The sole use of the earlier asymptotic upper bound here is to cover those other requests.

The sign list has mean $q$ and for large $h$ satisfies $`q\le mj/128`$. Every new list inside its span with full recovery and $`s=O(q)`$ satisfies

```math
 \sum_{r=1}^m\lambda(K_{\{r\}})-\lambda(K) \ge (m-1)q/16 . \qquad (13)
```

This exceeds every constant multiple of $`\sqrt m\,s`$ eventually. It rules out a universal milestone budget for (8) even after optimizing over such generators. Invertible mixing of measurements with inverse mixing of decoders preserves the function span. The test applies whenever the resulting mean is comparable.

**Redecoding control.** The dictionary also permits using just the original unswitched copy on signs, at the same cost $q$. Equation (8) then has equality with overlap $`mj/2-q`$. This is consistent with (13) because the new sign functions leave $V$. For example an unswitched block indicator with a nonzero cubic coefficient cannot lie in $V$. A tuple giving a function of degree at most $h$ must have all three differences zero, hence must be linear. This control separates the optimized basis statement from a claim about all redecodings. In particular the obstruction does not rule out a successful change of function space.

### The test also preserves a hypothetical strict saving

Fix $`b=128`$ and start instead with **any** full-grid scheme of order $`h\ge b`$, length at most $`h^3`$ and worst cost $t$. Set $`m=bh=j`$. On a tile of order $h$, subtract the decoders on complementary binary requests to get an odd sign table of cost at most $`2t`$. Tile both axes with $b$ blocks. Each column of the tiled decoder still depends only on a single input block. Here $`L_0\le b^2h^3=m^3/128`$. Use the four copies and column sums on binary requests. On every other request use the *original* tiled measurements, with two digits to base $`h^4`$ since $`m\le h^2`$. The original tiled measurements are already present as the identity copy. This works even if certain columns cancel everywhere on signs, since we keep the corresponding measurements.

The full dictionary has at most $`4b^2h^3+m\le m^3`$ labels. Worst common cost is at most $`2b^2t+m`$. Thus a hypothetical $`t=o(h^{3/2})`$ or $`t=o(h^2/\log h)`$ on unbounded sizes would keep the same strict saving at order $m$. In the first case (13), now with $`q=bm`$, would still force order at least $`m^2`$ loss in every sign reorganization inside $V$ of cost $`o(m^{3/2})`$. In the second it does so for every such reorganization of cost $`o(m^2/\log m)`$. This is a conditional preservation statement. No strict saving has been constructed.

## Decision

Retire estimates that add all local ranks or posit a uniform small weighted kernel overlap in the supplied decoder space. The remaining test for this approach is whether one can **select a new sign decoder space** with comparable mean cost and the required overlap bound, or use a charge that discounts exact repetitions even inside a common kernel. Neither the paired proof nor the switched test resolves that step. They concern linear measurement access only.

## Checks and attribution

[Switch.lean](Switch.lean) proves equality of the residual spaces given the three exposed nonzero contrast rows per index and the linear-intersection implication. It also proves the active-column rank bound for the selected lifts given pointwise span membership and the arithmetic of (12). The three `#print axioms` reports on Lean 4.19.0 list only `propext`, `Classical.choice` and `Quot.sound`. The projection estimate, construction of the signs, exposure of the contrasts, lifting and probabilistic arguments and all asymptotic steps are hand proofs.

[Switch test](switch.py) uses $`m=63,h=3,b=21,k=12`$, outside the sufficient parameter regime. It checks separation 14, all 16,384 patterns of the parity signs, and visibility on the 2,016 free sets of size one or two. It computes the row ranks using one output factor, replicated independently for all outputs. The three contrasts span the whole residual of dimension 273 per output. With four identical block partitions, that dimension stays 273 but the singleton test at the first coordinate sees just 253. These checks use sparse Fourier supports, with no sampling over the full sign cube.

[Lookup test](grid.py) reads the exact [published stress file](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/stress.py), checking its file digest. It keeps each path and final address distinct, including a charged zero label. It takes complementary binary differences on the two-stage toy with four inputs and **all 60 outputs**. Each path's nonzero matrix factor permits reading off its decoder up to a nonzero scalar, which preserves every rank and support here. Across 4,380 paths, the resulting table uses 4,994 path-address labels somewhere. The odd and residual ranks are 358 and 118. Exact weighted elimination gives $`s=12595/4`$, $`\lambda(H)=537/4`$ and singleton loss 57 in (8). Freeing the last bit with the four opposite pairs in binary order gives fresh ranks 60, 43, 12, 54 and cumulative singleton ranks 60, 104, 119, 174. On the second pair one rank comes from old capacity. I also replayed the source's check on all 256 toy queries. These finite tests concern the unswitched lookup algebra, outside the asymptotic schedule.

From the repository root use

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-restrict
python3 -B "$D/switch.py"
python3 -B "$D/grid.py"
node graph/github_math.cjs "$D/switch.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Switch.lean"
)
```

[Signed permutations in the earlier amplification](https://github.com/amcnamara/research-complexity/blob/a8e73cbb0be26210fc4d5ff9373bae7da8125af3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) average matrix directions to obtain a spanning family. Equation (10) instead bounds intersections level by level. The [earlier translated lists test, (25)](https://github.com/amcnamara/research-complexity/blob/6ccb706af4ab8a3f433c5603610828082efe7f62/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-extract/mixing.md) treats additional rank for low-degree sections with granted measurement spans. The present obstruction concerns a common Fourier kernel of decoder functions. The mean rank argument in (12) follows the [earlier sign completion calculation](https://github.com/amcnamara/research-complexity/blob/1a99f9f901f143e46ad741a0f660e0cab981523b/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sign-completion.md) and the [published multiplicity result](https://doi.org/10.1137/100783704). The averaging, restriction and multiplicity tools have prior sources. The switched obstruction is an author derivation. It has no independent verdict or priority claim.
