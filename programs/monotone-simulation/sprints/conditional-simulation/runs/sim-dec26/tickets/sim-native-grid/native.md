# What transfers to native HALF-CLIQUE

## A common placement

Use [the one-weight conventions](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/groups.md#assumptions). The labelled link counts are $`n=\binom v2`$ and $`N=\binom V2`$, with clique thresholds $`\lceil v/2\rceil`$ and $`\lceil V/2\rceil`$. Given a forbidden physical support, choose **one** increasing placement whose weight is $`c+2|x|`$ everywhere, with support at most $`k=\lceil C_*v\rceil`$ per physical output for a fixed $`C_*\gt0`$. Each nonconstant output occupies its own link off the forbidden support. The native bits must agree on every graph at one old weight in the middle third. Write
```math
f_v=\sqrt{\ln v/\ln\ln v}.
```
Allow the map and the fixed partition data to depend on the forbidden support.

For any fixed $`C_0\gt0`$, consider [the distributed supports](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md) of size at most $`C_0 V^2/(\ln V)^2`$. The worst-case order of required $V$ is $`\Theta(v f_v)`$ under either of the following additional assumptions on this placement.

* The two fixed partitions on the old links have degrees $`\Theta(\sqrt k)`$ and intersections at most one. Each output has a list of $`O(\sqrt k)`$ stars covering its support. Across all nonconstant outputs the [one-sided answer hypothesis (15)](answers.md) holds with $n$ in place of $P$. This allows arbitrary computation on the freely read side of each list.
* With the same partition and list bounds, fix a partition of the stars into classes. Except for $`o(n)`$ old labels, every label has both endpoints in one class, and **each** output using it lists at most $`\sqrt k/L`$ stars from that class, where $`L=\exp(f_v)`$. This is a sufficient condition for [dispersed selection (8)](selection.md). It allows arbitrary functions of the listed bits subject to monotonicity and conservation.

Indeed, for $`V\le c_* v f_v`$ at a sufficiently small fixed $`c_*\gt0`$, [necessity (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need) supplies a common reservoir of $`P=\Theta(v^2)`$ labels. For some test word $T$ on the other slots and one physical clique candidate $W$, the required outputs internal to $W$ give an event of acceptance with at least $`P/8`$ pivotal reservoir labels whose deficit satisfies
```math
D_{T,W}\le V\ln2+(l+1)\ln(P+1)+\ln(1/\theta)
= V\ln2+o(v).
```
This averages over the test words and charges all $`2^V`$ witnesses, at most $`(P+1)^l`$ upward extensions with $`l=O_{C_*}(\sqrt v)`$, the central layer and the covered fraction $`\theta\ge 2^{-14}\lfloor\sqrt v\rfloor^{-1/4}`$. There is one conjunction for each $`T,W`$, with no relabelling based on the free word.

Take the original stars restricted to that reservoir, keeping empty stars as indices if needed. There are still only $`O(P/\sqrt k)`$ per side, the upper degree and intersection bounds are unchanged, and the weight still has slope two on the full free cube. For (15) the projections and long-list counts use $`n=O(P)`$, and the group size and total use bounds only decrease. In the last, forced-deletion step of [the proof](answers.md#give-a-broken-output-only-one-insertion-per-group), instead of counting rows by their original lost labels, discard those containing fewer than $`\gamma\sqrt k`$ remaining bits. Over both sides this discards at most $`O(\gamma P)`$ by the number of stars. Choose fixed $`\gamma\gt0`$ small enough to lose less than $`P/100`$. The error in (14) is still uniformly vanishing and the proof gives $`D_{T,W}=\Omega(v\ln v)`$. For the second assumption the [restricted selection argument](selection.md#adaptive-choices) uses just the upper degree, number of vertices and list bounds. Discarding the $`o(n)`$ exceptions leaves at least $`P/9`$ dispersed pivots eventually. Hence $`D_{T,W}=\Omega(v f_v)`$. Both comparisons imply the stated lower bound, including larger $V$ outside the range of the necessity. No stronger order follows by extrapolating past that range.

The [raw placement](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md#placement-of-an-arbitrary-residual-vector) achieves the upper order and needs only one listed star per nonconstant output. For example let $`r=\lfloor\sqrt k\rfloor`$, $`h=\lfloor n/r\rfloor`$. On $h$ row and $h$ column indices modulo $h$ use the $r$ cyclic matchings of offsets $`0,\ldots,r-1`$ and the first $`n-rh`$ edges of the next matching. This is simple with degrees $r$ or $`r+1`$ eventually. Assign the links to the edges arbitrarily. Use one common class of all stars and read the single input freely from its row.

The second premise can instead be tested uniformly for each $`T,W`$ on a conditional fraction $`\exp(-o(v f_v))`$ of its nonempty pivotal event, requiring $`\rho P`$ dispersed pivots with the common-per-position certificate choices of (8). A list of $`\exp(o(v f_v))`$ fixed partitions of the stars loses another lower order term by the union bound. For choices made after querying reservoir labels use (10) with its explicit success probability and information charge. Neither grid covers alone nor an appropriate exposure for every conjunction have been deduced for unrestricted placements. Their [earlier lower bound](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md#native-consequence) remains $`\Omega(v\ln\ln v)`$.

## Physical control

The strongest [example (17)](responsive.md) has $`P=4b^2`$, $`k=8b`$, $`bu=o(b^2)`$ requirements, weight $`2|x|`$ and positive size $`O(k^3)`$. It can be hosted as one physical conjunction by [the earlier packing](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/native.md#put-the-examples-on-a-physical-witness) with the following counts. Take $`v=100b`$, $`V=4v`$, $`w=\lfloor n/2\rfloor`$. Put the $P$ labels among cross links of one fixed balanced old three-partition. Send each remaining link twice by raw wiring. Choose one fixed $W$ of size $`V/2`$. Use distinct eligible links internal to $W$ for just the required outputs and distinct eligible noninternal links for all other nonconstant outputs. Capacities are asymptotic to $`2v^2`$ and $`6v^2`$ respectively after excluding $`o(V^2)`$ links, and $`2n\le v^2`$.

Put high constants on all remaining internal links. Choose the other constants to reach $`c=\lfloor N/2\rfloor-2w`$ high constants altogether. This is feasible since $`c/v^2\to7/2`$ while $`(N-2n)/v^2\to7`$. All forbidden links are constant. The physical weight is central at old weight $w$. The two grid partitions extend to all inputs by the cyclic construction on the remaining labels, keeping the original copies separate.

At a reservoir word from (17) of weight $z$, fill $`w-z`$ further old cross links and leave all other inputs low. This is possible for every $`0\le z\le P`$, since $`P=v^2/2500`$ and there are $`v^2/3+O(1)`$ cross links. The old graph is three-partite and has no half-clique. Its image contains $W$. This **false positive** separates the structural example from the correctness specification even at a single weight.

## Exact cost with the additional source hypothesis

Retain the hypothetical eventual ordinary size bound $`n^{A_0}`$. As in [the signed-band conversion](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/result.md#exact-cost-of-the-conditional-conversion), also assume for every sufficiently large chosen $`V=\lceil C_3v f_v\rceil`$ at a sufficiently large fixed $`C_3`$ one signed source of size at most $`N^{B_0}`$ correct throughout a central band of $`D_{\rm band}\to\infty`$ consecutive weights on **all** physical graphs. The whole negative support, including links of both polarities, must satisfy the size cap above. Raw placement and shifts make all of those inputs constant.

For binary AND and OR, unary NOT counting input inversions, and free wires, fan-out and constants, an interval of $`w_0`$ old weights spans $`2w_0-1`$ physical weights. A single exact output has
```math
w_0=\lfloor(D_{\rm band}+1)/2\rfloor,\quad
M=\lceil n/w_0\rceil,\quad q=\lceil\log_2 M\rceil,\quad
\#\mathrm{NOT}\le q,
```
```math
\mathrm{size}\le G+MN^{B_0}+2n^2+4(2^q-1)+q+2M+1 .
```
Charge the union of positive preparation gates $G$ once, each shifted source separately, then the prefix thresholds, ordered selector, inversions, masked union and zero guard. The raw choice has $`G=0`$. If $`G=O(n^H)`$, one polynomial bound is $`O(n^{\max\{H,2B_0+2\}})`$ since $`N=O(n\ln n/\ln\ln n)`$. All exponents are fixed. The placement argument neither proves the signed-source premise from ordinary size nor lowers this NOT budget. It makes no transfer to K3.
