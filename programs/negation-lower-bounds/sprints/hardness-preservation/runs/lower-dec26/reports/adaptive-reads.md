# Reading labelled edges before seeing the scores

**Negation-Limited Circuit Lower Bounds · lower-dec26 · 26 December 2026, 11:37:17 UTC staffing supplement.** For [global](../../../../../OBLIGATIONS.md), the [previous method bound](probes.md) allowed a static set of raw edges. Here the reader can also ask for edges **adaptively** before seeing any comparisons. With no static information it needs a linear number of these reads to save one NOT deterministically. Even allowing a different probing scheme on every random draw gives a tradeoff between the reads and the remaining NOTs.

The [independent verdict](https://github.com/amcnamara/research-complexity/blob/cddb0005d3a0978e779a66a7443648c57e75ee0d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-orbits/review.md) confirms [GLOBAL's construction](https://github.com/amcnamara/research-complexity/blob/cddb0005d3a0978e779a66a7443648c57e75ee0d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/result.md) at `7a8bca6f263f14e0f60292f762b636d20254eb9e` for score-only readers, including both constant faults on each NOT. It supplies no review of either edge extension. The present hand argument uses the same degree-excess rank as the parent, including its ability to realize both answers at rank $K$. The reviewer's alternative disjoint ranges are unnecessary.

## What is available to the reader?

Use native HALF-CLIQUE on $`N=\binom v2`$ labelled edges with $`k=\lceil v/2\rceil`$ and answer $F$. For all sufficiently large $v$ take any exact full-cube circuit with $B$ binary AND/OR gates and $q$ unary NOTs, counting input NOTs. Let $`K=2^q=O(N/\log N)`$. GLOBAL constructs one circuit with $`q+1`$ NOTs and $`O(N^2+K(B+q+1))`$ total gates. Let $T$ be the integer given by its actual NOT inputs in order, most significant first.

On any fixed integer weight $t$ in the middle third, allow the following data.

1. Give a common static set $P$ of labelled edges and their values. The set may depend on $t$. Write $`M=N-|P|`$.
2. Allow a decision tree of depth at most $r$ querying further raw edges. Each choice can depend on $t$, the static values and all preceding replies. The tree may choose an entirely different circuit at each leaf. Grant this preprocessing for free.
3. Only now reveal every comparison $`[2T(\pi x)+F(x)\ge a]`$ for vertex permutations $`\pi`$ and constant integers $a$. Supply all these wires for free. The leaf may use the whole previous transcript, binary AND/OR and at most $p$ unary NOTs. Charge each gate once. Size, fan-out, sharing and depth are unrestricted. All other raw data remain unavailable.

Let $`b=\lfloor N/64\rfloor`$. Assume $`M\ge32768v`$ and put $`s=\lfloor M/2048\rfloor`$. For any integer $`1\le d\le\min(K,s)`$ the following bounds hold.

* **Deterministic.** With fewer than $`2^b`$ errors on this layer, $`r+d\le s`$ implies $`2^p-1\ge d`$. At $`d=K`$ this needs all $`q+1`$ NOTs. Thus saving one NOT requires $`M=O(v+K+r)`$, including the case below the assumed cutoff on $M$.
* **Randomized.** Take any finite input-independent mixture, with the same $P$ and caps $`r,p`$ on every draw. Both the raw tree and the leaf circuits may depend on the draw. Require pointwise error at most $`\epsilon`$ off a common set of fewer than $`2^b`$ words on this layer. Then

```math
2^p-1\ \ge\ d\left(1-2\epsilon-\frac{rd}{s}\right). \qquad (1)
```

For $`\epsilon=1/3`$, if $`p\le q-2`$ and $`s\ge K`$, take $`d=4\cdot2^p`$. Equation (1) yields $`r\,2^p\ge s/48`$. In particular $`P=\varnothing`$ gives $`r=\Omega(N/2^p)`$ in this range. This does not give the deterministic one-NOT conclusion at constant error.

The number of raw reads is a restriction on the supplied data. The proof gives no size lower bound when all edges are available, when the source can be replaced at will, or when free decision-tree branching on comparisons is allowed. With all edges the original source already computes $F$ using $q$ NOTs.

## Three reserves of unseen edges

Put $`h=\lfloor v/32\rfloor`$. Choose disjoint vertex sets $`S,W,U,V`$ of size $h$ each by a uniform random permutation. For each of the three rectangles $`S\times W`$, $`U\times W`$, $`U\times V`$, let $X$ count edges outside $P$ across the rectangle. Its expectation is

```math
\mu=M\alpha,\qquad \alpha=\frac{2h^2}{v(v-1)}\ge\frac1{1024}
```

eventually. Given a crossing edge, a fixed vertex-disjoint edge crosses the same rectangle with conditional probability $`2(h-1)^2/((v-2)(v-3))\le\alpha`$, since $`(h-1)/h`$ is at most both $`(v-2)/v`$ and $`(v-3)/(v-1)`$. Thus disjoint pairs contribute nonpositive covariance. Each edge meets fewer than $2v$ edges counting itself, each covariance at most $`\alpha`$. Hence $`\mathrm{Var}(X)\le2v\mu`$. The probability that **some** count falls below $`\mu/2`$ is at most $`24v/\mu\le3/4`$ by Chebyshev and a union bound. Fix a simultaneous choice with at least $s$ hidden edges in each rectangle. Reserve exactly $s$ in each, in arbitrary order. Call the three lists the increments, payments and switches respectively.

## One anchor per tag

Put $`w=v-k`$. Make a complete core of $k$ vertices containing $`S,U,V`$. The $h$ vertices of $S$ are special. Reserve two further core vertices outside these three sets, leaving $`a=k-h-2`$ ordinary vertices including $`U,V`$. The outside contains $W$ and is independent. Reserved vertices have no outside neighbours.

Join the special vertices to all outside vertices except $W$. Ordinary vertices may use a common pool of $`w-h`$ outside vertices containing $W$, with one mandatory neighbour outside $W$ in this pool. Put all payment edges in the graph. The switches are already present and the increments absent. Among remaining ordinary slots reserve $b$ pairs. A tag in $`\{0,1\}^b`$ chooses one in each. Fill other ordinary slots to reach weight $t$, using the same filler for all tags.

Indeed put $`C=\binom k2+h(w-h)+a`$ and $`D=a(w-h-1)`$. The required interval is

```math
C+s+b\le t\le C+D-b .
```

The left endpoint divided by $N$ has limit superior at most $`1/4+15/512+1/2048+1/64\lt1/3`$. The right ratio tends to $`45/64\gt2/3`$. Thus the filler count $`t-C-s-b`$ lies between zero and $`D-s-2b`$. All choices work at both parities eventually.

Starting from this anchor, use $d$ different increments, $`d-1`$ different payments and one switch. At step $`i=0,\ldots,d-1`$ take the two rows

| Row | Add increments | Remove payments | Remove switch | Answer | Rank |
|---|---|---|---|---|---|
| $`Y_i`$ | First $i$ | First $i$ | No | $1$ | $i$ |
| $`Z_i`$ | First $`i+1`$ | First $i$ | Yes | $0$ | $`i+1`$ |

All rows have weight $t$. The mandatory neighbour protects each switch endpoint. Exactly the core vertices have degree at least $`k-1`$, so only the core can be a clique of size $k$. The only vertices exceeding degree $`v-1-h`$ are special vertices receiving increments. Thus the sum of the positive excesses equals the number of increments, at most $K$. By [the pinned rank rule](https://github.com/amcnamara/research-complexity/blob/cddb0005d3a0978e779a66a7443648c57e75ee0d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md#one-positive-test-on-a-downward-closed-region) this is $T$ under **every** vertex permutation. The score wires are ordered along $`Y_0,Z_0,\ldots,Y_{d-1},Z_{d-1}`$, since the scores run from one to $2d$.

Different tags remain distinguishable throughout **all** choices of these lists, since the pairs never change. Choose a tag for which no possible row is exceptional. This is possible because there are fewer than $`2^b`$ exceptions. All rows of that tag give the same values on $P$.

## One tree, then a law of trees

For one deterministic tree, follow its path on the chosen anchor. If $`r+d\le s`$, each reserve contains at least $d$ edges unqueried on that path. Use only those edges in the rows above. Every row now gives the same replies as the anchor, inductively reaching the same leaf. A leaf with $p$ NOTs can have at most $`2^p-1`$ drops on ordered inputs. The binary integer of its successive NOT inputs never decreases, and must increase at a drop, as verified in [the reader argument](https://github.com/amcnamara/research-complexity/blob/cddb0005d3a0978e779a66a7443648c57e75ee0d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-orbits/review.md#the-reader-argument-also-proves-fault-sensitivity). All $d$ drops are required, proving the deterministic claim.

For the mixture, fix $s$ chains in advance. Index each reserve cyclically from zero. For chain $j$ use the $d$ increments beginning at $j$, the $`d-1`$ payments beginning at $j$ and switch $j$. Each hidden edge can affect at most $d$ of the chains. For a fixed draw its anchor path can therefore touch at most $rd$ chains. On every other chain the drawn reader stays at one leaf. Counting only drops from $`Y_i`$ to $`Z_i`$, the total over chains for that draw is at most

```math
s(2^p-1)+rd^2 .
```

At every requested pair the probability of a correct drop is at least $`1-2\epsilon`$. The expected total is at least $`sd(1-2\epsilon)`$ even when a graph occurs in several chains. Comparing proves (1). No single path has to work for every draw.

## Checks and scope

[AdaptiveReads.lean](AdaptiveReads.lean) checks path stability, the union bound by list length for touched shifts, the common-leaf implication and the aggregate upper count. [adaptive_reads.py](adaptive_reads.py) checks 99,873 orders, 115,016 path sets and 1,200 graph rows with reply-dependent reads. The small graph fixtures install the three reserves directly, without needing the sufficient lower bound on $M$. The probability estimates, graph argument, application of the prefix lemma and expectation calculation are hand proofs. This extension has no independent verdict or priority claim.

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/adaptive_reads.py
(cd lean && `/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/AdaptiveReads.lean)
```
