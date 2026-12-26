# It suffices to count requests on a small part of the graph

Use the [native model and hypotheses](placement.md#one-degree-for-a-growing-band) except for the restriction on proofs. At each large $V$ fix **any** set $E$ of $`M\ge N^\alpha`$ physical edges, for fixed $`0\lt\alpha\le1`$. Its arrangement is unrestricted. Suppose at every low true graph $Y$ there is a proof with

```math
|T(Y)\cap E|\le t\le M^{1-\delta},\qquad 0\lt\delta\le1. \qquad (6)
```

Here $E$ is common, the proof may vary with $Y$, and every other negative request is free for this condition. All physical gates are still charged. Even a member of $E$ may be tested in both signs at arbitrary gates. Rejection is required on every no input of the interval. Then **the same positive-band implication and growing saving hold** with a polynomial degree depending on $`C,\alpha,\delta`$.

## The count after masking

For a template with $`U_i\subseteq E`$ use [the wired copies](slots.md#one-wired-copy) with **empty reserve**. As an extra positive guard on each copy require

```math
|x\setminus J|\ge a. \qquad (7)
```

This costs at most $`2r^2`$ gates by the threshold recurrence. On a no input at weight at most $`a+g`$, either the test fails or the positive graph is a no at a weight between $w$ and $`w+g`$. The same signed domination proves rejection. A low yes copy with $`J\subseteq\bar x`$ retains all $a$ bits. Thus for the cost in (1), replacing $s$ by $`s+2r^2`$, the only expectation needed is

```math
\frac1B\sum_{i\notin x}|T(Y)\cap U_i|\le t/B .
```

This version also works when $t$ only bounds the sum in the numerator. In particular there is no payment for negative requests in a present data set either. The guard concerns the actual selected data bits. Applying it to the original weight would fail after deleting present bits. At $`h=0`$ it is dispensable if all inputs tested have weight at least $a$.

## Packing hidden positions in an arbitrary set

Let $`V\ge\max(128L,1024r)`$ as in [the certificate construction](placement.md), and put

```math
B=\left\lfloor M/(2^{22}r^2)\right\rfloor\ge1. \qquad (8)
```

There are two sufficient layouts. Either one center has $r$ disjoint sets of $B$ available leaves, or there are $r$ vertex-disjoint bipartite subgraphs of $E$ with $B$ edges each. In either case at most $`V/128`$ sites in total are needed for the data. Here is a deterministic packing proof.

If maximum degree $`\Delta\ge M/(16r)`$, take a star since $`rB\le\Delta/2^{18}`$. Use one common singleton right part consisting of its center. For input $i$ take the corresponding set of $B$ leaves as the ordinary vertices of the left part. Connect the waiver vertices to the center. The incidence of other sets of leaves places no additional condition on the chosen high link.

Otherwise sort the vertices by decreasing $E$-degree and deal cyclically to $`G=1024r`$ groups. Each group has at most $`\lceil V/G\rceil`$ members and degree sum at most $`\Delta+2M/G`$. Indeed every member after the first has degree at most the average in the preceding full round. After discarding at most $`2r`$ groups, the number of edges lost is at most

```math
2r\left(M/(16r)+2M/G\right)\lt M/2.
```

So there is a pair of remaining groups, possibly equal, containing at least $`M/(2G^2)`$ edges of one type, across those groups or internal to the one group. In the latter case some bipartition keeps at least half by averaging. Take $B$ of the resulting edges and discard their one or two groups. Repeat $r$ times. At most $`2r\lceil V/G\rceil\le V/256`$ vertices are used. Give the two sides of each selected bipartite graph separate parts. Fix every cross pair outside the designated $B$ positions between ordinary vertices of these two parts to **zero**.

In both cases add the certificate records, waivers and all other compatibility edges as in the original construction. All additional sites can be taken from the unused vertices. We only need membership in $E$ for the hidden positions. The site count including $L$ is at most $`V/64`$, so (4) still supplies the weight shift. The two layouts both give independent ORs on the $r$ sets for every simultaneous assignment to their positions.

## Applying the packing

For old length $`r=\binom v2`$ choose $`V=\lceil r^{2/(\alpha\delta)}\rceil`$. Then $`M^\delta/r^2\to\infty`$, hence $`2t\lt B`$ eventually. Use (7) and $`h=0`$ on the same blocks as in (5), at cost (5) with $`N^C+2r^2`$ in place of $`N^C`$. This argument also proves the transfer for any polynomially bounded choice of source lengths covering each sufficiently large $v$ for which the capacity, $`2t\lt B`$ and diverging width conditions hold. Infinitely many sparse lengths alone need not give that.

There is an equivalent probabilistic test for (6) up to changes of the positive constants. A single law $`\mu`$ on the physical edges has $`\max_e\mu(e)\le N^{-\beta}`$ for some $`\beta\gt0`$, and for each low yes there is a proof meeting $`\mu(T(Y))\le N^{-\gamma}`$ for some common $`\gamma\gt0`$. The uniform law on $E$ suffices in the forward direction. Conversely discard atoms below $`1/(2N)`$ and partition the rest into $`O(\log N)`$ dyadic bins. Choose one bin of mass $`\Omega(1/\log N)`$. Its cardinality $M$ is $`\Omega(N^\beta/\log N)`$. On this same bin for every proof selected above, $`|T(Y)\cap E|/M=O(N^{-\gamma}\log N)`$, which is at most $`M^{-\delta}`$ for a fixed small $`\delta\gt0`$. The law is only a test of a representation.

[NATIVE's earlier placement criterion](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md#what-if-only-some-lengths-work) requires a large set never read negatively by the circuit for its raw rule. Equation (6) allows the union of requests over the selected proofs to contain **every** edge of $E$. It even allows requests at all positions outside $E$ on which a negative is true. At the level of existence of *some* circuit on some growing band, the equivalence to positive bands still holds since a positive answer has $`t=0`$. A structural improvement for supplied answers does not establish their existence.
