# Integer extension over arbitrary lower tournaments

**Claim.** Fix $`3\le K\le n`$. On all tournaments with a nonempty set $H$ of at most $K$ labels beating every other label, one static signed **integer** ordering identity has degree $n$ and absolute coefficient mass at most

```math
n+3^K\binom nK . \qquad (1)
```

There is no requirement on the tournament outside $H$. The same list works without being told $H$, including when there are many cyclic components. Equivalently the leading strongly connected component has size at most $K$. Indeed distinct components of a tournament point uniformly one way and form a total order, and no winning cut can split a component. The earlier [rational interval list](../ge-primal-sharing/lift.md) at `f1a032d51733060ecfbd2f1223356a5cec79f05e` already works on this larger domain, as shown below. A fixed label order removes its denominators.

Use [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, Appendix C and section 4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). The literal $`x_{uv}`$ says $u$ beats $v$. A column fixes a global outgoing star or a directed triangle and possibly further comparisons. We work on the Boolean cube with one independent bit per pair. Cost counts absolute coefficients after merging, and degree charges every distinct comparison, including the violation. No auxiliary variable or dynamic inference occurs. Write $`s_v(S)`$ for the star of $v$ in $S$, and $`F(S)=1-\sum_{v\in S}s_v(S)`$ for nonempty $S$. It suffices to represent $`F(V)`$ on the promised tournaments since we append the $n$ global stars once each.

## A list that commutes with deleting an entire tail

Fix a priority order of the $n$ labels. Use the [two-copy expansion](../ge-primal/proof.md) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` on any subset $S$ in that order. For clarity, its triangle list $Z(S)$ is empty up to size two. Given the first two labels $u,v$ and remainder $R$, take

```math
x_{uv} Z(u,R)+x_{vu} Z(v,R)
+\sum_{z\in R}s_z(R)
(x_{zu}x_{uv}x_{vz}+x_{zv}x_{vu}x_{uz}). \qquad (2)
```

Each recursive list keeps the comparison winner first. The result equals $F(S)$ for nonempty $S$. After removing the loser of the comparison the only newly missed failure is a winner in $R$ beaten by that loser, exactly the mixed term. Each occurrence has a single directed cycle, a triangle, and every vertex has one incoming edge. It consists of that triangle with trees pointing outwards. The count for size $`s\ge1`$ is $`2^s-2s`$.

For each occurrence choose a center $c$ from its triangle by a rule depending only on the triangle and priority order. We use the latest triangle label, which is precisely $z$ at the mixed step in (2). Define $`P_V(S)`$ by adding $`c\to w`$ for all $`w\in V\setminus S`$ to this occurrence. This is a list of spanning degree $n$ triangle columns. Define $`P_V(\varnothing)=0`$.

Suppose $`H\ne\varnothing`$ beats its complement. After fixing this cut and **any** tournament on its lower side, the following holds even as lists of literals on the remaining labels, discarding zero terms and removing the other fixed comparisons.

```math
P_V(S)\big|_H=P_H(S\cap H). \qquad (3)
```

If $S$ misses $H$, every center loses to all of $H$, so its exterior guard fails. Otherwise first check $Z(S)$ itself, with the surviving triangle recorded. Induct on the length of its ordered input.

* If the first two labels are both in $H$, both recursive branches give exactly the corresponding guarded lists on the restricted input. A mixed triangle needs its third member in $H$. Its remaining star edges into the lower side are automatic.
* If just one of the pair is in $H$, only the branch retaining that label survives. The mixed triangle crosses the cut and is impossible.
* If both are lower, their fixed comparison keeps precisely one branch, which induces the same ordered top input. A mixed term either crosses the cut or requires a lower $z$ to win against a remaining label of $H$.

The recursion keeps a nonempty top input in these cases. A surviving triangle is unchanged, so its center is unchanged. Its added edges to the lower side are automatic and those to $`H\setminus S`$ are exactly the remaining exterior guard. This proves (3). In particular the lower labels can form arbitrary cycles, even while several of them enter the same marked tree.

## Subset inversion

On a fixed tournament put $`f(S)=P_V(S)`$ evaluated on its comparisons. Set

```math
\delta_f(R)=\sum_{S\subseteq R}(-1)^{|R|-|S|}f(S),\qquad
G_K(V)=\sum_{R\subseteq V,\ |R|\le K}\delta_f(R). \qquad (4)
```

The full sum returns $`f(V)=F(V)`$ by cancellation. Equation (3) gives $`f(S)=f(S\cap H)`$. Whenever $R$ contains a vertex outside $H$, pair subsets differing at that vertex to get $`\delta_f(R)=0`$. Thus the truncated sum is exact. In fact one may retain **any fixed collection of subsets** containing every subset of at least one winning $H$ for each promised tournament. The collection is chosen before the input. [Cut.lean](Cut.lean) checks this last implication for arbitrary integer-valued functions given the stated locality.

Collecting the repeated $`P_V(S)`$ terms gives one copy with weight $`w_s`$, where $`s=|S|`$. For $`n\gt K`$,

```math
w_s=\sum_{j=0}^{K-s}(-1)^j\binom{n-s}j
=(-1)^{K-s}\binom{n-s-1}{K-s}. \qquad (5)
```

The identity follows by Pascal cancellation. For $`n=K`$ simply take the original list. The absolute triangle charge before the last merges is at most

```math
\sum_{s=3}^K \binom ns\binom{n-s}{K-s}(2^s-2s)
\le\binom nK 3^K .
```

In particular the coefficient logarithm of this **promised** upper bound is at most $`K\log_2(3en/K)+O(\log n)`$. When $`K\le(1/2-\epsilon)\log_2 n`$ with $`0\lt\epsilon\lt1/2`$, the leading coefficient is below that of the [unrestricted direct insertion benchmark](../ge-primal/difference.md). The domains differ.

## Exact support and signs

Use the latest triangle label as center. Number the priority positions from one. Let $B$ be the $b$ labels processed up to and including the final compared pair of a term of (2), before adding its mixed third label $z$. Write $`j=\max B`$. There are $`2^{b-2}`$ comparison histories before that pair, and two triangle orientations. All labels outside $`B\cup\{z\}`$ are now leaves of $z$, whether originally selected in $S$ or added as exterior edges.

The resulting edge set recovers the triangle, $z$ as its latest member, and $B$ as the remaining two triangle vertices together with every label outside the triangle that is not a direct leaf of $z$. On the first $`b-1`$ labels of $B$ each comparison winner can be read successively from its edge. Thus for $`2\le b\le K-1`$, $`b\le j\le n-1`$ the number of distinct potential columns is

```math
C_{bj}=\binom{j-1}{b-1}(n-j)2^{b-1}.
```

For each such column we may include any further labels after position $j$ except $z$ in $S$. Summing (5) over them gives the coefficient

```math
a_{bj}=[x^{K-b-1}](1-x)^{n-b-2}
\left(1+\frac{x}{1-x}\right)^{n-j-1}
=\begin{cases}
1 & j=b,\\[0pt]
(-1)^{K-b-1}\binom{j-b-1}{K-b-1} & j\gt b .
\end{cases} \qquad (6)
```

For $`n=K`$ the same answer follows directly because exactly the initial segments $`j=b`$ occur. Add $n$ bare stars to obtain support $`n+\sum_{a_{bj}\ne0} C_{bj}`$, positive mass $`n+\sum C_{bj}\max(a_{bj},0)`$ and negative magnitude $`\sum C_{bj}\max(-a_{bj},0)`$. The maximum coefficient magnitude is the maximum of one and the displayed magnitudes on the given ranges. Each fits in $`O(n)`$ bits. Denominators are one. The lists are generated without a merge table by enumerating the nonzero pairs, choices of $B$, $z$, histories and orientations. Computing the binomial table and outputting each term takes polynomial time in $n$ per distinct column with $`O(n\log n)`$ bits per column. For example, at eight labels and $`K=5`$, the triangle part has 748 columns and masses 636 positive and 412 negative.

## Why the old rational lift also works

The [pinned lift](../ge-primal-sharing/lift.py) instead takes the **earliest** triangle label as center. For its $K$-label seed each occurrence has weight $`1/K!`$. Recall the operator $D$ that deletes a marked leaf once for each possible choice. Deleting a specified marked label as a last-place vertex gives zero unless that label is a leaf, in which case the incoming comparison is removed. Thus $`D^j`$ sums over ordered removals of $j$ distinct marked labels as successive losers. For $`0\le j\le K-3`$, (3) on the seed, before exterior leaves are added, gives exactly the ordered seed on the surviving labels for **every** such removal order.

Summing the injections of these $`K-j`$ remaining marked labels into $V$ with the exterior comparisons gives the average of $`\sum_{|S|=K-j}P_V(S)`$ over all global priority orders. Indeed the factor from summing the removal choices is $`(K)_j/K!=1/(K-j)!`$, using falling factorials, and every induced order of a fixed subset is equally frequent. In the inverse (22) of the parent, the coefficient multiplying this result is $`(-1)^j\binom{n-K+j-1}{j}`$, exactly (5) at $`s=K-j`$. Hence the old list is the average of integer constructions. The original denominator bound $`K!`$ and [mass estimate (20)](../ge-primal-sharing/lift.md) still apply. Formula (6) is for the new latest-center convention only.

## Limits and control

The construction covers, for example, a directed triple above a second directed triple and an arbitrary remainder at $`K=3`$. Every term still requires a triangle vertex with at most $`K-2`$ losses, since it beats every unselected label and one other triangle member. Hence the construction vanishes on regular tournaments of odd order $`n\ge2K-1`$. In fact on a regular leading block of odd size at least $`2K-1`$ above **any** remainder the same failure occurs. Every vertex in the block has too many losses and every lower vertex loses to the block.

[Exact replay](coherent.py) checks the projected lists themselves, both center conventions, over 105,378 choices through seven labels, comparing every lower orientation when at least three selected top labels remain. It checks 58,840 promised tournament and threshold pairs through six, merged counts through ten, and the original rational list at eight labels, $`K=3,4,5`$, against every tail and top orientation for one fixed cut per nontrivial top size. The rational list is invariant under relabeling. The finite checks and the Lean cancellation lemma do not formalize the proof of (3) or (6).
