# Short certificates suffice even when a guard reads the whole graph

Use the [native gate model](pairs.md). Put $`V=3v`$, $`N=\binom V2`$, $`n=\binom v2`$, and $`k=\lceil v/2\rceil`$, with $`v\ge4`$. This direction uses a law on a **larger native instance**. It is distinct from the [same-length pair theorem](pairs.md).

**Claim.** Suppose an external input-independent, finite law for HC on $V$ vertices has polynomial mean size and pointwise signed advantage $`\gamma`$. Each draw has at most one NOT. Its positive input $g$ may be any guard having at least one of these descriptions, independently chosen per draw.

* A positive DNF with each term touching at most $b$ vertices.
* A positive CNF with each clause touching at most $b$ vertices.

Here $`b\ge2`$ is constant. It suffices that one description exists. There is no bound on the number of terms or clauses and no cost-free access to such a description in the final circuit. Equivalently one side of the guard has short certificates, measured by the total number of distinct endpoints in an individual certificate. Gates of the supplied guard are counted in the original size.

There is a constant $`C_b`$ such that every band of $d$ weights at $v$ vertices with $`C_b(d-1)/n\le\gamma-\varepsilon`$ admits an **exact positive** circuit of one polynomial size degree for inverse-polynomial $`\varepsilon\gt0`$. For this statement a full-cube guarantee at $V$ suffices. In fact a promise on the translated band alone is enough, with either of the following translations.

| Source weights at $v$ | Required weights at $V$ |
|---|---|
| Any band $I$ | $`N/3+I`$ |
| $I$ starting at $`\lfloor n/2\rfloor`$ | Same width starting at $`\lfloor N/2\rfloor`$ |

The first row lies in the middle third. Thus even a single band starting at the middle works in the second row. At $`\gamma\ge c\log N/N`$, a logarithmic width suffices on the large side to recover a logarithmic width on the small side, reducing the coefficient as needed. More generally the same holds for growing widths if $`n\gamma\to\infty`$. No existence of such a law follows here from ordinary polynomial size.

## Embeddings

All random choices below are independent of the original draw, so for each fixed input, averaging its pointwise guarantee over embeddings is legitimate. The choice of where to put constant edges must be made **before** certain vertices are revealed.

1. Reserve a uniform set of $v$ fillers and a pool of $`2v`$ vertices. In the first embedding isolate every filler. In the centered embedding isolate a uniformly selected $`\lfloor v/2\rfloor`$ of the fillers. Denote the isolates by $Z$. There are at least $`V/9`$ of them.
2. In the centered case keep the remaining fillers independent, and place $a$ constant edges from them to the pool, at most $v$ per remaining filler. Any choice based only on the sets so far works. All other filler edges are zero.
3. Choose a uniform set $H$ of $v$ vertices in the pool. Fix every pool edge meeting $H$ to one. Denote the rest of the pool by $D$, with $`|D|=v`$. Substitute the data edges on $D$ by an independent uniform vertex bijection.

The forced ones in the pool number $`B=\binom v2+v^2=N/3`$. For the centered case use

```math
a=\lfloor N/2\rfloor-\lfloor n/2\rfloor-B,\qquad
0\le a\le\lceil v^2/2\rceil\le v\lceil v/2\rceil .
```

Indeed $`(N-n)/2-B=v^2/2`$. Thus the required edges fit, and the weight is translated exactly for either parity. A clique meeting a filler has size at most $`v+1\lt v+k`$. In the pool the maximum size is $`v+\omega(x)`$. Since $`\lceil V/2\rceil=v+k`$, the target is preserved.

## A one-sided vertex restriction

Here is the combinatorial step. On any $m$ vertices erase a uniform $h$-set with $`h\ge m/9`$, leaving vertices $R$. In a positive DNF set every edge incident to an erased vertex to one. Thus a term, regarded as an edge set $T$, becomes its trace $`T[R]`$ of edges internal to $R$. For a positive CNF set such edges to zero instead. Its clauses have exactly the same projection rule. In both cases the remaining relevant inputs lie in the union of the inclusion-minimal projected edge sets, by absorption. This includes the case of an empty projection, which makes the function constant.

**Lemma.** If every original edge set touches at most $b$ vertices, the number $X$ of edges in this union satisfies

```math
\|X\|_2\le C_b=\sqrt 2\binom b2\sum_{j=0}^{b}(2b^2\,36^b)^j,
\qquad \|X\|_2=(\mathbb E X^2)^{1/2}. \qquad (5)
```

The constant is deliberately loose. The law of erasure is correlated on edges and has a fixed number of erased vertices.

**Deterministic tree.** For each term write $`V(T)`$ for its endpoints. A node fixes a core $S$ and a trace on $S$. Its candidates contain $S$ in their endpoints and share that trace. Start with the empty core and all terms. Stop if there are no candidates, a candidate has endpoint set exactly $S$, or $`|S|=b`$. Otherwise choose a maximal family of $L$ candidates with pairwise disjoint nonempty petals $`V(T)\setminus S`$. Its petal union meets every candidate outside $S$. For each vertex of this union make children by adjoining it to $S$ and grouping the candidates containing that vertex by their extended trace. There are at most $`bL2^b`$ children since only edges from the new vertex into $S$ need specifying. Allow repetitions of a core on different paths. Depth is at most $b$. Fix the entire tree before drawing $R$.

**Which nodes are needed?** Mark the root reached. At a reached branching node mark all children reached only if every chosen petal meets $R$. For each minimal projection $`T[R]`$ follow its candidate until that projection lies inside a reached core. Indeed, while it still has an edge outside the core, any candidate with empty or completely erased petal would project to the common trace on $`S\cap R`$, a strict subset of $`T[R]`$. This contradicts minimality. Hence the node branches, the children are reached and one child contains the tracked candidate by maximality. No independence assumption on successive nodes is used. The union in question has size at most $`\binom b2`$ times the number of reached nodes.

**Cost of branching.** Put $`c=18^{-b}`$. If vertices were erased independently with probability $`1/18`$, the probability that no chosen petal was entirely erased would be at most $`(1-c)^L\le\exp(-cL)`$ by disjointness. This event decreases as the erased set grows. Conditional on the independent sample size the set is uniform, and its size is at most $h$ with probability at least $`1/2`$ by Markov. Thus at fixed size $h$ the event has probability at most $`2\exp(-cL)`$.

For a fixed nonroot node at depth $j$, let $`L_i`$ be the branching parameters of its ancestors. Reaching it requires **all** those events. Bound by the individual probability at the largest $`L_i`$. The $`L^2`$ norm of its reach indicator is at most

```math
\sqrt 2\exp(-c\max_i L_i/2)
\le\sqrt 2\prod_{i=1}^j\exp(-cL_i/(2b)).
```

This also gives a valid bound for the root using the empty product. Summing the products down one level multiplies their total by at most $`\sup_{L\ge1} b2^b L\exp(-cL/(2b))\le 2b^2 36^b`$. Apply the triangle inequality in $`L^2`$ to the sum of reach indicators. This proves (5). In particular it would be unnecessary and generally unjustified to multiply conditional avoidance probabilities using fresh independence at each node.

## Applying the lemma to the NOT wire

For a CNF first set the edges meeting $Z$ to zero. The lemma applies since $Z$ is uniform of its size. Later fixings cannot create relevance for a previously irrelevant input. For a DNF condition on the filler sets and all their incident constants. Drop terms meeting a zero and delete edges fixed to one from other terms. In the pool $H$ is still uniform. Apply (5) to the incident-one fixing there. In either case the number $X'$ of semantically relevant data edges of the restricted guard has $`\|X'\|_2\le C_b`$. Use $`X'=0`$ on positive draws. Let $`M=\mathbb E X'`$, including the original law and the embedding. In particular $`M\le C_b`$.

For each draw and embedding choose the relevant positions before seeing the data. In a copy of the restricted guard circuit fix all other positions to zero. This preserves its function by changing inessential bits one at a time. Dualize that copy, swapping AND with OR and the constants, feeding complemented literals at the chosen positions. This computes the negated guard with only $X'$ distinct raw complements. Keep the original positive wires for any other uses. Gate count starting with size $s$ is at most $`2s+n`$. This argument uses nonuniform choices and never expands the guard into a truth table.

For clarity, the [literal score argument](../sim-limit-padding/votes.md#the-literal-criterion-on-a-single-fixed-target) now charges the **actual mean** $M$. If $T$ is the chosen data set, $`u=\sum_{i\in T}x_i`$ and $y$ the output after substitution, then

```math
\mathbb E[u+y\mid x]=M|x|/n+\Pr(y=1\mid x).
```

The final vertex bijection gives equal marginal probability to each data edge, even conditional on the rest of the restriction. For $`0\le j\le |T|`$ replace each complemented literal by the positive threshold for $j$ ones on the other positions in $T$ to obtain $`D_j`$. It is exact at $u=j$. The cut for $`u+y\ge j+1`$ is

```math
[u\ge j+1]\lor([u\ge j]\land D_j).
```

All cuts together cost $`O(n(s+n)+n^3)`$ by sharing a prefix table for each omitted position and copying the positive computation at most $`n+1`$ times. Their sum is the score. On any promised band with

```math
M(d-1)/n\le\gamma-\varepsilon \qquad (6)
```

the expected scores of yes words exceed those of no words by at least $`\varepsilon`$. Draw $`J=\lceil128(n+1)^3/\varepsilon^2\rceil`$ independent copies. The probability of any error greater than $`\varepsilon/4`$ in an empirical mean is at most $`2^{n+1}\exp(-J\varepsilon^2/(8(n+1)^2))\lt1/4`$ by Hoeffding. Markov controls total cost by four times its mean with probability at least $`3/4`$. Fix one list and a separating threshold on its $`J(n+1)`$ or fewer positive cuts. Including this threshold, a bound in terms of original mean size $S$ is

```math
O\!\left(J(n(S+n)+n^3)+J^2(n+1)^2\right).
```

This proves the claim with a common degree because $`N=\Theta(n)`$. The same polynomial can pay for all intervals individually, or with one additional polynomial factor for their joint list. External random bits and the choice of lists give no inputs to the final circuit.

## Scope

* The estimate with the actual $M$ does not require bounded certificates. It survives replacing a guard by a polynomial-size positive substitute agreeing wherever the two frozen continuations differ on the embedded promise. Such a replacement must be fixed per draw and embedding, before the data. Use an extra independent uniform relabelling at the end if the replacement depends on labels. All positive wires used elsewhere must be retained, and the substitutes count toward mean cost.
* A positive combination of a bounded number of covered guards is also covered by the support bound with the corresponding constant factor. Each relevant variable of the combination must be relevant in some component. This allows mixed certificate directions. More generally sum the bounds on the component means, provided the original circuit for the guard is charged.
* The restriction does not simplify every small positive guard. Take the threshold on all $N$ inputs at the known number of fixed ones plus $`\lfloor n/2\rfloor`$ for the chosen embedding. Every data position is relevant on the residual cube. Such thresholds can still be handled by other scores or other embeddings. The example limits the support argument.

## Checks

[Trace.lean](Trace.lean) proves the strict subterm and surviving-vertex implications for finite edge sets with arbitrary endpoint maps, plus the gap inequality. The [pinned Lean setup](pairs.md#checks) printed only axioms within propext, Classical.choice and Quot.sound. [trace_check.py](trace_check.py) checks all 7,581 monotone functions on the five edges of a four-vertex graph missing one edge under each of 16 vertex restrictions. It compares the tree bound with semantic relevance by flipping each free edge. It also tests 13,440 combinations of overlapping families and three-way partitions on nine vertices and 10,000 parity and offset cases. The expectation bound, embeddings and circuit conversion are hand arguments.
