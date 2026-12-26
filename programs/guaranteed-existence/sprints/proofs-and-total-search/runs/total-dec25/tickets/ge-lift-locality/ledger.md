# From local transcripts to the same fixed answers in every model

Use [the charged-input relation](tables.md). All logs are binary. A labelled term must have a single answer valid throughout its nonzero support. Communication is worst case with deterministic public local reports and fixed vertex labels as in [GKRS, Remark 9 and Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38). There is no cost for tracking public transcript bits or for either player's local computation. We separately bound how many bits **of the two inputs** each answer predicate needs.

## Upper certificate and lower bound on mass

Keep the original logical gates. In the first block graph $i$ goes from $N$ permanent sites and layer $i$ to two copies of layer $i+1$ sharing activity bits. Each integer prefix update $`s_j-s_{j-1}-e_j`$ uses the incident edge and two prefixes, from zero to the site's activity. With sign $+1$ on the left and $-1$ on the right, the telescoping sum of signed updates at graph $i$ is $`N+x_i-2x_{i+1}`$, where $`x_i`$ counts active sites. The endpoints have $N+1$ and $N$ active sites. Consequently the sum over graphs with multiplier $`2^i`$ is one, pointwise, for all table contents. Keep also every output of the additional injection and interval blocks from [the control](../ge-lift-allfields/balances.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469`.

Each failure leaf for a first-block gate yields one rectangle, its subcube, weighted by that gate's signed update times $`2^i`$. Its answer is the actual leaf name. The integer sum is one, since exactly one leaf is visited at every failed gate. In particular there are at most $`F'=F2^{3p}`$ names and as many terms, each of magnitude at most $`2^m`$ and described with at most $m+2$ coefficient bits. This one polynomial-size list gives $`\chi_K\le F'`$ for every field $K$, including fields chosen after the size. Failure is determined before any field reduction.

For the lower bound fix the good routing tables from (3). Restrict any hypothetical real labelled rank-one sum equal to the all-ones matrix to that submatrix. Each term is still rank at most one, its maximum absolute entry can only decrease, and dropping the transcript from its label gives a legal original label everywhere on its support. No such restriction or label change is made in the statement of the relation.

We spell out the import from [the spectral argument (6)–(10)](../ge-lift-sparse/compression.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce`. On the formal logical cube write $`\chi_T`$ for the Walsh sign indexed by $T$. Use the [grouped-failure moment bound](../ge-lift-allfields/moments.md) for the shared flags with $`\delta=2^{1-m}`$. The truncated Walsh test $`h=\sum_{|S|\le D}Q(\chi_S)\chi_S`$ has mean one on the restricted product because each such set has its original joint law. Multiplication by the logical indicator of the label preserves the test on the support of a term $M$. On the logical cube this product has no coefficients beyond $D+3$. Its coefficients at size $t$ have magnitude at most $`8N^{2(t+3)}`$ with an extra factor $`\delta`$ for $`t\le D-3`$.

On the physical submatrix any such sign has correlation at most $`2^{-kt/2}\|M\|_{\max}=N^{-20t}\|M\|_{\max}`$ with $M$. Indeed $`D+3\le N`$, and (5) allows separate averaging of the arbitrary row and column factors over the equal-size fibers of the tested words. Apply Cauchy–Schwarz to the resulting binary Index sign. Two unequal address strings leave an unpaired fair table sign, and equality has probability $`2^{-kt}`$. There are at most $`N^{5t}`$ supports. The resulting ratio is $`\rho=N^{-13}`$, giving absolute correlation against the entire test at most

```math
 8N^6\frac{\delta+\rho^{D-2}}{1-\rho}\|M\|_{\max}
 \le 48 N^6 2^{-m}\|M\|_{\max}.
\qquad (7)
```

Summing and expanding integer weights in signed copies gives, for real total maximum-entry mass $R$ minimized by infimum and minimum signed unit rectangle count $U_1$,

```math
 \frac{2^m}{48N^6}\le R\le U_1\le F'2^m .
\qquad (8)
```

For each vertex of any PPAD protocol run its report and both proposed neighbors' reports. The at most $`2^{3q}`$ transcript rectangles for local cost $q$ determine the vertex charge $`1[v=v_*]+\deg^-(v)-\deg^+(v)`$ under mutual proposals. A nonzero charge has a valid fixed label, including at the root. Each charge has magnitude at most two, and they sum to one pointwise. Thus for vertex set $W$,

```math
 2|W|2^{3q}\ge U_1,\qquad
 \log |W|+q\ge (m-\log(96N^6))/3.
\qquad (9)
```

A further public decoder adds its bit cost to the exponent of the list bound. One-sided selection of a leaf by splitting a side costs a factor at most $F'$. These do not permit a sublinear combined cost. For fixed labels the [cover argument](../ge-lift-sparse/costs.md) also transfers by restriction and forgetting transcripts. Every cover needs $`\Omega(N)`$ distinct labels since all patterns on at most $D-3$ logical bits occur and the logical moment bound forbids a cover on those bits. Thus each fixed-label upper protocol below costs at least $`\Omega(\log L)`$.

## Fixed-label graph conversion

A variable answer chosen from the transcript at a single logical vertex would leave the fixed-label model. The following replacement preserves the model. Use the [three complete upper graphs](../ge-lift-allfields/protocols.md) at the dense pin above. Their logical local reports inspect at most nine logical bits, thus cost at most $9p$ by (6). They have proper distinguished roots, true rather than inconsistent neighbors, and fixed logical labels. Every logical answer appears at an output whenever legal, via the extra triangles or the extra two vertices in the acyclic construction. Only these pointwise properties are used. The graphs work for each word produced by (3)–(5), even on bad routing tables.

Give the proper root a single vertex. For each other vertex $v$ make two vertices per feasible failure leaf of its logical label, tagged with that fixed leaf name. Every logical label has some feasible leaf, since it can fail on some local pattern and all these patterns occur on the hard restriction. Unused logical labels for vertices never required to report can be fixed to any attainable one.

Order the copies publicly. On a given input test the logical label at $v$ to obtain its unique failure leaf if valid, or select the first leaf as a default if invalid. Put the two copies of this selection first and last respectively, with every other copy in public order in between. Connect this order into a path. A copy knows its path neighbors from the local test and its public number.

* In the directed graphs, connect the last copy of the tail to the first copy of the head for every actual old edge. Use the single vertex at the root. Internal copies have both pointers. A missing predecessor or successor therefore occurs only at the corresponding end of a path. The selected tag is valid whenever the old vertex was required to answer. In particular, an old isolated sink has a new last copy with a predecessor and the correct answer. Propose self for a missing pointer. No spurious mutual edge arises because each nonroot path has at least two vertices and the root has an outgoing edge and no incoming edge.
* For SoML let $`J=2^{3p+1}+1`$, so all path sizes are less than $J$. At old level $`\ell`$, use level $`J\ell+J-1-i`$ for zero-based path position $i$, including position zero for the root. Internal edges decrease by one and each old edge decreases even between extreme positions. The level bit length increases by $`O(p)`$.
* For PPA use undirected paths. In increasing neighbor order attach the first old neighbor to the first end, and the second if present to the last. At the other vertex the end is determined by that vertex's order. The distinguished root retains degree one. Other degrees different from two occur precisely at unattached ends of deficient vertices. Both ends carry the selected leaf. No path edge duplicates an external edge, since the old graphs are simple and loop-free.

Each old report plus selection costs at most $12p$. For each path report these can be run at the old vertex and up to two neighbors, with public names computed from earlier replies. Thus $36p$ bits suffice. There are at most $`2^{3p+1}`$ copies per vertex, adding at most $3p+1$ bits to the logarithm of the size. At a given input every old reportable label is refined to its unique legal leaf. This also shows that **every** legal leaf occurs as an answer on that input. The construction gives no isolated default-labelled sink.

## Full cost

Let $`P=N(N+1)/2`$, $`w_0=12N(N+1)+N`$ and $`J_0=w_0+F+1`$. Before the path replacement, the three respective vertex bounds are

```math
 \begin{aligned}
 \text{PPAD}&\quad 6F2^{m-1}+1+3F,\\[0pt]
 \text{PPA}&\quad 9F+1,\\[0pt]
 \text{SoML}&\quad 2P((J_0+1)w_0+J_0(J_0+1)/2)+2F .
 \end{aligned}
```

So the two cheap graphs cost $`O_a(\log L)`$ and PPAD costs at most $`m+O_a(\log L)`$. The sizes above are for public graphs with local descriptions. No exponential graph is output in order to evaluate the relation. Given a vertex name one can enumerate its polynomially many leaf copies in polynomial time, and the underlying multiplicity wires are indexed by gate, layer and copy number.

Since $`L=\Theta_a(N^{1+1/a}r)`$ and $`r=\Theta_a(\log L)`$, solving for $m=Nr$ gives (1). For two equal input lengths take the largest $r$ whose longer side fits and ignore pads, using a constant legal answer below the first instance. This side has length between $L/2$ and $L$, with bounded successive ratios for each fixed $a$. Fixing ignored bits transfers the lower bounds. This proves the result for all lengths on an unrestricted binary product.
