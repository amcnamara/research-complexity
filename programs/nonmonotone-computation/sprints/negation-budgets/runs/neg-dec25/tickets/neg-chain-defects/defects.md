# Positive matching through logarithmic excess with missing internal edges

**Claim for middle.** Take simple bipartite graphs of side $n$ on independent edge bits. Let $`b,D\ge0`$ be integers, and choose public sizes $`p,q\le n`$ with

```math
\min(p,q)\ \ge\ 2b+D+2.
```

There is an unknown set $L$ of $p$ rows and $R$ of $q$ columns. In the actual induced block $`C=G[L,R]`$ every vertex misses at most $b$ neighbors of the opposite block shore. Put $`d(X)=|E(X)|-|V(X)|+c(X)`$, counting isolates in the component count. Require

```math
0\le d(G)-d(C)\le D .
```

There is a deterministic nonuniform binary AND/OR DAG with constants, unrestricted depth and sharing, one output and no NOT gates, of size

```math
2^{O(b+D)}(n+1)^{O(1)}
```

deciding perfect matching (PM) on every such graph at once. No location, missing-edge list, actual internal nullity or decomposition is supplied. All attachments satisfying the excess bound are allowed. A version for even order of every component (EVEN) costs $`2^{O(D)}(n+1)^{O(1)}`$. Below we specify the computed functions on the full cube.

In particular take $`p=q=\lfloor n/2\rfloor`$ and $`b,D=O(\log n)`$ with any fixed constants. Both bounds are polynomial for all large $n$. The interval has $`D+1`$ levels above and including each actual baseline. For $m$ missing internal edges that baseline is $`(p-1)(q-1)-m`$, since $C$ is connected. This is one circuit across the different baselines. It also works with $`p=r+1,q=n-2r+1,r=\lfloor(n+1)/4\rfloor`$ at baseline $`\lfloor n^2/8\rfloor-m`$.

## Recover the labels

Call two distinct rows related when they have at least $`D+2`$ common neighbors. Use the same rule for columns. Mark a vertex if it has a related partner. These are positive pairwise ANDs, prefix count thresholds and ORs.

Every pair of internal rows has at least $`q-2b\ge D+2`$ common neighbors inside, and analogously for internal columns. Each side contains at least two vertices. These observations also prove connectivity since every internal column has a neighbor in the connected set of internal rows.

If at least one of two rows is outside and they have $`s\ge1`$ common neighbors, take the $`K_{2,s}`$ on them and those neighbors. Its intersection with $C$ is a forest, because at most one row is in the block. Hence

```math
d(G)\ge d(C\cup K_{2,s})\ge d(C)+s-1.
```

For the second inequality start with the common forest and extend it to a spanning forest of the biclique by adding edges. Add the same new edges to $C$ first, which cannot lower nullity. The remaining $`s-1`$ biclique edges were not in $C$ and each now closes a cycle. Thus $`s\le D+1`$. The column argument is identical. In particular the marked sets are exactly $`L,R`$ and the promised block is unique.

Under the exact count of $p$ marked rows the negative sign of any row mark is the positive test for at least $p$ marks among the other rows. Use $q$ similarly. With both signs available, a membership-controlled choice between wires uses only two ANDs and an OR. All such uses below are guarded.

## A total monotone extension

The following ordered description is implemented by positive gates. Write $P$ for the desired predicate.

1. Return one if either side has more marks than prescribed.
2. Otherwise return zero if a side has too few. On exact counts require every marked row to have at least $`q-b`$ marked neighbors and every marked column at least $`p-b`$. Return zero on failure.
3. With these guards let $H$ be the graph obtained by contracting the marked block and dropping its internal edges. Return $`[d(H)\ge D+1]\lor P(G)`$.

Indeed OR the overflow of the two mark counts with the AND of all positive lower count guards, the degree tests and the answer in step 3. At a label OR its negative mark sign with its degree test. Where the counts are exact, the degree tests verify the density and connectivity just used. At other counts the implementation of the inner wires is irrelevant.

For the guarded contraction introduce a node $z$ and leave the marked original vertices isolated. At every original edge position there are three possible exterior types. Keep an unmarked pair at its own endpoints, or replace the marked endpoint of a mixed pair by $z$ on the appropriate side. Keep separate edge labels even for parallel edges. All type signals and their complements are positive from the two mark signs. There are no loops. Contracting the connected block preserves component count if isolated placeholders are omitted, so

```math
d(H)=d(G)-\bigl(|E(C)|-(p+q)+1\bigr)=d(G)-d(C).
```

The threshold on $`d(H)`$ is positive. In fixed order, count present edges whose endpoints are already connected by earlier edges. Use the polynomial list of typed positions, assigning presence zero to inactive types. Prefix connectivity is positive by transitive closure. The count is the nullity also for parallel edges, since exactly $`|V(H)|-c(H)`$ present edges merge components. Thus only $`d(H)\le D`$ requires exact implementation of $P$.

## Shared witness and local relations

Use a Boolean variable for each of the $`N=n^2`$ original positions. Permit zero everywhere. Permit one just on present exterior edges. The type signals above choose incidences. Always fix discarded positions to zero, including in parity masks.

For PM, unmarked vertices require exactly one incident one. At $z$ impose the [exact extension relation](extension.md) using the original marked endpoint groups. A solution to the exterior relations gives a matching outside and an actual internal matching covering precisely the unused marked vertices. Conversely any perfect matching supplies this exterior word. Equality of unused counts alone would lose the first example in that proof.

For EVEN, unmarked vertices require odd incidence sum. At $z$ require incidence sum congruent to $`p+q`$ modulo two. A solution exists exactly when each component has even total demand, which is its original order modulo two. Necessity follows by summing degrees. For sufficiency pair the odd-demand vertices in each component and take the parity sum of connecting paths. Isolated unmarked vertices fail their own checks. Isolated placeholders have no check.

In both cases every check fixes the parity of the sum on its scope. The block check can use all boundary positions even when several go to the same exterior vertex. It only needs the original marked endpoint labels. Crucially all constraints refer to one exterior word.

A support round keeps a value if it was permitted and each incident check has a permitted tuple with that value. Require a tuple at every check and nonempty domains after $2N$ simultaneous rounds. This suffices since a strict round loses a permission. For each check and queried value, clamp that position and test the check for feasibility. Use the positive tables of [the boundary proof](extension.md#the-local-relation-and-its-supports) and ordinary two-state attainable counts or parities at the other vertices. Fixed arrays suffice. Inactive entries give the neutral pair $`(1,0)`$ to a table and impose no support restriction. A disabled vertex gives unconditional support and passes its guard. The membership signs implement all these switches.

Add masks, each requiring one prescribed parity of a fixed subset of the $N$ positions. For a schedule of masks OR over all right-side words. Each term runs support with all its checks together. AND the results over schedules. A genuine solution survives in every schedule by its own parity word. The next argument ensures that in one schedule every passing word supplies a solution.

## Paying for the residual graph

We include the nonuniform argument to separate it from the explicit list premise in [SYNTH's construction](https://github.com/amcnamara/research-complexity/blob/f1cff3cce5888ec6b73b1de1d82343913a0e4a7f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/masks.md#operation-for-chain). Use the [independently checked peeling argument](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/review.md#independent-count-of-the-required-steps) on the labelled loopless multigraph $H$. The changed local relations have precisely the property the argument uses. At a passing fixed point a scope cannot have exactly one position still allowing both values, since the other positions would force that value by parity.

For a covering calculation only, start with the present exterior edges. Delete leaf edges repeatedly. When stuck, a mask meeting the remaining edges in exactly one position allows deletion of that position. Continue stripping leaves. Inductively, no deleted edge can be free at a passing fixed point. The omitted and absent positions started fixed. A schedule clearing everything forces all positions in a passing branch to singletons. Then all checks agree on one actual word, so local support suffices.

After stripping leaves ignore isolated vertices. Charge each remaining component of nullity $u$ the amount $`2u-1`$. Its minimum degree is at least two, so $`u\ge1`$. Leaf stripping preserves nullity. A nonbridge hit lowers nullity by one, reducing the charge by two or removing the last unit. A bridge separates two sides each containing a cycle. On either side only the endpoint of the bridge could now have degree below two. A singleton side contradicts the old minimum degree, and a larger tree has at least two leaves. Thus both sides have positive nullities summing to $u$, and their total charge decreases by one. Parallel edges, including a two-edge cycle, obey the same counts. The number of mask hits is at most $`h=\max(0,2D-1)`$.

Generate a random table of $h$ rows and columns $`j=0,\ldots,\lceil\log_2 N\rceil`$. Each entry is an independent random subset of the $N$ positions with independent inclusion probability $`2^{-j}`$. Use every nonincreasing column sequence, one entry per row. For any fixed graph in the guarded range, in the covering calculation with $`m\ge1`$ remaining edges choose $`j=\lceil\log_2 m\rceil`$. These indices never increase. With $`Q=2^j`$ the chance of a singleton hit is one when $`m=1`$, and otherwise is

```math
(m/Q)(1-1/Q)^{m-1}\ge 1/(2\mathrm e)>1/8 .
```

Here $`(1-1/Q)^{Q-1}\ge\exp(-1)`$ by $`\log(1+x)\le x`$. This probability is conditional on earlier rows only. Pad with column zero after completion. One table therefore covers this graph with probability at least $`8^{-h}`$. Take $`(N+1)8^h`$ independent tables. Union bound over at most $`2^N`$ original graphs gives failure probability at most $`2^N\exp(-(N+1))<1`$, since the marked sets and contracted graph are fixed by each input. Fix a successful list independently of the actual graph. For $`h=0`$ one empty schedule suffices.

Each table gives at most $`2^{h+\lceil\log_2 N\rceil}`$ schedules by counting nonincreasing sequences. They have at most $`2^h`$ words apiece. The local support circuits per word cost $`2^{O(b)}(n+1)^{O(1)}`$ for PM and polynomial size for EVEN. Multiplication gives the claimed sizes including all gates. The random choices prove existence of deterministic wiring with no random input.

## What the baseline permits

Only the actual difference $`d(G)-d(C)`$ was charged. A band measured from the **complete** block value alone would be different. For even $`n=2s`$ let the first $s$ by $s$ block be complete minus a perfect matching, costing $s$ units of nullity for $`s\ge3`$. On the other $s$ pairs put a disjoint connected tree plus $s$ chords, possible for $`s\ge3`$. The total is exactly $`(s-1)^2`$ while the excess over the actual block is $s$. The total interval alone cannot justify the cap used here.
