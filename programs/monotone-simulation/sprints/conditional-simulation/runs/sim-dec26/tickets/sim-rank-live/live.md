# A live depth comparison contains perfect matching

**Candidate obstruction for both benchmarks.** A single positive comparison in the lower-median construction of [the preceding ticket](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/names.md) needs $`\exp(\Omega(n^{1/4}))`$ gates. It may err on every yes input and whenever a shallower weight is available. Even the **aggregate** comparison at this depth has the lower bound. It applies at every sufficiently large triangular length for native HALF-CLIQUE and every sufficiently large length for fixed K3. It is unconditional with respect to ordinary size. Assuming eventual ordinary size $`n^A`$ for fixed $A$ in a proposed conversion gives no discount on positive gates.

## The interface

Use exact nonuniform Boolean DAGs with arbitrary sharing and depth. Positive gates are binary AND and OR on the original inputs, with free wires, constants and fan-out. In a general circuit count each unary NOT as well, including on inputs. All logarithms are binary. On a no input of an increasing bit $f$, write

```math
I(x)=\{ |y| : y\ge x,\ f(y)=0 \}.
```

This is a nonempty interval starting at $`|x|`$ by monotonicity. Fix depths $`\delta(j)`$ on weights $`0,\ldots,n`$, independently of the input. Set $`e(x)=\min_{j\in I(x)}\delta(j)`$. A test at depth $d$ is **live** if $`f(x)=0`$ and $`e(x)\ge d`$. Ask for total positive circuits with one of the following guarantees only when live.

* For a weight $J$ at depth $d$, give $`[J\notin I(x)]`$.
* For the whole depth $d$, give $`[e(x)\gt d]`$.

The first requirement applies to each tested weight, the second to each tested depth. In either scheme to cover all queries, some one circuit incurs the bound. The same holds for any positive cut that agrees with this comparison on the indicated inputs. A rank using $e$ directly on no inputs needs just such thresholds. The proof will use an actual subcube where every point is a no, no earlier depth can serve, and $J$ is the only possible weight at depth $d$. Even the promise that all other weights at that depth have failed is harmless.

## The two length conventions

Let $`Q=\binom v2`$, $`H=\lceil v/2\rceil-1`$ and $`c=v-H`$. In native HC take $n=Q$. The answer is no precisely when the graph of **missing** edges has independence number at most $H$. Increasing the input deletes missing edges.

For K3 take $`v=\lfloor\sqrt{n/8}\rfloor`$ and the same HC on the root block of [Kardeş v1, (1), (6), Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7), with $`\varepsilon=1`$ and the fixed seed choices. Put the left child and ignored inputs at all ones. Pin the right child at a greatest-weight no. Write $b$ for its number of zeros. With the left child high both remaining branches must be no for the majority to be no. On any no extension the pinned right word cannot strictly increase. Thus for **all** no extensions of points on this face the total deficit from $n$ is $b$ plus the number of missing HC edges. Conversely any no extension in HC is allowed with the pins unchanged. This is the [previous shift](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/Shift.lean).

In detail, the seed length $u$ is the least prime at least $`(\log n)^2(\log\log n)^3`$ and $`j=\lfloor\log(Q/u)\rfloor`$. Let $a$ be the minimum number of zeros in any no seed input, between one and $u$. In a majority of three disjoint nonconstant increasing bits, minimum zeros for no is the sum of the two smallest child costs. The remaining child can be all ones. The two recursive copies and one seed in (1) therefore give cost $`(i+1)a`$ at height $i$ by induction from zero. The right child has height $`j-1`$, hence $`b=ja\le ju=o(v)`$ by the polylogarithmic seed length. No knowledge of a particular no word is used beyond existence. In native HC set $b=0$.

## Any desired ceiling in a long interval

Use every integer weight $J$ in the window

```math
\lfloor v^2/512\rfloor \le n-J \le \lfloor v^2/256\rfloor .
```

Its cardinality $W$ is $`\Theta(n)`$ on both length conventions. Set $`D=n-J-b`$. For any integer $`0\le m`$ with $`t=m+1\le v/16`$, we construct a face with $`m^2`$ free original bits, a matrix $P$. Throughout this face

```math
f(x(P))=0,\qquad
I(x(P))\subseteq [J-\tbinom t2-m^2,J],\qquad
[J\in I(x(P))]=\mathrm{PM}_m(\bar P). \qquad (1)
```

Here $`\mathrm{PM}_m`$ means perfect matching between two shores of size $m$. The empty matching succeeds for $m=0$.

**Variable block in the missing graph.** Use two shores of size $t$ with one distinguished vertex each. Make the left shore complete and the right shore independent. The distinguished right vertex is adjacent to the entire left shore. The distinguished left vertex has no other cross edge. Between the ordinary vertices the missing edges are the zeros of $P$. No edge joins this block to the rest of the missing graph.

Its independence number is exactly $t$ for all $P$. All right vertices can be taken. Taking even one left vertex excludes the distinguished right vertex and all other left vertices. A spanning subgraph retaining independence number at most $t$ needs at least $t$ edges. Indeed choosing one endpoint per edge covers them all, and the remaining vertices are independent. Equality requires a perfect matching, since two edges sharing a vertex would save one vertex in the cover. Conversely a perfect matching suffices. All right vertices must then match across, and the distinguished left vertex must take the distinguished right one. Thus equality is possible precisely for $`\mathrm{PM}_m(\bar P)=1`$. The initial edge count is $`t+\binom t2+|\bar P|`$.

**Fixed blocks.** Put $`H-t`$ disjoint nonempty cliques on the remaining $`v-2t`$ vertices, with exactly $`D-t`$ edges. For the counts, choose the largest $s$ satisfying $`\binom s2\le D-c`$, and let $`r=D-c-\binom s2`$. Then $`0\le r\lt s`$. For all large lengths $`3\le s\le v/8`$, since $`D-c=\Omega(v^2)`$ and $`D-c\le v^2/256`$. Use the following multiplicities.

| Clique size | Multiplicity |
|---|---|
| $`s+1`$ | $1$ |
| $3$ | $r$ |
| $2$ | $`c-t-s-2r`$ |
| $1$ | $`H-c+s+r-1`$ |

The pair count is nonnegative since $`c\ge v/2`$ and $`t+s+2r\le v/16+3v/8`$. The singleton count uses $`H-c\in\{-2,-1\}`$. Beyond one vertex per clique the extra vertices total $`c-t`$. Each extra vertex accounts for one edge, with a further $`\binom s2+r=D-c`$ edges. This proves all three counts.

**Why the ceiling is exact.** Independence adds across disjoint blocks, reaching $H$ already in the initial missing graph. No deletion can decrease any summand. Deleting an edge of any fixed clique increases its summand, so every fixed edge must survive. In the variable block at least $t$ edges must remain. There are therefore at least $D$ missing HC edges on every no extension, and exactly $D$ can survive just in the matching case. The initial weight is $`J-\binom t2-|\bar P|`$, giving (1). With $m=0$ the only feasible weight is $J$. In particular every depth appearing in the window occurs as an actual first depth.

## Putting the comparison first

Suppose $J$ has depth $d$ and each of the $`L-1`$ weights immediately to its left has strictly larger depth. Choose $m$ with

```math
m+1\le v/16,\qquad \binom{m+1}2+m^2\lt L .
```

By (1) both live failure tests on this face give $`1-\mathrm{PM}_m(\bar P)`$. A circuit restricted to the face uses only constants and the original free bits. Dualize the restricted circuit by swapping AND with OR and zero with one. Induction on gates gives $`\mathrm{PM}_m(P)`$ at no increase in size. The construction never provides a complemented free input. By [Rao, author's manuscript of 3 September 2026, Theorem 1 and Corollary 2](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf#page=1) the size is $`\exp(\Omega(\sqrt m))`$. Take $`2m`$ vertices, matching size $m$ and smaller threshold $`\lfloor m/2\rfloor`$. Exact matching distinguishes those cases. Even [Razborov's bound](https://doi.org/10.1007/BF01157687) as stated in [Cavalar et al. v2, page 1](https://arxiv.org/pdf/2507.16105v2#page=1) gives superpolynomial size whenever $`m=n^{\Omega(1)}`$.

**Lower medians.** Split the ordered weights by the lower median, delete it and recurse in each child. The rightmost pivot at depth $d$ has deficit $`D_d=\lfloor(n+1)/2^{d+1}\rfloor`$, since the right child of an interval of length $a$ has length $`\lfloor a/2\rfloor`$. Take the first depth with $`D_d\le\lfloor v^2/256\rfloor`$. It is positive and bounded by a constant in either convention. Its deficit is at least $`\lfloor v^2/512\rfloor`$ by halving the previous deficit. The previous pivot is at distance $`D_{d-1}-D_d\ge D_d`$ to its left. All weights strictly between have larger depth. With $`J=n-D_d`$, take $`L=\lfloor v^2/512\rfloor`$ and $`m=\lfloor\sqrt L/4\rfloor=\Theta(v)`$. Even a search visiting only the branch containing the input weight must reach this pivot. This gives the stated $`\exp(\Omega(n^{1/4}))`$.

**Any depth order with a unique minimum on every interval.** This is a path vertex ranking with colors reversed, as in [Even and Smorodinsky v1, Definition 4 and Proposition 5](https://arxiv.org/pdf/1207.2598v1#page=6). Let $p$ count just the distinct depths on the window. Take its shallowest position, discard the prefix through that position, and repeat on the suffix. The chosen depths strictly increase, so these prefixes partition the window into at most $p$ pieces. Some piece has length at least $`L=\lceil W/p\rceil`$. Its last weight $J$ is strictly shallower than all earlier weights in the piece. Use $`m=\lfloor\sqrt L/4\rfloor`$, which satisfies the two inequalities for large $v$. On any sequence with $`n/p\to\infty`$, one live comparison therefore costs

```math
\exp\!\left(\Omega\!\left((n/p)^{1/4}\right)\right).
```

Thus polynomial cost with one fixed exponent requires $`p=\Omega(n/(\log n)^4)`$, including when the depth order depends on the length and on a supplied source circuit. This follows directly for large $L$ by taking logs, and bounded $L$ already forces linear $p$. This count concerns the prescribed positive comparisons. It does not lower-bound the number of NOTs of an arbitrary implementation of a name.

**Control.** Take $P$ all ones with the same pins. This is a no word above every face input, so its weight $`J-\binom t2`$ is always legal. The answer and this free one-hot name are constant on the face. Putting that weight first also avoids this particular comparison here. The general order argument chooses its face **after** the order is fixed. An arbitrary rule may exploit the input or share other rank information. The proof does not force that rule to reveal the comparison as a positive wire.
