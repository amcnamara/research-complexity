# One certificate for an entire bit-length block

Write $`A_\theta(n)`$ for success on **exactly** $n$ points. Reject zero. At $`n\ge1`$ let $`k=\lceil\log_2(n+1)\rceil`$, so the entire block is

```math
 B_k=[2^{k-1},2^k-1]\cap\mathbb N .
```

There must be one labelled simple undirected graph of maximum degree at most $k$ with at least $k$ true and $k$ false choices of the first singleton for the ordinary two-variable sentence $\theta$. Only equality, adjacency and this singleton are available. The separate evaluations cannot read the labels.

**Claim.** There is a computable $`k_0`$ depending only on $`q=\mathrm{qr}(\theta)`$ such that $`A_\theta`$ is constant on each $`B_k`$ with $`k\ge k_0`$. From $\theta$ one can effectively produce a polynomially clocked nondeterministic unary machine for the language of successful lower endpoints $`1^k`$, including the early endpoints.

## A rank-only onset

At a given $k$ set

```math
 b=\sum_{i=0}^{q+1} k^i,\qquad K=b+k+2,\qquad N(k)=2kb+5 .
```

Take $`k_0`$ to be the first $`k\ge3(q+2)`$ satisfying $`2^{k-1}\ge N(k)`$. This search terminates since $N$ is a polynomial. It stays true because for $`k\ge3(q+2)`$ every term grows by a factor at most $`(1+1/k)^{q+2}\le \sum_{i\ge0}((q+2)/k)^i\le3/2`$. Hence the least size of every subsequent block already suffices.

The [exact-size comparison](../logic-synth-degree/sizes.md#a-transfer-between-exact-sizes) at `19d696ed377e8dfcbc99e6f085cee1feb6da1e44` applies with the **same** degree and threshold throughout a block. Its combinatorial statement holds separately at every integer degree. This by itself gives the block result. Its deterministic list enumeration need not be cheap as the degree grows. For the computational direction we give a direct nondeterministic certificate using [the reviewed pattern test](../logic-check-degree/review.md#the-finite-list) at `99dcd500cdd93afb29bfef609abd23738844d0ed`.

## What the rooted comparisons need

Call a point live if it is nonisolated. Write $M$ for the live count and $I$ for the isolate count. All isolates have the same answer, so $`M\ge k`$ for every witness. Use two consequences of [the two-name comparison](../logic-synth-degree/locality.md#a-comparison-with-two-reusable-variables) at the same revision as the size argument.

1. Keeping the entire live graph and $`\min(I,3)`$ preserves every corresponding answer. For an isolated start, at least two spare isolates remain when truncation takes place. For a live start even fewer are needed. Matching live points identically, the singleton exactly and other isolates up to equality with the one retained variable handles every move.
2. At $`M\ge K`$, the rooted answer is determined by the induced radius-$`(q+1)`$ ball of that point and $`\min(I,3)`$. Indeed the ball has at most $b$ points and at least $`k+2`$ live vertices remain outside, enough to avoid any closed neighborhood. If the root is isolated its ball is a singleton. Match the ball and retain the available isolates up to three. At a move with $i$ rounds to go after the move, match a point within radius $i$ by the ball correspondence. A retained point farther than $`i+1`$ cannot meet that smaller ball by equality or adjacency. A farther live neighbor of such a retained live point can be matched by any neighbor of its mate. Neighbors of a close retained point are in the corresponding ball. For a distinct nonneighbor use the reserve. Isolates match as in item 1. These replies work in both directions and preserve the singleton, equality and adjacency. This is the one-root comparison applied afresh for each test, on a common graph.

## Guess witnesses without listing all patterns

For $`n\ge N(k)`$ and $`k\ge3`$ the following tests are independent of the choice of $n$ within the block. Check every guessed graph for simplicity, symmetry, degree at most $k$ and the stated size and connectivity conditions.

**Small live part.** Guess a graph on $`k\le M\lt K`$ live points, without isolates, append three representative isolates and count the live starts $c$ answering oppositely to an isolate. Require $`c\ge k`$. Indeed $`K\le 2b+1`$ and $`n-M\ge k`$ throughout, so both old and new isolate totals reach three. With $`n-M`$ actual isolates the two sign counts, in some order, are

```math
 c,\qquad M-c+(n-M).
```

The second always reaches $k$. Thus the same guessed graph padded to the requested size realizes the answers, and any actual witness in this case passes. Merely counting three representative votes would fail.

**Large live part.** For $i$ in $`\{0,1,2,3\}`$ a pattern is a connected rooted graph of size two through $b$ and radius at most $`q+1`$ about its root. Evaluate that root with $K$ additional disjoint edges and $i$ isolates. Guess either

* two patterns with opposite root answers and the same $i$, or
* one pattern at $`i=3`$ with answer opposite to that of an isolated start on the disjoint edges with three isolates.

An actual witness with $`M\ge K`$ supplies these patterns. Take one induced ball per needed live sign. Its vertices are live there by shortest paths and the root has a neighbor. If one sign needs isolates, at least $`k\ge3`$ of them must exist. Item 2 transfers the answers to the stated tests.

Conversely take $k$ disjoint copies of each chosen pattern. In the two-pattern case add $i$ isolates. In the one-pattern case add $k$ isolates. The remaining size is at least two, since we used at most $`2kb+3`$ points. Fill with disjoint edges, using one three-vertex path first for an odd remainder. This respects the degree cap and leaves at least $K$ live points since $`n-\max(3,k)\ge 2b+1`$. Each designated root has the prescribed induced ball. Item 2 gives both signs with the required multiplicity on this one graph. The construction works even at the first and last sizes of the block.

## Uniformity and small sizes

A machine on $`1^k`$ rejects zero. It checks $`2^{k-1}\ge N(k)`$ and $`k\ge3`$ by integer arithmetic. On success use the preceding tests with nondeterministic guesses. Otherwise guess and verify the full adjacency table for **the lower endpoint**, of size $`2^{k-1}\lt N(k)`$ whenever the inequality fails. Values $`k\lt3`$ are constant. Thus even the exceptional branch guesses only a graph of size polynomial in $k$ for fixed $q$. The same procedure at an arbitrary supplied positive binary $n$ can use $`n\lt 2N(k)`$ in this branch for $`k\ge3`$.

These tests compile effectively with a clock. Every graph table used has $`O(N(k)+K)`$ vertices. A direct implementation guesses a quadratic number of bits, checks all pairs, computes distances by repeated scans, and computes all subformula truth tables over two positions at each start. At most a cubic loop over vertices per subformula and start suffices before charging table scans. Counter updates, repeated scans of those polynomial-length lists and one-sided tape simulation by sweeps multiply the bounds by effective polynomial factors. Each finite loop and table length is bounded from the syntax. For instance one can mechanically add bounds for sequential parts, multiply by the loop bounds and square the total for sweep simulation with an explicit implementation constant. Thus one can output integer coefficients of a polynomial clock, without determining the performance exponent of any inspector.

This argument avoids a search through all finite seeds. Alternatively [the earlier certificate](../logic-path-logdegree/upper.md) at `d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac` directly gives a unary machine at the lower endpoint. Where its fixed seed exists, all sufficiently large sizes pass. Where none exists the polynomial live bound leaves enough isolates at the lower endpoint, giving the same truncation argument.

The onset cannot in general be discarded. Take $\theta$ saying that the first point is isolated. Size four fails because $`2k=6`$. Size six with a triangle and three isolates passes. Both belong to $`B_3`$. An algorithm needing the exact exceptional answers can enumerate the finitely many sizes and graphs below $`2^{k_0-1}`$, or decide an individual small size directly. All this work is charged.

## Checks

[blocks.py](blocks.py) checks 13,000 endpoint and interior rows across 26 ranks, the isolated-start family through size 1,024 and 112 cases that lose votes under unweighted truncation. [Blocks.lean](Blocks.lean) checks the sign count and transfer, space for both constructions and the filler decomposition. It assumes the size and live-part inequalities. The logical comparison, effective clock construction and asymptotic bound are by hand.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-prescribed
python3 -B "$p/blocks.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Blocks.lean")
```
