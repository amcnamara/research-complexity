# Matching prices with a common support function

**Confirmed for the fixed graph model.** Both inequalities hold. With unrestricted edge prices and zero common summand, one bipartite perfect matching graph realizes every choice and tie at the requested sizes. The number $`t_a`$ counts the edges carrying nonzero price vectors **in the whole graph** of alternative $a$. Counting only those used in a single matching would make both inequalities false.

This CHECK addresses the block price statement of `shared-ports` at `bfeaf4c5b885cbd1e8a84aa80198a72831d23787`, specifically [the price model and bound](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/prices.md) and [the block and edge constructions](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/slices.md). I had previously reviewed the opening experiment and the host question, seen the program context and Git summaries, and knew of no prior reading of this price proof or code. The frozen test included arbitrary common summands, a possible rank bound, small switched components and a cycle construction. The rank test fails below. Before reading the proof I recorded the midpoint, switching and rescaling argument. The published proof also uses midpoints and switches. I use directional widths and a different rule for identifying masks.

## Statement and scope

Take $`g\ge1`$ blocks of odd size $`k\ge3`$, $u=gk$, $n=u-g$ and a nonempty compact convex set $`Q\subset\mathbb R^{1+u}`$. For $`D\gt0`$ write

```math
\begin{aligned}
q(p)&=h_Q(D,p),\\[0pt]
f_D(p)&=\sum_{i=1}^{g}\max_{x\in\{0,1\},\ y\in\{0,1\}^k}
\left(p_i\cdot y-D\sum_{j=1}^{k}|x-y_j|\right),\\[0pt]
T_D(p)&=q(p)+f_D(p).
\end{aligned}
```

Fix the $L$ nonempty alternatives before seeing $p$. Each is a finite loopless multigraph with $`V_a`$ vertices and fixed required cover and exclusion sets. A matching meeting these requirements earns an affine offset, fixed signed edge weights, linear prices on all covered vertices and linear prices on edges from the fixed list of size at most $`t_a`$. All coefficients may be real. Take $G$ to be the maximum over all alternatives and all their feasible matchings. With $`M=2^{k-1}`$ and $`B_a=(2V_a+1)^2 3^{t_a}`$, the conclusion is

```math
2^g\le\sum_{a=1}^{L}\left(1+\frac{\min(M,B_a)}{M}\right)^g.
```

It holds for exact agreement on all real $p$ at any fixed positive $D$. It also holds under the following finite hypothesis. Take any integer $H$ at least one plus the maximum coordinate width of $Q$ in its last $u$ coordinates. Set

```math
N=128nH,\qquad A=256ngH,\qquad D=4u(N+1)A.
```

Require $`|G(p)-T_D(p)|\le\epsilon=1/8`$ at every integer $p$ with $`\|p\|_\infty\le3D`$. Neither case requires unique winners, output witnesses, a bound on the number of faces of $Q$ or bounds on intercepts. We count alternatives even when they share data.

## One proof for both tests

It suffices to prove the finite case. For exact agreement at a given scale $`D_0\gt0`$, choose a permissible $H$ by compactness, then set $`\lambda=D/D_0`$. The function $`\lambda G(p/\lambda)`$ equals $`T_D(p)`$ by joint positive homogeneity in scale and prices. This changes only constant terms of the affine scores, preserving every graph, feasibility requirement and price vector.

### Exposing the ties

In each block independently choose an odd subset of positions and let $`m_i`$ be its indicator. There are $M$ choices by toggling any one bit to exchange parities. Each is nonempty and has an even number of zeros. Set the corresponding prices $b$ to zero on the ones and to $`+2D`$ and $`-2D`$ on equal halves of the zeros, in fixed order. Write $w$ for the indicator of the positive pins. For $`\|v\|_\infty\lt D`$, fixing $x$ forces the active positions to take $x$ and the pinned positions to take their sign bit. Each pair of opposite pins contributes $D$ at $b$ for either $x$. Hence

```math
f_D(b+v)=f_D(b)+w\cdot v+\sum_i\max(0,m_i\cdot v_i).
```

Let $`r_i`$ be the first one of $`m_i`$. The $n$ tangent directions and the candidate centers are

```math
d_{ij}=e_{ij}-m_{ij}e_{i,r_i}\quad(j\ne r_i),\qquad
c=b+A\sum_{i,j\ne r_i}\ell_{ij}d_{ij},\quad 1\le\ell_{ij}\le N,\quad\ell_{ij}\in\mathbb Z.
```

Each hinge stays tied along this grid and at each neighbor $`c\pm A d_{ij}`$. Put an independent sign on each pivot and zero elsewhere to get $z$. The centers, neighbors, probes $`c+z`$, doubles $`c+2z`$ and pairwise probe midpoints are integral. Their displacements from $b$ have infinity norm at most $`n(N+1)A+2\lt D`$, so they lie inside the box.

### Controlling all winners at one center

For a fixed step $v$, every difference $`q(p+v)-q(p)`$ lies between the minimum and maximum of $`(0,v)\cdot y`$ over $`y\in Q`$. Use a maximizer of the support function at each endpoint for the two bounds. This interval has length at most $`(H-1)\|v\|_1`$, even after a large translation of $Q$.

Write $`\Delta_v q(c)=q(c+v)+q(c-v)-2q(c)`$. Along one grid line in direction $d$, the sum of its $N$ second differences telescopes to the last first difference minus the first. The sum is at most $`2A(H-1)`$ since $`\|d\|_1\le2`$. Average over grid lines and sum over directions. Some common center satisfies

```math
0\le\sum_d\Delta_{Ad}T_D(c)=\sum_d\Delta_{Ad}q(c)
\le\frac{2nA(H-1)}{N}\le\frac{A}{64}.
```

Fix this center for all signs and alternatives for the chosen masks. On the segment from $c$ to $`c+2z`$ the block terms are affine, so the same first difference argument gives $`\Delta_z T_D(c+z)\le g(H-1)`$. For each sign choose any winning alternative and one of its winning affine scores $`F_z`$ at $`c+z`$. The doubled probe gives the lower bound

```math
F_z(c)=2G(c+z)-F_z(c+2z)\ge T_D(c)-g(H-1)-3\epsilon.
```

### Why slopes cannot cancel

Suppose distinct signs $`z,z'`$ choose the same alternative $a$. Let $`\ell`$ be their number of differing blocks, $`p_*=c+(z+z')/2`$ and $v$ the difference of the two winning slopes. By affinity, the upper bound on both scores at the midpoint and convexity of $q$,

```math
\begin{aligned}
\frac{z-z'}{2}\cdot v
&=G(c+z)+G(c+z')-F_z(p_*)-F_{z'}(p_*)\\[0pt]
&\ge T_D(c+z)+T_D(c+z')-2T_D(p_*)-4\epsilon\\[0pt]
&\ge \ell-4\epsilon\ge \ell/2.
\end{aligned}
```

Each differing block contributes one to the hinge gap. Thus some differing block has $`|v_{i,r_i}|\ge1/2`$.

Set the common edges of the two winning matchings aside. The components containing remaining edges are alternating paths and even cycles, including parallel pairs. Only path endpoints change coverage. Such endpoints must be free because both matchings were feasible. Interchanging the matchings on any subset of components preserves feasibility, their combined affine score and all common edges.

Write $`v=\sum_h u_h`$ for the individual component slope differences. For each tangent direction $d$ separately, interchange components where $`d\cdot u_h\lt0`$. The new slope difference has dot product $`\sum_h|d\cdot u_h|`$ with $d$. Evaluate it at opposite neighbors. The outer maximum there gives

```math
G(c+Ad)+G(c-Ad)\ge F_z(c)+F_{z'}(c)+A\sum_h|d\cdot u_h|.
```

Substitute the two lower bounds at the center and the two upper bounds at the neighbors. Summing gives

```math
A\sum_{d,h}|d\cdot u_h|\le \frac{A}{64}+n\bigl(2g(H-1)+8\epsilon\bigr)\le\frac{3A}{128}.
```

The last step uses $`2g(H-1)+1\le2gH`$. The cost of returning to the center is incurred once per direction, regardless of the number of switched components.

### Identifying the masks and counting signs

Before choosing masks, collect all possible single component slope changes in alternative $a$ over all feasible pairs. There are at most $`B_a`$ vectors. Each of two endpoint slots contributes zero or one signed vertex vector. Each of the $`t_a`$ priced edges contributes its vector with coefficient in $`\{-1,0,1\}`$. Cycles may contribute even when no coverage changes. The affine offset cancels.

Project each such vector onto each block $i$. Ignore zero projections. For a nonzero projection $`u'`$ choose one odd mask $m$ minimizing

```math
R(u',m)=\|u'-u'_{r(m)}m\|_1,
```

where $r(m)$ is its first one and ties use a fixed order. Let $`E_{ai}`$ be the resulting set of masks in this block. Its size is at most $`\min(M,B_a)`$. This rule depends only on the given graphs and price maps.

For distinct masks $`m,t`$ and arbitrary signed scalars $`\alpha,\beta`$, one has $`\|\alpha m-\beta t\|_1\ge|\alpha|`$. A position in $m$ outside $t$ suffices. If $m$ is strictly contained in $t$, use a common position and one added position to get $`|\alpha-\beta|+|\beta|`$. Therefore if $`m_i\notin E_{ai}`$, the triangle inequality through a minimizing mask gives, for each component projection $`u'=(u_h)_i`$,

```math
|u'_{r_i}|\le 2R(u',m_i)=2\sum_{j\ne r_i}|d_{ij}\cdot u_h|.
```

The same bound holds trivially for a zero projection. Summing shows $`|v_{i,r_i}|\le6/128\lt1/2`$ on every missed block. The differing block found by the midpoint test must therefore be a hit, meaning $`m_i\in E_{ai}`$.

For fixed masks let $`I_a=\{i:m_i\in E_{ai}\}`$. A sign vector is uniquely specified by its chosen alternative and its signs on $`I_a`$. Count these descriptions, then average over the independent uniform odd masks. The sets $`E_{ai}`$ are fixed even though the center and the winners may depend on the entire mask tuple. Consequently

```math
2^g\le\mathbb E\sum_a 2^{|I_a|}
=\sum_a\prod_i\left(1+\frac{|E_{ai}|}{M}\right)
\le\sum_a\left(1+\frac{\min(M,B_a)}{M}\right)^g.
```

## The unrestricted construction

For $`Q=\{0\}`$, use one cycle with $k$ left and $k$ right vertices per block. Index each side cyclically. From left vertex $j$ to right vertex $j+x$ put two parallel edges indexed by $`y_j\in\{0,1\}`$, for each $`x\in\{0,1\}`$. Give them weight $`p_j y_j-D|x-y_j|`$ within this block. Each edge uses at most one coordinate.

In a perfect matching the shifts must all be equal. A cyclic transition from one to zero would use the same right vertex twice. Conversely each constant shift allows every choice of parallel edges. This bijection preserves each affine score, hence every tie. The cycle with parallel edges uses $2k$ vertices and $4k$ edges. Adjoin a disjoint zero-weight path on $`2k+8`$ vertices. Successive endpoints force its unique perfect matching, adding $`2k+7`$ edges. The disjoint union over all blocks is one bipartite graph with $`g(4k+8)`$ vertices and $`g(6k+7)`$ edges.

## Attempts to break the proof

**Counting only selected edges in a matching.** Take $`g=1`$, $`k=9`$, $`Q=\{0\}`$, two required vertices and one parallel edge per choice $`(x,y)`$, with that choice's full affine score. The graph and prices are fixed. Every matching uses at most one priced edge and the optimum is exact everywhere. A per-matching budget would give $`B=5^2\cdot3=75\lt M=256`$, contradicting the inequality with $L=1$. The graph actually has $1022$ edges with nonzero price vectors in this presentation. The [pinned definition](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/prices.md#L19-L35) counts all of them.

**Cancellation inside a pair.** In [checks.py](checks.py), a parallel cycle, a length-two path and a single edge contribute the three coordinate vectors. Their sum is orthogonal to both tangent directions for the all-one mask. Both tested tangent directions give zero net change before switching and two after switching. Splitting each contribution into arbitrarily many equal pieces on disjoint copies preserves this discrepancy. A bound on only the largest component would lose the conclusion.

**Counting by dimension.** My proposed shortcut of allowing at most $`2^r`$ signs for an alternative with component changes spanning dimension $r$ fails. Take $`g=k=3`$, $D=2$, all-one masks and signs $`s\in\{-1,1\}^3`$ on the first coordinates, zero elsewhere. Let $P$ repeat each entry three times. With $`d=(1,2,4)`$, put

```math
r_s=c_s(21s-(s\cdot d)d),\qquad b_s=(\mathbf 1_{s_i=1})_i,\qquad q_s=r_s-b_s.
```

For the four signs starting with minus, take the factors $`11,5,5,6`$ in lexicographic order. Set $`c_{-s}=c_s`$. Let $Q$ be the convex hull of $`(0,Pq_s)`$. All $`r_s`$ lie in the plane perpendicular to $d$, with two independent vectors and their negatives. Direct integer calculation gives $`\min_{s\ne t}s\cdot(q_s-q_t)=1`$. At probe $s$ the block choices are uniquely the constant bits $`b_s`$, with zero penalty. Thus the affine score with slope $`Pr_s`$ and zero intercept wins there.

Use a star with required center and one free leaf for each such slope, priced on that leaf. Its matching changes have rank two. Each of these eight forms is a genuine target form. Put all remaining combinations of a corner of $Q$ and a block word into a second star, paying their constants on the edges and their slopes on the leaves. The outer maximum is now globally exact, and the first star wins all eight sign probes. This example is compatible with the proved count because a single change can mark several blocks.

## Cross-check against the pin

* In the direct exact proof in [prices.md](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/prices.md#exact-proof-also-for-polytopes-without-an-exchange-operation), there are finitely many proper tie sections to avoid in the relatively open tie plane. Equalities holding throughout that plane force equal tangential slopes. Each single switch between active matchings preserves optimality of both by conservation of their total. Thus on a missed block the active slopes agree. Finiteness excludes inactive matchings throughout a sufficiently small neighborhood. This validates the segment argument even when the summand has further ties.
* In equations (5)–(9) of [the finite proof](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/prices.md#finite-integer-test-with-errors-independent-of-graph-size), translation by one point of $Q$ justifies the Lipschitz estimate. The half-maximum rule marks the correct mask if all tangent errors are strictly below a third of the pivot magnitude. The resulting lower bound $`A/6`$ exceeds $`A/32+n(8gH+1)\le17A/256`$. Equality at a threshold cannot evade the weak residual bound. The independent proof above uses different constants and needs only the count of vectors.
* For the [two-chain graph](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/slices.md#controls-on-exactly-these-prices), the return arc and one entry arc force one entire chain. Every vertex of the unused chain uses its loop, which becomes an ordinary edge between copies in the bipartite graph. The counts are $`2(2+2(k+1))`$ vertices and $`5+2(k+1)+4k`$ edges per block. Parallel arcs keep both choices even when prices tie.

### Replay and formal boundary

I verified all six pinned file hashes against the review record. From the checkout root, with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` built in the sibling math workspace, run

```sh
C=bfeaf4c5b885cbd1e8a84aa80198a72831d23787
B=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets
git show "$C:$B/shared-ports/probes.py" | python3 -B -
git show "$C:$B/shared-ports/exchange.py" | python3 -B -
git show "$C:$B/shared-ports/Charge.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
python3 -B "$B/check-prices/checks.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$B/check-prices/Decoder.lean")
```

The pinned probes passed 1,360 perturbations, 508 perfect matchings, 16,753 missed directions and a grid of 589,824 centers with 768 tied centers rejected. The exchange script also passed. The separate flag-table claim, the reduction from the full mixed hull and later revisions lie outside this verdict. My [independent checks](checks.py) exhaust the padded cycle for $`k=3,5,7,9`$ with respectively 16, 64, 256 and 1,024 perfect matchings. They compare labeled affine coefficients with multiplicity and test the three adverse examples above.

The pinned [Charge.lean](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/Charge.lean) checks six declarations with integer arithmetic for the scaled bounds. [Decoder.lean](Decoder.lean) proves `separate`, `missed` and `smallPivot` for real coordinates, `orient` for signed contributions, `line` for the telescope, `encode` for the sign injection and `count` for the final inequality with denominators cleared. The latter assumes fixed families of bounded size and separation within each winner. Both Lean runs passed at trust zero. The only reported axioms across the declarations are `propext`, `Classical.choice` and `Quot.sound`. The graph decomposition, masks and grid construction, support estimates, derivation of separation and perfect matching bijections remain hand proofs.

## Prior work and remaining implication

[Murota, Example 2.2](https://www.keisu.t.u-tokyo.ac.jp/data/2004/METR04-43.pdf#page=7) uses alternating paths for weighted degree factors ([journal](https://doi.org/10.1137/040618710)). [Kazda, Kolmogorov and Rolínek, Lemma 59 and proof](https://arxiv.org/pdf/1602.03124v6#page=29) pair changed terminals in matching realizations of even delta-matroids ([journal](https://doi.org/10.1145/3230649)). [McQuillan, Theorem 6](https://arxiv.org/pdf/1301.2880v1#page=5) concerns ternary nonnegative weights and counting. These supply related exchange mechanisms. Applying them here still requires quantitative control after optimization over alternatives, addition of an arbitrary support function and uniform finite-grid error.

Program, historical and semantic searches on matching prices and simultaneous exchange were supplemented by academic searches on matching realizability and convex functions on jump systems. I checked citation neighborhoods under the preprint and publication identifiers above, including the [Kazda–Kolmogorov–Rolínek conference edition](https://doi.org/10.1137/1.9781611974782.20) where indexed. Coverage included arXiv release 316 with dated additions through 29 December 2026, the 10 November 2026 CS graph and July 2026 Crossref links to arXiv. The CS subset has abstracts from 2018 and citing papers from 2020. Several citation searches were empty or unresolved in the local graph, including the conference DOI. The publisher confirms that edition. Priority remains open.

For obligation `third`, if every $`B_a\le M/2`$, the bound forces $`L\ge(4/3)^g`$. A transfer to general formulations would need to control how many distinct changes a representation can realize per block at the same observation and error. The cycle construction shows why small graphs alone cannot supply that control. A separate test would be to bound the number of marked masks for a proposed price map even when many edges are priced.
