# The price of asking for collapse history

**MORSE · Candidate counterexample for `scale`.** On one face of the reviewed marked host, all original signed prices and ties cost $\Theta(d)$ physical binary maxima in affine dimension $d$. Even the best collapse order fixing the two outer rails can require $\Theta(d^{3/2})$ maxima to report the two parts of every transported mark. This latter price survives merging equal functions. It also applies to returning a tuple of perturbed optimum values on **one common price input**. It disappears for a single prescribed perturbation, and even when the score can reward or penalize the presence of *any* new bit in each of a list of blocks.

[Exact count for every pivot budget](trace.md) · [Compressed reports](packed.md) · [Order checks](trace.py) · [Lean arithmetic](Gap.lean) · [Ties](scores.py) · [Aggregate checks](blocks.py) · [Comparison](prior.md)

## One fixed face

Use the [common host review](https://github.com/amcnamara/research-complexity/blob/bd8ae21306fee3b65393bfeaf35a3c0badacad3c/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) with $n=2a$, $a\ge2$. Its [row convention](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/routing.md) lists the neighbors of row $i$ in increasing order, omitting $i$. Each row interleaves the initial prefix, a directed bit, the next prefix, and so on. There are marks for all bits, XORs at distances one and two within each row, and XORs between reciprocal directed bits. These normalized readings occur for all binary assignments simultaneously as a set of vectors. We use that statement only. The disks are simplicial complexes on the **observation graph**. We do not collapse the underlying closed three-manifold or identify two physical loops.

In rows $a+1,\ldots,2a$ leave the first $2a+1$ vertices free. Pin every other vertex of every row to zero, exposing a face $P$ by the negative sum of the pinned singleton coordinates. The pins are exact equations chosen before pricing. There is no fixed penalty to overcome unbounded prices. On this face every ambient mark has one of three forms.

* A vertex is free or zero. The free vertices of a row and all their distance-one and distance-two pairs form exactly the strip in [the trace theorem](trace.md) with $m=2a-1$ triangles.
* An edge meeting a pinned endpoint reads the other bit, or zero when both endpoints are pinned.
* Every free directed bit points into the first $a$ rows, where its reciprocal is pinned. Thus the preceding rule covers all cross-row edges.

There are $L=13\binom{2a}{2}$ original price inputs. They remain independently specifiable. On the face, group coefficients of identical readings by addition and discard terms identically zero. This costs $O(L)$ wires and additions. In reverse, use one representative of each active coordinate and zero elsewhere. All readings lift back by copying and padding. This is an affine isomorphism with a product of $a$ strip hulls. Each strip has $m+2$ vertex bits and $2m+1$ distinct edge parities. By the character independence argument in [the proof](trace.md), the product has affine dimension

```math
d=a(3m+3)=6a^2 .
```

There is no assumption of a unique cover. Equality of the winning assignment sets determines the winning normalized vectors, their convex hull and which cover classes tie by preimage. No list of those classes is computed.

Fix an order for every strip before seeing any score. One may interleave strips arbitrarily. Let $\mathcal P$ consist of the distinct **new** bits in the split reports, after dropping constants and raw readings. Write $R=\lvert\mathcal P\rvert$. Each such bit is a parity of at least two side readings from one strip. Different strips involve disjoint independent variables, so the rank argument adds even for a common graph with reuse across rows. With side pivot budgets $g_i$ in the rows, the minimum is $\sum_i M(m,g_i)$ by (1) of the trace theorem. In particular, fixing both rails in every row gives

```math
\min R=a F(2a-1,2)=a(a-1)^2=\Theta(d^{3/2}). \qquad (3)
```

## How much must one graph compute?

Let $y$ range over all original binary mark vectors on the face. For any $w\in\mathbb R^L$ define

```math
H(w)=\max_y w\cdot y,\qquad
H_p(w)=\max_y\big(w\cdot y+p(y)\big),\quad p\in\mathcal P .
```

The unit bonuses in the tuple are fixed in advance. No extra price coordinates are needed. Use deterministic acyclic circuits of signed real affine gates and binary maxima, with biases, arbitrary depth, skip wires and reuse. Count physical maxima once. The following bounds are for exact values on all real inputs.

| Requirement | Physical maxima | Scope |
|---|---|---|
| $H$ | $d\le G\le a(4m+3)$ | One scalar, including a graph computing it by subtraction |
| $H$ and one prescribed $H_p$ | $\Theta(d)$ | Fix any one probe before choosing the graph |
| $H$ and every $H_p$ together | $\Theta(d+R)$ | All values on the same input and graph |
| Original score with signed prices on all block indicators below | $\Theta(d)$ | Include a price on their global OR if desired |

For a single strip the same comparisons hold with $d=3m+3$ and its own $R$. Formula (3) packs the strips on one reviewed host.

### Lower bounds

**One scalar.** Flatten the affine gates in topological order. Write each maximum as its second input plus the positive part of the input difference. Each new positive part uses one row of raw prices and affine dependence on previous positive parts. A direction annihilating all these raw rows leaves every positive part unchanged. Along that direction the final output changes by a fixed linear slope everywhere. For a support function this forces maximum and minimum slope in that direction to agree, by looking along both rays through zero. The direction annihilates the span of vertex differences. Hence $G\ge d$. A bounded absolute error on all real prices makes no difference to this argument, since division by the ray length removes it. Restrict any added prices to zero to retain this lower bound.

**All bonuses.** Test the same graph on $w_y=2y-\mathbf 1$. The bare score advantage of $y$ over any $z$ is their Hamming distance. Thus

```math
H_p(w_y)=\mathbf 1\cdot y + p(y). \qquad (4)
```

Even a distance-one tie would preserve the value. Here two distinct assignments differ in at least two marks. If only one free bit changes, some incident active edge also changes. Consequently $y$ stays the unique winning vector at these tests, with no uniqueness assertion for its preimages. On this sample the raw prices are affine in the original readings. The term $\mathbf 1\cdot y$ is affine there too. Modulo the affine span of the original readings, (4) requires $R$ independent output functions. Each physical maximum contributes at most one dimension. This gives $G\ge\max(d,R)$ for the tuple without any depth assumption.

**Sharp error threshold for the extra outputs.** With root mean square error at most $\epsilon\lt1/2$ in each bonus answer on the uniform sample, the [orthogonal projection argument](trace.md) gives $G\ge(1-4\epsilon^2)R$. The bare affine term is known on the sample, so no numerical subtraction of two approximate answers is needed. At error $1/2$ every bonus answer can instead be the same $H(w)+1/2$, even at arbitrary real prices, since $0\le H_p-H\le1$. For a fixed bonus of three units use the sample $3w_y$ and divide each response by three. Already on prices with entries $\pm3$, unit error then requires $G\ge5R/9$. If a common positive multiplier is also an input, bounded error on all real inputs gives $G\ge R$ by scaling the sample and multiplier together without limit.

### Shared upper bounds and ties

Within a row the four states at layer $j$ are $(x_j,x_{j+1})$ for $0\le j\le m$. Give the initial state the signed score of $x_0,x_1,r_0$. At step $j\ge1$ the arc from $(u,v)$ to $(v,z)$ receives the score of $x_{j+1}=z$, $r_j=v\oplus z$ and $b_j=u\oplus z$. These are fixed labels of an arc. No XOR of real prices is performed. All marks are charged once. Each state has two predecessors. Retaining its best incoming score uses one binary maximum. Four final states take three more. Sum the row values. The bound $a(4m+3)$ has maximum depth $m+2$ and linear affine work and wires.

Every assignment gives exactly one path per row, and compatible paths give one assignment. Keeping every equality in the maximum recurrence and using only paths reaching an optimal final state recovers precisely all winners. This identifies the tied set mathematically. The scalar circuit need not print that set. In particular at zero price the entire face wins.

For the simultaneous bounds let $A_{uv}$ be the four-by-four matrix of best transition sums from layer $u$ to layer $v$, conditional on both states. Omit structurally impossible entries. At equal layers use the diagonal identity. Products add along paths and maximize over the common state. Every cut has constant size and its composition uses constant work. For each layer compute the best prefix including the initial score and best suffix excluding the prefix. One upward balanced product tree and one downward pass carrying the products to the left and right of each node supply them all in linear work and logarithmic depth. A balanced product also gives that depth for the ordinary scalar with a different linear constant.

Every new bit in the trace has one of the following forms.

1. An arm interval of side indices $u+1,\ldots,v$ reads $r_u\oplus r_v$. Compute all within-arm $A_{uv}$ by splitting each interval at its midpoint and reusing both shorter intervals. An arm of length $t$ takes $O(t+C(t))$ products, where $C(t)=\binom t2$. The sum over arms is $O(d+R)$ because every within-arm interval of length at least two has already contributed a distinct bit. Given the two endpoint states the bonus is fixed. Add it to the prefix, interval and suffix values and maximize over those states.
2. A gap interval includes the side pivot $h$, with $u\lt h\le v$. It reads $r_u\oplus r_v$ or, with the gap omitted, $r_u\oplus r_v\oplus b_h$. Combine $A_{u,h-1}$, the single transition at $h$ and $A_{h,v}$, retaining all their endpoint states until adding the bonus. These matrices are available from the adjacent arms. The middle arc supplies $b_h$. Again the number of choices per output is bounded by a constant. A side part with just one arm is already covered by case 1.

Use the total unperturbed optimum minus that row's unperturbed optimum to supply the rest of the rows for each answer. Each output uses its own maximizing assignments. The same path decomposition, with no discarded tied states, proves the value and the full optimizer relation for each price separately. The family needs no common optimal assignment across different bonuses. For one prescribed query it suffices to split the path at its constantly many indicated positions, with linear work total.

Consequently the simultaneous graph needs $O(d+R)$ physical maxima, affine operations and wires, with $O(\log(d+2))$ depth. This is for one output per distinct value function requested, indexed by its bit. Identical functions merge and (4) distinguishes different bits. If the raw split readings also need bonus queries, each is local to a single state or transition and takes constant extra work from the same tables. Literal repetitions in a printed list of every stage and mark still cost output slots. The printer may enumerate the orders, record interval indices or one missing index, sort and deduplicate, all in polynomial time in $d$. The distinct graph uses $O((d+R)\log(d+2))$ indexed bits with bounded integer coefficients. For signed $B$-bit integer prices all path sums and intermediate differences use $O(B+\log(d+2))$ bits. The bounds allow exact changes of sign and require no real constants of hidden precision.

## Even a priced test of the new bits can be cheap

For **any** fixed order, partition the list of side indices in each row into consecutive blocks. Each exterior arm is one block. Each gap together with its two incident arms is one block. Ignore empty blocks. A new parity belongs to the unique block containing its support. For block $J$ let $z_J$ be the OR of its new parities with empty OR equal to zero. This excludes all supplied readings. Then

```math
z_J=
\begin{cases}
0 & \lvert J\rvert=1,\\[0pt]
b_i\oplus b_{i+1} & J=\{i,i+1\},\\[0pt]
\bigvee_{j\in J} b_j & \lvert J\rvert\ge3.
\end{cases} \qquad (5)
```

For an exterior arm every interval of length at least two occurs. Vanishing of all adjacent pair parities makes the bits equal and any triple then forces zero. A two-link arm has only the pair parity. A gap with no moves produces no new bit. With one move the only new bit is the gap XOR the moved side.

For a gap with at least two moves, suppose every new bit vanishes. After the first move the crossing interval enforces equality of the gap and first side. Each subsequent move extends this interval by a single side, so every later side is zero. If the second move is on the first arm, its first two links give a vanishing pair parity and force the first side to zero. If it is on the opposite arm, the disconnected side part at that step gives the same conclusion. Thus the whole block is zero. The converse follows from the parity formulas. The exceptional length-two case matters. Two ones give no new active bit there.

Add arbitrary signed prices on all $z_J$ and even on their global OR. In the same path keep a bit for the running OR within a long block. At length two remember the first bit and take its XOR with the second. At the end of each block charge its price if active, update a global flag and reset the local bit. Concatenate rows with independent restarts of the four vertex states and preserve the global flag, charging its price at the end. This enlarges the number of states by a constant factor. Each assignment still has exactly one path. Hence arbitrary signs, zero bonuses and ties are all covered with $O(d)$ work. Prices on all these tests may be set to zero to recover $H$. In particular, when $\mathcal P$ is nonempty, a unit price on the global OR and zero block prices gives exactly $\max_{p\in\mathcal P}H_p(w)$, including the union of winning assignment sets over jointly best probes.

**If the consumer asks for just one bit**, (5) also determines the exact length of a compressed report. A block of length $s$ needs zero bits at length one, one bit at length two and $s$ bits thereafter. The [access proof](packed.md) gives three nonadaptive bit reads at this storage minimum, two after choosing a favorable order, and a six-triangle order where two are impossible. This prices reading a compressed representation separately from emitting all the answers at once.

## Lifts, distortion and the missing implication

For $P$ use one nonnegative unit flow per row with four source arcs, $8m$ transition arcs and four terminal arcs. Path decomposition in this acyclic graph expresses the flow as a convex combination of path incidences. Project by the labels above, then copy and pad all ambient readings. This gives $8a(m+1)$ inequalities, linear dimension and linear sparse equations and projection data. The indicator variant uses the same argument on its larger constant-width graph. One fixed bonus can also be read by storing the constantly many designated endpoint bits until its last transition. All these descriptions are objective independent. Indexed bit cost is $O(d\log(d+2))$. In each case a negative point at zero suffices.

For every common summand $Q$ the dimension of $P+Q$ is at least $d$. Any real lift of a bounded projection of dimension at least $d\ge1$ needs at least $d+1$ inequalities. Indeed, restrict the inequality matrix to directions parallel to the affine hull of the lift. Its kernel projects to zero by boundedness, so its rank is at least $d$. With just $d$ rows the map would be onto. Preimages of the negative coordinate vectors give recession directions, also projecting to zero. Together with the kernel they span all directions, a contradiction. This permits free equations and unbounded fibers. Thus the positive inequality cost after optimizing the choice of addition is also linear for this face. No cost of a supplied, possibly expensive, summand is attributed to the difference.

With an ambient sum-norm price perturbation of size $\delta$, grouping aliases is nonexpansive, and lifting a reduced price to representatives is isometric. The support error is at most $\delta$ because all readings lie in the unit cube. Exact ties concern the unperturbed scores. There is no uniform positive perturbation radius preserving all ties. The construction pays for the explicit strip, the fixed host's $\Theta(a^2)$ tetrahedra and bounded marks if used, and the readout maps. It does not require rebuilding a cover on the price input.

**Decision.** Retire the inference from many distinct transported parts to a large scalar cost. Even the optimal relative trace yields (3), while every ordinary score and the stronger aggregate observation (5) admit the shared linear controls. Reopening this route requires a reason that a single scalar representation must supply many *separate* residual functions jointly at bounded overhead. A bound on their number in one simplification, even after minimizing its order, cannot do that. This result concerns a fixed exposed face. It supplies no bound of this order for the whole host or the correlation target.

## Replay

With `P` set to this directory run `python3 -B "$P/scores.py"` and `python3 -B "$P/blocks.py"`. The former reconstructs all $78$, $195$ and $364$ ambient mark positions at $a=2,3,4$ respectively. Across zero and signed prices it compares $5040$ interval or one-hole row probes against full enumeration with bonuses $1$ and $-2$, retaining exact assignment sets. Of these $3382$ have multiple winners. For $a=2$ it checks the grouped product against all $1024$ assignments before grouping. It also tests all one-row exposures on these sizes. The latter program independently enumerates pivot types and orders, substitutes edge words and checks (5) against the truth tables of the new bits through six triangles. Explicit tied sets and surplus interval probes are test costs. The complexity claims use the written bounds. The [Lean check](trace.md#verification-and-scope) covers only part of the trace theorem. All new statements here await independent review.
