# Which register payments must be distinct?

**Independent CHECK of the [historical register claim](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6`.** The link to `pr-register` assigns this [faces](../../../../../../OBLIGATIONS.md) review. Its scope is the [two opening questions](../../../../SPRINT.md#statement-for-check) only. It gives no verdict on subsequent work by that ticket.

* **Distinct sources confirmed.** Every path allows $`tm`$ distinct positive inequalities, one retained at each payload step. With probability at least $`1-tb\,2^{-d/64}`$ one can choose them so the second conclusion holds on the same path.
* **Simultaneous payments confirmed.** Fix the path and these sources. One can fix one disjoint family of switches per source, including its witnesses, before **any** split. For every simultaneous legal split, each source has more than $`k=\lfloor d/(64\log_2(2s+2))\rfloor`$ distinct negative recipients getting more than $`2^{d/32}`$ each in total from it, for all sufficiently large $n$ and $`s=a+b\le n^c`$ with fixed $c$. Recipient identities may depend on the split and may repeat across sources.

Since $`tm=\Theta(n^2/\log n)`$ and $`k+1=\Omega(n/\log n)`$, the number of distinct ordered pairs is at least $`tm(k+1)`$, hence $`\Omega(n^3/\log^2 n)`$. There is no bound here on how many sources share a negative inequality. The [reviewed unrestricted bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) stays at $`\Omega(D\log D)`$ for $`D=n(n+1)/2`$.

**Independence.** No prior exposure to these claims or their proof beyond the masked statement and required instructions. I knew LP duality and unique disjointness. I froze a test for reuse on a later column and for concentration on a small set of recipients, including interleaved orders and changes of leaf. After the freeze I recorded the dyadic counting approach before opening either source proof. The one-bit moment and support coloring also occur in the historical argument. The proof below uses unweighted cells, dyadic prefixes and a separate block of masks for each switch. It requires neither the two-hit rank test nor the weighted interval lemma.

## 1. What one path gives

Take the nonempty polytope $Q$ and affine real lifts of $Q$ and $`R=Q+C_n`$ with $a$ and $b$ physical inequalities. Here $`C_n`$ is the hull of binary words displayed by bits and distinct pair products. Allow free equations, unbounded fibers and arbitrary real coefficients. Fix all node prices and their optimal multiplier vectors, terminal negative optimizers and lifted columns as in the question. A column is fixed across prices. Conclusions hold separately for every such choice, including after redesign within the size premise.

Use $`d=2\lfloor n/6\rfloor`$, $`m=\lfloor n/3\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$ and $`t=\lfloor n/(3r)\rfloor`$. Then $`d+m+tr\le n`$ and $`2^r-1\ge d`$. At stage $h$ with mask $A$, write $`S=1+\sum_{i\in A}x_i-u_h`$. On a word, the payload and closing losses are

```math
 F_j=(S-y_j)(S-y_j-1)/2,\qquad G=(S-1)^2.
```

They are nonnegative for all integer $S$, including negative values, and affine on the display after reducing bit squares. At $`u_h=\sum_{i\in A}x_i`$ they vanish for every payload, and $G$ forces this equality. The registers can therefore be filled successively without fixing data, payload or future registers. There is a common zero through every node.

At each step adding a sufficiently large positive multiple of the preceding price makes the new winners exactly the minimizers of the new reading on the preceding winning face. Compare the finite vertex lists of the three projected polytopes, taking the largest required scale. No bound on lifted fibers is used. The cumulative target gap sums the scaled losses because of the common zero, with unit coefficient on the newest one. Every terminal $q$ wins along its branch.

At price $w$ let $`H_w(p),d_w(q)`$ denote target and negative gaps above minimum. Write $`f_i,z_\ell`$ for the fixed positive and negative slacks over $`q+p,q`$ respectively. Additivity of the minimum and the optimal dual identities give

```math
 \sum_i\lambda_{wi} f_i=H_w(p)+d_w(q),\qquad
 \sum_\ell\beta_{w\ell}z_\ell=d_w(q).                              \qquad (1)
```

Indeed, subtract the attained dual value from the primal linear objective at any feasible preimage. Equation residuals and affine constants cancel. The projections are nonempty and the objective values bounded, so finite-dimensional LP duality applies. All summands in (1) are nonnegative.

Set $`x=\mathbf1_B`$, fill earlier registers from this $B$ and their path masks, take current register one, later registers and spare bits zero, and $`y=e_j`$. Now $`S=|A\cap B|`$. Disjointness makes the previous losses zero and the current loss one. With the terminal optimizer the positive payments sum to one. In particular $`b\ge1`$ and there is a payment at least $`1/(2b)`$. A single hit makes **all** payload losses zero, including when the paying substep changes.

For any two payload steps in order on a path, read the earlier price on the later disjoint probe and its own terminal optimizer. Both gaps are zero. Any multiplier positive at the earlier price forces its row slack to vanish at this later column. A row retained later has positive slack there. Thus the selected payers are distinct. At one prefix and mask this also proves uniqueness of the paying substep for a physical row **across all descendant leaves**, since the earlier price and multipliers are common. This is the only uniqueness needed to order the siblings.

## 2. A one-direction count from scratch

Give each of the $`3^d`$ disjoint pairs $`(A,B)`$ equal mass under $`\mu`$. The marginal $`\nu`$ on each side has independent bits of probability $`1/3`$. In an ordered list of distinct masks mark disjoint cells. Suppose no earlier marked row meets the column of a later mark in exactly one index. I obtain

```math
 \mu(\text{marks})\le(d+1)\epsilon,\qquad \epsilon=(2/3)^{d/5}.      \qquad (2)
```

Reverse hits are allowed. For one bit, placing the empty mask first allows all three disjoint cells. Applying the ordinary two-sided count to the whole list would already fail.

**Rectangle inputs.** For a rectangle $`E\times F`$ put $`p=\nu(E), q=\nu(F), x=\mu(E\times F)`$. If the rectangle has no single hit, $`x\le(2/3)^d`$. This is the valid-set bound in [Kaibel and Weltge, v6, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3). To check it, group disjoint pairs by their last bits. Project the $`10`$ pairs together with any $`00`$ pair lacking a $`10`$ copy. Separately project $`01`$ with those $`00`$ lacking a $`01`$ copy. Each projection is injective on its list and preserves the absence of single hits across the list. Both copies of the same $`00`$ pair would themselves give a single hit. The two lists thus cover everything, proving the count $`2^d`$ inductively from one in dimension zero.

For every rectangle, $`x^4\le p^3q^2`$. Here is a direct slice induction. Let $`p_0,p_1`$ be the two marginal masses of the first-side slices in one coordinate, and $`u^2,v^2`$ the second-side masses with $`u,v\ge0`$. The three disjoint bit pairs and the induction hypothesis give

```math
 x\le\frac{2}{3}p_0^{3/4}\frac{u+v}{2}+\frac{1}{3}p_1^{3/4}u
 \le p^{3/4}\left(\frac{2((u+v)/2)^4+u^4}{3}\right)^{1/4}.
```

The second step is Hölder. The expression under the fourth root is at most $`q^2=((2u^2+v^2)/3)^2`$ since the difference is $`(u-v)^2(5u^2-2uv+5v^2)/72`$. Dimension zero is immediate.

**Dyadic step.** Remove unmarked rows, number the rest from zero, and cut each column just before its first hit, or at the list length if it has none. All marks lie strictly before the cutoff in their column. Decompose each allowed prefix into aligned dyadic intervals according to the binary expansion of its length, at most one per size. For each interval group the columns using that interval. Within one size the distinct intervals are disjoint, and so are the column groups. Each resulting rectangle is free of hits. Multiplying the two bounds and using weighted AM–GM gives

```math
 x^5\le\epsilon^5 p^3 q^2,\qquad x\le\epsilon(3p+2q)/5.
```

Thus each size costs at most $`\epsilon`$ by summing both marginals. There are at most $`d+1`$ sizes, proving (2). The same proof works for a subsequence of a single color. A block with at most $`2^k`$ colors and no same-color switch has marked mass at most $`2^k(d+1)\epsilon`$.

## 3. Selecting the same rows and excluding every small recipient set

**Keep actual witnesses.** Put $`\tau=2^{-d/64}`$. Work from the leaves up. At a prefix each mask still has an admitted continuation by induction. For each physical positive row $i$, mark a disjoint cell $`(A,B)`$ if some admitted descendant and some payload substep give a retained payment there on $i$. Count a cell at most once for this row. Preserve its witnessing column. If a row has marked mass strictly between zero and $`\tau`$, delete all its marked cells from **every** row. Repeat with the original weights. The selected row disappears permanently, so the union of deletions has mass at most $`b\tau`$.

Keep every mask with at least one undeleted disjoint cell. Discarded masks have marginal probability at most $`b\tau`$ since all their disjoint cells were deleted. There is a remaining child for all sufficiently large $n$. The chosen cell under a kept mask works for all payload steps and every admitted continuation, since deletions removed whole cells. All retained payers there have marked mass at least $`\tau`$ among the surviving siblings. With independent fresh masks at each stage, the probability of following kept masks through $t$ stages is at least $`(1-b\tau)^t\ge1-tb\tau=1-2^{-\Omega(n)}`$. This uses the conditional bound at each visited prefix, with no sum over the number of prefixes.

Choose such a path. At each stage choose one remaining cell and use the selected path's own terminal column for each payload probe. Section 1 gives $`tm`$ different payers. Fix one of these rows $i$ at its prefix, and order the masks with its remaining marks by decreasing multiplier at their unique paying substeps. Any resolution of ties works. This order is a subsequence of the given row order, so disjoint intervals here stay disjoint in that order.

**Exclude a set.** For a set $U$ of at most $k$ negative indices color each mask by the support of its negative multiplier vector restricted to $U$. Suppose a same-color switch goes from $u$ to $v$. Use the retained end column at $v$ with point $`q_v+p_v`$ and single hit at $u$. The end leaf need not be the chosen path. At the start price all earlier registers agree with the shared prefix on the end data. The single hit clears every payload reading up to the start substep. Consequently (1) on these very columns gives

```math
 \frac1{2b}\le P=\lambda_{vi}f_i
 \le\lambda_{ui} f_i\le d_{w_u}(q_v)
 =\sum_\ell\beta_{u\ell}z_\ell(q_v),\qquad
 \sum_\ell\beta_{v\ell}z_\ell(q_v)=0.                              \qquad (3)
```

Here the price subscripts use the respective paying substeps. The start has its own retained occurrence. The demand $P$ can be split, for example proportionally to the terms in the first sum. For $`\ell\in U`$ a positive start multiplier implies a positive end multiplier, forcing zero slack in the second sum. Hence every legal split gives **zero** to all of $U$ on this switch.

**Choose intervals before any split.** Set

```math
 N=\sum_{j=0}^{\min(a,k)}\binom aj\le (s+1)^k\le2^{d/64},
 \qquad M=\lceil2^{3d/64}\rceil,\qquad \theta=\frac{\tau}{2NM}.
```

A sorted list padded with blanks encodes each $U$. Reserve $M$ consecutive blocks for each of the $N$ sets. Make each block by taking whole masks up to the first time its marked mass reaches $`\theta`$. The following inequalities hold for all sufficiently large $d$.

```math
 \theta\ge 2^{-2-5d/64},\qquad
 (2/3)^d\lt\theta,\qquad 2^k(d+1)\epsilon\lt\theta.
```

Indeed $`k\le d/64`$ and $`\log_2(3/2)/5\gt6/64`$. No mask weighs more than $`(2/3)^d`$. Each finished block therefore uses less than $`2\theta`$ of the available mass, which is at least $`2NM\theta`$ overall. All blocks can be filled. By (2), every block has a same-color switch for its assigned set. Fix one such switch and its witnesses in each block. Their half-open intervals are disjoint, even in endpoints. This uses just the retention threshold, with no maximization over intervals.

For **every** split, outside **each** $U$ the resulting total is at least

```math
 \frac{M}{2b}\gt a\,2^{d/32}.
```

The strict inequality uses $`2^{d/64}\gt 2ab`$ eventually. Take $U$ to be all recipients whose total from this source exceeds $`2^{d/32}`$. If $`|U|\le k`$, the other recipients together get at most $`a\,2^{d/32}`$, contradicting the lower bound for this $U$. It also rules out $`a\le k`$ under the size premise. The same reasoning works on all selected lists together, since they use the fixed lifts and apply to every split. No optimizer is changed to suit a start price.

## 4. Relation to the pinned proof

The pin uses the [ordered estimate, (1) and (5)](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md) at the same revision in its §4, equation (6). I checked those steps separately.

* The predecessor groups marked rows to marginal mass $`1/L`$ with $`L=\lfloor(3/2)^{4d/5}\rfloor`$, assigning each column to its last marked group. Earlier groups against that column group have no hits. At most $L$ such rectangles contribute $`L(2/3)^d`$. The largest group mass is at most $`2/L`$. The fourth-moment bound and Cauchy–Schwarz on the diagonal give at most $`(2/L)^{1/4}`$ more. Together these give the stated $`3\epsilon`$.
* For the [interval argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-load/histories.md), let $`D_v`$ be the best total through $v$ with one optional initial artificial interval of weight at most one to ensure $`D_v\ge P`$ for every end payment $P$ there. For a same-color hit from $u$, appending $`(u,v]`$ gives $`D_u\le D_v-P`$. Thus at levels in $`(D_v-P,D_v]`$ that earlier row cannot also be marked. Integrating the ordered bound by color over a length at most one plus the real packing optimum gives precisely the pin's mean bound. Its $`N`$ blocks have mean at least $`2^{-1-d/32}`$ each. The inequality $`\log_2(3/2)/5\gt5/64`$ suffices for its (7).
* My proof uses the weaker prefactor in (2) and a separate block for every switch. It drops the preliminary two-hit deletion in §3 of the pin. No two-hit rank, common optimizer across siblings, or compatibility of off-diagonal losses across stages is claimed. If $Q$ is a point, (3) forbids any switch, so the polynomial-size premise must fail for large $n$. Common additions or replacements preserving that premise face the same proof afresh.

Correctness and attribution are separate. The symmetric rectangle bound is prior work. The [v6 correction notice](https://arxiv.org/abs/1307.3543v6) concerns the journal version's Lemma 2, which the argument here does not use. I checked v6 dated 25 February 2016, the program index, local lexical and semantic results, and academic references and citations under `arxiv:1307.3543` and `doi:10.1007/s00454-014-9655-9`. The local history index flagged staleness. Coverage included the CS snapshot of 10 November 2026, July 2026 Crossref links, arXiv updates through 29 December and a 30 December OpenAlex citation update. Edition and citation coverage is incomplete. No priority determination follows.

## 5. A control for the order of choices

The identities of large recipients can change even with fixed multipliers and a fixed switch family. Here is a finite check of that distinction on genuine lifts. It makes no asymptotic counterclaim.

Take $`n=12`$ so $`(d,m,r,t)=(4,4,3,1)`$. In the four data singleton coordinates, put $`Q=\{\sum_{i=0}^2 z_i g_i:0\le z_i\le1\}`$ with all other coordinates zero, where

```math
 g_0=(0,-1,1,1),\quad g_1=(1,0,-1,0),\quad g_2=(1,0,0,-1).
```

Use tags $`T_0=\varnothing,T_1=\{3\},T_2=\{4\}`$. In consecutive pairs take start masks $`\{1\}\cup T_i`$ at $`F_1`$ and end masks $`\{2\}\cup T_i`$ at $`7F_1+F_2`$. On the box the start slopes are one except for zero at $i$. The end slopes are $`-8`$ at $i$ and zero elsewhere. Use the all-zero box vertex at every start and all-one vertex at every end. These remain optimal through closing because the data singleton coefficients of each reading, including $G$, equal the mask. Use the ordinary box bound multipliers from the slopes.

For $R$ take simplex weights on all box-vertex and word pairs, projecting to their translated sums. Distinguish two generators with register one and spare bit zero. Use the start vertex with $`B=\{2\},y=e_1`$ and the end vertex with $`B=\{1\},y=e_2`$. Add one scalar $v$ between zero and the sum of these two coordinates. Fix its unit simplex column with $`v=1`$ at each distinguished generator. This gives $`a=6,b=8\cdot2^{12}+2`$. It maps onto exactly $R$, as the sum of two finite convex hulls is the hull of all pair sums.

At each of the six prices place multiplier one on both new bounds. Their combined slack is exactly the sum of the two distinguished coordinates. Each distinguished generator has gap at least one there. The residual gap on each generator supplies its nonnegative simplex multiplier. Other prices can use the simplex gaps alone. The lower bound on $v$ pays one on its own probe at each chosen price. Break the six ties in the indicated order. Each end probe has a single hit at its start, and the three switches are disjoint.

Each demand is one. At the end vertex the available negative terms for switch $i$ are one on each of the two lower bounds other than $i$, zero elsewhere. Every singleton has a switch with matching support on that index. Whatever the split, more than one recipient gets above $`1/7`$ since even outside any singleton at least one unit is forced. Yet any one lower bound can be avoided by directing each demand to another available position. The check concerns the given family. It does not rule out reselection.

## 6. Verification and replay

* [Ordered.lean](Ordered.lean) proves the interpolation and ordered aggregation by splitting the index range in halves. Apply it to marked mass with each column cut before its first hit, offset zero and depth $`d+1`$. The two rectangle hypotheses are proved by hand in §2.
* [Payments.lean](Payments.lean) proves source injectivity from the earlier zero sums, existence of a split from the crossed bound, and the post-split count for fixed subfamilies. For `many_recipients` take the threshold $`2^{d/32}`$ and for each excluded set take its $M$ switches. All five printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The LP geometry, tree pruning, subfamily construction and asymptotics remain hand arguments.
* [controls.py](controls.py) checks the dyadic decomposition in all orders through three bits, with maximum marked counts $`3,8,20`$. It verifies 196,608 price and generator combinations in §5 and 125 quarter-unit splits. The observed large sets are the three pairs and the triple of lower bounds. The proof for real splits is in §5.
* I also replayed both historical scripts and both Lean companions from the reviewed revision, including their 16 printed declarations. These are supplementary checks. Only the register report is the formal review pin.

From the repository root with the checkout's Lean 4.19.0 toolchain and matching Mathlib build, run the following commands.

```sh
set -eo pipefail
ticket=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check
historic=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/reports
rev=b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6
python3 -B "$ticket/controls.py"
for file in ordered_hits.py register_tree.py; do
  git show "$rev:$historic/$file" | python3 -B -
done
node graph/github_math.cjs "$ticket/review.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Ordered.lean Payments.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file"
  done
  for file in OrderedHits.lean RegisterTree.lean; do
    git show "$rev:$historic/$file" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
```
