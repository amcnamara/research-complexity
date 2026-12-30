# The same earlier labels at every split

Use [the order test (1)–(2)](congestion.md), the two versions of [the open price family](prices.md) or [the finite family](germs.md). Use the term *copy* for one inverse relabelling $`P_s`$ of the price coordinates. The fixed graph contains **one** common subgraph $`B`$ for all copies. It is minimum for the canonical restriction in question. In the near-equal square case take copies of just one of the two orientations, choosing that orientation as canonical for the test. This retains at least half the requested partitions. We can instead take all partitions with $`q=p+1`$ and ordinary near-equal weights, or with $`q=p`$ and the distinguished column.

Here is a stronger assertion than a high average multiplicity. All the permitted minimum source sets can be identified across all copies, including the ones chosen after previous eliminations. This supplies one simultaneous choice with identical charges. There is no requirement that two independently made choices match.

## Exact identification of the histories

Let $`w(u,X)`$ be the canonical price in (11). Use $`P_s w(u,X)`$ for the test at split $`s`$. All copies have the **same** $`u`$ in these coordinates. In the finite version intersect the finitely many neighborhoods after taking inverse images under $`X\mapsto w(u,X)`$. This leaves a nonempty open box about the fixed weight matrix. In either version choose $`X_0`$ in this box avoiding every proper zero set of a formal gap on every such weight patch. The points for all orders can therefore be chosen together. The indispensable-label statement for the finite version continues to concern the designated central prices, which need not be generic.

Order the graph with all first preprocessing through (13) first, then $`B`$ contiguously, then the optional finer tests, input clips, exterior graph and output clip. In the test of (32) in [the parent](../surviving-interactions/pools.md) at `4091a321146c974759784d3e4f61485855327764` supply just the first preprocessing signs initially. At a given split these signs are known in advance with **zero bits about $`u`$**. This step does not remove their cost from the graph.

1. On a full ambient neighborhood this substitution gives the linear map $`P_s^{-1}`$. Increments, including every single price and every pair price, enter the same physical input of $`B`$ in the same coordinates after transport. The slots at each label in $`B`$ have identical expressions in those inputs and earlier readings. For any consistent orientations its normalized raw rows and triangular matrix are identical in the canonical coordinates.
2. Every incident open continuation in $`B`$ transports to every copy. The finer tests if present and the input and output clips are strict near the test points. All exterior comparisons have identically zero gaps there. In particular every exterior tie has zero auxiliary raw row, regardless of its resolution, and none of those comparisons feeds $`B`$. The output on these neighborhoods is precisely $`B`$. An incident ambient gradient $`v`$ transports to $`P_s v`$, a binary word on singles with its own pair products. This works for **every** winner and in reverse. The pair evaluated against a transported increment has its original value, including the nonzero reading of the single mixed entry in (11). Crossings between different orders within each split are preserved. Even across different splits every pairing is the ordinary ambient pairing of an actual winner and a price increment, with relative permutation $`P_s^{-1}P_{s'}`$.
3. Supply any further identical list of true strict labels in $`B`$ on these corresponding orders. For normalized gaps $`Lw+Nh`$ with hinge readings $`h`$, eliminate labels $`Q`$ with positive-bit diagonal $`D_Q`$. On the remaining labels $`R`$ the new raw and interaction matrices are

```math
 \begin{aligned}
 H_Q&=(I-D_QN_{QQ})^{-1}D_Q,\\[0pt]
 L'&=L_R+N_{RQ}H_Q L_Q,\qquad
 N'=N_{RR}+N_{RQ}H_Q N_{QR}.                                             \qquad (19)
 \end{aligned}
```

   This is forward substitution, including every induced path through $`Q`$. By strictness it preserves the full local function and all its actual incident gradients. It also gives identical auxiliary rows in canonical coordinates for all the remaining labels of $`B`$. Ties are retained. Their zero outgoing bits for auxiliary slope calculations need not describe any one actual ambient continuation.
4. Consequently every permitted projected group in $`B`$, the start of each interval in the remaining order and the entire matrices $`S,F,Z,S-F`$ in (2) agree for matched choices. An interval ending in $`B`$ after the first substitutions cannot contain a later test. The earlier columns of $`Z`$ are precisely physical names in $`B`$. The assertions hold also when columns with zero actual auxiliary raw slope are excluded. Thus **the families of all minimum sets** in [equation (30)](../surviving-interactions/windows.md) at the same pin agree. Select any member, supply its true strict signs and repeat step 3. Arbitrary prescribed common pools, either global orientation, and any number of matched rounds work by induction.

This identifies even the signed coefficients in each use. If zero-slope columns were excluded, each selected label $`j`$ has some $`Z_{ij} S_j\ne0`$ in that round. No replacement slope from the minimization is substituted into the true scalar. A term can still cancel against other columns. Neither realizability of the auxiliary word nor an individual effect on the final scalar at this particular order follows from this calculation.

## Quantities on the full target

Let $`h_B`$ be the cost of $`B`$, either $`h`$ or $`h_*`$. The entire graph costs $`O(g)`$, where $`g`$ is the minimum on all real prices, and $`h_B\le g`$. For the open regions the cost is at most $`(2+o(1))g`$. We may apply the parent's estimates to $`B`$ **alone**. Their hypotheses use the fixed raw map, a common weight patch, the genuine crossed pairs (1), and triangular substitution. All are local here. The same estimates can then be read in the full graph after the specified preprocessing signs. In particular there is no cost assumption on the exterior graph in the following implication.

If $`h_B\le C a L`$ and $`k\le n^{1-\gamma}`$ for fixed $`C`$ and $`0\lt\gamma\lt1`$, use the good orders of (32). Outside a $`2^{-\Omega(a)}`$ fraction of orders, every matched history of [the rounds in (3)](congestion.md) satisfies

```math
             A_s=A_{s'}\quad\text{for every }s,s',
             \qquad \left|\bigcap_s A_s\right|=\Omega(a L).              \qquad (20)
```

This includes matched histories selected for maximum avoidance of a given small pool. For each split separately every one of the labels of $`B`$ is also necessary somewhere on the indicated restriction against fixing either slot, by [interior recovery](regions.md#what-is-indispensable) or [minimality at the centers](germs.md#why-the-whole-scalar-stays-correct). In the latter case the witness for a given fix can be transported to every split. It can depend on the fix. Equation (20) and this necessity result have different witnesses.

There is a version without the counting assumption. For $`k h_B\le a n^{1-\xi}`$, fixed $`0\lt\xi\lt1`$, start with no further advice and at each step take any minimum set on a permitted large independent group. Stop the first time a zero correction is chosen. All nonempty sets contain fresh strict positives and a stop is possible at latest when none remain. By [equation (5)](congestion.md), except on a $`2^{-\Omega_\xi(a)}`$ fraction, **every** matched history to this stop shares at least

```math
                    \Omega_\xi\left(
                    \frac{aL}{\log_2(2+h_B/(aL))}\right)                 \qquad (21)
```

different physical labels across all copies. For $`k=1`$, failure of the size premise already gives $`g\ge h_B\gt a n^{1-\xi}`$.

These arguments give a precise limitation on adding across roles. A bound of $`o(m)`$ on the multiplicity of every label for arbitrary choices of the pivots fails on these synchronized families whenever (20) or (21) applies. Even an optimized simultaneous choice in an arbitrary counting-size graph has the obstruction (3) for joint distributions with uniform marginals. This does not prove a counting-size realization exists. The representation comparison uses *unknown minima* and costs a constant factor. An obstruction specific to global minimizers, or one using many sufficiently incompatible choices of orders within a split, is not ruled out. A hypothesis about indispensable labels at a single order after arbitrary redesign would require a separate definition and proof.
