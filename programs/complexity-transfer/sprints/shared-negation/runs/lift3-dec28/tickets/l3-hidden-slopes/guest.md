# What the hidden trees cost after attaching permissions

**WINDOW · circuit · candidate.** Use the [same experiment, raw ports, placements and detector](detector.md#the-comparison-and-the-words). The placement is not supplied. Below $t$ bounds the number of owners in any attached expanding permission block. There may be many blocks. A single family of circuits works at each bound $t$ simultaneously for all the placements below it. Lower claims retain [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

## One answer after sharing

Let $`\mathcal Q_t`$ be the preceding placements where each block is connected, induced in the owner skeleton and has at most $t$ owners and the fixed positive expansion lower bound. Include all ternary settings and the allowed padding. Block sizes can differ. Write $`U_t=\mathcal Q_t\cap U`$ and $`V_t=\mathcal Q_t\cap V`$. Put $`V'_t=\downarrow V_t\cap\{I=1\}`$, using the [upward guard](detector.md#one-upward-guard). In particular $`V_t\subseteq V'_t`$. We obtain the following decisions. Each line specifies a *single* output.

| Decision | Required ones | Required zeros |
|---|---|---|
| $`F_-\lor(F_+\land(C\lor A))`$ | $U$ | $`(V\setminus Z)\cup V'_t`$ |
| $`F_-\lor(F_+\land E)`$ | $`(U\setminus Z)\cup \uparrow U_t`$ | $V$ |

Here $C$ is (1) in the detector, $E$ is its [opposite test](detector.md#opposite-guarantee-without-a-guard), and the two guest contributions are constructed below. The second line provides one evasion with **all negatives**. In the first line the guard qualification matters. A downward deletion can leave only the zero choice on a main vertex other than the demand site, eliminating every short direction there. Even at the demand vertex a singleton enabled unit removes the guard. Thus coverage at an original failure does not imply coverage on every subword by that line. The two lines do not supply a rule for choosing between them on a fresh word of $Z$.

Let
```math
 B=1+\log_2\max(1,t/\ell),\qquad
 w=\max(1,\lfloor c\ell/B\rfloor),
```
for a sufficiently small **fixed** $`c\gt0`$. The raw residual part, and separately the entire computation including the pair, use at most
```math
 O(P^4)\ \text{gates},\qquad
 \ell-\log_2 w+O(1)=\ell-L+\log_2 B+O(1)\ \text{NOTs}. \qquad (2)
```
When $`B=o(\ell)`$ the gate estimate improves to $`O(P^{7/2})`$. The following are all-orders restricted upper bounds, hence also fit the literal eighth power with the replay slack $`o(P^8/L)`$.

* All hidden expanding attachments through $`t=2^{O(\sqrt{\ell})}`$ reach the midpoint or better. One may cap the chosen width at a sufficiently small multiple of $`\sqrt{\ell}`$ for that target.
* For $`t=O(\ell)`$ use width of order $\ell$ and obtain the upper endpoint. Even at $`t=\ell^{O(1)}`$ the loss from the endpoint is at most $`\log_2 L+O(1)`$.
* More generally every $`t=P^{o(1)}`$ gives an unbounded saving at one exponent. A restriction on a subsequence gives the same conclusion only there. When $`t=P^{\Omega(1)}`$, including the whole block, this estimate only gives $`\ell+O(1)`$. It supplies no improved unrestricted bound.

## Computing the guest contributions

Use the guest graph before request matching with every request as a boundary coordinate. Only anchor requests matter to the core test.

1. For each anchor request $e$, take every listed region containing its guest endpoint. On each ask for an assignment in the affine hulls there with $e$ set to one, all other boundary coordinates free. AND these answers for $e$, then OR over $e$ to give $A$. Include singletons. A coherent guest assignment with any nonzero anchor request passes. On a failed placement any such request is either forced to zero at an unused anchor or belongs to a failed block. Some region contains that entire block. The block's other boundary coordinates are pinned to zero on its side. Its equations imply that this request cannot be one. This persists for every deletion, by hull inclusion.
2. For $E$ use the same regions. Now ask for an assignment in the **direction spaces** at every site there, with $e$ one and all other boundary coordinates zero. OR over the regions at each request. Extend any such response by zero outside the region. This is sound for [the unit supplied to the core](detector.md#opposite-guarantee-without-a-guard) on arbitrary words. A successful block sends one on its marked request while all other boundary coordinates are zero. Every list in that block contains zero. The solution extended by zero therefore certifies the corresponding test in a containing region, even if that region cuts other blocks. Direction spaces only grow under added ports.

Both families are increasing on all raw guest inputs. They use no exterior data to choose a region. The two core arguments now prove the table.

## Growing sets of centers

Use the [Lift2 net](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md) with a radius depending on $t$. Each block has at most $`D t`$ vertices including its reserved anchors, with $D$ a host constant, and has expansion at least a fixed $`h\gt0`$ in the guest. Use the [connected owner rounding](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#cover-all-regions-without-determining-the-partition) on all retained tuple and tree vertices, even when a retained unit tree has only zero stars. These extra vertices have no effect on the permission criterion.

Fix $`0\lt\delta\lt1/16`$. Take $`r=\lceil C_0 B\rceil`$ for a sufficiently large constant $`C_0`$. A maximal set of centers at distances greater than $`2r`$ within the block covers it at distance $`2r`$. Unless a ball has already exceeded half the block size it grows by a factor at least $`1+h/4`$ each step. Disjoint radius-$`r`$ balls therefore give at most $`1+Dt/(1+h/4)^r`$ centers. Join them by paths of length at most $`4r+1`$ along a tree of adjacent nearest-center parts. This yields a connected set of size at most
```math
 1+(4r+1)Dt/(1+h/4)^r \le \lfloor\delta\ell\rfloor .
```
Indeed $`t\le\ell 2^{B-1}`$ and the coefficient of $\ell$ in the second term tends to zero uniformly for $`B\ge1`$ as $`C_0`$ increases.

When $`B=o(\ell)`$, list the guest radius-$`2r`$ neighborhoods of all connected sets up to this size. The double tree walk counts at most $`v4^{2(j-1)}`$ sets of size $j$. Including singletons, at most $`P^{5/4}`$ regions occur eventually. Their port counts $a$ satisfy
```math
 a\le \ell 2^{O(B)}.
```
We use this same rule up to $`B\le c_1\ell`$, where $`c_1\gt0`$ is fixed so small that $`a\le P^{1/4}`$ eventually in that range. Thus at most $`N=P^{3/2}`$ regional predicates per direction are needed, counting each request-region pair. For $`B\gt c_1\ell`$ simply take one region, the whole guest, and choose $`c\lt c_1`$, so $`w=1`$. There are then $`O(P)`$ predicates.

The [earlier growing-ball estimate](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#one-test-for-all-bounded-radius-placements) already prices radius $`o(\ell)`$ for local odd components. Using a connected set of logarithmic size instead of a single center changes the radius from order $`1+\log_2 t`$ to order $`1+\log_2\max(1,t/\ell)`$ in this upper estimate. The main obstruction here need not be local. Its parity runs through a linear-sized hidden core.

## Price of the physical gates

For $`B\le c_1\ell`$, a regional test on $a$ ports has signed size $`O((a+1)^3)`$. Write the constant local affine or homogeneous equations and use binary elimination with quadratic work per column, including pivot choice and broadcasting. For $`w\ge2`$ the number of cleared sets in the [shared clipping construction](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) satisfies
```math
 \sum_{i=0}^{\min(a,w)}\binom ai\le P^{1/2}.
```
Enlarge $a$ in the count to an integer upper bound $`a_0=\lceil \ell 2^{C_2 B}\rceil`$ for a fixed $`C_2`$. Then $`w\log_2(ea_0/w)\le(c\ell/B)\log_2(ea_0 B/(c\ell))\le\ell/2`$ by taking $c$ sufficiently small. This follows by monotonicity up to $`a_0`$ and $`c\log_2(1/c)\to0`$. At width one the count is at most $`1+P^{1/4}`$.

Compute the unary thresholds of $`|x_I|+wf(x_I)`$ for each regional predicate $f$ with support $I$. At threshold $j$ it is the signed test in the band $`[j-w,j-1]`$ and the constant answer on either side. Replace a negative literal by clearing that coordinate and shortening the band from above, sharing by cleared set at each threshold. On true words a correct high negative literal clears an absent bit, so cannot lose the answer. On false words an incorrectly supplied high literal at a present bit would require a true answer on a smaller word still below the new upper cutoff, impossible by monotonicity and induction. At zero width only the lower cut is needed. Push signs to literals using both rails. All physical gates here are positive. Append the outside raw bits to the unary table by binary insertion. At cut $`(i+1)w`$ the new table gives $f$ exactly when $`\lfloor |x|/w\rfloor=i`$.

With $`M=1+\lfloor P/w\rfloor`$ the total positive cost over these predicates, including routing and storage in wires and gates, is
```math
 O\big(N((a_{\max}+w+1)(a_{\max}+1)^3 P^{1/2}+(P+w)^2+M)\big)
 = O(P^{7/2}).
```
Here $`a_{\max}\le P^{1/4}`$. For the whole guest at $`B\gt c_1\ell`$ instead use exact raw weight. All input complements follow from the chosen weight by testing the sum omitting each input, at cost $`O(P^3)`$ for all tables and flags. Each signed guest calculation costs $`O(P^3)`$ with two rails. All requests together cost $`O(P^4)`$.

Before sharing, independent selectors for the reviewed pair and the detector use the sum of their NOT counts. Making separate positive copies at every refined interval also multiplies the binary upper estimate by $`O(M)`$. Instead refine the fixed raw grids by the union of their endpoints, including the reviewed width $`w_0=\Theta(\ell)`$. The refinement has $`M'=O(M)`$ cells. Generate thresholds once in $`O(P^2)`$ gates. The [reviewed selector](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) takes $`4(2^k-1)`$ gates with $`k=\lceil\log_2 M'\rceil`$ NOTs by padding its binary tree. OR refined flags to get the two sets of original flags. Keep each positive network once, add $`O(P^3)`$ for the shared core and at most one more NOT for the guard. The guest OR or unit connections, demand tests, and the final binary AND and OR are included. This proves (2). No sum of NOT counts is inferred from a lower bound on a part.
