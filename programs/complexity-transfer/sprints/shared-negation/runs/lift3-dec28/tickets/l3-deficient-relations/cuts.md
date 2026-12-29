# A barrier for freely chosen propagation trees

**PRIOR · compare · candidate.** In the [fixed model](states.md#model-and-local-tables) there is a single family of coupled affine tests on which **no choice of subspace and binary propagation tree** keeps both dimensions in (2) of [the positive construction](states.md#charged-dimensions) small. The choice may be different for every input. The conclusion survives exact contraction into arbitrary small bags, invertible changes of state coordinates and removal of every local tuple lacking global support. It concerns the class that represents the surviving partial dual relation, with the stated exterior rank charge. A separate inexpensive decision works on the same inputs including their extensions.

## A graph with three colors

Take $n$ vertices of each of three variable types and $n$ of each of three check types. Between every variable type and check type place a perfect matching. At a variable require all three bits equal. At a check require their sum zero. The $`3n`$ by $`3n`$ binary adjacency matrix from variable bits to check sums is $A$. There is a choice of the nine matchings with the following two properties for all sufficiently large $n$.

1. Every cut with between $`2n`$ and $`4n`$ of the $`6n`$ vertices on one side crosses at least $`n/100`$ edges.
2. $`|\ker A|=|\ker A^\top|\le4(n+1)^3`$.

For the first, use independent uniform permutations. In a bad cut, for each of the nine type pairs the two selected sizes differ by at most $`n/100`$. All six selected fractions thus differ by at most $`2/100`$, hence all lie between a quarter and three quarters. For any fixed choice of sets, a matching sends the selected variable subset to a uniform subset of its size. Its symmetric difference from the selected check subset must have size at most $`n/100`$. The numerator counting such possibilities is at most $`(100e)^{n/100}\le2^{0.081n}`$, by the binomial sum bound. The denominator is at least $`\binom n{\lfloor n/4\rfloor}\ge2^{0.80n}`$ eventually by integrating the logarithm in the factorials. Union over $`2^{6n}`$ cuts after taking the ninth power. The failure probability tends to zero.

For the second, fix the three Hamming weights $`w_i`$ of one candidate kernel word. Put $`M=\max_i\binom n{w_i}`$. There are at most $`M^3`$ candidates. For one check type expose the two permutations other than a maximizing one. The last image is now completely prescribed for the parity to pass, with probability at most $`1/M`$. The three check types are independent. Thus the expected number of kernel words is at most $`(n+1)^3`$. Markov's inequality and equal rank of a square matrix and its transpose finish the proof.

Both the zeros and the three nonzero constant type assignments with even sum are solutions. They realize **both** tuples at every variable and **all four** tuples at every check. This full local support also holds on every compatible translate. No unary support test, even for exact global extendibility of an individual tuple, can thin these lists.

## Actual residual tests and shifts

Choose $`n=\lfloor cP/\ell^3\rfloor`$ for sufficiently small fixed $`c\gt0`$. Use [the signed subdivision](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1) in the actual socket graph, with more than the fixed regional observation bound $`H_0\ell`$ internal vertices on **each** original edge before routing. There are $`O(n\ell)`$ guest vertices and edges, within the elementary $`O(P/\ell^2)`$ allowance. The paths together occupy $`O(n\ell^2)=o(P)`$ sockets. At unused sockets enable zero and pad first by nonbinary tuple permissions. At used sockets require zero labels on all unused incidences. The [fixed margins](https://github.com/amcnamara/research-complexity/blob/2a8449289b75210fed3c4bc043f78a4fbd3b31ed/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-unsound-joins/failures.md#physical-placement-and-additions) leave room at the lower end. At the upper end, if necessary to accommodate the last $`O(N)`$ binary padding permissions, use arbitrary padding at unused sockets. These added choices never affect a used edge because its used endpoints have only the indicated tuples. For the lower argument below any such extra rows are on disjoint variables from the routed edges.

At one bivalent site of each wire, optionally interrupt the transmission by adding one to the decoded bit. These options define independent shifts, with one choice made at every wire. Use wire signs so the first two and last two physical edge signs alternate and at most one adjacent pair of signs repeats in the effective transport from the first end. Explicitly the transported value on each edge is the first bit plus its sign. Set the first sign to the required terminal sign and the last to the other terminal sign XOR the shift. Use the [alternating formula](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#make-long-wires-carry-short-runs) between these signs. Thus the change of relation is on a bivalent transmission and the terminal lists stay fixed. Every used list is an affine coset with fixed direction. The number of raw ones is the same for all shifts.

Check right sides can now be arbitrary by using one shift per check. The homogeneous case and all compatible shifts give short-path positives by the signing rule. Inconsistent shifts exist since the kernel contains the two independent type assignments, so $A$ is singular. By odd marginal agreement on affine lists the latter masks are in $V$. Every observed region can be repaired. On each original edge one unused-by-the-region subdivision site permits its ends to be assigned independently, so choose local allowed terminal tuples and extend along the two stretches. No regional test sees the change. Together with the direct anchor this gives $Z$ for both answers. This uses the same repair argument as [the long pin](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#test-both-signs-in-the-residual), now on all wires. No edge length or new charge is installed in the physical graph.

## Dimension lower bound

Call the routed graph $G$ with edge set $E_G$, and denote the full map on its directions by $`B_G`$ as in (2) of [states.md](states.md#charged-dimensions). On bivalent transmission sites a legal dual slope has equal bits on its two edges. At a check its three bits are equal, and at a variable their sum is zero. Thus

```math
 g=\dim\ker B_G=\dim\ker A^\top\le 2+3\log_2(n+1).
```

Take **any** subspace $H$ on all edge slopes, with exterior rank loss $`s_*`$ as in (2). Projecting the image to the routed row coordinates shows that $`H_G=\pi_{E_G}H`$ has codimension at most $`g+s_*`$ in the routed slope space. We first give the cut argument without padding variables. Their effect is addressed below.

For a subtree side $S$, look just at the surviving **crossing edge values**. If its cut has size $b$ in $G$, and $`e_S`$ edges lie inside, then the full space of partial solutions on the incident edges has dimension at least $`e_S+b-\sum_{i\in S}d_i`$. The kernel of projecting these solutions onto the crossing edges extends by zero to a global homogeneous solution. Its dimension is at most $g$. Thus the surviving crossing dimension before imposing $H$ is at least

```math
 e_S+b-\sum_{i\in S}d_i-g
 =\frac b2+\frac{v_S-c_S}{2}-g
 \ge \frac b3-g ,                                           \qquad (1)
```

where $`v_S,c_S`$ count the original variable and check terminals on this side. The equality uses direction dimensions one, two and one at variables, checks and subdivisions. The last inequality holds since the original graph is cubic bipartite and every original edge between opposite terminal sides yields at least one crossing in the subdivision. In particular $`3|v_S-c_S|\le b`$.

In the full problem, require the extra rows outside the routed system to give zero. The full image of $B$ is the direct sum of the image of $`B_G`$ and the image on the other coordinates, since no enabled tuple at a used site varies an unused incidence. Intersect $`B(H)`$ with the routed summand. Its codimension in that summand is at most $`s_*`$. Consequently the projection to $`E_G`$ of the subspace of $H$ giving zero on the extra rows still has codimension at most $`g+s_*`$. This projection may be used instead of $`H_G`$ above. Intersecting the full partial-solution space with it costs at most that many dimensions, also after projecting onto crossing edges. Every surviving crossing bit is a function of the cut state, because both shortenings vanish on the cut. Hence

```math
 r_S+s_*\ \ge\ b/3-2g .                                    \qquad (2)
```

This bound is independent of the signs of the local affine shifts.

### Free contraction, recoding and order

Allow the cells to be chosen **after seeing the word**, even with arbitrary internal computations producing the exact affine projection and regardless of connectivity. Require each leaf cell to contain fewer than $`2n`$ original terminals. Every binary tree then has a subtree with between $`2n`$ and $`4n`$ terminals. Descend from the root while a child has more than $`4n`$. At the stopping node a larger child contains more than $`2n`$ and at most $`4n`$. At that cut $`b\ge n/100`$.

To justify use of (2) after projection, lift the proposed space $H'$ on the surviving edges to $H$ allowing **all** internal edge coefficients. Quotient the original row image by the image of those internal coefficients. The remaining map is exactly the map of functionals on projected cell directions, up to an injection of its image. Indeed an external functional vanishes on the projection if and only if it is canceled on all the local directions by some internal functional, by factoring through internal edge disagreement. This is true cell by cell. Thus the rank loss for $H$ equals that for $H'$, and the possible crossing values at unions of cells are identical. This also proves invariance under exact repeated contractions at the leaves.

Every such presentation has $`r_*+s_*=\Omega(P/\ell^3)`$. Even a nonlinear lossless name for the possible partial crossing strings at the large cut needs exponentially many names when $`s_*=o(n)`$. This includes arbitrary invertible local coordinate changes with the same interface semantics. The conclusion holds even if each input selects a different presentation at no cost. In particular a union with a requirement of some small-dimensional presentation for each covered word fails on these positives. No bound on the number of proposed layouts is needed.

The argument grants free removal of unsupported **individual** tuples before contracting. On a compatible shift the color solutions prove that all routed tuples extend, also at the subdivision sites. The argument does not impose a bound after deleting some supported choices, after replacing a whole cell by its globally supported joint relation, or after using information from the other side to avoid representing all partial states. Nor is $`s_*`$ a necessary number of bits for locating one particular witness. It is the loss for matching all possible right sides. These restrictions are essential.
