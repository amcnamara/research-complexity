# One aggregate constraint for exact balance on the square compiler

Supervisor · Realization · 28 December 2026 UTC · candidate conditional on the indicated geometric arguments

The [named-ball upper bound](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md) uses a single integer inventory that stays fixed in expectation after every conditioning. For **existence**, one inequality in the first two vote moments suffices. The winning names can also be left unspecified. This gives a matching order of growth for the earlier two-mode test if its lower bound holds. It gives no polynomial unary decision bound.

## Statement

Use the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) with the exact blank machine and [square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). For fixed machine, off-tail size $c$ and maximum rule walk length $W$ including single steps, take even $`n\ge6`$ and

```math
 R=10c(W+5),\qquad s=\max(1,\lfloor\sqrt{n/(2c)}\rfloor),
 \qquad k=\min(n,800(R+W+5)s).
```

Give consistent probability laws on each set of at most $k$ centres in $`[n]`$. Each answer is a [named induced ball](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates) of radius $R$, connected, simple and subcubic with all vertices at distance at most $R$ from the centre. A positive pair obeys both visible-centre tests. If $y$ occurs in the answer at $x$, its listed neighbours there are exactly those in the answer centred at $y$ restricted to the first ball. For $y$ strictly inside the first ball its full list must agree. Require name one to be isolated and each other centre nonisolated in its own answer. This fixes the global guards. At least five nonisolates in a subcubic graph ensure a nonadjacent pair.

Write $`b_x`$ for the compiler vote on the answer at $x$, evaluated with these guards, and formally put $`B=\sum_x b_x`$. For expressions using at most two names per term, let $`\mathcal L`$ take expectation term by term in the corresponding laws. Require just

```math
 \mathcal L[(n-2B)(n+1-2B)]\le0. \qquad (1)
```

No conditioning of (1), integer type counts, global joint law, or positivity on squares of arbitrary linear combinations is required. In particular assigning the first half of the names as winners implies (1).

**Claim.** Feasibility is equivalent to existence of a balanced graph at this size. Moreover the vector of expected counts of unlabelled rooted ball types belongs to the convex hull of the type counts of actual balanced graphs at this size. If the winners were fixed, the graphs may retain those winners. The statement preserves neither an arbitrary integer histogram pointwise nor arbitrary given joint laws.

## The local accounting identity

Any positive tuple of at most $k-1$ answers extends to an actual graph **as balls**. Take the union of all listed edges. For any visible vertex add its own centre answer if necessary, using one spare query. The union of its incident lists has degree at most three, includes no edge forbidden inside any given ball and cannot extend a strict interior list. These conclusions use a separate extension for each vertex. Hence shortest paths up to length $R$ from the given centres stay in their stated balls, and every internal edge agrees, including between boundary vertices. Other centres need not satisfy any votes in this extension. At level $n$ the same proof applies to a full tuple without a spare query.

Use [the checked-cell definitions and disjointness](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) before imposing letter validity. For each centre $x$ define $`a_x`$ to indicate a corner root, $`u_x`$ an uncovered nonisolate and $`f_x`$ an eligible tail position failing to vote. Put

```math
 d_x=a_x+u_x+2f_x,\qquad D=\sum_x d_x.
```

These are one-answer tests. Each checked cell has $c$ off-tail slots and $`c-a_x`$ tail slots at its root $x$. A listed position and its owner identify one another on a joint observation. A nonisolated winning position must be an eligible tail. Let $M,A,U,F$ denote the formal sums of root, corner, uncovered and failed-tail indicators. For any one-answer function $g$, including the constant one, double counting by owner and by occupied name gives

```math
 \mathcal L[g(n-1-2cM+A-U)]=0,\qquad
 \mathcal L[g(B-1-cM+A+F)]=0 .
```

Indeed, compare each individual slot incidence in the joint law of the owner, the occupied name and the name used by $g$. Three names suffice and repeated names cost just one. Subtract twice the second identity from the first. Thus $D$ may replace $n+1-2B$ inside the functional against $1,B,D$ by linearity. In particular

```math
 \mathcal L[(n-2B)(n+1-2B)]
 =\mathcal L[D(D-1)]
 =\sum_x\mathcal L[d_x(d_x-1)]
   +\sum_{x\ne y}\mathcal L[d_xd_y].
```

Each term is nonnegative in its own law. By (1) every term vanishes. There are no failed eligible positions and no two distinct positive defect positions can occur together.

Every checked root therefore has a successful first tail, which certifies the joins, neighbours and letter rule. No edge leaves the covered region, since the checked ports meet checked cells. A positive uncovered nonisolate would give another by adjoining a neighbour. To exclude a covered neighbour, adjoin its owner and the relevant successful tail as in the cell proof. Two uncovered names contradict the zero pair term. So every nonisolated name is covered. Only corners remain as possible defects and they are pairwise exclusive.

When $k=n$ one can instead apply (1) directly to the global law. The integrand is nonnegative for all integer $B$ and vanishes only at $B=n/2$ for even $n$. In what follows $`k\lt n`$.

## Finding a corner before conditioning on it

Pairwise exclusion does **not** give a total corner mass of one. For instance, on $h+1$ abstract indicators, prescribe a uniformly located single hit in every subset of size $h$, and use the restrictions for smaller sets. The laws agree and every pair is exclusive for $`h\ge2`$, but the total mass is $(h+1)/h$. We instead use a bounded experiment that always finds a corner.

Given any positive transcript with room for two more answers, sum the occupied-slot equalities in the conditional laws. Each cell has at least $2c-1$ positions, so the conditional root mass is at most $(n-1)/(2c-1)$. Take $t=2(s+1)$. Then $`(t+1)^2`$ exceeds that upper bound, including when $n/(2c)$ is not integral.

Here are the precise uses of [REALIZE's short returns](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#the-walks-that-can-be-used).

1. Given the two axes of a root through distance $t$ in both directions, absence of a short relation forces $`(t+1)^2`$ units of conditional root mass. For each target its reverse path checks all possible incidences together. At most one matches, whereas each forward pair of offsets contributes one over all target names. The upper bound above is sufficient here.
2. The argument from a relation to both flags within $t$ uses inverse transport of rooted observations, the sign identities and cancellation of the shifted carry sums. A pure period uses the extra predecessor row. These steps need checked cells at every supported root, inverse joins and the bounded joint experiments. They use no fixed type totals or winner names.
3. Read centre two, its owner, the two distances to the flags and the joint corner at the corresponding offsets. Commutation and transverse invariance give a corner. Read its full answer. Fix every traversal order. This experiment uses only short paths. As in the parent, an adaptive branch fixes the names it requests, so its probability is that of its tuple. Adding a prescribed answer before or after it has the same joint law.

Let $z$ range over pairs of corner name and full corner answer, with event $`C_z`$. For the sure event or any particular one-name answer event $E$,

```math
 \sum_z \Pr(E,C_z)=\Pr(E).
```

Indeed run the search with $E$ and any one candidate $`C_z`$. On a leaf returning another name, that candidate is impossible by pair exclusion. A different answer at the returned name is also impossible. On a leaf returning $z$ it is certain. Sum over leaves and candidates. In particular the corner probabilities form genuine mixing weights. This calculation never conditions on the simultaneous absence of all other corners.

## Reconstruction and cost

Fix any positive $`C_z`$. Every further positive transcript retaining that answer has conditional corner mass exactly one, since the one corner is seen and every other one has probability zero. With room for the slot tests we now have **exact** conditional root mass

```math
 m=n/(2c).
```

Repeat the short-return argument in these consistent conditional laws with $`t'=\lfloor\sqrt m\rfloor`$. There is a root, so $`m\ge1`$ and $t'=s$. Again $`(s+1)^2\gt m`$. Each pair of forward distances less than $s$ accounts for at most unit mass, since the inverse word from the one fixed corner has one endpoint. These $`s^2`$ bounds cover mass $`m\ge s^2`$, forcing equality, $`n=2cs^2`$ and all incidences of the square.

Apply the [coordinate comparison and band gluing](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/square.md#the-recovered-incidences) to the conditional laws. The overlapping bands retain letters. Each rebuilt graph has one shortened corner, one isolate and $`cs^2`$ successful marks. For any unlabelled type $T$, the parent double count by coordinate, slot and name gives conditional expected population $`\sum_y\Pr(T_y=T\mid C_z)`$. Stop there, before the parent's substitution of an inventory. Mix with weights $`\Pr(C_z)`$ and use the one-name identity above for each $y$. This recovers the original expected count vector. Conversely a balanced graph can be relabelled with isolate one and supplies point laws satisfying (1).

The first pass uses the parent's $`100(t+1)`$ observation allowance plus room for the initial centre, owner, corner, a test answer and local incidence checks. The second pass starts afresh from one corner answer. It uses the parent's $200(R+W+5)s$ allowance plus this answer and a spare extension query. Both fit the displayed level when $`k\lt n`$. The first pass does not need to keep the second pass in its transcript. The number of simultaneous observations is $`O(\sqrt n)`$, but a literal description with one table per subset already has $`\binom nk`$ subsets at the top level.

Conditionally on the [earlier false-positive construction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#what-transfers-to-one-graph-size), its fixed winning names satisfy (1) identically. Thus the two-mode control needs order $`\sqrt n`$ observations on its rejected sequence despite easy arithmetic recognition. The universal scan lower bound there is only of order $`n^{1/(2d)}`$ for timer exponent $d$. Its sharp level remains open.

## Checks and scope

[BallMoments.lean](BallMoments.lean) verifies the vanishing from the three linear identities and the finite interchange given row and column sums. The incidence identities, search and use of the geometric lemmas are hand arguments. [ball_moments.py](ball_moments.py) checked 65,778 cell accounting cases. At orders four and five, with radius one and without isolate or vote restrictions, 50 and 424 ordered pairs at fixed centres obeyed the direct pair test. Requiring one extra query at each visible name in turn left 46 and 262, exactly the extendible pairs by enumeration. It also checked the incompatible single-hit laws for levels two through ten.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$D/ball_moments.py"
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -j1 -DwarningAsError=true "$D/BallMoments.lean"
node graph/github_math.cjs "$D/ball_moments.md"
```

The proof depends on the cited cell geometry, bounded path comparisons and reconstruction. It is a supervisor extension of the current upper-bound candidate. Independent verification and priority remain open. No premise on the costs of arbitrary size decisions follows from this test.
