# Candidate matching exponent for real ordering mass

Write $`L=\log_2 n`$. In the all-degree real tournament model of [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, §4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), the following is a **candidate lower bound**. Each independent comparison has both literal polarities. A column is a conjunction containing the full outgoing star of a source or a specified directed triangle. Include every refinement by further literals. For any pointwise identity on all tournaments,
```math
\sum_W c_W W=1
\quad\Longrightarrow\quad
\boxed{\displaystyle\sum_W|c_W|\ge 2^{L^2/2-O(L\log L)}.}
\qquad (40)
```
There is no hypothesis on support, degree, coefficient precision, or signs beyond real coefficients. Repetitions may be merged. Together with the [reviewed integer upper bound](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` this would give leading exponent $1/2$ over both reals and integers. The new lower argument is unreviewed. It does not use the degree conversion.

We build one signed measure with mass one and small absolute value on **every** column. The new ingredient is [the order-dependent prescription and insertion error (31)–(39)](insertion.md) at `811eac3eb85f77eaa965473de6eed0b7517fff4b`. The block has size $n$ divided by a power of $\log n$. The earlier exact cutoffs near $\sqrt n$ and the [single-comparison obstruction](centers.md) at `dfc401a076de61e68a4b27dbc5ea4072389938f0` concern other prescriptions or scales.

## Comparing two successive markings

Use (31)–(39) on $m$ labels. Fix a set $A$ of $i-1$ marked labels and $z\notin A$. Let $f$ be a product of literals and comparison signs covered by $A$, meaning every pair meets $A$. Consider one order of $A$. Each factor between marks is fixed. For each outside label $x$ the product of its factors depends just on its gap, with profile $`u_x`$ indexed by $0,\ldots,i-1$. Let
```math
N(u)=|u_0|+\sum_{j=1}^{i-1}|u_j-u_{j-1}|.
```
Expansion in steps costs $`N(u_x)`$ in absolute coefficient sum. Step zero imposes no requirement and step $j\ge1$ says that the mark in position $j$ beats this label. Thus the expectation under $`\lambda_A`$ for one choice of steps is an ordered-star value (31) times the fixed factor. In particular, by (37), each such value has magnitude at most $`2^{i-1}`$.

For all labels except $z$ keep the chosen steps. Their counts define a size tuple on the ordered centers $A$, with sizes one plus the numbers assigned. Suppose $z$ has step $r$. Under $`\lambda_{A\cup\{z\}}`$ sum over the positions $j=r+1,\ldots,i$ of $z$ in the extended order. The tuple $`\mathbf a^{(j)}`$ in each term simply inserts a size one in position $j$. Indeed no other unmarked label has a factor involving $z$, and its step still refers to the same member of $A$. In
```math
d_i(\mathbf a^{(j)})=
 d_{i-1}(L_j\mathbf a^{(j)})-
 d_{i-1}(R_j\mathbf a^{(j)})+
 e_i(\mathbf a^{(j)},j)
```
the right merge equals the next left merge. The last right term is zero. The first left term assigns $z$ to step $r$, including the unrestricted case. This is exactly the old contribution. Thus (39), the step costs and the $(i-1)!$ orders give
```math
|(\lambda_{A\cup\{z\}}-\lambda_A)(f)|
\le i!\, 2^i i^k\,2^{-k(k+1)/2}
 \max_{\text{orders of }A}\prod_{x\notin A} N(u_x).
\qquad (41)
```
This argument is linear in the observed function. It never sums the magnitudes of the ordinary rank weights.

### Exact agreement when few extra labels are involved

We will also need a stronger exact statement at the lower levels. Suppose $C$ is a set of $c\lt k$ labels and $R$ is a disjoint set of at most $`b_{c+1}`$ labels. For any $D\subseteq R$, the laws $`\lambda_{C\cup D}`$ and $`\lambda_C`$ agree on the full rows of $C$ jointly with **all comparisons inside $R$**.

To prove it, fix the order of $C\cup D$, specify the gaps of $R\setminus D$ in that order, and fix the gaps of all remaining labels with respect to $C$ alone. Within each gap of $C\cup D$ the order of its members from $R\setminus D$ costs just the reciprocal of their factorial, by symmetry under either law. These data suffice for any event in the assertion. Expand the gap indicators in steps relative to $C\cup D$. Labels outside $C\cup R$ have noninitial steps only at positions of $C$. Thus the total sizes at positions of $D$ are at most $`|R|`$. For nonempty $D$, the set of positions of $C$ is eligible in (33), so (34) gives exactly the same ordered contribution as the law marking $C$ alone. For empty $D$ the claim is immediate.

In particular two covers of the same edge set give the same moment whenever each cover has size at most $k$. Use $C$ their intersection and $R$ their symmetric difference. Every edge not meeting $C$ is inside $R$, and $`|R|\le 2(k-c)\le 2^{k-c}=b_{c+1}`$ for $c\lt k$. This includes observations of all functions on the shared comparisons.

## One functional on all comparisons

Take $K\ge k$ with $2K\lt m$. Let $O$ be the uniform transitive probability law and $`\chi_F`$ the product of comparison signs on a set $F$ of pairs in fixed orientations. Use a **single** deterministic rule selecting a minimum cover $D(F)$ for $\tau(F)\le K$, where $\tau$ is vertex cover number. Specify a signed block measure by
```math
\mu(\chi_F)=
\begin{cases}
\lambda_{D(F)}(\chi_F),&\tau(F)\le K,\\[0pt]
O(\chi_F),&\tau(F)\gt K .
\end{cases}
\qquad (42)
```
The character basis gives a genuine signed measure. Its mass is one by the empty cover. Every observation on at most $k$ rows has the required marginal by the exact agreement just proved. It also agrees with $O$ on every induced set of size at most $`b_1`$ before deletion. Indeed a minimum cover contains only incident vertices, so use exact agreement with $C$ empty for the first case. The second case agrees by definition.

Use [the alternating-path exposure](../ge-order-peak/exact.md#the-exposure-rule) at `23815365fee47d73d610e1388f72c4366eb44aac` with a fixed pair order and deterministic ties. We specify why the same rule simultaneously gives minimum size and a short list of positive queries.

* Scan for a greedy matching on the positive pairs by asking only when both endpoints are free. Reject above $K$ matches. Otherwise the endpoints $H$ cover every positive and every unread pair. Read all pairs inside $H$.
* Collect outside labels in $U$ with a positive matching into $H$, initially empty. Always read the internal pairs of $H\cup U$. From the unmatched members of $H$ take the closure that adds the partner of any collected label having a positive neighbor already reached. Query unread pairs from the reached set to the outside of $H\cup U$ up to the first positive. If found, the alternating path frees that endpoint of $H$, allowing the new label to join $U$. Repeat. Stop if the scan finds none.
* Now the unreached members $B$ of $H$ are matched to distinct labels of $U$ with no positive neighbors outside $B$. All unread pairs touch $B$. In any cover of the known positives replace the vertices in $B$ and their matched partners by $B$ itself. This cannot increase size by the disjoint matching and leaves a cover. Therefore one can select a minimum cover of the known positives containing $B$, within the collected vertices and $H$. It covers all unread pairs, so is minimum for every completion. Reject if its size exceeds $K$.

The positive queries touch at most $4K$ labels, even on rejection. When supplied with a graph having a cover of size $a\le K$ the same bound is $4a$, by the initial matching and $`|U|\le|H|`$. This rule is used to specify the functional, independently of the eventual test. Exhaustive choice of a cover inside the queried set is allowed. In particular we do not average separately chosen measures for different columns.

## The cost on a fixed block

Let $W$ be a surviving block subcube containing a triangle. Let $S$ be **any** cover of its fixed pairs, $`a=|S|`$, and let $j$ count labels outside $S$ required to beat some label of $S$. For $`B_K=(32(K+1))^{20}`$ we claim
```math
|\mu(W)|\le 2^{a+j}
\begin{cases}
 B_K^a (2K)^k 2^{-k(k+1)/2}, & a\le K,\\[0pt]
 B_K^K, & a\gt K.
\end{cases}
\qquad (43)
```

Expand $W$ by independently including each specified pair with probability one half, using its sign facing the required direction if included. Run the deterministic exposure on the inclusion bits. Conditional on any transcript, all unread coins remain independent. Summing them restores their literals. Thus the conditional product $f$ consists of the queried positive signs and the unread literals. The rejected record contributes $O(f)$ and the accepted one $`\lambda_D(f)`$ with $D$ the selected cover, because it is common to all remaining choices. This notation $O(f)$ means expectation under the uniform order.

If $a\le K$, every record accepts and $`|D|\le a`$. Both $D$ and $S$ cover $f$. Compare $`\lambda_D`$ and $`\lambda_S`$ through $`\lambda_{D\cup S}`$, adding one mark at a time from either side. For every addition $f$ is covered by the earlier marks, so (41) applies. The use of a common character map and a comparison through the union parallels [PRIMAL's change of cover](../ge-primal-degree/chains.md#changing-the-cover-costs-legal-triangles) at `4d5c3abc1420e8e14105880657d43e874d532501`. Here the error is evaluated on the ordered rank coefficients.

In each order any unmarked label touching a queried sign has $N(u)\le 2(2K+1)$, with at most $4a$ such labels. For the other labels the profile is an interval of allowed gaps. It costs at most one unless there is an outgoing requirement, in which case it costs at most two. All such labels are in $S$ or among the $j$ other labels. Thus the total cost of changing the marking is bounded by
```math
2a\,(2a)!\,2^{2a}(2K)^k 2^{-k(k+1)/2}
 [2(2K+1)]^{4a} 2^{a+j}.
```
The fixed powers and factorial fit (43). Averaging the $`\lambda_S(f)`$ terms returns $`\lambda_S(W)`$, which is zero because this law is supported on total orders. The order of these operations matters. Individual records need not still contain a triangle.

If $a\gt K$, use (37) directly for an accepted record, costing at most $`K!2^K[2(K+1)]^{4K}2^{a+j}`$. Rejected records have absolute value at most one. This proves (43). No count of possible transcripts multiplies either bound.

## Random leaders and source deletion

Take $`K=\lceil L^2\rceil`$, $`m=\lfloor n/L^{100}\rfloor`$, $`k=\lfloor\log_2(m+1)\rfloor-1`$ for sufficiently large $n$. Put $p=m/n$. Then $k=L-O(\log L)$, $2K\lt m$ and $`4p B_K\le 1/8`$. Place $\mu$ on a uniform $m$-set of leaders beating a transitive tail in independent uniform order. Let $`Y_0`$ be this signed measure.

Fix any triangle refinement on $n$ labels. Choose a maximal matching of size $q$ in its comparison graph, with endpoint set $P$. Condition by cases on the exact set $S$ of endpoints in the block. It covers all internal comparisons. For a given $S$ the $j$ labels outside $P$ required to beat some member of $S$ must enter. This $j$ is exactly the outside count in (43) on surviving placements. A fixed choice of $S$ of size $a$ and these necessary inclusions costs at most $`p^{a+j}`$. At least $q-a$ disjoint matching pairs remain in the tail, giving a factor at most $`2^{a-q}`$ from the independent tail order. A surviving directed triangle must lie inside the block. These are the [matching and placement estimates](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`.

Multiply (43) by these factors and discard $`(2p)^j\le1`$. For $a\le K$ the coefficient of $`(2K)^k2^{-k(k+1)/2}`$ is bounded by
```math
2^{-q}\sum_{a=0}^{2q}\binom{2q}a (4p B_K)^a\le 1.
```
For $a\gt K$ use $`(4p)^a B_K^K\le (1/8)^a\le 2^{-K}(1/4)^a`$. The same binomial sum with $1/4$ instead of $`4p B_K`$ is at most one. Thus **every** triangle refinement has absolute response under $`Y_0`$ at most
```math
(2K)^k 2^{-k(k+1)/2}+2^{-K}.
\qquad (44)
```
All source stars have mass zero since their centers must be leaders and the full outgoing star there has the exact one-row law excluding rank zero. Delete all tournaments with sources. This leaves mass one by disjointness and kills every source refinement. The change on each triangle refinement is the sum of at most $n$ source intersections, themselves triangle refinements or empty. Hence the final peak is at most $n+1$ times (44), which is $`2^{-L^2/2+O(L\log L)}`$. Evaluating any identity on this single measure proves (40). Symmetrization is optional and cannot increase the peak.
