# When two consecutive nonzero edges suffice

**PRIOR · compare · candidate.** Drop the spacing between small patches in [the joint test](regions.md). A monotone circuit on **one interior interval** for references consisting only of vertex-disjoint paths of one or two edges would suffice for both full closures at a smaller order. This works for paths on the actual socket graph, with unrestricted extra permissions. Every negative used in the reduction is in the actual remaining promise. No reference, location or label is returned. The new ingredient relative to [the reviewed band reduction](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/review.md) is the restriction of the positive witnesses together with enforcing the residual condition on the all-owner cube. The cost of the required monotone circuit is open.

## A supplier on the fixed host

Use the [fixed model, notation and costs](regions.md#fixed-installation) throughout. Let $w$ count weights, including both ends. Choose any integer interval with

```math
 D+N+\eta P\le a\le a+w-1\le D+M-\eta P
```

for a fixed $`\eta\gt0`$ allowing such intervals. Write $`R_3(P,a,w)`$ for the minimum physical binary AND/OR size on the following promise at these weights.

* Accept every word of $Q$ containing the permitted tuples of a coherent logical row using just labels zero and one, with the one-edges forming vertex-disjoint paths of length at most two. They can be adjacent by other edges. Include **all** permission additions reaching the interval. These are in $`U\cap Z`$.
* Reject $`V\cap Q\cap Z`$. Other answers are free.

The circuit sees every raw port. Write $`B_Z,B_{\rm full}`$ for analogous minima on the actual residual and full physical promises on the interval. Let $`H_h(m,w)`$ be the worst minimum monotone size for binary target span with $m$ independently enabled columns, at most $h$ ones in the column matrix and an arbitrary interval of at most $w$ weights, per [the earlier convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#precise-quantifiers). Circuits can depend on the matrix, target and interval. For some fixed $`\gamma\gt0`$ at all sufficiently large orders,

```math
 H_h(m,w)\ \le\ R_3(P,a,w)\ \le\ B_Z(P,a,w)\ \le\ B_{\rm full}(P,a,w)\ \le\ H_{5P}(P,w),\qquad m+h\le\gamma P/\ell^2 .\qquad (1)
```

Only the leftmost inequality uses the margins and the size condition. It remains true if the supplier is required to reject all physical negatives on the interval. The upper comparisons also work for that strengthened rejection if one compares directly to $`B_{\rm full}`$. No upper bound here assumes correctness only on an undiluted row at weight $D+N$.

For the right side, use the [physical span matrix](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-short-bands/band.md#one-copy-back-on-the-whole-host) with target $`e_*`$ and column at star $z$ of vertex $u$ equal to

```math
 c_u e_*+\sum_{e\ni u} e_{e,z_e},
```

where $`c_u`$ is the original singleton charge. A coherent row sums to the target and a covering table gives a linear functional taking one on the target and zero on enabled columns. This includes both physical closures. Each column has at most five ones. The other upper comparisons are restrictions.

## Encoding the left side of (1)

For a nonconstant source require $`Ay=\tau t`$ over the binary field and $t=1$, with each $`y_i=1`$ allowed only at $`x_i=1`$. Remove empty true equations. An empty false one or a constant function can be handled separately by a constant circuit. There are at most $h$ nonempty equations. Encode variables by wires. Give each $`y_i`$ a unary leaf with zero always permitted and one controlled by $`x_i`$. Give unused variables an unconstrained other end. Split occurrences with ternary equality trees. Implement each homogeneous equation by a parity tree with zero or equality for arity one or two and ternary even parity for larger fan-in, using partial sums. The distinguished wire from the unary pin $t=1$ goes to its uses, with an equality tree when needed.

Insert at least three subdivision sites per wire **before** routing, with more than $`H\ell`$ on the distinguished wire. Here $H$ is the fixed regional port bound. This simple subcubic guest costs $`O(m+h+\ell)`$ vertices plus edges. Use the [elementary subdivision bound](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#elementary-routing-bound-used-in-1) on the $N$ sockets. Their constant expansion follows by rounding split owner cycles as in [the placement check](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/placement.md). Since $`N=\Theta(P)`$, a sufficiently small $`\gamma`$ suffices. The union of the routing walks uses $`O((m+h+\ell)\ell)=o(P)`$ sockets. Retain each original wire as its whole routed path including all inserted sites. No unrelated paths share interiors. All unused incidences at used sockets are fixed to zero.

### Make long wires carry short runs

Assign each terminal incidence a fixed binary sign. The wire label there is the decoded bit XOR its sign. At ternary parity use signs $000$. At ternary equality use $100$. In each case the encoded relation excludes $111$. Use zero signs at all lower arities. This changes which tuples are hardwired in the installation. No input complement is taken.

On a wire with $n\ge3$ internal sites, number its edges from zero through $n$. For endpoint signs $x,y$ use edge signs

```math
 s_0=x,\qquad s_1=1-x,\qquad s_i=y\oplus((n-i)\bmod 2)\quad(2\le i\le n).
```

At site $i$ allow just the two tuples with $`z_i\oplus s_i=z_{i+1}\oplus s_{i+1}`$ for consecutive labels. This transmits one arbitrary decoded bit. The first two and the last two labels differ. There is at most one pair of consecutive equal labels, so at most two consecutive ones. At a terminal with an incident one each such edge ends a run on that wire. At most two can meet since $111$ is excluded. Consequently **every** encoded solution, extended by zeros outside the routing, has its one-edges split into the required paths, even in the presence of unused chords.

### Test both signs in the residual

At used sockets allow exactly the encoded lists on the participating incidences and put zero on all others. At unused sockets enable the zero tuple and leave every other permission independently adjustable. A source solution gives the required short-path row. Conversely if the direct test succeeds, odd coefficients at each used socket sum to a tuple of the local affine list, since every defining equation is preserved by odd sums. Only binary labels occur there and their label-one marginal agrees across each participating edge. This gives a genuine decoded solution. Thus a source failure is in $V$ regardless of the padding. Allowing a choice of a different affine solution at each socket without matching its marginals would break this implication.

For **each** tested region choose a site on the distinguished wire with no permission port observed there. Distinct sites have disjoint port sets. On the system side set all decoded variables and partial sums, including $t$, to zero. On the pin side transmit one. All other equations hold and the only discrepancy is at that site. Enable its one missing tuple to get a successful direct word agreeing on every observed port. Hence $`F_+=1`$ on the original word. Also $`F_-=0`$ throughout the direct cube. This argument does not require the repaired word to stay in the interval or to have short runs. The raw source words, positive or negative, all map into $Z$.

### Preserve one narrow interval

Let $Y$ be the set of extra enabled permissions away from used sockets. With all constants fixed, the weight and capacity are

```math
 B+|x|+|Y|,\qquad B=D+N+o(P),\qquad |Y|\le M-N-o(P).
```

Here the last right side denotes the actual capacity. There is one nonempty constant list per used socket plus at most a constant number of other fixed permissions there, and precisely one additional occurrence of each data input. For a source interval beginning at $b$ fix $`|Y|=a-B-b`$. This is available since $`m=o(P)`$ and the two margins are linear. All substitutions use wires and constants. This proves (1) even for $w=1$. Nothing here promotes a solver for one weight to a wider one.

**Optional size improvement.** With [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) as an additional upper premise, $`m+h\le\gamma_\eta P/\ell`$ suffices. Use the [disjoint copies argument](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/placement.md#first-check-by-disjoint-copies) with a **constant** number $T$ of copies chosen so $`q^3 N/T\le\eta P/4`$. The socket graph has fixed expansion (reduce the parameter below one) and maximum degree three. The theorem embeds the union as a minor for sufficiently small $`\gamma_\eta`$. One copy has branch sets occupying at most $N/T$ vertices in total. Choose a link per guest edge and join attachments by a tree in each branch, using their median at a triple and an attachment at a pair. Subcubic degree gives a subdivision retaining all inserted sites. The increase in baseline above $D+N$ and loss of capacity below $M-N$ are each at most $`q^3 N/T`$. They need only fit the margins with room for $`O(m)`$ further positions. The new capacity uses no randomness at query time.

**Dense comparison.** The [reviewed grouping](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/review.md#three-monotone-comparisons) also works unchanged before signing the wires. Keep a basis of the augmented rows, at most $m+1$. In each block of $`\lfloor\log_2 m\rfloor`$ unknowns for $m\ge2$ name its nonempty subset sums by successive ternary parities. Each remaining row needs at most one name per block and a possible $t$. There are $`O(m^2/\log_2(2m))`$ occurrences and gates including the original unary leaves and splits. Substitute that bound for $m+h$ in the routing condition with a suitably smaller constant. All data permissions still occur once. This dense comparison is unnecessary for the physical return.

## Why the guards do not supply this circuit

Even for any fixed bounded partition with **zero** defaults, a matching defeats the guarded test. The cell graph has constant expansion. Indeed each cut lifts to a socket cut with at least the smaller cell count on both sides and at most $3b$ logical edges per adjacency. A depth-first search has a stack forming a simple path. When a third of the cells have finished, they have no edges to undiscovered cells. The boundary of the finished set forces a linear stack by expansion and bounded degree.

Take an even segment of that path with a sufficiently small linear number of cells. Pair consecutive cells along it. Give one crossing of each pair label one and all other edges zero. At both endpoints of each such crossing allow only its row tuple. The selected edges are a matching even before contraction. Pad elsewhere to $a$ as in [the tree control](regions.md#two-failure-tests). No chosen cell is idle, even in the marginal model. A guarded region covering one must cover all of them, since each successive cell lies within the guard radius and fails idle. This exceeds both $d$ and $K$ at $`h=O(\ell)`$. It gives an actual missed positive in the required band. A new grouping tailored to that matching would pass. This diagnoses the guard hypothesis for one circuit and gives no lower bound on the cost of arbitrary redesigns.

## One price for the pair and both closures

Let $p$ be the receiving physical length, $`\ell_p=\log_2 p`$, $`L_p=\log_2\ell_p`$. Use the sparse physical matrix in (1) on **all** $p$ raw bits. Choose an available supplying length $`P=\Theta(p\ell_p^2)`$ with large enough fixed multiplier for $`6p\le\gamma P/\ell^2`$, or $`\Theta(p\ell_p)`$ with the separate minor premise. Let $S$ be the size of a single supplier as above. The graph and charge at each order are the given ones. The larger graph supplies a circuit by wire substitution, with no change to the receiving inputs.

Without retaining the pair, the [reviewed one-copy price](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band/review.md) applies verbatim. For $`v_p=p/16`$, $`R'=\lceil(p-v_p+1)/w\rceil`$ and $`k'=\lceil\log_2 R'\rceil`$ at $1\le w\le p$, use

```math
 k'\ \text{NOTs},\qquad S+p(p+1)+4(2^{k'}-1)+k'+1\ \text{total gates at most}.
```

Above or at $`v_p`$, bucket $j$ begins at $`v_p+jw`$. The complements of its binary digits drive $`w2^i`$ padding positions at digit $i$ and another $`a-B-v_p-w(2^{k'}-1)`$ positions are pinned high. Mask the result with the threshold at $`v_p`$ since no positive lies below it.

**Retaining both outputs exactly.** Keep the [reviewed projected computation](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#paying-for-the-two-outputs-together) with its fixed raw-weight buckets of $`w_0=\lfloor c_0'\ell_p\rfloor`$ weights starting at zero. Split each bucket into consecutive subintervals of at most $w$ weights, filling from the left. Include the last truncated bucket. Write $`s_j`$ for the resulting starts, $R$ for their number, $`k=\lceil\log_2 R\rceil`$, $`K=2^k`$, $`b_p=\lceil\log_2(p+1)\rceil`$. Then

```math
 R\le(1+\lfloor p/w_0\rfloor)\lceil w_0/w\rceil .
```

1. Compute every raw threshold by appending each port to the preceding unary count, at most $p(p+1)$ gates. Use a depth-$k$ binary tree with $K$ leaves. At each level OR the terms consisting of a parent flag AND the threshold at the first start of its right half (false for absent starts). Exactly one parent is live, beginning with constant true. Negate this digit once. Mask both signs by each parent to form both children. This costs $`4(K-1)`$ binary gates at most and $k$ NOTs total.
2. OR subinterval flags of each original bucket to supply the original selection flags. This costs at most $R$ gates. The remaining pair circuit costs $`O(p^{7/2})`$ and no NOTs. The pair is exact on every raw word.
3. Set $`a-B-p`$ padding positions high. For each digit $i$ of $`p-s_j`$ OR all subinterval flags whose start requires that digit. Feed that wire to $2^i$ different available positions. This uses at most $`Rb_p`$ binary gates and fewer than $2(p+1)$ additional positions. The margins give the required space for large orders. All remaining positions are zero. The weight is $`a+|x|-s_j`$, within the one supplying interval, including its final partial use. Although the padding now depends on the input, the encoding worked for **every** padding. This one copy gives $G$ correct on both full sides, hence on both sides in $Z$.
4. Output $`F_-\lor(F_+\land G)`$. On a positive the second pair wire passes. On a negative the first fails. A disagreement with first wire zero and second wire one is decided by $G$. This final combination would work also with only residual correctness.

Total physical gates, including the $k$ NOTs and the two final gates, are at most

```math
 S+p(p+1)+4(K-1)+k+R(1+b_p)+2+O(p^{7/2}).\qquad (2)
```

If using separate monotone tests directly on $`U\cap Z,V\cap Z`$ at the receiving order instead, choose one per subinterval and mask each by its own flag. Replace $S$ and the padding gates in (2) by the sum of their actual sizes plus at most $2R$ gates, with common producers counted once. In particular a uniform $`O(p^7)`$ per test fits the literal cap at either growing width below. The [reviewed general residual merge](https://github.com/amcnamara/research-complexity/blob/72616c7cf35ce0c110b100dfbb1e1747cc4b9ec8/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) handles arbitrary residual circuits of size $`o(p^8/L_p)`$ with at most $`\lceil\ell_p\rceil`$ NOTs at an additive cost of three NOTs above the larger count. Here the one-copy bound uses the specific common interval selector. The reviewed results do not cover this new combination.

## Stakes at fixed degree

At $`w=\Theta(\sqrt{\ell})`$ equation (2) uses $`\ell_p-L_p/2+O(1)`$ NOTs. At $`w=\Theta(\ell)`$ it uses $`\ell_p-L_p+O(1)`$. In both cases $`\ell/\ell_p\to1`$. One interval of the specified width at every sufficiently large supplying order would suffice. A uniform bound $`S=O(P^{8-\epsilon})`$ with any fixed $`\epsilon\gt0`$ fits $p^8$ eventually. A bare bound of $P^8$ leaves a factor of order $`\ell_p^{16}`$ in the elementary rescaling and $`\ell_p^8`$ in the optional one. A fixed exponent $a_0$ instead gives the result at every fixed degree strictly above $`\max(a_0,7/2)`$ with the pair, or above $`\max(a_0,2)`$ without it. A subsequence of suppliers gives a subsequence of receiving orders by choosing a sufficiently small constant times $`P/\ell^2`$ (optionally $P/\ell$), rounded to multiples of sixteen. The guarded result alone gives no such unrestricted gain.

Conversely, suppose the only negative information for a residual circuit is a selector into at most $2^k$ raw-weight intervals. On each interval, fixing its flags gives a monotone circuit. Intersect these intervals with any fixed interior range of linear length in the direct cube. One intersection has length $`\Omega(P/2^k)`$. At $`k\le\ell-\alpha L+O(1)`$ this requires a short-path supplier of width $`\Omega(\ell^\alpha)`$ at that same order and no greater size. This argument uses that the controls are constant throughout the chosen interval. It does not cover arbitrary NOT inputs.

Independently, keep the [three lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, fixed-alphabet Index lifting and rational degree for connected Tseitin. The [existing full direct residual bound](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece/large.md#claim) gives $`\log_2(2s+1)\ge c(\ell+P/2^k)`$ on its full promise. The second term has order $`\sqrt\ell`$ at halfway and $`\ell`$ at the upper endpoint, compatible in order with a fixed polynomial. This gives neither a halfway lower bound nor a constant-gap lower bound. Its hard rows need not obey the present path restriction. In particular (1) asserts a sufficient monotone upper lemma and a necessary condition for interval selectors, with no improved bound for general NOT budgets.

## Verification

[Runs.lean](Runs.lean) verifies both signs, alternation off one site, transport equivalence, absence of three consecutive ones and single-site repair. All five axiom reports use only `propext` and `Quot.sound`. Use the toolchain specified in [the first check](regions.md#checks).

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions
python3 -B "$ticket/paths.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/Runs.lean")
```

[paths.py](paths.py) exhausts 16,320 signed wire words with three through ten interior sites. In a two-parity network with copying and an unused input, all 16 permission settings agreed with the direct predicate (ten positive settings, 18 solutions). The script checks the local odd closures, the one-occurrence weight formula, every active component and 128 separate repairs. It also checks 1,196,028 combinations of words, coarse widths and supplying widths for up to twelve raw ports with counted selector gates. These finite controls omit physical routing. The graph, residual placement, gate bounds, scaling and deductions in (1) and (2) are hand proofs.
