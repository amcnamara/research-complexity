# What can one NOT on disjoint rows save?

**SIGN · reuse · candidate.** Polynomial positive DAG size for *every* growing guard remains open. Mixing the two directions of the mask construction settles exactly which shapes admit polynomial simulation by universal positive access to the two frozen branches. On square guards the worst formula and depth losses can be proved even for circuits designed for the particular output. The unrestricted size gap proved here is a fixed power under an external premise.

The model has binary AND and OR, unary NOT, free inputs, constants, wires and fan-out, one total increasing Boolean output and no depth restriction unless stated. Count every gate of the source and simulator, including the guard. Write $n$ for the input count and $s$ for source size. The guard is

```math
G=\bigvee_{i=1}^m\bigwedge_{j=1}^{b_i}(u_{ij}\lor v_{ij})
```

on distinct ports with optional additional data bits. Freeze the same NOT wire at every use to obtain ordered positive branches $`A\le B`$ of size at most $`s-1`$ each. Thus $`F=A\lor(B\land\neg G)`$. The results are nonuniform. Randomized lower bounds assume an input-independent distribution with a fixed cost cap per draw and success at least $`2/3`$ separately on every input.

## Quantitative answers

Define the row parameter by

```math
\tau=\max_{d\in\mathbb Z_{\ge1}}
\min\left\{d,\sum_i\log_2\max(1,b_i/d)\right\}.
```

1. **Positive simulation.** [The mixed construction](mixed.md) gives a deterministic positive DAG of size $`(n+s)^{O(1)}2^{O(\tau)}`$ for every source, with $`\tau\le\sqrt{n/(2e\ln 2)}`$. One test of all small completions per row can be shared across a list of partial deletions. This includes polynomial cases where both pure lists are superpolynomial.
2. **Adaptive branch queries.** In the same note, every target-independent positive template incurs $`\Omega(2^\tau)`$ calls even if both answers at an arbitrary word are returned together and arbitrary positive processing is free. This holds for bounded pointwise error and linear-size targets. A polynomial template exists precisely for $`\tau=O(\log(n+2))`$. Two different targets certify the barrier, so it cannot by itself obstruct inspection of the source gates.
3. **Square guards.** For all large even $w$ on $`N=2w^2`$ essential ports, a [linear-size logarithmic-depth source](linear.md) has positive formula leaf cost $`2^{\Theta(\sqrt N)}`$ and positive depth cost $`\Theta(\sqrt N)`$, even with pointwise randomization. The exact source also has a polynomial one-NOT formula. The hand proof uses [a signed parity test](sharp.md). A separate [clique and coloring construction](formula.md) explains the role of the extra port information. The parity proof is sufficient without the color construction.
4. **Unrestricted positive size.** Under the [reviewed sparse matching premise](transfer.md#a-power-lower-bound-with-any-fixed-aspect-exponent), for each fixed $`0\lt\alpha\lt1`$ some $`\delta_\alpha\gt0`$ and infinitely many lengths $N$ give linear sources with $`\Theta(N^\alpha)`$ rows of width $`\Theta(N^{1-\alpha})`$ and positive size above $`N^{1+\delta_\alpha}`$, even with pointwise randomization. All inputs are essential and read by the guard. For square guards the [join](linear.md#one-source-with-both-lower-bounds) gives both power size and square-root depth on the **same** output with a linear source. Only the size separation uses the external premise.

## It suffices to handle linear sources and essential square guards

Here is an exact reduction for the unrestricted polynomial question. It also explains why padding just the pair lower bound after choosing its length would give a misleading cost.

Let $`b_*=\max_i b_i`$ and take the least even $w$ at least

```math
\max\{2m,b_*,2\sqrt{n+s+2},4\}.
```

Constant outputs or constant guards are immediate. Use $m$ active rows of width $w$. Label the extra columns of each by the same two labels as its first column. As functions on the original variables these clauses are redundant. Keep raw copies of all data coordinates. The [projection criterion](transfer.md#when-can-the-guard-itself-be-recovered) gives a positive decoder $D$ for these inputs. It satisfies $`D(P(x))=x`$ and $`G(D(z))=C_0(z)`$ for all inputs, where $P$ copies the labels and $`C_0`$ is the active guard. In this step $D$ uses only $`C_0`$ and the indicated wires.

Place the data, two selectors $u,v$ and one extra bit in the remaining $`w-m`$ rows. Reserve at least one entire column in each as padding. There is room since $`2(w-m)(w-1)\ge w(w-1)\ge n+3`$. Put all unused positions in the padding set. Let $q$ be their OR and $p$ the OR of all nonpadding inputs except the selectors, including the extra bit and every active port.

Use one NOT on the full square guard $C$. The circuit computes

```math
q\lor \left(u\land\left(A(D(z))\lor(B(D(z))\land\neg C)\right)\right)
\lor(v\land p).
```

When $`q=1`$ this is one. When $`q=0`$, the full guard equals the active guard, so the middle term is $`u\land F(D(z))`$. This proves total monotonicity. Setting padding and extra bits to zero, $`u=1,v=0`$ and using $P$ recovers the original answer with **zero added positive gates**. All nonpadding inputs other than the selectors are exposed by $`u=0,v=1`$. Expose padding with both selectors zero. A true original word exposes $u$ and the extra bit set to one exposes $v$ with the other selector zero. The resulting single-NOT DAG costs $`O(s+n+w^2)=O(w^2)`$, entirely on essential ports. Since $`w^2`$ is polynomial in $`n+s`$, a polynomial guarantee on precisely these squares suffices. The converse is immediate.

This reduction applies to unrestricted deterministic or pointwise randomized elimination. Those two polynomial questions are equivalent by majority amplification on $`O(n)`$ samples, fixed simultaneously correct by a union bound and combined using a positive $`O(n^2)`$ counting DAG. The amplification changes the size exponent.

## An exact remaining task for DAGs

Define two sets of words

```math
U=\{x:G(x)=0,\ B(x)=1\},\qquad
V=\{y:G(y)=1,\ A(y)=0\}.
```

A positive separator $H$ takes value one on $U$ and zero on $V$. The output itself is one such separator. Conversely

```math
F=A\lor(B\land H).
```

On low inputs the formula agrees with $B$ since $`A\le B`$ and $H$ passes the true cases. On high inputs $H$ rejects every failure of $A$. Thus minimum positive size lies between minimum separator size and that size plus $`2s`$.

For completeness the exact separator measure below is the rectangle DAG formulation of monotone Karchmer–Wigderson communication, as in [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, §2](https://www.theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3). For nonempty $U,V$ start at $`U\times V`$. Each internal node is a rectangle $`X\times Y`$ contained in the union of two child rectangles. Children can extend outside the parent. At a sink one fixed coordinate is one throughout $X$ and zero throughout $Y$. Count internal nodes once each.

A positive separator supplies this DAG by taking true Alice inputs and false Bob inputs for each gate. Conversely, construct a positive gate true on $X$ and false on $Y$ at each node, starting with the sink variables. Empty rectangles cost only a constant signal. If the children whose second sets contain all of $Y$ have first sets covering $X$, use their OR. Otherwise take a missed $x$. Both children must contain $x$ in their first sets, their second sets must cover $Y$, and neither second set contains all of $Y$. It follows that both first sets must contain **all** of $X$, so take their AND. This costs at most one binary gate per internal node. If $U$ or $V$ is empty a constant signal separates. Thus the first missing implication is a polynomial construction of such locally covered rectangles for arbitrary admissible branches, or a superpolynomial minimum for some polynomial source.

### Why a formula partition cannot simply be charged to the gates

For the parity examples of [the signed proof](sharp.md) and [the linear source](linear.md), let $r$ be the number of graph vertices, $`r=\Theta(\sqrt N)`$. A valid rectangle has a single coordinate witnessing the difference of the two words. Consider covers of **all** $`U\times V`$ by valid rectangles. Count overlap at a point by the number of containing rectangles. For these examples:

* Any polynomial-size cover has maximum overlap at least $`\Omega(r/\log r)`$, even considering only compatible test pairs.
* A polynomial-size cover with maximum overlap $`O(r/\log r)`$ exists on the whole product.

Indeed, on the compatible pairs let a cover have $L$ pieces and maximum overlap $h$. Inclusion-exclusion through order $h$ expresses one there as a signed sum of intersections. Each nonempty intersection is a rectangle valid for any of its constituent labels. The signed mass estimate (4) in [the parity proof](sharp.md#from-a-rectangle-to-a-depth-bound) gives

```math
2^{r-1/2}\le\sum_{j=1}^h\binom L j\le (L+1)^h.
```

The last estimate encodes subsets as increasing lists padded to length $h$. This proves the first assertion. In particular an argument requiring bounded overlap at the sinks would lose exponentially for any constant bound.

For the upper bound each low true Alice word chooses one unready group in every active row by a fixed rule, giving a selector $p$. It has the data items for those choices. Every high false Bob word selects one full row by a fixed rule. It has no double, decodes to some table $y$, and Bob lacks every item bad for that table. In the padded example separate off Alice words with any padding bit set by the first such bit. All Bob words have padding zero. On the remaining words the same choices apply since no data row is full.

Partition the vertices into blocks of at most $`\lceil\log_2 r\rceil`$ vertices, using the minimum possible number of blocks. In each block, enumerate every restriction of $p$ to edges incident with the block. There are at most $`2^{194\lceil\log_2 r\rceil}`$ possibilities. For each restriction and vertex $v$ of that block use the rectangle whose Alice side has this restriction and whose Bob side sees $v$ as the first violation in the block using that restriction in $y$. Its label is the data bit at $v$ for the indicated incident choices. Every pair has a violation and is covered at most once per block. This proves the second assertion. As a check, any valid rectangle can be intersected with the promise, irrespective of how a selector or a table was chosen off the promise.

Even the individual data-coordinate rectangles of the original test family cover all compatible pairs with **zero signed mass per piece**. For a fixed compatible selector $p$, the prescribed data item is either absent for Alice or its difference indicator is the violation at its vertex. The signed mean in the latter case is zero by the vanishing constant coefficient in (3) of the parity proof. Their union has mass one. Thus neither signed mass additivity under overlaps nor an arbitrary polynomial cover supplies the missing DAG estimate.

### Limit of the independent Index comparison

In [the lifting proof, `4–5](https://www.theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=10), a row with a fixed Alice index can be combined with many Bob tables in a product rectangle. Here Alice sees the orientations outside her missing groups. The sign estimates control products of two such views under a particular sampling. They do not provide the simultaneous alignment of query sets needed after deleting exceptional rows and columns throughout a DAG.

In particular one cannot fix the visible orientations separately for every selector and still pair them compatibly with **every** table. Each column of each row is visible to some selector, so such a fixing pins every Bob orientation and therefore its decoded table. On incompatible pairs a differing port can itself be a legal sink. Restricting to the compatible inputs within each rectangle avoids that sink but loses the product condition. Also the parity instance uses binary selectors, whereas the large-alphabet Index theorem has its own width hypotheses. This explains the failed direct transfer. A new argument that keeps the orientations and controls merging would change the size conclusion.

[Checks and comparisons](checks.md) separate the formal verification, finite tests, external premise and open priority questions.
