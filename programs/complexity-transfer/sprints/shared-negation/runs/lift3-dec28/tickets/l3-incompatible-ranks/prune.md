# One copy at unchanged height, without a clock

**Main transfer for the prescribed monitors.** Keep [the full fixed experiment](projection.md). For the incompatible layouts of [the two alternatives](fork.md) and [the linear-width example](wide.md), every sufficiently large order admits one positive preprocessing circuit $Q$ with the following simultaneous properties.

* On **every** raw word $x$, $Q(x)\subseteq x$ and every coherent row in $x$ remains in $Q(x)$. In particular $Q$ maps $U$ to $U$ and $V$ to $V$.
* Every fixed switch step has equal images, including every permutation and every internal translation. Every tested moving deletion is rejected by one positive bit on its piece that accepts **all** of $U$. Thus even the full downward closure of the monitored moving negatives can be handled against all positives with **zero NOTs**.
* In [the linear-width example](wide.md), $Q$ is constant on any nested activation sequence at fixed exterior and common upper row on the active piece. This includes the entire interval between a singleton coherent row there and the installed upper. No timing, parity of pieces, knowledge of the chosen count or sampling is used by $Q$.

For $g$ monitors the joint positive price is $O(gP^4)$ on disjoint pieces, or $O(gP^5)$ allowing **arbitrary overlap**, including several different templates on one piece. Use $g=O(P)$ or in particular the geometric $g=O(\ell)$. Each monitor can cover exponentially many layouts. A single arbitrary sufficient observation $W$ becomes $W\circ Q$ with the **same decoder, range bound and global height bound**. This strengthens [the three-copy transfer](masks.md) for these monitors. It is conditional on the original observation for the full decision. The zero-NOT assertion is about a restricted negative side.

## The positive pass

The key change to (2) and (11) is at the **fixed** vertices. Require only a hit of some coset. Use the entire hit coset in the linear calculation and still flag two distinct hits. This relaxes any partial list of that type. For (11) even a single raw hit suffices after forming hulls. At a permission require one projection onto the other three incidences and flag a competitor. Retain the boundary violation flag of (11). The free test (2) alone needs no boundary condition. For both tests keep the remaining presence and rival computations, using just the necessary test in (11), without a final full-coset requirement. Let $a$ be the conjunction of the presence tests including the final membership requirement if used, $b$ the OR of rival and boundary violations, and $J$ the free test or actual permission check. Return

```math
 B=b\lor(a\land J). \qquad (14)
```

All its gates are positive. Rival flags of a later round may be gated by the presence tests through the preceding round. This avoids consulting later flags after a missing input. No NOT is needed to ignore invalid calculations.

**Every local raw row implies $B=1$.** If $b=1$ this is immediate. Otherwise follow any row through the computation. The initial presence tests succeed because each fixed vertex and each block gets an assignment from this row. Wherever a coset is used it is unique, hence the reference signs are correct. In (2) the resulting relaxed free problem is feasible. In (11) the row gives an opened solution. At each subsequent round it supplies a surviving assignment in every block by (10)–(11). Each presence test therefore continues to succeed, and no competing coset is seen. The final membership test succeeds and the predicted permission bits agree with this row, so their raw ports are indeed present. This proof does **not** assume that the row comes from a designated layout or has a specified rank. In particular there is no false negative on a coherent singleton list inside a higher-dimensional fixed coset.

On the actual installations these changes do not enlarge a fixed list. The previous conclusions on moving and fixed deletions hold. A moving deletion has $B=0$, even with arbitrary exterior. Its entire downset has $B=0$ by monotonicity. AND all the passes to obtain the claimed restricted decision. Formula (3) by itself did not yield this conclusion because a missing complete coset had to be allowed on positives.

## Removing unsupported tuples

At each monitored piece use a map $Q_i$ returning a subword, leaving the exterior alone. Always intersect proposed output bits with the input bit. Multiply every output on the piece by (14). The following additional rules preserve all local rows.

1. **Projection test.** For each port require its support by (14) with that port fixed at its vertex. For a vertex already in a block, just restrict its assignment table to tuples using that port. For a fixed vertex, remove it from the fixed part and make a one-vertex block with only the indicated tuple allowed and zero difference space. Use the free mode. The new quotient maps to the old one with kernel of dimension at most four, the lost fixed columns. Thus the new cut intersection maps into the old one with at most four extra dimensions. Attach the zero block above the root, which costs no further width. A local raw row using this port still passes. On intended inputs the rest of the fixed lists are full cosets, so the test is exact for support when the guards are valid. If the constrained table is empty, no competing hit is introduced on such inputs and the presence test fails. This costs $O(P^3)$ per piece in the quadratic regime of (2).
2. **Repeated restrictions.** For a permission port retain it only if $b=1$ or all presence tests pass and it has the indicated value and projection. Keep the other sites subject to (14). The row argument above applied to each row gives preservation. On intended positives this removes every permission alternative to the unique required one. Thus every fixed permutation is mapped to the same lists at all steps. This already works whenever $S\cap D=0$, with no need to prove existence from a prediction.

## Recovering the entire row when it is unique

Here is a stronger version of rule 2 for $D=0$. Maintain assignment indicators all the way through (11), retaining assignments according to their projected hit. Also require **one assignment**, rather than merely one image, in each final block. Use a further rival flag for two assignments. Require injectivity of $M$ on the fixed difference space $D_0$ of [the original quotient](projection.md#a-width-measure-and-a-physical-bound), a condition on the monitor. On valid data the surviving block assignments and predicted permissions are available in both signs. Their full discrepancies combined with the fixed coset shifts uniquely determine the fixed differences, by applying a precomputed linear inverse on the image, extended linearly elsewhere. At each vertex require the tuple prescribed by these data. Bypass that requirement on any rival, pass no tuple on a missing presence without a rival, and intersect with the initial raw input. The new rival can be included in $b$ for this map. Use the original (14) also, so an independent rejection still empties the piece. All of this is positive and within the $O(P^4)$ price. On an arbitrary word with a local raw row, in the absence of rivals **each** such row survives all restrictions and equals the result of this recovery. Thus all its tuples are kept.

On an intended upper in the stronger case, suppose there is just one row on the piece. All final assignments in a block have the same image in $E$. Replacing the true assignment there by any other retained assignment can be compensated in the fixed part, by definition of the quotient. Here the fixed cosets are complete and all installed lists affine. The unchanged permissions still work. This would give a second row. Therefore the extra rival does not occur and recovery is exact. Injectivity on $D_0$ follows as well from uniqueness, since a nonzero kernel element would give a different assignment.

In [the linear-width family](wide.md#prescribing-the-directions), the old nonrepeated contribution rows are jointly independent, and each new edge adds $B_{\rm edge}+1$ independent rows in the sum, where $B_{\rm edge}=4096$. Indeed its two ordinary halves supply the fresh bits and the extra row supplies the chosen old shift modulo them. All these shifts are independent together with the switches modulo the old sum. Thus when the right sides are fixed, there is at most one tuple of contribution vectors and permission values on a solution. Repeated draws name no extra physical variables. Contributions determine all channel, relay and copy values. Each parity tree with all its leaf bits and right sides given has at most one completion by elimination from the leaves. All unused incidences are pinned. This verifies uniqueness on the actual vertices, preserved by translation. Hence the entire upper filters to its one row on the piece. The same is true on any intermediate lists still containing that row by monotonicity and local preservation. In particular it holds when linearly many new rank extensions are inserted. The proof of rule 1 and the permission-only conclusion of rule 2 require no such uniqueness of all the wiring.

## Overlap and the cost of composition

On disjoint monitors use all maps once. With overlap form $`R(x)=\bigcap_i Q_i(x)`$ and iterate $P$ times, calling the result $Q(x)$. All maps are increasing and contained in their input. Each strict iteration deletes at least one raw bit, so $Q$ is idempotent and $Q(x)\subseteq Q_i(x)$ for every $i$. Every global row survives the whole iteration, since it supplies a local row to each map. For $y\subseteq x$, if just one $Q_i(x)\subseteq y$, then

```math
 Q(x)=Q(Q(x))\subseteq Q(y)\subseteq Q(x).
```

Thus one monitor can enforce silence even in the presence of different overlapping monitors. Applying the maps just once and intersecting can lose silence. Each relevant deletion removes only positions that the successful monitor discards. With disjoint monitors the others see identical data. No special status for the active piece is furnished to the computation.

Let $W$ be a sufficient positive observation of joint size $s$, with $H$ strict changes at most on any positive chain, or separately with that bound on all raw chains. Every positive chain maps to a positive chain with repetitions, and any raw chain to a raw chain. Consequently the composition has

```math
 H'\le H,\qquad s'\le s+O(gP^5)
 \quad\text{or}\quad s'\le s+O(gP^4)\text{ for disjoint pieces}. \qquad (15)
```

No new input is given to the decoder, and no phase index has to be encoded. The moving pairs still have opposite promised signs by preservation and downward closure. Every fixed pair is equal after preprocessing. Therefore the adverse discrepancy is exactly one at every step of every covered schedule, even after conditioning on its full random choices. The same conclusion holds on the original residual trials using a **full** sufficient observer. A residual-only decoder may fail on a preprocessed word outside its original promise.

## It suffices to decide fixed points of the residual

Use the idempotent version even on disjoint pieces in this paragraph. For $g=O(P)$ the one shared positive cost is $O(P^6)$. Keep the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` and put

```math
 Z_Q=\{z:Q(z)=z,\ (F_-(z),F_+(z))=(0,1)\}\subseteq Z .
```

Let $G$ be a raw circuit correct only on $U\cap Z_Q$ and $V\cap Z_Q$, with $k$ NOTs, $u$ binary gates and $u+k\le P^8$. The single decision

```math
 F_-(Q(x))\lor\big(F_+(Q(x))\land G(Q(x))\big) \qquad (16)
```

works on both full closures. Indeed $Q(x)$ is a fixed point of the same promised sign. Outside the disagreement set the pair suffices, and inside it $G$ has the required guarantee. For any negative ruled out by (14), preprocessing empties at least one vertex list, forcing $F_+(Q(x))=0$ by the singleton tests. There is no need to supply tests, counters or rank flags to $G$. Designing just on $Z_Q$ is a sufficient reduction, and every full separator also restricts at its original price.

This reduction is strict for the monitored geometric family. A pinned moving deletion is in $V\cap Z$ by [the residual placement](../l3-moving-schedules/fusion.md#a-sweep-wholly-inside-the-remaining-promise) at `2139d0d6124d90480ecb0406e0071046c1f85062` and is removed. The [extra disjoint piece](../l3-moving-schedules/filter.md#a-surviving-negative) there still supplies a negative in $Z_Q$ when the monitors are the stated geometric pieces. Indeed give each monitored piece just its singleton coherent local row. Every filter leaves **each** such row unchanged regardless of exterior and all other ports are untouched. This also works with a positive on the extra piece. Extra overlapping monitors outside this union could change that last example.

Apply [the reviewed merger](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` directly on the input $z=Q(x)$. Its simulation of the outputs is exact on every word, so the restricted correctness of $G$ suffices. For $k\le\lceil\ell\rceil$, $h=\max(k,k_0)$ and $k_0=\ell-L+O(1)$ the price is at most

```math
 h+3\text{ NOTs},\qquad
 (2\lceil\log_2(h+1)\rceil+3)u+O(P^{7/2}+gP^5)
```

total physical gates. This transfers either upper target to the literal eighth power if $u+k=o(P^8/L)$. The bound alone does not provide such a $G$.

In the opposite direction first apply [the ordered conversion](../l3-moving-schedules/fusion.md#positive-production-with-all-thresholds-shared) to the circuit and the pair on the formal input $z$, then feed the result by $Q$. This order of operations shares $Q$ across all substituted words. Even if the decision on $z$ need only be correct on fixed points, the resulting integer on $x$ is increasing, full and decoded by parity by (16). Put $N=2^k$ and let $r=\Theta(P/\ell)$ count the reviewed weight bins. Its range lies in $[0,2(N+r-1)-1]$. Its positive height in changes is at most $N+r-2$, and its all-raw height at most $2(N+r-1)-1$. Its joint positive price is at most

```math
 \sum_{j=0}^k 2^j u_j+
 O(kN+P^{7/2}+(N+r)^2+gP^5), \qquad (17)
```

where $u_j$ counts the actual binary gates by last NOT ancestor. The same range gives $F\le N+r-1$ on the original seven-rank grid by [the half-integer charge](../l3-moving-schedules/fusion.md#grid-activated-switches-and-literal-costs), with optional additional cost $O(P^7+P(N+r))$. Thus even the simultaneous conditions of near-total grid loss, a single globally sufficient record, and **maximum** discrepancy on all these monitors would hold for a signed source with $N=o(P)$. The order and size deductions concern the full physical decision and are conditional on such a source. There is no assumption that a given arbitrary observation retains its grid loss under preprocessing.

For example, at $N\le P/2$ (17) including the grid fits $P^9$ eventually for arbitrary eighth-power sources, and above this split the endpoint lower target already holds. At $N=O(P/\sqrt\ell)$ the price is $O(P^9/\sqrt\ell)$. At size $P^8$ for the positive implementation one may assume $\sum_j2^ju_j\le (1-\epsilon)P^8$ for fixed $\epsilon\gt0$, which holds for $u=O(P^7)$ at sublinear $N$. It cannot be assumed for every saturated source. This improves the overhead in (9) for the stated class. No growing exponent is used.

## Precedents and checks

Turning a consistency test into support tests by assigning one value at a time is classical. See [Bessiere, Katsirelos, Narodytska and Walsh, *Circuit Complexity and Decompositions of Global Constraints*, Theorem 1, reverse construction and (6), and Theorem 2](https://arxiv.org/pdf/0905.3757#page=3). Here exactness is required only on the specified systems. The fixed-part relaxation ensures soundness for **every** raw row. The new application is to the original physical closures, simultaneous conditioning of the two sweeps and the same arbitrary paid circuit after filtering. The iteration argument itself uses only finite order.

[Prune.lean](Prune.lean) checks downward containment, order, both closure implications, interval collapse, chain preservation and the idempotent overlap implication. [prune.py](prune.py) exhausts 65,536 raw words and 524,288 ordered edges of a two-block quotient. It verifies preservation of all contained rows on 8,810 positives, including 1,024 with one of two rigid hits in the same coset, and checks 80 constant images and 80 required deletions. A relabelled overlapping map gives 928 unequal one-stage pairs among 271,434 pairs collapsed by iteration. That last test concerns the order implication alone. The physical gate, uniqueness and large-order proofs remain hand arguments.
