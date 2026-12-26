# Global real mass for the ordering principle

**Confirmed for the stated identity.** I checked (40) in [mass.md](https://github.com/amcnamara/research-complexity/blob/1364ef00983c603e3b6993c044db6d13605d8f88/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-local/mass.md) with (31)–(39) in [insertion.md](https://github.com/amcnamara/research-complexity/blob/1364ef00983c603e3b6993c044db6d13605d8f88/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-local/insertion.md) from `ge-order-local` at `1364ef00983c603e3b6993c044db6d13605d8f88`. The calculation below gives, for example,

```math
L=\log_2 n,\qquad n\ge 2^{65536},\qquad
\sum_W |c_W| \ \ge\ 2^{L^2/2-110 L\log_2 L}.
```

There is one Boolean comparison per unordered pair. Each column fixes every edge directed out from one vertex or all edges of a directed triangle. Any further comparisons are allowed. The same finite real list must sum against these indicators to one on every tournament. Contradictions vanish, repeating a literal has no effect and the triangle inequality permits merging duplicates. The proof covers signed coefficients at arbitrary precision, degree and support. It needs exact equality, the original variables and the entire cube.

The frozen record discloses material prior exposure. I reviewed the historical control and other ordering work in this run and knew the program and literature. I had no settled answer for this global leading term. The statement test and exposure preceded the default nine-file pin. This verdict covers only the two texts above and the lower bound. It excludes later revisions, other proofs, upper bounds and priority. I found no failed premise in the indicated argument.

## First attempt to break the estimate

A linear order admits just its top star. Reverse the edge between the first and third members of any consecutive triple. Every outside vertex sees the triple uniformly, so this creates precisely one cyclic triple. At the top it also removes the source. Each of the $n$ stars and $`2\binom n3`$ oriented cycles therefore has a private test point. A column meeting such a point can certify only that violation, and the absolute coefficient cost at the point is at least one. This gives $`n+2\binom n3`$. Moving the cycle down by even one place lets the source coexist with it. A refined star can pay on many of these tests. Adding the costs for all positions would double count.

I therefore tested a signed evaluation on individual refinements, including disconnected comparisons, overlapping violations and many tests among the leaves of a star. For seven labels the zero value of a star can become $`-29/512`$ after just three more tests. The proof must control **all** source intersections of each triangle refinement before deleting sources. The last section gives the data.

## Reconstruction of the rank argument

Take $`k\ge2`$, $`b_j=2^{k-j+1}`$ for $`0\le j\le k`$, and $`m\ge b_0-1`$. Ranks start at zero. In a permutation with $i$ marked labels the sorted ranks are equivalent to gap lengths $`g_0,\ldots,g_i`$ of total $`m-i`$. The weight is $`w_i(g)/m!`$. Labels within each of the marked and unmarked sets are exchangeable. For a specified order of centers, fix disjoint groups of sizes $`a_j\ge1`$, each including its center, who must beat the other members. Put $`u=m-\sum_j a_j\ge0`$. The unused labels are free.

To count this event, assign leaves from right to left. At center rank $`r_j`$ the available slots after it number $`m-1-r_j-\sum_{h\gt j}a_h`$, since the later groups are already placed. Choose $`a_j-1`$ of them. With impossible placements contributing zero the signed value is

```math
d_i(\mathbf a)=
\frac{u!\prod_j(a_j-1)!}{m!}
\sum_{r_1\lt\cdots\lt r_i} w_i(g(r))
\prod_{j=1}^i \binom{m-1-r_j-\sum_{h\gt j} a_h}{a_j-1}.
```

Equivalently a slot in gap $h$ takes a free label or a leaf of any group numbered at most $h$. This yields (31) by substituting $`z_h=y_0+\cdots+y_h`$ in $`P_i=\sum_g w_i(g)z^g`$ and extracting the coefficient of $`y_0^u\prod_j y_j^{a_j-1}`$ with the same factorial multiplier. Every monomial of degree $`m-i`$ occurs as a possible index. Inverting by $`y_0=z_0`$ and $`y_j=z_j-z_{j-1}`$ is unique. The initial empty marking has uniform law.

### What the insertion identity buys

Delete position $j$ and merge its group left or right, writing $`L_j,R_j`$. At the far left release the group as free labels. The missing right term at the far right is zero. For a previously constructed level $`i\le k`$, suppose (32) holds for sizes $`a_j\le b_i`$. Compare $`P_i`$ with the divided difference

```math
H=\frac{P_{i-1}(z_0,\ldots,\widehat z_{j-1},\ldots,z_i)
       -P_{i-1}(z_0,\ldots,\widehat z_j,\ldots,z_i)}
       {z_j-z_{j-1}} .
```

In the numerator after substitution, look at degree $`a_j`$ in $`y_j`$ and retain the other exponents. If the adjacent exponent was $t$ before the merge, the old coefficient has factorial $`(t+a_j)!`$ in its denominator. Expansion multiplies by $`\binom{t+a_j}{a_j}`$. Restoring the current factorials gives $`t!(a_j-1)!\binom{t+a_j}{a_j}/(t+a_j)!=1/a_j`$. This also works for $`t=u`$ at the left. At the right end the second polynomial lacks $`y_i`$. Constant terms cancel. Division by $`y_j`$ and (32) now match all powers below $`b_i`$. Thus $`P_i-H`$ is divisible by $`(z_j-z_{j-1})^{b_i}`$.

Fix the remaining marked ranks. An old gap of length $g$ splits around the new mark into lengths $h$ and $`g-1-h`$. In $H$ each split inherits exactly the old weight by the difference of powers formula. Set $`z_{j-1}=z_j+t`$ and read the coefficients below degree $`b_i`$ in $t$, fixing the other exponents. Homogeneity fixes the combined gap length. For each $`s\lt b_i`$ this gives

```math
\sum_{h=0}^{g-1} (w_i(h)-w_{i-1})\binom{h}{s}=0 .
```

Here the other ranks and gap are implicit. These binomial polynomials span all polynomials of degree below $`b_i`$. An empty gap contributes zero. In particular a new mark can be forgotten in sums with such a polynomial multiplicity.

### Why the definition is consistent at all levels

At level $i$ use any proper subset $X$ of positions with $`d=|X|\lt k`$ and $`R(X)=\sum_{j\notin X}a_j\le b_{d+1}`$. Evaluate the entire ordered event using only the centers in $X$ as marks, giving $`D^X`$. Use zero if there is no eligible choice. Induct on $i$, assuming choice independence at all earlier levels and (32) through the earlier levels up to $k$.

* For $`j\notin X`$ all members of group $j$ are unmarked. With the remaining order and stars fixed, place the whole group after the predecessor and subtract the event that it lies wholly after the successor. The two boundary conventions above give the same description at the ends. Among the group members exactly one is first. Permuting their names preserves each summand's weight, so the part with the designated center first is exactly $`1/a_j`$ of the difference, even for signed sums. Either merge can only reduce or preserve the size outside the surviving marks. The remaining choice is eligible or already marks all centers. Hence
```math
a_j D^X=d_{i-1}(L_j\mathbf a)-d_{i-1}(R_j\mathbf a).
```

* Suppose $`j\in X`$ and $`R(X)+a_j\le b_d`$. Retain the ranks of the other $`d-1`$ marks. Assign every other label to a gap of these retained marks. This fixes their own leaf requirements. Only group $j$ and the groups outside $X$ require further relative orders. Fix compatible orders of the participating labels in each gap. If the gap of the designated center has length $g$ with $r$ participating labels before and $s$ after it, its multiplicity at offset $h$ is
```math
\binom{h}{r}\binom{g-1-h}{s}(g-1-r-s)!
```
times factors independent of $h$. Its degree is at most $`r+s\le R(X)+a_j-1\lt b_d`$. Summing with the insertion identity at level $`d\lt i`$ proves $`D^X=D^{X\setminus\{j\}}`$. The new choice is eligible since the outside size is at most $`b_d`$.

For any two choices, take $`|X|\le |Y|`$ and any $j$ omitted by $Y$. Its size is at most $`b_{|Y|+1}\le b_{d+1}`$. Either $X$ also omits it or the second step applies since $`2b_{d+1}=b_d`$. Both values therefore equal the same merged difference divided by $`a_j`$. This proves independence without a recursion at the current level. For $`i\le k`$ and $`a_j\le b_i`$, all positions except $j$ form an eligible choice. This proves (32) and completes the induction. The constant polynomial in the gap test also recovers unit mass through level $k$. No later level needs that normalization.

Three quantitative consequences matter.

1. Any eligible choice has an omitted position. Apply the merge formula there and use induction. Since the remaining sizes never decrease, $`|d_i|\le 2^i/\prod_j a_j`$. This holds for zero entries too.
2. The earliest marked rank for $`i\ge1`$ is at least $`b_{\min(i,k)}-1`$ on the support. For the empty eligible choice $`u\ge m-b_1\ge b_1-1`$. Otherwise the earliest center of the eligible marking has at least $`b_d-1`$ predecessors by induction. Only free labels and groups outside $X$ can supply them. This forces $`u\ge b_d-1-R(X)\ge b_{d+1}-1`$. Inverting the substitution preserves divisibility by the required power of $`z_0`$. Rank zero is excluded.
3. For a unit group $`a_j=1`$ the error $`e_i=d_i-d_{i-1}(L_j\mathbf a)+d_{i-1}(R_j\mathbf a)`$ vanishes if any choice is eligible, by the same omission or forgetting step. Otherwise $`i\gt k`$. Sort the sizes as $`x_1\ge\cdots\ge x_i`$. For every $`0\le r\lt k`$ marking the largest $r$ fails, so $`i x_{r+1}\ge\sum_{h=r+1}^i x_h\gt 2^{k-r}`$. Multiplication charges all $k$ scales. A unit deletion with either merge preserves or increases the product, including at the free boundary. Since $`d_i=0`$ in this case, the two earlier terms give
```math
i^k\prod_j a_j\ge 2^{k(k+1)/2},\qquad
|e_i|\le \frac{2^i}{\prod_j a_j}\le 2^i i^k 2^{-k(k+1)/2}.
```

This is the origin of the leading coefficient. The next step sums errors for successive changes of marking. It uses the product estimate once per summand.

## The common functional

Write $`\lambda_A`$ for the signed order law marking $A$. A set covers an observation if it meets every tested pair. Fix the order of $`i-1`$ marks in $A$ covering a product $f$ of signs and literals. Comparisons within $A$ give a fixed factor of magnitude at most one. For each outside label $x$ the remaining factors involving $x$ give a function $`u_x`$ of its gap. Expand $u$ into its initial value and jumps on successive gaps. The absolute coefficient sum is $`N(u)=|u_0|+\sum_{h=1}^{i-1}|u_h-u_{h-1}|`$. A step at $`r\gt0`$ assigns a leaf to center $r$, and step zero leaves it free.

For one new mark $`z\notin A`$ assigned step $r$, insert a unit center at positions $`j=r+1,\ldots,i`$. All other steps still refer to the same original centers. There is no comparison of $z$ to an outside label because $A$ covers $f$. The first left merge assigns $z$ precisely as before, even when $`r=0`$. The right merge at each position equals the next left merge, and the last right value vanishes. Thus at most $i$ insertion errors survive for each choice of steps. Including the $`(i-1)!`$ mark orders gives (41),

```math
|(\lambda_{A\cup\{z\}}-\lambda_A)(f)|
\le i!\,2^i i^k 2^{-k(k+1)/2}
\max_{\text{orders of }A}\prod_{x\notin A}N(u_x).
```

For exact agreement let $`|C|=c\lt k`$, $`R\cap C=\varnothing`$, $`|R|\le b_{c+1}`$ and $`D\subseteq R`$. Fix the order of $`C\cup D`$, gaps of $`R\setminus D`$ in it and gaps of all other outside labels relative to $C$ alone. Ordering the members of $`R\setminus D`$ in each gap splits the total signed sum equally by permutation symmetry. This statement holds even when that sum vanishes. These data determine the rows of $C$ and all internal comparisons of $R$. Expand the gap indicators in steps. Outside $`C\cup R`$ all noninitial jumps occur at $C$. The total size assigned to positions of $D$, including the centers, is therefore at most $`|R|`$. If $D$ is nonempty, marking just $C$ is eligible. Equality with the law marking $`C\cup D`$ follows term by term. Empty $D$ gives equality directly.

In particular for two covers of size at most $k$, use their intersection as $C$ and their symmetric difference as $R$. All edges avoiding $C$ lie in $R$, and $`2(k-c)\le2^{k-c}=b_{c+1}`$ when $`c\lt k`$. If $`c=k`$ the covers coincide.

### One rule for every sign product

Fix $`k\le K`$ with $`2K\lt m`$. Products of comparison signs form an orthogonal basis on the independent cube. For a set $F$ of pairs, use the moment of its sign product under the law marking a deterministically selected minimum cover when the cover size is at most $K$. Otherwise use the uniform order law. This defines a single real signed measure $`\mu`$. The empty moment is one. Every observation on $k$ or fewer rows has its marked-law value by the exact agreement just proved. In particular each bare star is zero.

The choice needs to work with partially read inclusion bits. I checked it on the entire pair universe with fixed pair order and fixed ties.

1. Ask about pairs with both ends free in a greedy matching. More than $K$ matches certifies rejection. Otherwise their endpoints $H$ cover all positives and all unread edges, since an edge with both ends still free was asked and answered negatively. Read the internal edges of $H$.
2. Keep a matching from collected outside vertices $U$ into $H$ and read all internal pairs of $`H\cup U`$. Starting at unmatched vertices of $H$, follow positive edges to collected labels and then their matched edges back to $H$. Search unread pairs from reached vertices of $H$ to uncollected vertices. A positive answer extends the matching by reversing a simple alternating path from a free root. It collects one new vertex, so the loop is finite.
3. At termination all unread edges meet the unreached part $B$ of $H$. Each member of $B$ has a distinct matched partner. Such a partner has no positive neighbor outside $B$, by closure and independence of vertices outside $H$. Replace a cover's choices on these matched pairs by $B$. Every pair required a choice and the only removed vertices have all neighbors in $B$. A minimum cover of known positives containing $B$ therefore exists within $`H\cup U`$. Select it deterministically. It covers every completion, and each completion contains the known positives, so its size remains minimum. Reject if this size exceeds $K$.

On early rejection the positives touch $`2(K+1)\le4K`$ labels. Otherwise they touch at most $`2|H|\le4K`$. If the input has a cover of size $`a\le K`$, no rejection is possible and the bound becomes $`4a`$.

### Bound on every triangle refinement

Let $S$ cover the fixed comparisons of a block column $W$ containing a directed triangle. Set $`a=|S|`$ and let $j$ count outside labels required to beat a member of $S$. For each fixed pair include its sign facing the specified direction with probability one half, independently. Averaging gives the literal, and off the column the inclusion bits are fixed at zero. Sign reversals only change scalar signs. Run the common rule on these bits. Determinism means that a transcript fixes exactly the queried answers and leaves all unread column bits independent. The law selected on the transcript is the same for all completions. Averaging unread signs under it restores the unread literals. Call the product of these literals and the queried positive signs $f$.

For $`a\le K`$ each transcript accepts with a cover $D$ of size at most $a$. Both $D$ and $S$ cover $f$. Compare the two marked values through their union, adding at most $`2a`$ marks in total. On each path the earlier set still covers $f$, so (41) applies with $`i\le2a`$. At most $`4a`$ outside labels touch a sign, each with $`N\le1+2(i-1)\le2(2K+1)`$. For a label touching only literals its allowed gaps form an interval. Without an outgoing requirement this is a suffix, costing at most one. An interval with an outgoing requirement costs at most two, and its label lies in $S$ or among the $j$ labels counted above. Hence, with

```math
B=(32(K+1))^{20},\qquad E=(2K)^k 2^{-k(k+1)/2},
```

the comparison costs at most

```math
2a(2a)!\,2^{2a}[2(2K+1)]^{4a} 2^{a+j} E
\le 2^{a+j} B^a E.
```

Indeed the factorial is at most $`(2K)^{2a}`$, the prefactor $`2a\le(2K)^a`$ and the bracket at most $`4(K+1)`$. Average the differences. The reference law marking $S$ is fixed, so its average is exactly $`\lambda_S(W)=0`$ by transitivity. A transcript alone can have lost the triangle. There is no factor for the number of transcripts.

For $`a\gt K`$, an accepted record has at most $K$ marks and at most $`4K`$ touched vertices. Apply the ordered event bound directly to the step expansion, including the empty marking. The cost is at most $`K!2^K[2(K+1)]^{4K}2^{a+j}\le B^K2^{a+j}`$. A rejected record has absolute value at most one by uniform averaging. This verifies both branches of (43).

## From a block to the inequality

On a uniformly sampled set of $m$ leaders put the block law with a fixed relabeling, direct every crossing pair out of the block and use an independent uniform tail order. Write $`p=m/n`$ and assume $`4pB\le1/8`$. Fix any triangle refinement. Take a maximal matching of size $q$ in its comparison graph, with endpoint set $P$. The endpoints cover every fixed edge. Partition placements by the exact leader subset $`S\subseteq P`$ among endpoints, with $`a=|S|`$.

* A triangle crossing the cut is impossible since every crossing edge points the same way across it. A triangle entirely in the tail is impossible by transitivity. Every surviving placement therefore has a block triangle. All internal tests are covered by $S$.
* Every label outside $P$ required to beat a member of $S$ must enter the block. These are exactly the $j$ labels counted by (43) on a surviving placement. A required incoming edge to $S$ from $`P\setminus S`$ makes that placement impossible. The **joint** probability of the specified endpoint event and these mandatory entries is at most $`p^{a+j}`$. Drop exclusions and multiply $`(m-h)/(n-h)\le p`$ for the successive required entries, taking zero if they exceed capacity.
* At least $`q-a`$ disjoint matching pairs lie in the tail. Conditional on a placement, exchanging the ranks within each of these pairs gives equiprobable orientations. Their cost is at most $`2^{a-q}`$, valid also for $`a\gt q`$. Dropping other tail tests increases this probability. The signed block is bounded separately at each placement with its full internal tests.

Consequently the absolute contribution for one exact $S$ is bounded by

```math
2^{-q}(2p)^j
\begin{cases}
(4pB)^a E & a\le K,\\[0pt]
(4p)^a B^K & a\gt K.
\end{cases}
```

Since $`B\ge1`$, the second power is at most $`8^{-a}\le 4^{-a}2^{-K}`$. Both branches fit $`2^{-q}4^{-a}(E+2^{-K})`$. Summing over subsets costs $`2^{-q}(1+1/4)^{2q}=(25/32)^q\le1`$. This proves (44) simultaneously for every triangle refinement, including those with several witnesses.

The resulting signed law has mass one. A source must be in the block and its bare star there has value zero by the single marked row and rank exclusion. Since sources are unique when present, deleting all tournaments with sources leaves mass one. It kills every source refinement, however many extra comparisons it fixes. Intersecting a triangle refinement with any one source gives another triangle refinement or the empty set. Hence every surviving column value is bounded in absolute value by $`(n+1)(E+2^{-K})`$. Evaluating the original pointwise identity now forces

```math
1\le (n+1)(E+2^{-K})\sum_W |c_W|.
```

### Rounding and an explicit margin

Put $`\ell=\log_2 L`$ and take $`L\ge65536`$. Then $`L\ge 200\ell+4`$ by monotonicity of the difference on this interval. Use

```math
K=\lceil L^2\rceil,\qquad m=\lfloor n/L^{100}\rfloor,\qquad
k=\lfloor\log_2(m+1)\rfloor-1 .
```

Here $`m\ge 2^{L-100\ell-1}\gt 4L^2`$, $`K+1\le2L^2`$ and $`L-100\ell-2\le k\le L`$. Thus $`2\le k\le K`$, $`2K\lt m`$ and $`2^{k+1}\le m+1`$. Also $`B\le2^{120} L^{40}`$ and $`4pB\le2^{122}L^{-60}\le1/8`$. We have

```math
\begin{aligned}
\log_2 E &\le -L^2/2+(100\ell+2)L+(2+2\ell)L,\\[0pt]
-K &\le -L^2,\\[0pt]
\log_2\big((n+1)(E+2^{-K})\big)
&\le -L^2/2+(102\ell+5)L+2
\le -L^2/2+110L\ell .
\end{aligned}
```

This retains all scales. The large starting value is a sufficient threshold and has no optimality claim.

## Independent checks and limits

The Python checks use integers and exact fractions. They exercise the finite construction at small sizes where the asymptotic choice of parameters would be inapplicable.

* [ranks.py](ranks.py) constructs the ordered values by the slot count above for every eligible subset, then inverts the change of variables by a binomial expansion. It checks the earlier-law recurrence only after construction. At $`(m,k)=(7,2),(8,2),(15,3)`$ it examined respectively 127, 255 and 32,767 nonempty tuples. Forward evaluation after inversion checks every tuple at the first two sizes and all tuples through three marks at the last. The last case has 391 ties between eligible choices and 758 gap moment checks. Among 131,072 unit positions it finds 538 genuine errors beyond the exact range. At seven labels the first position of $`(1,2,2)`$ has error $`-1/8`$, and the ordinary rank weights run from $`-630`$ to $455$. Treating these weights as probabilities would fail.
* [expose.py](expose.py) takes all $`2^{15}`$ graphs on six vertices at each of $`K=1,2,3`$. It compares with the truth table of vertex subsets, checks the touched vertices, tests coverage of every unread edge on acceptance and counts all completions per observed record. The numbers of distinct records are 276, 17,914 and 31,787. The last case tests the exposure rule alone, including a threshold above the range needed for insertion.
* [responses.py](responses.py) enumerates the private tests for three through seven labels. It compares a full Walsh transform on the specified pairs with a separate sum over compatible order projections for each transcript at $`m=7,k=2`$, $`K=2,3`$. For $`K=3`$ the star at label $6$ augmented by $`0\to1,2\to3,4\to5`$ has value $`-29/512`$. The cycle $`0\to1\to2\to0`$ with $`3\to4,6\to5`$ has value $`-7/32`$. Only $3$ and $6$ can be sources, with intersection values $`61/3072`$ and $`-209/3072`$. The value after deletion is $`-131/768`$. This checks both signs of the correction.
* [leaders.py](leaders.py) uses each of 330 leader sets of size seven among eleven labels and all maximal matchings of four tested graphs, 47 matchings counting the graphs separately. Crossings, mandatory entries and actual tail orders are checked. For the same cycle with $`3\to4,5\to6,7\to0`$, take the matching on $`\{0,1\},\{3,4\},\{5,6\}`$. Given exactly $`\{0,1\}`$ among the six endpoints, both $2$ and $7$ enter with probability one, exceeding $`(7/11)^2`$. This would invalidate charging an additional independent probability after conditioning. The joint bound above survives.

Lean 4.19.0 verified 19 declarations. All listed axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`.

| File | Verified implication |
|---|---|
| [Choice.lean](Choice.lean) | Given the omitted group and forgetting identities, every eligible choice agrees. A unit size is exact for any eligible choice, and an omission exists throughout the stated exact width. |
| [Scales.lean](Scales.lean) | All sorted tail failures and the merged estimate imply the triangular exponent and the resulting error bound. |
| [Restore.lean](Restore.lean) | Summing the unread signs under a fixed signed law restores literals. Averaging differences with a cancelling reference incurs no transcript factor. |
| [Placement.lean](Placement.lean) | Given the two bounds per endpoint subset, the small placement cost absorbs the large-cover branch and the full powerset sum. |
| [Delete.lean](Delete.lean) | With a unique optional source, zero bare masses and bounds on all triangle refinements and intersections, deletion preserves normalization, kills star refinements and implies the real mass inequality. |

The rank coordinates, divisibility, actual permutation symmetries and forgetting multiplicities, validity of the common exposure, comparison profiles, per-subset placement estimates and final logarithmic arithmetic remain hand arguments. The finite tests do not establish these implications for all sizes. The most useful further formal check would be the passage from the divided difference to forgetting a marked rank with prescribed leaf placements.

### Literature and decision

[Potechin and Zhang, ICALP 2024, Definitions 5–9 and Remark 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) price the multipliers in the two literal polarities. [Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) gives exactly the full stars and the two orientations of each triangle. Expanding their multipliers and reducing on the cube cannot raise cost, so the audited estimate supplies a superpolynomial lower bound of the kind asked for in [§4, question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13). The [long version, Lemma 6 and the discussion on pages 14–15](https://arxiv.org/pdf/2205.03577#page=14) treats the restriction to instances without a minimum and reports full cost 52 at six labels against 58 for the explicit construction. Those finite data do not predict the leading term.

I checked the shared search for ordering, tournament and total coefficient terminology, the academic index and external results. The semantic query reported stale vectors in several shards. The S2AG CS snapshot of 2026-11-10 limits citing coverage to CS pairs from 2020 onward. The Crossref to arXiv snapshot is dated 2026-07, with arXiv metadata through 2026-12-25. For `arxiv:2205.03577` the graph returned one citing record and 27 references in S2AG. The ICALP DOI did not resolve to a corpus ID there. I checked the conference text and long version directly. Priority remains open.

For the ordering obligation the signed construction survives all weakenings at the stated leading exponent. The next verification decision concerns the hand argument on ranks. A discrepancy in the coefficient normalization, the gap multiplicity or the fixed cover rule would warrant reopening this check. No broader comparison is certified here.

## Replay from the repository root

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen
for script in ranks expose responses leaders
do
  python3 -B "$d/$script.py"
done
node graph/github_math.cjs "$d/review.md"
root="$PWD"
work="$root/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for name in Choice Scales Restore Placement Delete
do
  lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
done
```
