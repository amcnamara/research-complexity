# Global selectors still pay the girth factor for sparse affine slots

**Candidate theorem.** Take the [full Index vertex search model](walk.md#model) with independent legal inputs, fixed public charges of odd sum, one fixed decoder sound at every defective host vertex, and no error. The source is simple cubic with $n$ edges and edge expansion at least $`\rho\gt0`$. The host is simple cubic with $N$ edges and girth $g$. Alice maps a row of $n$ addresses in $`[M]`$ to $N$ binary selectors, using the whole row if desired. Bob maps his $`nM`$ cells to two affine bits per host edge. Suppose the difference of each pair of slots has at most $`2k`$ cells. Then

```math
M\ge3,\quad k\ge1\quad\Longrightarrow\quad N\ge c_\rho\,ng/k \qquad (1)
```

for some positive constant depending only on expansion. In particular this settles the question for **every fixed slot sparsity**, and does not require three-edge-connectivity. The two slots may have arbitrarily many additional cells in common. [Sharpness and the source exponent](checks.md) are separate from this structural claim.

The proof uses a walk of $g$ steps. Projecting the selected affine supports onto its traversal parities yields a simple host path. The danger is that two consecutive host edges might refer to very distant times of the walk. To limit such jumps we count short routes twice. Fixing the walk limits the number of distinct labels that a route can match on a random row. Fixing the row then limits which labels can occur on such a route from a given start. A high-girth graph permits a small set of possible starts for each time interval.

## The two inputs to the count

Assume $`N\lt ng`$, and take $g$ sufficiently large in terms of $`\rho`$. Smaller girths follow from $`N\ge n`$. Here are the facts needed from [the difference test and pruning](walk.md#pruning-and-normalization). The previous logarithmic estimate and the earlier fixed-label path theorem are not used.

1. Let $`B_e`$ consist of host edges at which the slot difference mentions any cell of source edge $e$. Then $`\sum_e|B_e|\le2kN`$. Delete source edges with $`|B_e|\ge g`$. If at least $`\rho n/24`$ edges were deleted we are done. Otherwise prune small shores as in the difference test to obtain a connected subgraph $U$ with $`u\gt n/3`$ vertices, maximum degree three and expansion at least $`\rho/4`$. All its edges satisfy $`|B_e|\lt g`$. Restrict off-subgraph inputs as there, leaving full independent addresses and tables on $U$.
2. There are static source edge sets $`R_h\subseteq E(U)`$ at host edges $h$, with a fixed prescribed address for each member. Membership $`e\in R_h`$ implies $`h\in B_e`$. An indicator $`\tau_h(x)`$ can be one only when all prescriptions match the row $x$. At every fixed row a host defect over $v$ is either zero or identical to the source defect there as a function of Bob. The latter vertices are active, with oddly many over each $v$ in $U$. At each host vertex $w$ the sum by symmetric difference of $`R_h`$ over incident edges with $`\tau_h(x)=1`$ is the source star of $`\pi(w)`$ if active and empty otherwise.

In brief, the supervisor's light-cell test works because the selected coefficient changes evenly between any two rows avoiding that cell. Its change is supported in a forest. The selector is therefore fixed there, and simultaneous avoidance of any two cells gives the common off value. This is where $`M\ge3`$ enters.

Take $x$ uniform on the restricted row set. Independently take $`P=(v_0,\ldots,v_g)`$ to be the stationary walk on $U$ moving along each incident edge with probability $`1/6`$ and otherwise holding. As [calculated here](walk.md#finding-a-walk-at-low-cost), $`u\gt 2^{\lfloor(g-1)/2\rfloor}/(3g)`$ by host girth, and for some $`0\lt\theta\lt1`$ depending only on $`\rho`$,

```math
\Pr[v_j=b\mid v_i=a]\le 1/u+\theta^{|j-i|}.
\qquad (2)
```

The estimate in either time direction uses symmetry of the transition matrix. In particular $`v_0\ne v_g`$ with probability tending to one.

Let $f$ be the binary vector of traversal counts in $P$, ignoring holds and direction. Keep a host edge if $`\tau_h(x)=1`$ and $`\sum_{e\in R_h} f_e=1`$ modulo two. Taking the dot product of the star identity with $f$ shows that for distinct ends the odd-degree host vertices are exactly the active preimages of the two ends. Each type has odd size. Some component contains both types. Choose a shortest path $`\gamma`$ between the types. It is simple, and every **internal vertex has retained degree two**. Indeed any internal odd vertex would permit shortening at one end, and the host is cubic.

Every edge of $`\gamma`$ has a label traversed by $P$. If $m$ is the size of the union of $`B_e`$ over all traversed source edges, then

```math
|\gamma|\le m,\qquad
\mathbb E m\le \frac{g}{3u}\sum_{e\in E(U)} |B_e|\le \frac{2kNg}{3u}. \qquad (3)
```

Here lengths count edges. Each source edge is traversed with probability $`1/(3u)`$ per step. It suffices to show that with probability bounded below the path has length $`\Omega_\rho(g^2)`$.

## Finding a small set of possible starts

Put $`r=\lfloor g/40\rfloor`$, taking $`g\ge80`$, and $`K=2^{16}`$. For a vertex $v$ of $U$ let $`B(v)`$ be the union of the sets $`B_e`$ on its incident edges, of size at most $`3g`$. For any integer $`L\ge1`$ choose a set of host vertices $`A(v,L)`$, called anchors, **determined by $v$ and $L$ alone** once the reduction is fixed. It has size at most $`K L^2`$ and meets every simple host path of length $r$ containing at least $`r/L`$ edges of $`B(v)`$.

For $`L\ge r`$ take all endpoints of $`B(v)`$. This costs at most $`6g\le480L`$. Otherwise let $`a=\lceil r/L\rceil`$. Take a maximal collection of centers at pairwise distance greater than $`2r`$ whose balls of radius $r$ each contain at least $a$ edges of $`B(v)`$. There are at most $`3g/a\le240L`$ by disjointness. The desired paths lie in the radius-$`3r`$ balls about these centers. Indeed their starting vertices qualify and are within $`2r`$ of a center.

Each enlarged ball is a tree, since an extra edge beyond a breadth-first tree gives a cycle of length at most $`6r+1\lt g`$. In this rooted tree repeatedly mark a deepest vertex whose current descendant subtree contains at least $a$ edges of $`B(v)`$, and discard that subtree. This marks at most $`3g/a`$ vertices. After deleting just the marked vertices all remaining components contain fewer than $a$ such edges by the choice of depth. Thus the marks work, using at most $`(240L)^2`$ anchors in total.

For an interval $I$ of $L$ consecutive walk times put $`A_I=\bigcup_{i\in I} A(v_i,L)`$. Say that an edge $h$ **touches** time $i$ if $`v_i`$ is an endpoint of some edge in $`R_h`$. In particular $`h\in B(v_i)`$. Any simple path of length $r$ each of whose edges touches some time in $I$ meets $`A_I`$, by pigeonholing the times. We will also use that the endpoints of $`\gamma`$ belong to $`A(v_0,g+1)`$ and $`A(v_g,g+1)`$. This follows from their nonempty active stars and the choice for $`L\ge r`$.

## Two counts for one interval

Fix a time interval $I$ of length $L$, counting **times**, and set

```math
d_L=\lceil 50\log_2(2L)\rceil,\qquad
b_L=\left\lceil \frac{200\log(2L)}{-\log\theta}\right\rceil .
```

A label here is a source edge, regardless of its prescribed address. Count the union of **all** labels $`R_h`$ along a route, including those never traversed by the walk.

**Fix the walk first.** Call a route switched when all its indicators $`\tau_h(x)`$ are one. There are at most $`K^2L^6`$ simple paths of length at most $`8r`$ between distinct anchors of $`A_I`$. Each ordered pair determines at most one because two different paths give a cycle of length at most $`16r\lt g`$. With $P$ fixed these paths are independent of $x$. The probability that any such route is switched and uses more than $`d_L`$ distinct labels is at most

```math
K^2 L^6 M^{-d_L}\le 2^{-18}L^{-44}. \qquad (4)
```

Indeed all its distinct address prescriptions must hold, with inconsistent prescriptions giving probability zero.

**Fix the row first.** From a given start vertex consider all possible oriented paths of length at most $`8r`$ in the retained graph, allowing **any** parity vector $f$. Require retained degree two at internal vertices and at most $`d_L`$ distinct labels on the path. Even though $f$ varies, the union of all labels on all these paths has size at most

```math
3d_L 4^{d_L}. \qquad (5)
```

To prove this, specify the first edge in at most three ways. Record one pair of bits for each distinct label on first encounter, in fixed order within each edge. The first bit names which of the two forward edges was taken, repeated on all new labels of that step. Use a fixed bit on the initial edge. The other bit gives the traversal parity of the new label. Pad to $`d_L`$ pairs.

For a given first edge and tape, any two valid paths agree through the end of the shorter one. On reaching a vertex, if either candidate forward edge has only known labels, its retention is determined from those bits and the fixed row. The rule of exactly one retained continuation forces the choice for both paths. Otherwise both candidates have new labels, so the first bit of the next pair forces the choice. In either case the same newly encountered parities are then read. Thus all labels for that tape occur on a longest path using it. There is no branching charge for steps on already known labels, nor any cost for the stopping time. This proves (5). [Decoder.lean](Decoder.lean) verifies the tape length and the needed containment of touched label sets.

Now fix $x$ and condition only on $`v_i`$ for one $`i\in I`$. For every anchor in $`A(v_i,L)`$, take the possible labels in (5) and both endpoints of each. This gives a list of at most $`6K L^2 d_L 4^{d_L}`$ source vertices determined without the rest of the walk. For sufficiently large $g$ we have $`1/u\le(2(g+1))^{-200}`$. By (2), summing over ordered pairs $`i,j\in I`$, the probability that $`v_j`$ hits this list for any $`|j-i|\gt b_L`$ is at most

```math
6K L^4 d_L 4^{d_L}(1/u+\theta^{b_L})\le 2^{-18}L^{-44}. \qquad (6)
```

For instance use $`d_L\le51(2L)`$, $`4^{d_L}\le4(2L)^{100}`$ and $`1/u+\theta^{b_L}\le2(2L)^{-200}`$.

Call $I$ bad if the event of (4) or (6) occurs. These are bounds in the same product experiment, obtained by conditioning in opposite orders. No independence between these two events is needed. Their complement gives the following fact for **every** eligible segment of the actual path in either orientation.

> If $I$ is good and a nonempty subpath of $`\gamma`$ of length at most $`8r`$ goes from an anchor in $`A(v_i,L)`$ with $`i\in I`$ to another anchor in $`A_I`$, every time in $I$ touched by the subpath is within $`b_L`$ of $i$.

Indeed (4) limits the label count and (6) then applies to the list from that anchor. Neither estimate conditions on how the path or the starting anchor was selected.

## From local control to physical length

Sum the lengths of **distinct** bad intervals in $`[0,g]`$. Their expected total is at most

```math
2^{-17}(g+1)\sum_{L\ge1} L^{-43}\lt 2^{-16}(g+1).
```

With probability at least one half the ends of the walk differ and the total is at most $`(g+1)/100`$, by Markov's inequality and (2). Work on that event. The whole time interval is good. The path $`\gamma`$ must have more than $`8r`$ edges. Otherwise apply the fact above from its two endpoint anchors. Any touched time on the path would be within $`b_{g+1}`$ of both ends, impossible for large $g$.

Partition the path edges into $p$ successive pieces of lengths between $r$ and $`2r`$, appending a remainder smaller than $r$ to the last full piece. For $`1\le j\lt p`$ let $`J_j`$ be the smallest time interval containing every time touched by pieces $j$ and $`j+1`$. Include time zero also in the first span and time $g$ also in the last. Consecutive spans overlap since the shared piece touches a time. Thus their union covers $`[0,g]`$.

The first and last spans have length at most $`1+b_{g+1}`$. For the first, take the initial anchor and an anchor in piece three for the whole time interval. The intervening subpath has length at most $`6r`$ and contains both initial pieces. Use the reverse path for the last span.

For an interior span let $`I=J_{j-1}\cup J_j\cup J_{j+1}`$ and $`L=|I|`$. If $I$ is good, choose anchors in pieces $`j-1`$ and $`j+2`$ for this interval. This works since **each edge** of both pieces touches a time in $I$. The intervening subpath has length at most $`8r`$ and contains both middle pieces. Hence

```math
|J_j|\le 1+2b_L. \qquad (7)
```

Choose a constant $`B=B_\rho`$ so large that $`1+2b_{5s}\lt s`$ for all integers $`s\gt B`$. A span of length $`s\gt B`$ is contained in a bad interval, is an end span, or meets a neighboring span of length at least $`2s`$. Otherwise $`L\le5s`$ contradicts (7).

Dilate an interval by its own length at each end. The dilated interval of any span is contained in the dilation of an interval containing it. It is also contained in the dilation of any intersecting span of at least twice the length. Repeated doubling must terminate. Thus all large spans are covered by the dilations of the bad intervals and the two end spans, **regardless of multiplicity**. [Spans.lean](Spans.lean) verifies this finite union bound. Consequently

```math
g+1\le B(p-1)+3(g+1)/100+6(1+b_{g+1}).
```

This gives $`p=\Omega_\rho(g)`$ and $`|\gamma|\ge rp=\Omega_\rho(g^2)`$. Inserting this positive-probability bound into (3) proves (1). In fact when $`N\lt ng`$ and $g$ is sufficiently large, the argument charges $`\Omega_\rho(ng)`$ incidences of underlying edges in the affine differences. It does not charge how many addresses each selector inspects.

## Concentration on a few source edges cannot pay the bill

In the case $`N\lt ng`$ and $g$ sufficiently large, at least $`\rho n/24`$ source edges individually satisfy $`|B_e|\ge \varepsilon_\rho g`$ for a fixed positive constant. This conclusion does not require any bound on $k$.

Indeed the path lower bound before using (3) gives $`|\gamma|\ge a_\rho g^2`$ for some $`a_\rho\gt0`$. It used only the uniform upper bound $`|B_e|\lt g`$ on the retained subgraph, its expansion and order, the binary selectors with affine slots, and the matching and parity conditions. Take $`\varepsilon_\rho=\min(1/2,a_\rho/2)`$. If fewer than $`\rho n/24`$ edges reach this new threshold, prune after deleting just those reaching it. The hypotheses are unchanged for the new subgraph. Yet on every walk of length $g$ the union of its edge supports has size at most $`\varepsilon_\rho g^2`$, contradicting the positive-probability path bound.
