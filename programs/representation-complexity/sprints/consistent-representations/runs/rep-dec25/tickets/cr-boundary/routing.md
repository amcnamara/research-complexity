# A restriction on the tree orders carrying the probability mass

SYNTH · `rep-dec25/cr-boundary` · [robust](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Consequence for the receiving test.** Consider the [six-bit stationary instrument](../cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1`, after independent uniform replacement with $`\tau_N\to0`$. Fix $`0\lt\eta\lt1`$ and whole-word TV tolerance $`0\le\delta\lt1`$. A successful globally normalized list with at most $`\exp(N^{1-\eta})`$ scalar complex squares of polylogarithmic width must place probability weight at least $`1-\delta-o(1)`$ on terms with this property.

> Join each consecutive pair of time positions by its unique path in that term's tree. One can omit $`O(N^{1-\eta})`$ pairs in all so that **every** tree edge is used by at most $`O(\log\log N)`$ remaining paths.

Each term can use a different subcubic tree and leaf order fixed before observing the word. Each physical bit labels one leaf. There is no discarded local index. Width counts virtual edge dimension, and the external label costs $`\lceil\log_2 M\rceil`$ bits for $M$ terms. The conclusion is necessary only. Chronological trees satisfy it immediately. [Boundary (3)](boundary.md#the-test-and-the-obstruction) explains why the spectral test itself cannot decide the polylogarithmic-width threshold when every term has full redesign.

## One collection of omitted pairs per term

Let $P$ denote the target and $`Q=\sum_j w_j Q_j`$ the proposal with its nonzero squared terms normalized separately. Assign to tree edge $e$ of a term capacity $`u_e=\ln W_e`$, with $`W_e`$ its dimension. For a split $C$ of leaves, let $`U(C)`$ be the minimum sum of capacities of a separating set. Contracting after fixing the cut indices gives scalar rank at most $`e^{U(C)}`$.

First take one law admitting the lower estimate

```math
 J(P,C)\ge \lambda b(C)-a,\qquad\lambda\gt0,\quad a\ge0 ,
 \qquad (1)
```

where $`b(C)`$ counts the separated pairs in a prescribed graph of demands on the leaves. For the physical path in [boundary (5)](boundary.md#quantitative-estimate-for-the-receiving-source), $`\lambda=\kappa(1-\tau)^4`$ and $`a=\ln6+10\lambda`$. For every tree define

```math
 D_T(\lambda)=\max_C \{\lambda b(C)-U(C)\}.
```

Include the trivial split, so the deficit is nonnegative. [The affinity bound (1)](boundary.md#the-test-and-the-obstruction) gives $`A(P,Q_j)^2\le\exp(a-D_{T_j}(\lambda))`$. The maximizing split can be chosen separately **after seeing each tree**.

For $`0\lt\xi\lt1`$, call a term bad if $`D_{T_j}(\lambda)\gt L=a+\ln(M/\xi^2)`$. Allocate the common mass $`\min(P(x),Q(x))`$ proportionally to $`w_jQ_j(x)`$ at each word, skipping zero denominators. The amount $`m_j`$ received is at most $`w_j`$ and at most $`\sqrt{w_j}\,A(P,Q_j)`$, since its summand is at most each of $`P(x),w_jQ_j(x)`$. Summing the latter bound over bad terms by Cauchy–Schwarz gives at most $`\xi`$. The common mass totals at least $`1-\delta`$. Thus at least $`1-\delta-\xi`$ proposal weight lies on terms with deficit at most $L$.

**Greedy deletion.** For a tree of deficit at most $L$, start with all demands. While any edge carries strictly more than $`4u_e/\lambda`$ current paths, select it and remove all pairs using it. Each edge is selected at most once. If $s$ pairs in total were removed, the selected edges have total capacity $`U\le\lambda s/4`$. Removing the selected edges from the tree disconnects the endpoints of every deleted pair. Color the remaining components independently with fair bits. The induced leaf split costs at most $U$ and separates each deleted pair with probability one half. Averaging (1)'s geometric deficit constraint over these colorings gives

```math
 \lambda s/2\le U+L,\qquad
 s\le4L/\lambda .
 \qquad (2)
```

This charges the slack **once** over all tree edges. Take $`\xi=1/N`$ for the opening conclusion. The same proof works if actual edge ranks replace bond dimensions, by factoring along the tree.

**Reverse test.** If deleting $s$ demands leaves at most $`u_e/\lambda`$ paths per edge, any separator counts every remaining separated demand at least once, so $`D_T(\lambda)\le\lambda s`$. In particular if $`J(P,C)\le\Lambda b(C)+a'`$, the same deletion guarantee with $`u_e/\Lambda`$ bounds the maximum log spectral advantage $`J(P,C)-U(C)`$ by $`\Lambda s+a'`$. Together with [boundary (5)](boundary.md#quantitative-estimate-for-the-receiving-source), this prices the test up to absolute changes in the capacity scale and an additive phase cost.

### Five-position control with different cuts per hidden phase

For the [starting law](../cr-homogeneous/windows.md#one-binary-instrument-and-synchronization) at `3065c558e05d1dd2d9a89eaf0e0a3b668f2f507f` apply (1) at each phase separately using [boundary (6)](boundary.md#the-starting-control-on-the-original-five-position-source). Now the demand graph is the union of the two paths in their deinterleaved orders. Use $`a=0`$ and $`\lambda=(1-\tau)^4\min(64/(3\cdot169^2),4r_*^2/9)`$.

For target $`P=\sum_i \mu_i P_i`$ with five phases, distribute the overlap to **pairs** of phase and term by multiplying at word $x$ by

```math
 \frac{\mu_i P_i(x)}{P(x)}\frac{w_j Q_j(x)}{Q(x)}
```

where the common mass is positive. The resulting entries satisfy $`m_{ij}\le\sqrt{\mu_i w_j} A(P_i,Q_j)`$ and have row and column sums bounded by $`\mu_i,w_j`$. Use $`L=\ln(5M/\xi^2)`$ and the deficit for each phase on each term's tree. Bad pairs receive at most $`\xi`$ in total. Hence at least $`1-\delta-\xi`$ proposal mass sits on trees satisfying (2) for **some** phase. No simultaneous success over phases or revealed phase is assumed. A cut of a given term may now depend on the target phase as well.

This distinction can matter even on a path. Concatenate the five residue classes of a 100-bit word, putting even frames before odd frames within each class. For each possible fifth stream one prefix separates all 19 successive pairs. Every prefix has zero such crossings for at least four choices of the stream. This control concerns the fifth-stream statistic alone.

## Controls on the same six-bit process

**1. A list cost hidden from every individual edge.** Let each term use a path order formed by consecutive blocks of $`B=2\lceil\ln^2 N\rceil`$ physical positions, shortening the last block. Within a block put the odd positions together and the even positions together, in either order, with arbitrary internal permutations. Each path edge separates a prefix of this order, so $`b(C)\le B+2`$. A leaf edge has at most two crossings. Thus every single-edge score is $`O(B+1)`$ by (5). This is smaller than the allowed log-list budget $`N^{1-\eta}`$. Instead separate all odd positions from all even ones. Then $`b(C)=N-1`$ and cutting at most $`2\lceil N/B\rceil`$ path edges suffices on each tree. Consequently [boundary (2)](boundary.md#the-test-and-the-obstruction) gives

```math
 \ln M \ \ge\space
 \kappa t^4(N-11)-\ln 6-2\lceil N/B\rceil\ln W+2\ln(1-\delta).
 \qquad (3)
```

At retention bounded below and polylogarithmic width this forces exponential list size. Individual terms can also use different splits. For example alternate the two colors within each block in physical time with a separate starting color per term and block, then group by color within blocks. This still has at least $`N-\lceil N/B\rceil`$ physical crossings and the same separator cost. The chronological path avoids this test because splitting alternating bits costs a linear number of edges at uniform bond dimensions.

**2. Uniform leaf relabeling.** Fix any tree shape per term and give each shape a uniform random labeling. Each subcubic tree has an edge with between one third and two thirds of the leaves on one side. To see this, move toward any component containing more than half the leaves until none exists. The largest remaining component has at least a third. For large $N$ this gives the desired edge. Its colors are a uniform string conditional on the side size. Generate it by independent bits of bias that side fraction and condition on their sum, a mode with probability at least $`1/(N+1)`$. Every specified string therefore has probability at most $`(N+1)(2/3)^N`$. The number with at most $`(N-1)/10`$ changes is at most

```math
 2\sum_{j\le(N-1)/10}\binom{N-1}{j}
 \ \le\ 2(10/9)^{N-1}9^{(N-1)/10}.
```

Multiply the binomial terms by $`(1/9)^j`$ to get the bound. Since $`(10/9)9^{1/10}(2/3)\lt1`$, except with exponentially small probability every term of any such subexponential list has a linear-crossing edge. A union bound suffices without independence between labelings. At retention bounded below and $`\ln W=o(N)`$, (2) of [boundary.md](boundary.md) then forces TV tending to one, even if entries and weights are chosen after seeing the labels. This controls typical orders only.

**3. Width one, both noise endpoints.** Every split has rank one for a normalized product term. Use the alternating split at no rank cost. Then $`\ln M\ge\kappa t^4(N-11)-\ln6+2\ln(1-\delta)`$ even with full redesign. In the opposite regime $`Nt^4\to0`$, use at most six product terms, one for each phase's individual bit marginals. At fixed phase the divergence to their product is the sum of the information of each bit about preceding bits. The panel proof of [boundary (5)](boundary.md#upper-estimate-by-conditioning-on-the-remote-observations) bounds it by $`K_{12}Nt^4`$. Pinsker's inequality and mixture convexity give vanishing whole-word TV. At complete replacement one fair product is exact. These endpoints do not characterize the transition at all intermediate constants.

## Checks

[Boundary.lean](Boundary.lean) checks four finite implications with only `propext`, `Classical.choice` and `Quot.sound`. Besides the two in [boundary.md](boundary.md#verification-boundary), `badMass` bounds mass on a finite set of bad pairs from their squared-affinity upper bounds and `greedy` charges all removed links in one averaging step given the crossing and overload premises. The coupling, geometry, counting and application to the sources are hand proofs.

[crossings.py](crossings.py) checks 163,820 colorings with phase, an overlap coupling including zeros, the distinct-prefix example and an alternating-frame example with 107 successive fifth-stream crossings for 17 paid edges. It enumerates all component colorings up to complementation on 120 small trees with generated capacities. Fifty-two have a strictly larger deficit using multiple edges than using one. It also tests the covariance and panel calculations in [boundary.md](boundary.md). Use the [pinned environment](projections.md#checks).

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-boundary
python3 -B "$ticket/crossings.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Boundary.lean")
```
