# Fixed observations with one Boolean output per oracle gate

Keep the exact $`s=n^2`$ paid De Morgan **inner** decision slice of [the main proof](pinning.md). Allow an arbitrary fixed Boolean language at the outer gates, with one charge per answer bit. Pinning one such gate replaces that answer at all uses. Count oracle gates, maximum arity, nested queries on any path and input pin occurrences separately. The construction below addresses fixed observations. It does not use the earlier proposal about a quantitative adaptive lower bound with oracle gates.

**Result.** There is an unconditional oracle implementation in which every single pin changes the decision and the minimum fixed width is $N$. Write
```math
a=2^{\lfloor\log_2 s\rfloor},\qquad b=a^3,\qquad w=\Theta(s\log s).
```
After pruning the counts are
```math
\Theta(Nw/b)\text{ queries},\qquad
\Theta(b)\text{ maximal arity},\qquad
\Theta(n/\log s)\text{ oracle depth},\qquad
\Theta(Nw)\text{ pins}. \qquad (5)
```
There are also at most two ordinary constant gates. These are the asymptotic orders of the **short** [packed comparison of ORACLE](https://github.com/amcnamara/research-complexity/blob/5d54a8a140d5f40e424f7547664c03a3d246dfdb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/comparison.md#two-trees-for-the-same-decision). Constants and the outer oracle language may change.

## Guarding an exact decision tree

The packed circuit reads $`M=N/b`$ bottom blocks of $b$ raw bits, using consecutive addresses, and combines at most $a$ adjacent children per join. A nonroot node reports failure or a canonical size-bounded description agreeing with its whole subcube. Rank the ordered descriptions among the gate lists used to bound the catalog, with space for a validity bit, giving width $w$. Each bit is a separate query with a fixed header identifying the subcube and requested bit. A join can recover the child labels from valid descriptions and ask for the canonical description on their union. Child failure forces failure. The root asks only for validity. This defines a fixed language with no cost assumption on its internal computation. The original number of calls is $`O(Mw)`$ since each level shrinks geometrically. Every data list has length at most $`\max(b,aw)=O(b)`$, and headers use $`O(n+\log w)`$ pins.

Use $t=1$ and make the partition $`L,H`$ of the first proof a union of whole bottom blocks on each side. This is possible since
```math
2^M\gt 2+2|Y|\sum_{j=0}^2\binom Nj .
```
There are $`2^M`$ block indicators. Exclude the two trivial subsets and every indicator or complement within distance two of a positive. Each nonempty side has size at least $b$.

Use two distinct query trees on the raw words, both recognizing weight at most one. Each has the following form.

1. Group consecutive leaves in a tree with branching at most $b$, using full levels and a last root of arity between 2 and $b$. Every internal node except the root computes the OR of its child activities, raw bits at leaves. At **every** internal node a separate query detects at least two active children.
2. Aggregate those collision answers by OR queries of fan-in at most $b$ and negate once. Use a balanced tree without unary OR gates.

The two trees use identical groupings. If the activity tree has $J$ internal nodes then $`J=O(N/b)`$ by geometric summation, since $b$ and $N$ are powers of two. With $I$ ORs aggregating collisions the count per copy is $`(J-1)+J+I+1=2J+I`$ with $`I\le J-1`$. Both parts have height $`O(1+\log_b N)`$. Sibling witnesses work at every arity. Pinning an activity low loses a collision between one leaf below it and one in a sibling. Pinning it high creates a collision with just the sibling leaf. A collision query can be made the sole positive one by choosing leaves in two children. This also tests each aggregation OR against zero. On the zero word every such query can be tested against one. The final NOT has witnesses of weights zero and two.

A bottom query now receives the one guard bit of its side. When that bit is one the query returns the original answer on the **all-ones block**. Otherwise it uses the actual data. This implements the formal masking inside each answer, with no physical per-coordinate mask gates. A constant-size tag distinguishes OR, at least two, NOT, guarded bottom and join queries in a single fixed language. All header, tag and guard pins count on every call. The entire downstream circuit is a function of the formal vector of transformed inputs, also after pinning any of its answer bits. All upper estimates in (5) follow, using $`bMw=Nw`$.

The same [normal image argument](pinning.md#all-single-pins-including-after-pruning) applies. The guard-zero data range over every table of weight at least two, including both rejected hybrids for each fault witness. Thus neither guard can incur a harmless first pin. Pin any harmless downstream bits to termination. On zero and units the bottom and later answers still see identical transformed data. Every other varying label is a subtree or a raw singleton. The same laminar argument gives fixed width $N$. The guards are global. They do not supply exterior-only ports for the bottom blocks.

## Why the orders survive pruning

The guard trees still require maximal arity at least $b$ and a path of length at least $`\lceil\log_b N\rceil`$ to the output. An unused guard gate would admit a harmless pin. For the other two lower estimates, one can count surviving **physical bottom queries** directly.

Write $`K=\log_2|Y|`$. On each block consider the same set $U$ of all words of length $b$ and weight $`j=\lfloor s/16\rfloor`$. For sufficiently large $n$ we have $`j\ge2`$ and
```math
\log_2|U|=\log_2\binom bj\ge j\log_2(b/j)=\Omega(s\log s).
```

Every $`u\in U`$ repeated identically at all $M$ blocks is accepted. Its witness ignores all prefix bits and uses only the last $`\log_2 b\le6\log_2 n`$ bits. Divide those into at most seven pieces of width at most $`\lfloor\log_2 n\rfloor`$. The shared indicator construction costs at most $`28n+7j\le s`$ for large $n$. This is the suffix version of the [sparse equality calculation](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/ports.md#tolerance-of-several-ports).

On the whole product $`U^M`$ both guards are zero. Let $`d_i`$ be the number of surviving bottom bit queries at block $i$. Their answers now depend only on that block. Fix $`u\in U`$. Call a block ambiguous for $u$ when some other word of $U$ gives the same surviving local answers there. If there are $k$ such blocks, choose one alternative per block. Independently substitute or omit each alternative starting from the repeated $u$. All $`2^k`$ outcomes keep every bottom answer and guard unchanged and hence are accepted. Thus $`k\le K`$. This argument uses the absence of raw bypasses above the guarded bottom queries.

Summing ambiguous incidences over $U$ gives at most $`K|U|`$. A block with $`d_i\lt\log_2|U|-1`$ has at most $`2^{d_i}\lt|U|/2`$ words with singleton fibers in $U$. There are at most $`2K`$ such blocks. Consequently
```math
\sum_i d_i\ge(M-2K)(\log_2|U|-1)=\Omega(Mw).
```

Each surviving bottom call retains all $b$ original data pins. Pruning here replaces whole answers by constants and preserves the other gates and their data lists. This proves the pin lower estimate in (5) for this implementation. It counts separate calls to the same language separately, without charging repeated uses of a single answer.

## The precise binary step

Backward expansion for added gates of arities $`r_g`$ gives
```math
N\le D+\sum_g\max(0,r_g-1).
```
A new binary gate increases the number of needed old signals by at most one. The unit-price conclusion actually fails for oracle postprocessing on the very same decision DAG. Use the raw taps and add just the original bottom queries, each with its guard pin hardwired to zero. These are legal calls to the same tagged language. On every accepted table every block is live and its unguarded description determines the entire restriction. The resulting fixed output vector recovers the table with $`R=D=Mw=o(N)`$ using the two available constants. If either constant must be supplied anew add at most two gates. Thus $`D+R=o(N)`$ is possible with polynomial arity even though the old wires alone require $N$ observations. The fixed-width obstruction itself survives. Neither the ordinary pinning assumption nor this observation inequality at the matched oracle budget suffices for the unrestricted decision lower bound.
