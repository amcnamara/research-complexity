# Information needed even after a failed first stage

**MERGE · reuse · candidate.** Consider a positive propagation in which the first bank permits or suppresses every bit of a second bank. The final answer is forced to zero on suppression. Even there a small exact decision circuit must keep many different settings of its physical NOTs as the suppressed raw data vary. This holds on required negatives in the residual itself. The conclusion is about the decision alone, allows all raw wires throughout the circuit and does not require the circuit to compute a particular rank.

## Experiment and claim

Use the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) and [present targets](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md). Keep the labelled Lift2 ordered split graph on $v$ vertices, all requests, trees, matching and the singleton charge at the first core vertex. Put $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Accept the entire upward closure $U$ of coherent binary edge rows and reject the entire downward closure $V$ of the words allowed by common two-entry edge tables at the specified parities. Every binary AND, binary OR and unary NOT counts once, even at an input. Wires, constants, inputs, fan-out and depth are free. Circuits are exact, deterministic and nonuniform. The cap is $`P^8`$.

Use the [regional outputs](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md) as covered by [CHECK](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Write $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. A residual decision need only accept $X$ and reject $Y$. No region or sign flags are supplied.

Under the [same three lower inputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) there is a physical subcube in $Z$ with two disjoint linear banks $u,z$ of raw permissions. Each has $`h=\Theta(P/\ell)`$ blocks. Write $A(u),B(z)$ for their respective conjunctions of local success predicates. The decision is exactly $`A(u)\land B(z)`$. For any residual or full decision with $k$ physical NOTs and any topological order let $p(u,z)$ be the integer with the actual inputs to these NOTs as bits, first bit most significant. Put $`M=2^k`$ and

```math
 R(u)=|\{p(u,z):z\text{ arbitrary}\}|.
```

There is one law on failed $u$ chosen **before** the circuit. With probability at least $1/2$ under this law,

```math
 M R(u)\ge c h^2 . \qquad (1)
```

Here $`c\gt 0`$ is absolute. In fact the same bound holds with just the number of distinct words visited on a random descending path of successful $z$ and probability over both draws. The law has no implementation cost because it only proves necessity.

The two-stage realization tests all the early tasks, propagates their conjunction by binary AND to every late permission, and applies the late local tasks to $y=A(u)z$. Each task is monotone on $`O(\ell)`$ inputs and has ordinary size polynomial in $`\ell`$ by the coefficient equations below. All late tasks reject the zero vector. Both the open variation from zero to linearly many enabled bits for **fixed** successful $u$ and total suppression on failed $u$ occur on this subcube. Thus even within an early count bin there is no uniform small interval for the late count. The circuit challenged in (1) can abandon this realization entirely.

## Installation and one-block input

Use the [common path](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) for $2h$ [direct blocks](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) with $`T=\lceil C\ell\rceil`$ owners each and the full constant alphabet $`q=2^{32784}`$. At each socket choose binary coefficients supported on enabled tuples. The cell sums agree across each internal edge at every value, and the sum at one socket is one. Success means existence. The equations on $O(T)$ variables have a polynomial signed test by elimination. There are $`\Theta(T)`$ permissions per block, each on a distinct physical port. By simultaneous induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree, separating coherent task rows from the failing task columns needs $`2^{\Omega(T)}`$ positive gates. The expansion and alphabet constants are fixed first. Choose $C$ sufficiently large for the next paragraph. The long common path permits any such fixed $C$.

In this placement the source forces one along the path and a tree to every unit demand. Other incidences are pinned as in the direct installation. All successes yield a coherent row. A failure makes the affine lists inconsistent. Summing a contradiction gives common slopes on the edges and local constants of odd total, adjustable to the singleton charge by edge offsets along a spanning tree. This is a covering table with the original charge. Each tested neighborhood misses an internal path vertex, so a free-boundary solution can terminate the one there and use zero in every block. A supported response at the source would have to propagate one past the first missing vertex. This proves membership in $Z$ at **every** setting. Use just zero stars in unused padding.

Take $`\epsilon=P^{-5}`$. The [one-block law argument](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#hard-laws-on-a-single-piece) supplies laws $+,-$ on successful rows and failing columns of each block. Every positive test of size at most $`P^8`$ has expectation on $+$ at most its expectation on $-$ plus $`\epsilon`$. Indeed otherwise finite minimax supplies a mixture with a gap exceeding $`\epsilon`$ between all rows and columns. Taking $`O(P/\epsilon^2)`$ independent trials and a midpoint threshold separates them simultaneously by the Bernoulli tail bound and a union bound over at most $`2^P`$ words. The total price with quadratic counting is below $`P^{24}`$ eventually. Choose $C$ to exclude this. All restrictions of raw tests by constants are allowed.

## Two traversals of the same decision

For a fixed $k$-bit guess $m$, cut each NOT output to the complement of its guessed input. Fold the cut producers around a tail bit in reverse order, using OR at guessed zero and AND at guessed one. At the first mismatch the corresponding producer is genuine and decides whether $`p\gt m`$. At equality the tail passes. Thus tail one gives $`[p\ge m]`$ and the cut decision gives $`[p\gt m]\lor([p=m]\land\text{decision})`$. Each positive test costs at most the original size, replacing the $k$ NOTs by at most $k$ binary gates. This [earlier comparison](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#what-an-imperfect-signed-circuit-would-buy) also shows $p$ is increasing.

From top replace the early blocks in order by independent $+$ draws, obtaining $`u_0,\ldots,u_h`$. Let $`v_i`$ be $`u_{i-1}`$ with block $i$ replaced by an independent $-$ draw. Take uniform $I$ in $`1,\ldots,h`$. Our failed law is $`v_I`$. Independently from late top replace late blocks in uniform random order by independent $+$ draws, obtaining $`z_0,\ldots,z_h`$.

**Horizontal change.** For any fixed successful $u$, condition on the late order and past. At step $j$ use guess $`p(u,z_{j-1})`$ and the cut decision as tail. No replacement can exceed that guess. The test rejects every failing column on this block, and accepts a successful row exactly when the word stays equal. Hence the conditional probability of equality is at most $`\epsilon`$. Except with probability at most $`h\epsilon`$, the integers $`p(u,z_j)`$ strictly decrease at every step. This already gives $`M\ge h+1`$ eventually. In particular the assertion applies to the independent choice $`u=u_{I-1}`$.

**Vertical deficit.** For fixed successful $z$, apply the one-block estimate to each $`[p\ge m]`$ at step $i$ of the early traversal with its past fixed. Sum over $`1\le m\lt M`$. It gives

```math
 \mathbb E p(u_i,z)\le \mathbb E p(v_i,z)+(M-1)\epsilon.
```

Subtract from the preceding value in the direction that bounds the loss to failure, and telescope in $i$. With $`\Delta_j=p(u_{I-1},z_j)-p(v_I,z_j)`$ this proves

```math
 \Delta_j\ge0,\qquad
 \mathbb E\Delta_j\le (M-1)(1+h\epsilon)/h . \qquad (2)
```

Nonnegativity holds pointwise because $`v_I\le u_{I-1}`$. No simultaneous stochastic coupling of all threshold tests was assumed.

**Count distinct words.** Take $`n=1+\lfloor h/2\rfloor`$ and $`d=\lceil8M(1+h\epsilon)/h\rceil`$. By (2) and Markov, with probability at least $3/4$, at least half the indices $`0\le j\lt n`$ have $`\Delta_j\lt d`$. Intersect with strict horizontal change. Each failed word at those indices can account for at most $d$ distinct successful integers, all between itself and itself plus $d-1$. Thus at least $n/(2d)$ different failed words occur with probability at least $`3/4-h\epsilon`$. Since $`d\le17M/h`$ eventually this proves (1), for example with $c=1/68$.

## Consequences for redesign

* If on closure the word factors through the earlier data and the propagated bank alone, $R=1$. This includes arbitrary recodings of both bank counts, any extra earlier signals and any use of all raw inputs in gates so long as the final word has this invariance. Even allowing $b$ additional arbitrary bits there gives $`k+b\ge2\ell-2L-O(1)`$. The dependence can change completely upon opening.
* At $`k\le\ell-L+O(1)`$ one needs $`\Omega(P/\ell)`$ distinct settings on typical failed rows. At $`k\le\ell-L/2+O(1)`$ one needs $`\Omega(P/\ell^{3/2})`$. Saving any $`s(P)\to\infty`$ from $`\ell`$ requires $`\Omega(2^{s(P)}P/\ell^2)`$ there. Conversely a uniform bound $`R=O(P/\ell^2)`$ forces $`k\ge\ell-O(1)`$ in this class. These are restrictions on the comparison used by **any** physical answer circuit. They include every paid NOT, also those for regional outputs. There is no general lower gain for arbitrary raw dependence.
* Suppose on failed earlier inputs the word can be predicted exactly by adaptively reading at most $`q_*`$ late blocks, even getting a whole block per read and unlimited computation. Fix $`v_I`$ and a path prefix of length $`j\lt n-1`$. Unless the next changed block was probed on this input, the entire probe history repeats. Its conditional chance of being probed is at most $`q_* /(h-j)`$. Thus the expected number of distinct words in the prefix of $n$ states is at most $`1+q_*`$. By (1) in path form, $`M(1+q_*)=\Omega(h^2)`$. Free early information and arbitrary probes inside the selected blocks do not weaken this necessity.
* The construction works for all sufficiently large orders. At any other fixed gate exponent increase $C$ once in the one-block argument to overwhelm that exponent plus the sampling cost. There is no degree depending on the saving, and no subsequence condition.

The two laws and individual comparisons are inherited. The extra conclusion comes from keeping the successful traversal as a reference **while measuring the failed word**. Separate one-dimensional drops alone would only charge $O(h)$ levels. A raw weight or another high-range signal can escape (1)'s restriction, and a conversion must pay to use it.
