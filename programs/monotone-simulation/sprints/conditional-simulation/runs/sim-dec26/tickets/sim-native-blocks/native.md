# Native application and the missing correctness condition

## One weight under the covering hypothesis

Use the [native placement conventions](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/groups.md#assumptions). HALF-CLIQUE has thresholds $`\lceil v/2\rceil,\lceil V/2\rceil`$ and $`n=\binom v2,N=\binom V2`$ labelled links. For each support, one increasing placement of arity at most $`k=\lceil C_*v\rceil`$ per link obeys $`|F(x)|=c+2|x|`$ everywhere. It places each nonconstant output on its own physical link off the forbidden support. Correctness requires equality of the two clique bits on **every** graph at one old weight in the middle third. Set $`f_v=\sqrt{\ln v/\ln\ln v}`$.

**Consequence of (8) and the use bound.** For the [distributed supports](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md) of size at most $`C_0V^2/(\ln V)^2`$, the required enlargement has order at least $`v f_v`$ under either of the following extra assumptions on the full placement.

* For a fixed $d$ there are $d$ partitions of the $n$ old labels into parts of size at most $Ck$. Each output support is covered by parts of total size at most $Ck$ as in [the theorem](overlap.md#statement). All but $`o(n)`$ labels have product of normalized containing sizes at least $`k^{-1+\epsilon}`$ for some fixed $`\epsilon\gt0`$.

* Alternatively the placement uses [two partitions of arbitrary sizes](reads.md), with at most $Ck$ total group size per output and $`O(nk^a)`$ total incidences of inner answers across the nonconstant outputs, for some fixed $`0\le a\lt 1/6`$. The inner functions must be increasing.

Both assumptions permit completely different partitions on different forbidden supports. The [raw placement](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md#placement-of-an-arbitrary-residual-vector) gives the matching upper order and satisfies both alternatives. For the first, group the old links arbitrarily into parts of size $k$ and at most one smaller part. For the second, raw singletons need only one use per output. The conclusion is a worst-case statement about this placement operation.

Indeed [the necessity (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need) applies for $`V\le c_*v f_v`$ with sufficiently small fixed $`c_*\gt0`$. It gives a reservoir of $`P=\Theta(v^2)`$ old labels, a test word $T$ on the other slots and a physical clique candidate $W$ for which the log deficit of acceptance of the required edges of $W$ with at least $`P/8`$ pivotal deletions satisfies
```math
D_{T,W}\le V\ln2+(l+1)\ln(P+1)+\ln(1/\theta)=V\ln2+o(v).
```
The test averages over $T$ and charges all $`2^V`$ witness choices, upward extensions by at most $`l=O_{C_*}(\sqrt v)`$ links, the central layer and the word fraction $`\theta\ge2^{-14}\lfloor\sqrt v\rfloor^{-1/4}`$. Here an extension adds at most $l$ labels, with up to $`(P+1)^l`$ choices. No partition is selected using the reservoir word.

Restrict each part to the reservoir. The covers only shrink. Under the first assumption proceed as follows. For each partition the retained labels in parts that shrink to less than $`k^{-\epsilon/(2d)}`$ of their old size number at most $`n k^{-\epsilon/(2d)}=o(P)`$ by summation. Thus all but $`o(P)`$ labels meet (7) with exponent $`\epsilon/2`$. The restricted vector has slope two with a new offset on the entire reservoir cube. By (8), $`D_{T,W}=\Omega((P/k)\ln k)=\Omega(v\ln v)`$. This contradicts the upper bound throughout the stated range. Larger $V$ already meet the desired lower bound. Extending the placement conclusion past the range of the necessity would require a separate argument.

Under the second assumption the restrictions preserve the two partitions after discarding empty groups. Fixed inner answers can be absorbed as constants. Total uses for the requirements of any candidate $W$ remain bounded by $`O(nk^a)=O(Pk^a)`$. Thus [the mixed-size result](reads.md) gives the same contradiction without a lower bound on any group size.

Equally, one may assume directly for each $`T,W`$ that a subfamily of conditional mass at least $`\exp(-o((P/k)\ln k))`$ in its nonempty pivotal event satisfies the [certificate version](overlap.md#covers-of-certificates-chosen-after-the-word) on a fixed positive fraction of the labels, with common constants. A list of $`\exp(o((P/k)\ln k))`$ choices of the partitions costs only another lower order term. Without an extra hypothesis the [unrestricted lower order](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md#native-consequence) remains $`v\ln\ln v`$.

## Put the examples on a physical witness

Both [the incompatible partitions](separation.md) and [the transverse array](transverse.md) have $`P\lt 2b^2`$ for large sizes, $`k\le 9b`$, $`o(b^2)`$ requirements, exactly $`2P`$ nonconstant outputs and full-cube mass $`2|x|`$. Use [the earlier packing](https://github.com/amcnamara/research-complexity/blob/2c4469009bb0772185ea562d9e1609c88fa8e7eb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-scores/middle.md#host-the-one-conjunction) with $`v=100b`$, $`V=4v`$ and $`w=\lfloor n/2\rfloor`$. Put the $P$ inputs among the cross links of a fixed balanced old three-partition. Duplicate the other old links raw, leaving the positive cost $`O(k^3)`$. Fix $W$ of size $`V/2`$ independently of all values. Place the required outputs on separate eligible internal links of $W$, all other nonconstant outputs separately outside its internal links. This fits after any $`o(V^2)`$ forbidden links, since internal and external capacities are asymptotic to $`2v^2`$ and $`6v^2`$ respectively and $`2n\le v^2`$.

Fill every other internal link with a high constant. Make the total number of high constants $`c=\lfloor N/2\rfloor-2w`$, feasible since $`c/v^2\to7/2`$ and the number of available constants divided by $`v^2`$ tends to seven. Use low constants elsewhere. All forbidden links are constant, the arity is at most $v$ and the physical weight is central at old weight $w$. The fixed physical witness tests exactly the original conjunction on the reservoir.

**There is a false positive.** Take any reservoir word from the respective pivotal event, shown nonempty in the constructions. If its weight is $z$, choose $`w-z`$ other cross links high and all remaining old links low. This fits for every $`0\le z\le P`$ since there are $`v^2/3+O(1)`$ cross links and $`P\lt v^2/5000`$. The old graph is three-partite and has no half-clique, while its image contains $W$. Thus the vector examples test conservation, support, arity, feasibility of one physical witness and positive cost. Equivalence at one weight remains an independent demand.

## Conditional circuit budget

Retain the hypothetical eventual ordinary size $`n^{A_0}`$. The [separate conversion](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/result.md#exact-cost-of-the-conditional-conversion) also requires, at each sufficiently large chosen $`V=\lceil C_3 v f_v\rceil`$ for fixed sufficiently large $`C_3`$, a single signed source of size at most $`N^{B_0}`$ correct throughout a central band of $`D_{\rm band}\to\infty`$ consecutive weights. Its entire negative support, including links read in both polarities, must satisfy the stated cap. Raw placement and shifts tie those inputs to constants.

With binary AND and OR, unary NOT including input inversions, free wires, fan-out and constants, a block of $`w_0`$ old weights spans $`2w_0-1`$ physical weights. The exact nonuniform budget is
```math
w_0=\lfloor(D_{\rm band}+1)/2\rfloor,\qquad M=\lceil n/w_0\rceil,\qquad
q=\lceil\log_2 M\rceil,\qquad \#\mathrm{NOT}\le q ,
```
```math
\mathrm{size}\le G+MN^{B_0}+2n^2+4(2^q-1)+q+2M+1.
```
Charge the union of positive preparation gates $G$ once, then shifted copies, prefix thresholds, the ordered selector, inversions, masks and the zero guard. The raw choice has $`G=0`$. If $`G=O(n^H)`$ this gives $`O(n^{\max\{H,2B_0+2\}})`$ at fixed exponents since $`N=O(n\ln n/\ln\ln n)`$. The structural lower bound supplies neither the extra signed source nor an improved conditional budget.
