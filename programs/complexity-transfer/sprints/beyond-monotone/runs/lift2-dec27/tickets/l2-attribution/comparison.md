# The cost of fixing the polynomial and the host

**HOST · compare · author deductions.** At the exact cap $`P^8`$ the five, six and eleven savings below all survive imposing **one specified total output**. Another allowed choice of link trees and request order gives fourteen. The five, six and eleven savings come from the two assigned pins. Fourteen is a specialization here. None is an optimality or priority claim.

## One experiment, first at the eighth power

Choose once the constants, skeletons, socket order, trivalent trees, filler, cubic completion and request bijection of [the simultaneous construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Use any fixed tie breaking among valid choices at each sufficiently large integer order $v$. Charge just the first core vertex. Freeze the entire sequence before the size exponent $a$ or NOT budget $k$. An extra construction convention below is a hypothesis on this choice. For an already supplied graph do not switch conventions to get a different entry in the table.

There are $`P=16v`$ ports. Alice supplies one address bit per edge and Bob an independent two-bit truth table per edge. A positive word contains all tuples of one global address assignment. A negative word is contained in the tuples passing the vertex parity checks for one set of tables. Count physical binary AND, binary OR and unary NOT gates once, including input complements. Depth, fan-out, inputs, constants and wires are free. Require deterministic exact separation on both closures, with other answers free. Write $`C_k`$ for minimum size using at most $k$ NOTs, $`K_a(P)`$ for minimum NOT count at size at most $`P^a`$, infinity if infeasible, and $`H=\lceil\log_2 P\rceil`$. A saving $s$ means $`K_a(P)\le H-s`$ eventually at **every** order. All logs are binary.

| Sufficient method | Conditions on the fixed choice | Size bound used | Saving at $`P^8`$ |
|---|---|---|---|
| [Kardeş v1 Section 5](https://arxiv.org/pdf/2612.00464v1#page=10), gate count below | Every choice | $`O(P^7)`$ | 2 |
| [Rank intervals](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) | Every choice | $`O(P^7)`$ | 5 |
| [Grouped intervals, (1)](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#count-edges-leaving-the-groups) | Cycle core with $`J_0=1000\Delta`$, every request bijection | $`O(P^7)`$ | 6 |
| [Grouped intervals, (2)](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#what-the-ordered-matching-adds) | Same core, requests consecutive by the specified groups and core cycles | $`O(P^6)`$ at width four | 11 |
| Split link trees, proved below | Same core, new trees and request order by side, $`B=d=\Delta`$ | $`O(P^6)`$ | 14 |

The [independent verdict](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at the stated pin gives $`\log(2C_k+1)\ge c(\log v+v/2^k)`$ simultaneously in $k$, assuming induced packings at all required sizes, the fixed-alphabet Index implication and the connected rational Tseitin degree bound. Hence at the exact cap

```math
2^{K_8(P)}\ge \frac{cP}{16(8\log P+2)},\qquad
K_8(P)\ge \log P-\log\log P-O(1).
```

Replace eight by any fixed $`a\gt0`$ to obtain the degree-specific lower bound, since $`\log(2P^a+1)\le a\log P+2`$. It permits all the displayed fixed savings. The table and the refinements here are outside that review.

## A single total output, with an additive price

Use the largest increasing extension $F$, one exactly off the downward Bob closure. This is the [binary span predicate](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). For enabled tuple $t$ at vertex $u$, take the vector $`c_u e_*+\sum_{e\ni u}e_{e,t_e}`$ and ask whether these vectors span $`e_*`$ over the binary field. A functional zero on the vectors and one on the target is precisely a Bob cover. A coherent assignment sums to the target by edge cancellation.

Apply the earlier [local hull preprocessing](https://github.com/amcnamara/research-complexity/blob/b3b3b02857863019bc0820cc1f63097e470350c5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/interface.md#what-the-messages-must-distinguish). For each vertex replace its list by the affine hull with the empty hull empty. Every Bob equation is affine since each table takes one bit. A cover persists in both directions. If the resulting local equations are inconsistent, some sum of them is $`0=1`$. Combine the selected equations at each vertex. The coefficient of an edge must agree at its two ends, so use it as that table's slope. The combined right sides have odd sum. Their differences from the fixed charges have even sum, realized by the edge offsets along a spanning tree. This gives a Bob cover, including if an empty list supplied the contradiction. Otherwise a global assignment exists and the new word is positive. Thus every separator on the preprocessed ports computes $F$ everywhere. This explains why a grouped circuit that happens to differ on a gap input can still be used in the same total comparison.

Here is an explicit price. At one vertex form, for each of fifteen nonzero differences $b$, the OR of the eight distinct pair products $`x_i x_{i+b}`$. Call it $`p_b`$. This uses $`15(8+7)=225`$ gates. Start with $`y=x`$ and apply twice, reusing the original pair bits,

```math
y'_t=y_t\lor\bigvee_{b\ne0}(p_b\land y_{t+b}).
```

Each round costs $`16(15+15)=480`$ gates. It adds sums of two original points to existing witnesses. Conversely every point in the hull has an odd-sum representation by at most five enabled points, by taking a basis of the lifted vectors $`(1,t)`$ in dimension five. Two rounds suffice, with no NOT. For the size minimum $`S_k(F)`$ of the total bit this proves

```math
C_k\le S_k(F)\le C_k+1185v.
```

Every upper estimate in the table has room for that addition. An arbitrary circuit using exactly $`P^8`$ gates only gives $`P^8+1185v`$ this way, which fits $`P^{8+\epsilon}`$ eventually for each fixed $`\epsilon\gt0`$. Existence of a growing saving at some fixed exponent is equivalent for these two problems. Equality of the minima at an exact cap does not follow.

## Count the two recursions

**Raw weight.** Directly specialize [Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) as in [ESCAPE's estimate](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). Gaussian elimination inserting $P$ rows through $`O(P)`$ pivots with $`O(P)`$ bit operations each gives an ordinary binary $`O(P^3)`$ circuit for $F$. Keeping both signs at each internal gate and swapping at negations costs at most twice the binary gates. For weights one through $P$ use blocks of length at most $w$, clipping to zero below and one above. On $`[i,j]`$ the substitute for the complement of port $x$ is the clipped zero restriction OR the threshold $j$ on the remaining ports. This lies between the two restricted outputs. A true negative literal needed for acceptance stays true and a false one for rejection stays false. Recursing shortens the interval at the upper end. For each block there are $`O_w(P^{w-1})`$ internal calls of cost $`O(P^3)`$ and $`O_w(P^w)`$ threshold leaves of cost $`O(P^2)`$ by prefix threshold tables. Even separate blocks therefore cost $`O_w(P^{w+3})`$. Weight zero uses the first block since $`F(0)=0`$.

For either recursion on $M$ consecutive scores use $`\lceil M/w\rceil`$ leaves before padding to a power of two. At a given depth OR the active flags ANDed with their split thresholds. Negate the result once. Use the two signs to route the flags. Exactly one survives. This costs linear size beyond the thresholds and $`\lceil\log\lceil M/w\rceil\rceil`$ NOTs. For fixed $s$ the exact test for saving $s$ is

```math
M\le w2^{H-s}.
\qquad (1)
```

For $`M=P`$ this holds at all orders iff $`2^s\le w`$, testing the necessity on powers of two. Width four therefore gives two saved at the eighth power. Using this sufficient estimate to certify five, six or eleven at all orders would require widths at least 32, 64 or 2048 and displayed size exponents 35, 67 or 2051 respectively. These are costs of a bound, without any converse about minimal circuits. Even $`O(P^8)`$ alone would leave the leading constant open.

**Grouped rank.** For bounded groups list boundary strings with an internal extension through the group. These are monotone tests by constant-size enumeration per group. Require all lists nonempty. The grouped test asks for a common assignment through their affine hulls. It accepts coherent words. Summing Bob equations inside each group cancels internal terms, so every listed string and its affine hull obey a common boundary equation. A solution on a negative would violate odd total charge. The score is the sum of the list dimensions, counting empty lists as zero. Write $D$ for the count of external incidences. Now $`M=D+1`$.

The [rank argument](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) tests each local noncontainment in a hyperplane. Absent tests supply equations to the same type of cubic solver. A negative literal is replaced by the recursive answer after intersecting that list with the hyperplane. On a true instance a needed true literal changes nothing. On a false instance a false literal empties a list or drops the score while preserving falsity. Guard each call by nonemptiness and the lower endpoint, force acceptance above its interval subject to that guard, and use the guard alone at width zero. These two cases give correctness by induction. The original selected lower endpoint is shared through every call. Dimension thresholds use constant-size independence tests per group and quadratic prefix tables. Endpoint selection costs at most linear extra per call. This removes the factor for separate blocks, giving $`O_w(P^{w+2})`$, with constants depending on the group bound.

For the three pinned rank estimates use respectively $`D/v\le 12/5,1.201,0.030`$. The first two use width five. The last pin uses five too, but already $`2048\cdot0.030=61.44\lt64`$ permits width four in (1). Hence eleven holds for every fixed $`a\gt6`$ there. In general $`D\le\beta v`$, $`2^s\beta\lt16w`$ and $`w+2\lt a`$ suffice. The two stronger savings on the early part of a dyadic interval in [the grouping proof](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#all-orders-other-caps-and-rounding) are subsequence statements. For example $`1.201\cdot128\gt80`$ and $`0.030\cdot4096\gt80`$ fail the all-orders test at width five using those bounds alone. Neither the exact selector nor these comparisons exclude other designs.

## What can be gained by choosing the graph first

Here is a control on any comparison allowing the host constants to vary between claims. Keep **the same** packing skeleton sequence with a true maximum-degree bound $`d\ge3`$, expansion and coverage constants $`h,\rho`$. Instantiate the admissible degree bound in [HOST](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) by any fixed integer $`\Delta=B\ge d`$. Use

```math
q=2^{32784},\quad L=B+1,\quad A=(4L+2)q^3,\quad
n=\lfloor v/(10A)\rfloor,\quad J_0=1000B .
```

Use the cycle completion from the same skeleton sequence, $`\ell=\lfloor r'/(J_0+1)\rfloor`$ cycles on the $`r'`$ core vertices. The charge stays on the first core vertex. Consider either of these two conventions, chosen before all circuit parameters.

1. **Whole link trees.** Use arbitrary allowed tree shapes. As in the ordered pin, each skeleton vertex owns its socket cycle, tuples, anchor and internal trees, and the interiors of its incident link cell trees for which it is the smaller endpoint. A link cell has $`q^2`$ leaves on the far side. At most $`q^3`$ edges per skeleton link leave the ownership groups.
2. **Split link trees.** For each of the $q$ cells of each inter-socket link representing a skeleton edge, make a rooted full binary tree on the $`q^2`$ tuple leaves at each end. Join the two roots by an edge. All interior degrees are three and the leaf sets are unchanged. Let each end own its half, including its root. Only $q$ edges per skeleton link can cross. The cell is still one tree. Keeping or dropping its full interior for the lower-bound restriction is unchanged. This choice specifies the tree and the ownership used to order requests.

For each convention order the guest requests consecutively by owner, then the four requests of each isolated filler consecutively, then those of the at most four independent filler edges. Match in order to the core cycles listed consecutively. All orders within these rules can be deterministic. The second convention does not require the lexicographic prescription of the first. No conclusion about that particular matching for arbitrary split trees is needed.

**Count the external incidences.** Batch up to $B$ consecutive guest owners together, making $`z=\lceil n/B\rceil`$ batches. Merge any core cycle taking requests entirely from a batch into that batch. Leave all other cycles as separate groups initially. Place each filler vertex with the cycle receiving its first request. All group sizes are bounded in terms of the fixed constants since every owner has bounded size and every core vertex takes just one request. Disconnected groups may be split into their induced components, which adds no crossing edges.

The ownership intervals are consecutive. Each cycle taking a guest request that was not merged straddles at least one batch end, possibly the last guest end. No batch end splits two cycles. At most $`(1000B+3)z`$ guest requests can therefore cross. At most $`\ell`$ isolated fillers meet two cycles, each losing at most three requests. Each filler edge loses at most five edges including itself. The inter-cycle links cost at most $`d\ell/2`$ edges, using the **true** bound on the skeleton. With $U$ twice the guest crossing bound we obtain

```math
\begin{aligned}
D+1 &\le U+2(1000B+3)z+41+(d+6)\ell,\\[0pt]
U &\le d n q^3\quad\text{or}\quad d n q
\end{aligned}
\qquad (2)
```

respectively. Indeed the first skeleton has at most $`dn/2`$ edges. For $`n\ge B`$ use $`Bz\le2n`$, $`40Bq^3n\le v`$ and $`1000B\ell\le v`$. The batch and constant terms sum to at most $`4045n\le dv/(60000B)`$ already for $`q\ge128`$. The core term is at most $`3dv/(1000B)`$. The two guest bounds are at most $`dv/(40B)`$ and $`dv/(600000B)`$ respectively. Thus

```math
D+1\le \frac{3dv}{100B}\quad\text{or}\quad D+1\le\frac{dv}{320B}.
```

By (1), for every positive integer $w$ with $`w+2\lt a`$ these give the respective all-orders savings

```math
s=9+\lfloor\log(wB/d)\rfloor
\quad\text{or}\quad
s=12+\lfloor\log(wB/d)\rfloor .
\qquad (3)
```

Indeed $`512\cdot 3/100\lt16`$ and $`4096/320\lt16`$. With $`w=4`$ and $`B=d`$ this gives eleven and fourteen. Even $`w=1`$ gives a saving increasing with the **choice of constant** $B$ at one fixed degree. The assertion is for each fixed $B$ eventually, with a separate onset.

## The loss in the very same lower bound

The graph change has a measurable cost. Conditional on the three inputs above there is a constant $`c_0\gt0`$ independent of $B$ such that, for every fixed $`B\ge d`$ and all sufficiently large $v$ depending on $B$, simultaneously for every $k$,

```math
\log(2C_k+1)\ge c_0\left(\log v+\frac{v}{B2^k}\right),
\qquad
\log(2C_0+1)=\Theta(v/B).
\qquad (4)
```

Here the implied constants can depend on $`d,h,\rho,q`$ but are independent of $B$. This is a re-evaluation of the [cycle cut calculation](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) and [extraction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#all-scales-on-that-host). A cut of the $Lt$ sockets for an induced packing piece of size $t$ with boundary $b$ splits at most $`b/2`$ cycles. Rounding those cycles changes the number of crossing skeleton links by at most $`db/2`$. If the smaller rounded count is $x$ cycles, then $`hx\le b+db/2`$. A middle cut has $`Lt/3\le L(x+b/2)`$, so $`b\ge ht/(3(1+(d+h)/2))`$, independent of $B$. This cancellation uses the true link degree again.

Here $`A=(4B+6)q^3\le6Bq^3`$ and eventually $`n\ge v/(120Bq^3)`$. At $`t=\lfloor\rho n/2^k\rfloor\ge\lceil\log n\rceil`$ the unchanged disjoint-piece argument gives a lower bound linear in $t$ up to an additive constant for $`\log(2C_k+1)`$. Otherwise $`v/(B2^k)\le(120q^3/\rho)\lceil\log n\rceil`$. Essentiality of every port gives $`C_k\ge P-1`$ throughout. These prove the first assertion. For the reverse estimate when $`k=0`$, enumerate all $`2^{D/2}`$ assignments to crossing edges. AND the corresponding membership bits over groups and OR over assignments. This recognizes global feasibility, and after hull preprocessing it even computes $F$. Sharing the bounded local lists, this costs $`O_B(P)+O(P2^{D/2})`$. For fixed $B$ the additive logarithmic terms are absorbed eventually by $`v/B`$. This proves (4). Also, taking a union of bounded groups of size between $`v/3`$ and $`v/2`$ shows expansion at most $`O_d(1/B)`$.

Consequently the lower comparison reads $`K_a(P)\ge\log P-\log\log P-\log B-O_a(1)`$ with the original skeleton and alphabet constants understood. The gain in (3) across families has a matching $`\log B`$ loss in this estimate. The zero-NOT upper bound in (4) excludes a coefficient independent of $B$ in front of $`v/2^k`$ across these families. In particular no **uniform** additive constant at a fixed $`a\gt3`$ works over all these choices, even with separate onsets. A separate additive constant for **one fixed family** is still possible. Letting $B$ grow with order would also lose the fixed expansion and bounded enumeration costs. No such diagonal choice proves a growing saving here.

## Verification

[Caps.lean](Caps.lean) checks both normalized inequalities from the count hypotheses in (2) and the power-of-two leaf capacity, including the extra rank. Both declarations reported only `propext`, `Classical.choice` and `Quot.sound`. [The replay](replay.py) checks the 1,185-gate preprocessing on all 65,536 local masks against lifted span. On the complete five-vertex graph it compares 3,074 words to span elimination and coherent assignments, including 331 outside both closures. It checks 4,032 selector calculations with small and actual alphabets around powers of two and at batch boundaries. These tests do not prove asymptotics. Graph realization, affine separation, circuit transformations and the deductions from the three premises are hand arguments. Use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/replay.py
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/Caps.lean")
```
