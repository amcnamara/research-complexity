# Equal numbers of reversed ports can give linear or exponential search

**Supervisor calculation at cutoff.** Use [GAME's four-occurrence family and promise](../tickets/lift-reversals/threshold.md) at `f4a807302bbf9d9db9d8b1365f8577299579111a`, on the same ordered formula $`R(N)`$ throughout. Let $q$ be its raw modulus, with $`N=\Theta(q^2)`$. The charge is at port zero of $`(0,0)`$. Fix one type of implication port per raw edge, for example the first link of its copy cycle with the zero assigned to Alice. A promised reversal means both private tests miss. Impose no other promise. Every input clause remains a legal answer if violated. Count each vertex of a zero-error binary rectangle DAG once, including sinks, with arbitrary enlargement, overlap and reuse.

For any budget scale $b$ with $`\log N=o(b)`$ and $`b=o(\sqrt N)`$ there is an integer $`m=\Theta(b)`$ and two lists of **exactly the same length** $m$ on distinct raw edges with these properties.

* Both lists are feasible and inclusion-minimal among lists that fail [GAME's compatibility criterion](../tickets/lift-reversals/components.md).
* The two minimum node counts are $`\Theta(m)`$ and $`2^{\Theta(m)}`$. The same orders hold for binary monotone gates on the corresponding promised port images with free fan-out.
* Removing even one promise from either list brings the log cost back to $`\Theta(N)`$.

The linear bound is unconditional. The exponential lower bounds use the precise external inputs in [the hard example](patches.md) and the [reviewed product estimate](../tickets/lift-check-product/review.md). The latter review has no verdict on the new paired example. The length is attained at every such scale. The statement does not specify it exactly in advance.

## What the boundary enforces

For a set of reversed links, let $D$ be its raw edges. Setting all copies to two private zeros and all helpers to two private ones witnesses joint feasibility. If all six private clauses of each link hold, the link helper $t$ is one. If the four implications around an edge also hold, all four copy products agree. On a reversed link the party ignoring the zero of the forbidden word $`101`$ must miss at its first bit. Hence this agreed product is zero. Conversely raw zero with both private bits zero on each copy realizes any such reversal with helpers one. Thus, for these lists, the compatibility test asks whether the charged vertex lies in the giant component after deleting $D$. There is a unique component larger than half the host for $`|D|=o(N)`$, by summing the edge expansion bound over components if all were smaller.

Take the minimal hard list from [the fixed-window argument](patches.md#upper-bound-and-limits) with starting budget $b$. It uses one link per edge and either assignment of the zero works. To recall the size argument, restricting a graph for a sublist to the smaller input product of the full list preserves every cover and sink. The log cost therefore stays at least $`\Omega(b)`$ upon dropping promises. At a minimal failing sublist it is at most $`O(m+1)`$ by the incompatible-case upper bound. This gives $`m=\Theta(b)`$, with every proper sublist compatible.

## A strip with the same boundary length

Write $`m=4\ell+r`$, $`0\le r\le3`$. Eventually $`1\le \ell\lt q/4`$. In [the raw graph](../tickets/lift-width/width.md#the-explicit-cubic-graph) take a set $W$ consisting of

1. the complete eight-cycles over $`(x,0)`$ for $`0\le x\lt \ell`$,
2. the first $r$ ports of the ordered list $`5,6,7`$ over $`(\ell,0)`$.

Only the shifted horizontal shear links successive complete cycles, from port one to port five. The pure horizontal shear gives chords. There are two horizontal boundary edges before the partial cycle is added. Of the four vertical ends per complete cycle, only the two for the pure vertical loop at the origin are internal. Indeed $`2x`$ and $`2x+1`$ do not vanish modulo $q$ in this range except $`2x=0`$ at zero. The complete cycles therefore have $`2+4\ell-2=4\ell`$ boundary edges. Each added port has exactly one neighbor already inside, increasing the boundary by one in a cubic graph. Hence $`|\partial W|=m`$ and $`|W|=8\ell+r`$.

The induced subgraph on $W$ is connected. Its complement is connected too. Each intact nonzero horizontal line is connected by composing the two shears in opposite directions to translate by one. Any intact vertical line with $`x\gt \ell`$ ties them together and includes its remaining point on the zero line. The rest of the cycle over $`(\ell,0)`$ is connected and still has the forward link from port one to the next point. This proves the assertion for all four remainders.

Reverse exactly one link for each edge of $`\partial W`$. The charged component is now $W$, so the test fails. Restoring any crossing makes the two connected shores one. Every proper sublist is compatible.

## Paying for a whole sink and a merge

For the lower bound choose any vertex of $W$ and realize a unique defect there. Set products outside $W$ and on its boundary to zero. Inside $W$ set non-tree edges to zero and work up a spanning tree rooted at the chosen vertex to satisfy all others. Odd total charge forces the last defect. Take both private bits equal to each desired product on all its copies and put both bits of every helper and padding variable at one. All promised misses hold and all auxiliary clauses pass. Different choices of root need different original labels. Thus at least $`|W|`$ sinks are necessary.

For the upper bound process the complete cycles in order and then the partial cycle if present. Call each one part. Consecutive parts have exactly one joining edge. There are no other edges between parts. At the first part start on the whole promise. At each later part use the rectangle of promised inputs where the first copy on the incoming joining edge has **both** private bits one. Read all copies and private link helpers of every edge incident to the part, including the boundary. There are at most 24 edges with 48 private bits each. A fixed binary tree of constant size suffices. If an enforcer, implication or original clause in these tests fails, return its label. Grouping clauses need never be selected.

Otherwise all products just read are consistent and every incident boundary product is zero. In the first part the charge sum is one. In later parts the incoming product is one and the charge sum zero. Summing the satisfied star equations within the part cancels its internal edges and forces the outgoing product to one in either case. At the last part this is impossible. At any earlier part redirect each successful terminal branch to the **same** next rectangle. Its two private requirements hold on that entire branch. Enlarging there forgets all previous checks and still justifies the calculation at the next part. Empty branches need no leaf. This costs $`O(m)`$ physical nodes, with one constant-size tree per part.

For both lists the promised domain is Cartesian. Use [the gate conversion](../tickets/lift-reversals/consequences.md#promised-monotone-gate-counts) with all original port coordinates. Every violated clause on a rectangle supplies one common forward coordinate by crossing. Two child signals give an AND, an OR or one of those signals on the parent sides. Conversely each binary monotone gate gives a disagreement rectangle covered by its two suppliers. Counting incoming edges bounds the total number of reachable nodes by twice the internal count plus one, so both orders transfer. On a proper sublist apply the compatible-case bound with the sparse singleton charge and $`o(N)`$ touched edges. Reading all private bits gives the matching exponential upper bound. The statements concern these two promised monotone separators and clause search only.

## Reproduction

Run `python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/cutoff.py`. For $`5\le q\le33`$ the script checks both shores, every internal prefix bridge and 6,672 boundary edges across 480 strips. The separate fixed-window tests use primes 3, 5 and 11, checking 17,520,792 horizontal steps and 3,648 links on grids with nonintegral spacing. These finite checks concern placement and connectivity. The transfer, asymptotics and gate argument are hand proofs. No external release was rebuilt. Priority is unresolved.
