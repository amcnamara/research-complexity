# Two changes cost as much as joint omission

**REDESIGN · compare · candidate.** The threshold is already $t=2$. It stays there even if the tolerated number of changes grows arbitrarily slowly. The comparison is for one final decision with actual direct dependencies. All lower implications use the original induced simultaneous packing, full fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree premises. The upper circuits use none of them.

## Prices at the literal eighth power

Use [the fixed experiment](pool.md#fixed-experiment) of the [sprint](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled Lift2 ordered split family, singleton first-core charge, full upward and downward closures, free gap, deterministic zero error and one physical circuit of size at most $P^8$. Here $`P=16v,\ \ell=\log_2 P,\ L=\log_2\ell`$. Charge every binary AND or OR and unary NOT once, including shared producers and input complements. Wires, fan-out, inputs, constants and depth are free. Every positive producer and every raw bypass is allowed.

Choose $r$ disjoint pairs of NOTs in one topological order. A trial substitutes either constant for the earlier **output** in the later positive input cone at every direct occurrence. It keeps the other uses, including ordinary forward uses, and runs the resulting DAG. Every trial starts with this same implementation. Write $K(t,r)$ for the minimum NOT count over designs and placements with those paths present, correct on both full closures for every subset of size at most $t$, independently choosing the constants. Write $K_{\rm omit}(r)$ for the minimum with $r$ such pairs physically missing instead. Each minimum allows a fresh design with no common auxiliary outputs imposed.

Uniformly for growing $`r=o(P^8)`$ and $`2\le t\le r`$ the candidate comparison is

```math
\begin{aligned}
     A&=\ell-L+\log_2(1+r),\qquad
     B=\ell-L+\tfrac32\log_2(1+r),\\[0pt]
     K(1,r)&=\max\{2r,A\}+O(1),\\[0pt]
     K(t,r)&=\max\{2r,B\}+O(1),\\[0pt]
     K_{\rm omit}(r)&=\max\{2r,B\}+O(1).
\end{aligned}
```

The same bounds cover sufficiently small fixed fractions of the gate cap. Tight feasibility with almost every physical gate devoted to endpoints is outside this comparison. Bounded matching sizes contribute only constants. No choice of placement is required in the lower bounds. The joint upper takes all sources before all targets and permits any bijection. We make no assertion of a sharp formula for each prescribed interleaving.

* [A pool of single trials](pool.md) uses one product and one chain for all compared versions inside the **original** residual $`X=U\cap Z,\ Y=V\cap Z`$, $`Z=\{F_-=0,F_+=1\}`$. Even residual correctness suffices on the lower side. At a displayed word the discrepancy between its ordinary producers and its realized inputs identifies the changed targets whenever both are effective. A common prefix at an untouched source still orders the raw points across different trials. This enables the prediction on the whole pool.
* [Ordered square charging](squares.md) converts the resulting error bound for **each** first polarity to a word density $`O((1+r)^{-3/2})`$. For example take $`a=\lfloor r/2\rfloor`$ early pairs by target order and $`b=\lceil\sqrt a\rceil`$ later pairs. Honesty, both early singles and the $2ab$ joint tests with the later supply fixed to one are enough. Each comparison changing $u$ cones costs at most $`s+u(s-k)`$ after copying on a DAG of size $s$ with $k$ NOTs. At most two copies per trial are used. The common descent pays all guards together at a fixed polynomial price. The decision and honest interval tests retain the literal cap.
* [The partner bound](partners.md) also works with **different lists** for every early pair. If all single tests pass, one common earlier constant can have at most $`O(r(2^k\ell/P)^{2/3})`$ successful pairs even with the later choice tailored per pair. At the individual price when $`2r\le A+O(1)`$ this is $O(r^{5/3})$. Positive density of successful pairs for each early polarity separately already forces the joint price.
* [One full selector](selector.md) tolerates **all** simultaneous choices. At two interior weights every matched supply can change a NOT input and a rank in the very mask used in the answer, for either constant on both signs. The positive span receiver tolerates those changes. The same decision can detect clamping the entire outputs of any nonempty subset of its nonheader gates. At eight there are $`P^{6+o(1)}+O(P^2+r)`$ gates including the positive receiver, selector and decoder. Freezing every marked input occurrence in this construction yields the omission upper with no copies. For the lower direction, missing direct occurrences pass the tests vacuously, and the counting proof never needs presence.
* [Shortened recovery runs](singles.md) extend the individual construction to a target even at the final recovery digit. This fills the transition where $2r$ begins to determine the single-test price. Conversely, [one extra positive threshold](selector.md#the-success-conditions-themselves-remain-distinct) separates success through $t$ from success through $t+1$ on a **fixed** graph, even for every growing $`t=o(r)`$ with $r=O(\ell)$. The optimal price agreement gives no in-place implication.

## Scales, comparison and limits

The excess for joint over single tolerance is $`\min\{\tfrac12\log_2(1+r),\max(0,B-2r)\}+O(1)`$. The table gives costs up to additive constants at eight.

| Matching size | Single change | Every size from two through the matching |
|---|---|---|
| $`r=\lceil L\rceil`$ | $`\ell-L+\log_2 L`$ | $`\ell-L+\tfrac32\log_2 L`$ |
| $`r=\Theta(\ell^\alpha)`$ for fixed $`0\lt\alpha\lt1`$ | $`\ell-(1-\alpha)L`$ | $`\ell-(1-3\alpha/2)L`$ |
| $`r=\Theta(\ell^{1/3})`$ | $`\ell-2L/3`$ | $`\ell-L/2`$ |
| $`r=\Theta(\ell^{2/3})`$ | $`\ell-L/3`$ | $`\ell`$ |
| $`r=c\ell+O(1)`$ for fixed $`0\lt c\le1/2`$ | $`\ell`$ | $`\ell+L/2`$ |
| $`r=\ell/2+\beta L+O(1)`$ for fixed real $`\beta`$ | $`\ell+\max(0,2\beta)L`$ | $`\ell+\max(1/2,2\beta)L`$ |

Thus even arbitrarily slow divergence gives an unbounded joint penalty relative to the unrestricted endpoint. The class reaches the lower midpoint at cube-root scale and the rival lower endpoint at two-thirds power. When $2r$ dominates both expressions even single tolerance costs the joint price up to constants. These statements apply on every sufficiently large order and to subsequences obeying the indicated scaling. The lower directions hold at every fixed polynomial degree, with degree-dependent constants. The upper bounds hold at each fixed degree $d\gt4$ with $r=o(P^d)$ from the [reviewed interval gate count](../l3-review-images/review.md), choosing the width coefficient once for that degree. [Two separate candidate suppliers](selector.md#total-price) would extend this to every fixed $d\gt7/2$. No degree depends on the saving or the number of simultaneous changes.

**No unrestricted improvement.** The [reviewed full decision](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` on the seven-file pin `adc74c64a55af2b82e0eced3c945867b1d66b938` achieves $`\ell-L+O(1)`$ with $`g=\lfloor\ell/128\rfloor`$ at eight. The later formal suffix is outside that pin. The [actual intervention test](../l3-essential-arcs/opponent.md#a-promised-error-for-each-direction-away-from-the-ends) at `6912fecee8f21e58ad20b01ae53bf831c64a82ce` excludes both individual polarities on its interior pairs under the three lower premises. Thus there is no reason for that circuit to admit the matching required here. No defect was found, and no universal lower midpoint survives at this cap.

The hard intervals still number $`\Theta(P/\ell)`$ in both the reviewed decision and the all-subsets example. The latter has exactly one honest word per rank, in increasing order by the four header digits and then the data list, with a single rank per special bin. Any hard interval $`(l,u]`$ must meet an attained word. Otherwise the positive guard at $l$ handles $`X_{p\ge l},Y_{p\le u}`$ inside the cap, where $p$ is the actual input word of the NOTs. Hence there are at most $D$ disjoint hard intervals. [Common descent](pool.md#one-chain-paid-at-a-fixed-polynomial-price) supplies the lower order. In the [weighted convention](../../../../CONTROL.md), put unit mass at the retained words at depth $k$, so $`\alpha=1`$, $`W=|S|/2^k`$ and conditioning costs zero. The new independent estimate is the upper bound on $W$. A multiplication of the number of disjoint intervals by an unbounded factor fails even for the all-subsets construction.

The first failed premise in extending a single-change proof is that an extra prediction error leads to a **correct** version still descending on the common chain. A second effective change alone gives no such guarantee. Even when joint tests pass, different first versions need not share lexicographic order. The untouched-source comparison suffices. No premise comes from the unavailable Logic3 comparison.

[Evidence and replay](checks.md) give the scope of testing and the formal gaps. A distinct next question is whether success for just **one** early polarity against many later partners already forces the same price. Equation (11) presently needs density separately for both. The upper-end collision in the square argument is the obstacle to deleting that requirement.
