# Two copies still require superlinear enlargement

**NATIVE · candidate for [native](../../../../../../OBLIGATIONS.md).** In the [earlier distributed family](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#support-tests-at-linear-blowup), take each physical edge independently negative with probability $`\rho=(\log_2 V)^{-2}`$. With probability tending to one, even allowing two positive occurrences of each old edge requires

```math
V=\Omega\bigl(v\sqrt{\ln v/\ln\ln v}\bigr). \qquad (1)
```

This holds for every assignment of the links and constants, simultaneously for all old orders $v$ tested at that $V$. The same order suffices in the worst case for the whole count class $`O(V^2/\log^2 V)`$ of negative supports, with **exactly two** copies and the full weight shift. In particular eligible density tending to one does not guarantee a linear enlargement. The proof uses the random family at the pinned revision. The earlier proof fixed no particular random seed. We impose an additional high-probability property on the same draws.

## Model and quantifiers

Use native HALF-CLIQUE (HC) as in the [benchmark](../../../../../../../negation-bounds.md). Write $`n=\binom v2`$, $`k=\lceil v/2\rceil`$ for old edge count and threshold, and $`N=\binom V2`$, $`K=\lceil V/2\rceil`$ for the larger graph. Put $`I_n=[\lceil n/3\rceil,\lfloor 2n/3\rfloor]\cap\mathbb Z`$. The negative support $R$ consists of all physical edges read negatively in a signed circuit, including those also read positively. Let $U$ be its complement. Only $U$ is eligible for variable data. Each old edge labels two distinct physical links carrying its bit. Each physical link has just one label or is constant zero or one. Every negative literal is thereby fixed consistently. Wires are chosen once for the interval.

A projection must preserve the **HC bit** throughout the old interval and land inside the source promise. With two copies every weight $x$ goes to $`c+2x`$ for a fixed count $c$ of ones, so $d$ consecutive weights span $`2d-1`$ source weights. Necessity below uses just two adjacent old weights in $I_n$ and even allows *at most* two occurrences. It makes no assumption on how a physical clique depends on the input.

The upper circuit consequence assumes ordinary size $`n^A`$ eventually as in the sprint and **additionally** one signed HC circuit of size at most $`N^B`$ per sufficiently large larger order of interest, with $A,B$ fixed. It agrees on all words of $`D(V)\to\infty`$ consecutive weights in $I_N$, without any other correctness guarantee. We count binary AND and OR and unary input NOTs in this DAG. Constants, wires, fan-out and depth are free. The final circuit must be exact everywhere. The support lower examples concern the projection rule itself. They make no claim that a small signed circuit with any such support exists.

## Pivotal tests varying many labels at once

Fix adjacent weights $`b-1,b\in I_n`$. Use $`m=\lfloor v/3\rfloor`$ old test vertices, each with a different partner outside the test set. For **every** subset $T$ of the test vertices, make a $k$-set $S$ by choosing the members of $T$, the partners of the remaining test vertices and $`k-m`$ fixed vertices outside all pairs. This fits because $`m+k\le v`$.

Put the clique on $S$ in the graph. Increase the weight to $b$ using only links from outsiders to a fixed choice of $`k-2`$ vertices of $S$, skipping **all** links between test vertices. At most $`|T|(m-|T|)\le m^2/4`$ potential additions are lost. There is enough room since eventually

```math
\binom k2\le n/3,\qquad
\binom k2+(v-k)(k-2)-m^2/4\ge 2n/3.
```

For the second inequality the limiting left coefficient of $`v^2`$ is $`3/8-1/36\gt1/3`$. Every outsider has degree at most $`k-2`$. Hence the unique $k$-clique is $S$, and deleting any interior edge makes the graph negative at the lower promised weight.

For each $T$ fix **any one** accepting physical $K$-clique $`W_T`$. It must contain both ends of at least one copy of each interior link or it survives the pivotal deletion. It can contain neither copy in full for any absent label. Thus for every test pair $e$,

```math
e\subseteq T\quad\Longleftrightarrow\quad
\text{some physical link labelled }e\text{ lies inside }W_T. \qquad (2)
```

The same $`W_T`$ has to satisfy every test pair simultaneously. A different choice for every pair separately would lose this implication.

## How many old vertices can a set of physical sites certify?

Choose $T$ uniformly from all $`2^m`$ possibilities. For each pair $e$, the left event in (2) has probability $`1/4`$. Fix one of its physical links $`\ell_e`$ whose two ends lie in $`W_T`$ with probability at least $`1/8`$. The links so chosen may **never** all be active together. Only their separate frequencies will be used.

For a set $Z$ of physical sites let $`F(Z)`$ be the union of old endpoints of those test labels with $`\ell_e\subseteq Z`$. Then

```math
|F(Z)|\le8|Z|\qquad\text{for every }Z. \qquad (3)
```

To see this, observe the pattern $`P=W_T\cap Z`$. The old vertices in $`F(P)`$ must all be in $T$ by (2). Thus at most $`2^{m-|F(P)|}`$ words give a specified pattern. Summing over at most $`2^{|Z|}`$ patterns,

```math
\mathbb E\,2^{|F(P)|}\le 2^{|Z|},\qquad
\mathbb E\,|F(P)|\le |Z|.
```

The second inequality follows by convexity, or the integer inequality $`(u+1)2^w\le w2^w+2^u`$ with $`u=|F(P)|`$, $`w=|Z|`$. Each vertex in $`F(Z)`$ has at least one designated incident link inside $Z$ and therefore belongs to $`F(P)`$ with probability at least $`1/8`$. Linearity of expectation proves (3). The bound counts **old vertices** and uses only the consistency of the physical clique pattern. No independence among links or across clique choices is required.

## From local information to small sets of sites

For each test vertex $i$ let $`H_i`$ be the simple graph of the designated links $`\ell_{\{i,j\}}`$ over other test vertices $j$. Set $`r=\lceil128V/m\rceil`$. Form $Z$ by taking the union of two independent samples of the sites, including each site independently with probability $`1/r`$ in each sample. By (3),

```math
\sum_i\Pr[Z\text{ induces an edge of }H_i]
=\mathbb E\,|F(Z)|\le 16V/r\le m/8.
```

At least $`m/2`$ test vertices have probability at most $`1/4`$. Keep these vertices. For each of them let $`C_i`$ be the sites of degree at least $r$ in $`H_i`$.

* We have $`|C_i|\lt r`$. Otherwise the first sample hits one with probability at least $`1-\mathrm e^{-1}`$. Given a hit, fix its first such site. The independent second sample hits its neighborhood with at least the same probability. The product exceeds $`1/4`$.
* A matching of $`r^2`$ edges in $`H_i`$ would have one edge entirely in the first sample with probability at least $`1-\mathrm e^{-1}`$. Thus the matching number is smaller. Outside $`C_i`$ both ends of each edge have degree less than $r$. The endpoints of a maximal matching in this remaining graph cover its edges, so fewer than $`2r^3`$ links avoid $`C_i`$.

The sets $`C_i`$ can overlap. Put $`L=\lceil V^{1/4}\rceil`$. Their total cardinality is at most $`mr\le129V`$, using $`v\le V`$ from the distinct links. Erase from all sets any physical site occurring more than $L$ times, leaving sets $`B_i`$. At most $`129V/L`$ sites were erased. Each erased site meets fewer than $V$ designated links in total.

For all but at most

```math
2mr^3+129V^2/L+129VL \qquad (4)
```

pairs of retained labels $i,j$, the designated link witnesses an edge of $U$ between $`B_i`$ and $`B_j`$. The first term covers links missing one of the corresponding high-degree sets. The second pays for erased sites. If a remaining link meets both sets but does so at the same endpoint, the two sets intersect. The number of intersecting pairs is at most the sum of the binomial coefficients of the site loads taken two at a time, bounded by the last term. This proves the necessary condition for **arbitrary** placements of the two copies.

## Missing adjacencies in the distributed example

Independently remove each physical pair with probability $`\rho=(\log_2 V)^{-2}`$ to form $U$, as in [the earlier test](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md#dense-eligible-graphs-and-a-sparse-negative-support). The same argument below works for any fixed $`0\lt\rho\lt1`$. We show that with probability tending to one, (4) is impossible whenever

```math
\frac Vv\le\frac1{4096}\sqrt{\frac{\ln V}{\ln(1/\rho)}}. \qquad (5)
```

Indeed $`m\ge v/4`$ eventually, so $`r\le513V/v\le\frac14\sqrt{\ln V/\ln(1/\rho)}`$. Thus $`r=O(\sqrt{\ln V})`$, the number $Q$ of pairs among the retained labels is $`\Omega(V^2/\ln V)`$ and (4) is $`O(V^{7/4})`$.

Fix a list of the proposed sets $`B_i`$. For each pair the chance of no eligible edge between the two sets is at least $`\rho^{r^2}\ge V^{-1/16}`$, even if they intersect or are empty. The events can be dependent. Each tests at most $`r^2`$ physical pairs, and each physical pair occurs in at most $`L^2`$ tests because its two endpoints have load at most $L$ each. Join tests sharing a physical pair. Greedy coloring of this conflict graph partitions the tests into at most

```math
J=1+r^2L^2=O(V^{1/2}\ln V)
```

classes with independent tests inside each class. The coloring is fixed from the list alone. At least half of all tests are in classes of size at least $`Q/(2J)`$. In such a class of size $u$, the count $Z'$ of missing adjacencies has mean $`\mu\ge uV^{-1/16}=\Omega(V^{23/16}/(\ln V)^2)`$. Independence and Markov applied to $`\exp(-Z')`$ give

```math
\Pr[Z'\le\mu/2]\le
\exp\bigl(-(1/2-\mathrm e^{-1})\mu\bigr).
```

There are at most $`\exp(O(V\ln V))`$ lists, including choices of retained labels and $v$. For example, describe the label subset and at most $`129V`$ label-site incidences. A union bound over lists and their large classes therefore works. Simultaneously every such list misses at least $`QV^{-1/16}/4=\Omega(V^{31/16}/\ln V)`$ adjacencies. This exceeds (4). There was no need to enumerate all assignments of physical links to inputs or all possible witness functions.

The negative degree is at most $`\lceil4V\rho\rceil`$ with probability tending to one, by the binomial upper tail $`V(\mathrm e/4)^{\lceil4V\rho\rceil}`$ for exceeding the bound somewhere. We can fix a realization at each large $V$ meeting both conclusions and the earlier high-probability tests. If desired this is a defined family by taking the first such labelled realization in a fixed order. Since $`V\ge v`$ and the factor in (5) is eventually increasing, failure of (5) implies (1). For constant removal probability we similarly obtain $`\Omega(v\sqrt{\ln v})`$. This argument concerns a simultaneous choice of a family, with no assertion that just the previously stated one-use conclusion implies the new one for every realization.

## Matching upper bounds with both copies live

For any fixed $`C_0\gt0`$ suppose $`|E(R)|\le C_0 V^2/(\ln V)^2`$. Choose $V$ at a sufficiently large constant times $`v\sqrt{\ln v/\ln\ln v}`$, rounding up. We also give the positive-density variant $`|E(U)|\ge c_0 V^2`$, $`0\lt c_0\lt1/2`$, at order $`v\sqrt{\ln v}`$. The lower example for this variant uses any fixed $`\rho\lt1-2c_0`$ with $`\rho\gt0`$, since the count condition then holds with probability tending to one by the binomial variance.

The [group construction](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md#dense-eligible-graphs-and-a-sparse-negative-support) works with twice as many colors. For clarity, choose disjoint sides $A,B$ both of order $V$ so every site of $B$ misses at most a fraction $f$ of $A$.

* In the sparse negative case split evenly and discard right sites missing more than $`8 C_0 V/(\ln V)^2`$ left neighbors. At most $`V/8`$ are discarded. Use $`f=24C_0/(\ln V)^2`$.
* In the positive-density case split with at least $`c_0 V^2/2`$ eligible crossing links by averaging. Retain right sites with at least $`c_0 V/4`$ left neighbors. At least $`c_0 V^2/4`$ links remain. Use $`f=1-c_0/4`$.

Let $`u=\lceil\sqrt{8\ln V/\ln(1/f)}\rceil`$. Choose $`4v`$ disjoint uniform groups of $u$ left sites by permutation. Each misses an expected fraction at most $`f^u`$ of $B$, so by averaging we can keep $`2v`$ groups each missing at most $`f^{u/2}`$. Uniform disjoint groups of the same size on the right, $`2v`$ of them, then miss any designated left group with probability at most $`f^{u^2/2}\le V^{-4}`$ per pair. Fix a choice with all group pairs adjacent. These choices fit for a sufficiently large fixed enlargement constant since $u$ has order at most the respective square root factor.

Index the groups on **each** side by a copy index in $`\{1,2\}`$ and an old vertex. For each $`i\lt j`$ take a link from the left group of $i$ to the right group of $j$ in each copy. These are $`2n`$ distinct eligible links. Every used site is assigned one old vertex, shared by all its incident labels. At most $`h=4uv`$ sites are used. The enlarged order may be taken to satisfy $`V\ge64(37v+3h)`$.

### Native threshold, shift and selector

Use the [membership records and padding](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#realizing-any-placement-that-passes) with a separate part for each site. Here are the details of the two-copy specialization.

1. Enforce a choice of exactly $k$ old vertices by binary addition of membership bits. Pad to a power of two $`P\lt2v`$ by zeros. Give each bit a part listing its possible values. Add up the tree by one part per full adder listing at most eight consistent records. At level $i$ use $`iP/2^i`$ adders with initial carry zero and top output the last carry. Prescribe the root bits by one singleton record. There are fewer than $`2P`$ adders and at most $`37v`$ vertices. Distinct parts have constant links for agreement on all shared named bits. Within each part all links are absent.
2. A site colored $i$ has its actual vertex requiring membership of $i$, plus a dummy requiring nonmembership. Between actual sites of a data link use its positive bit. Each such link joins two different colors. A transversal must test **both** copies exactly for each pair inside the chosen set. Thus the old clique bit is preserved. This uses at most $`2h`$ further vertices.
3. Let $p$ count parts and $z$ excess vertices over parts, so $`p,z\le V/64`$. Add $`K-p`$ completely joined singleton parts. The remaining $`V-K-z`$ vertices are independent spares, each with optional links to one representative in each part except two new singleton parts. A $K$-clique cannot include a spare and must be a transversal. With $`F=(V-K-z)(K-2)`$ adjustable constants and $b_0$ fixed ones before adjustment, we have

```math
\binom{K-p}{2}\le b_0,\qquad
b_0+2n\le\binom{K+z}{2}\le N/3,\qquad b_0+F\ge2N/3 .
```

All data links lie among nonspares. For both parities $`K+z\le13V/25`$ and $`K-p-1,V-K-z,K-2\ge12V/25`$ at large $V$. If the source band starts at $w$ and the old block at $a$, tie exactly $`w-2a-b_0`$ optional links high. The inequalities put this in $`[0,F]`$ for every $`0\le a\le n`$. The weight becomes $`w+2(x-a)`$ at old weight $x$. Negative edges may be tied high or low, with both signed polarities consistent. This accounts for every position and adds no gates.

For every sufficiently large $v$ use one source at this $`V(v)`$, with $`D=D(V(v))\to\infty`$. Put

```math
d=\lfloor(D+1)/2\rfloor,\qquad
M=\lceil n/d\rceil,\qquad q=\lceil\log_2 M\rceil .
```

Partition all positive weights into $M$ blocks of length $d$, shortening the last. The same projection works for arbitrary blocks after changing the offset. Each differently wired copy of the signed source now gives a positive interval answer. The [ordered selector](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#charging-every-output-and-selector) gives one exact output with $q$ NOTs and size at most

```math
MN^B+2n^2+4(2^q-1)+q+2M+1. \qquad (6)
```

Indeed positive prefix thresholds cost at most two binary gates per table entry. In a balanced ordered tree pad empty leaves at start weight $`n+1`$. At each depth OR together each node's active flag AND the threshold for its right half. This is the unique active decision. Invert once and use the two polarities with each flag for child activity. This costs four binary gates per internal node and one NOT per depth. Mask answers by leaf flags, OR and mask zero by the first threshold. Use zero off triangular lengths and handle finitely many initial orders separately. In (1)'s matching construction $`N=O(n\ln n/\ln\ln n)`$. Even the positive-density version has $`N=O(n\ln n)`$, so (6) is polynomial at one degree and conditionally saves $`\log_2\min(n,d)-O(1)`$ NOTs. The extra signed-band premise remains open under ordinary size alone.

## Which changes to the rule are covered?

For a fixed bound $a$ on the number of copies, each test pair has a designated link of mass at least $`1/(4a)`$. Replace 8 in (3) by $`4a`$ and use $`r=\lceil64a V/m\rceil`$. The rest of the lower argument goes through with constants depending on $a$. In particular the two-copy conclusion includes a mixture of single and double uses.

There is also a consequence if only the **width** is specified and the old central interval has $`2\le d\le v`$. Allow arbitrary raw multiplicities, fixing all other edges to constants. There are at most $`d-2`$ old labels with at least three copies. Otherwise take a chain between the two extreme old weights adding $`d-1`$ such labels. Its weight rise is at least $`3(d-1)`$, too large. Omit those exceptional test pairs in (2)–(3), keeping all words and using only the remaining pairs to define the graphs. This adds at most $v$ exceptions to (4), which leaves the contradiction unchanged. No such argument here handles general positive preprocessing or arbitrary circuit redesign.

## Verification and comparisons

[Patterns.lean](Patterns.lean) proves `pivotal` for the abstract clique witness, `frequent` for two covering events, `exponential_bound` for pattern fibers, `mean_bound` by the integer inequality and `local_bound` for the last double count in (3). Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` across the five results. The graph interpretation, sampling, asymptotic and circuit arguments are hand proofs. [patterns.py](patterns.py) checks 23,040 pivotal deletions and 16,384 combinations of site sets and choices of frequent links, using two full copies switched by parity. It also checks 78,984 padding bounds through $`v=10{,}000`$ and 183,040 interval weights. These are finite internal checks. From this directory with `mathlib_project` pointing to a built project at that pin use

```sh
python3 -B patterns.py
file="$PWD/Patterns.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

* [The original one-use argument](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#the-incidence-test) uses a single site per endpoint per placed link. [Its distributed example](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md#dense-eligible-graphs-and-a-sparse-negative-support) needs only disjoint color classes. Compare [Fountoulakis, Kühn and Osthus v1, Section 2](https://arxiv.org/pdf/0705.0325v1#page=4) ([journal](https://doi.org/10.1002/rsa.20215)) on disjoint branch sets. Here missing adjacencies are tested for overlapping site sets after a load bound, allowing substantially more exceptions.
* In [Garg and Radhakrishnan v1, Definition 1](https://arxiv.org/pdf/1612.09388v1#page=2) ([STACS 2017](https://doi.org/10.4230/LIPIcs.STACS.2017.38)) a static set is represented by bits and membership is tested at fixed locations per query. Compare [Baig et al. v1, Section 1](https://arxiv.org/pdf/2610.19706v1#page=1) on majority queries. Our queries in (2) are **pair containment** on unrestricted membership words, by an OR of two products with a prescribed graph of allowable products. These papers supply model comparisons only.
* [Kardeş v1, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) uses a compatibility graph with repeated variables. The upper construction above specializes the [parent records](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#realizing-any-placement-that-passes) to exact multiplicity two. The lower proof needs no circuit lower bound.

The local program, history and public indexes were searched for repeated clique projections, pivotal edges, membership probes and coloring. The historical vectors were stale. The academic snapshot uses CS references and citations with citing years from 2020 as of 2026-11-10, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Lookups covered the preprint and published identifiers of the minor and probe comparisons. The STACS DOI and the Kardeş preprint lacked a resolved local CS citation record. Comparisons are to the linked preprint versions. Edition differences, priority and independent review remain open.
