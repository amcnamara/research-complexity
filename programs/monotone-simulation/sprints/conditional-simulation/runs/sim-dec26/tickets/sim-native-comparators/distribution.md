# Distributed forbidden links and one comparison layer

**Claim.** Keep the [one-layer model](exchange.md#one-layer-two-copies) and require exact native HALF-CLIQUE on even **one** old central weight. For each fixed $`C_0\gt0`$ the worst-case required order over $`|R|\le C_0V^2/(\ln V)^2`$ is

```math
V=\Theta\!\left(v\sqrt{\ln v/\ln\ln v}\right). \qquad (3)
```

This is for the best matching, allowing comparisons between copies of the same label. Necessity allows arbitrary partial matchings, all placements, constants and clique choices. The upper bound works throughout the old range with separate offsets per block. If a perfect matching must use **distinct** labels in every comparison, [the exchange argument](exchange.md#when-both-copies-meet-other-labels) instead gives impossibility on two adjacent central weights, and the best order for one central weight is quadratic by [the star construction](exchange.md#sharpness-for-one-weight).

These are structural statements about the support. The [circuit consequence](#conditional-circuit-budget) needs an additional signed-band hypothesis.

## A pattern can certify two labels at once

Consider the lower bound. If some label has two mixed comparisons, [inequality (1)](exchange.md#a-single-layer-still-has-a-cost) already gives a larger lower bound. Otherwise each label has at most one. Use the [lists on raw outputs and ANDs](exchange.md#what-a-remaining-link-must-certify). A single physical link can list two old pairs. The earlier [pattern proof](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#pivotal-tests-varying-many-labels-at-once) treated two raw copies on adjacent weights, with a [single-weight extension](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/result.md#one-central-weight-suffices-for-the-obstruction) by exchanging for a spare filler. Here an absent partner can determine which edge we must add. We give the argument with the changed multiplicities and same-weight test.

Fix $`b\in I_n`$ and a set of $`m=\lfloor v/3\rfloor`$ test vertices. For every subset $T$ of these, extend $T$ to a $k$-set $S$ using only nontest vertices. Plant the clique on $S$. Fill to weight $b$ using edges from outsiders into a fixed $`k-3`$ members of $S$, skipping all test-test pairs. The pool suffices since eventually

```math
\binom k2\le n/3,\quad
\binom k2+(v-k)(k-3)-m^2/4\ge2n/3.
```

Indeed at most $`|T|(m-|T|)\le m^2/4`$ choices are skipped and $`3/8-1/36\gt1/3`$. Every outsider has degree at most $`k-3`$. By the exchange test, any one accepting physical clique $`W_T`$ satisfies simultaneously for all test pairs $e$

```math
e\subseteq T\quad\Longleftrightarrow\quad
\text{some link listing }e\text{ is inside }W_T. \qquad (4)
```

The forward direction uses deletion of $e$ and addition of a suitable missing label. The reverse uses that a high listed link certifies every label on its list.

Take $T$ uniform. Fix for each $e$ one listed link $`\ell_e`$ with activation probability at least $`1/8`$ since $e$ is internal with probability $`1/4`$ and has two occurrences. Distinct $e$ may designate the same link. Two disjoint test pairs cannot do so since their joint probability is $`1/16`$, but pairs sharing an endpoint can attain $`1/8`$.

Let $`F(Z)`$ collect all old endpoints of test pairs whose designated links lie in a physical site set $Z$. Write $`P=W_T\cap Z`$. Each pattern certifies $`F(P)\subseteq T`$, so its probability is at most $`2^{-|F(P)|}`$. Consequently

```math
\mathbb E\,2^{|F(P)|}\le 2^{|Z|},\qquad
|F(Z)|/8\le \mathbb E\,|F(P)|\le |Z|. \qquad (5)
```

For the left inequality in the second bound, each endpoint has a designated link there of probability at least $`1/8`$. The right inequality is convexity. This count uses only marginal frequencies.

## From site sets to missing adjacencies

For each old test vertex $i$, take the simple graph $`H_i`$ of its designated incident links, dropping duplicates. Set $`r=\lceil128V/m\rceil`$. Sample $Z$ as the union of two independent subsets of physical vertices, each including every vertex independently with probability $`1/r`$. By (5) the sum over $i$ of probabilities of inducing an edge of $`H_i`$ is at most $`16V/r\le m/8`$. Keep at least $`m/2`$ vertices with probability at most $`1/4`$ each.

For a kept vertex let $`C_i`$ consist of the sites of degree at least $r$ in $`H_i`$. Then $`|C_i|\lt r`$, since otherwise hitting such a site in the first sample and some neighbor in the second has probability at least $`(1-\mathrm e^{-1})^2\gt1/4`$. A matching of size $`r^2`$ is also impossible, since even the first sample would contain a full edge with probability at least $`1-\mathrm e^{-1}`$. Outside $`C_i`$ a maximal matching therefore covers the remaining edges by fewer than $`2r^2`$ endpoints of degree below $r$. Fewer than $`2r^3`$ distinct links miss $`C_i`$.

There are at most $`mr\le129V`$ total site memberships, using $`v\le V`$. Remove from all sets each site belonging to more than $`L=\lceil V^{1/4}\rceil`$ sets, obtaining $`B_i`$. Except for at most

```math
4mr^3+258V^2/L+129VL \qquad (6)
```

pairs of kept vertices, there must be an eligible link between the corresponding $`B_i,B_j`$. The first two terms double the [previous count](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#from-local-information-to-small-sets-of-sites). Each exceptional link can serve two pairs, and each of at most $`129V/L`$ removed sites meets fewer than $V$ links. A link meeting both remaining sets at one endpoint requires the sets to intersect. Summing binomial coefficients of remaining site loads taken two at a time bounds these intersecting pairs by the last term.

### A support obstructing every small enlargement

Take independent forbidden pairs with probability $`\rho=c_1(\log_2 V)^{-2}`$ for a fixed $`0\lt c_1\le1`$. The choice $`c_1=1`$ is the [original distributed example](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#missing-adjacencies-in-the-distributed-example). For any given $`C_0`$, take $`c_1`$ small enough that $`2c_1(\ln2)^2\lt C_0`$. With probability tending to one all forbidden degrees are at most $`\lceil4V\rho\rceil`$ by the binomial union bound $`V(\mathrm e/4)^{\lceil4V\rho\rceil}`$, so the count constraint holds.

Suppose

```math
V/v\le \frac1{4096}\sqrt{\frac{\ln V}{\ln(1/\rho)}}.
```

At large orders $`m\ge v/4`$, so $`r\le513V/v\le\frac14\sqrt{\ln V/\ln(1/\rho)}`$. Among the kept vertices there are $`Q=\Omega(V^2/\ln V)`$ pairs and (6) is $`O(V^{7/4})`$. Fix the entire list of sets. For each pair of sets, no eligible edge joins them with probability at least $`\rho^{r^2}\ge V^{-1/16}`$. The test uses at most $`r^2`$ physical pairs. Each physical pair occurs in at most $`L^2`$ tests by the endpoint loads. Greedily color tests sharing a physical pair differently. This uses at most $`J=1+r^2L^2=O(V^{1/2}\ln V)`$ classes, each with independent tests.

At least half the tests belong to classes of size at least $`Q/(2J)`$. In each such class the count $X$ of missing adjacencies has mean $`\mu=\Omega(V^{23/16}/(\ln V)^2)`$. Applying Markov to $`\exp(-X)`$ and multiplying the independent expectations gives

```math
\Pr[X\le\mu/2]\le \exp(-(1/2-\mathrm e^{-1})\mu).
```

There are at most $`\exp(O(V\ln V))`$ lists, including the choices of $v$, kept labels and at most $`129V`$ incidences. A union bound works simultaneously over them and their large classes. Every list misses at least $`QV^{-1/16}/4=\Omega(V^{31/16}/\ln V)`$ adjacencies with high probability, contradicting (6). Fix one such support at each large $V$. This excludes the displayed range simultaneously for all old orders and central weights, even if the wiring is chosen after seeing the support. Since $`\ln V/\ln(1/\rho)`$ is eventually increasing, the lower half of (3) follows.

## A small vertex cover still costs nearly the old order

For any vertex cover of size $s$ of the data links, let $h$ count all data sites as before. The [previous cover bound](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/cover.md) still holds, now on **one** central weight and allowing one comparison layer.

```math
h=o(v^2)\quad\Longrightarrow\quad
s\ge v-O\bigl(vz\log(2/z)\bigr)=v-o(v),\qquad
z=(h/v^2)^{1/16}. \qquad (7)
```

Indeed (1) again excludes a label with two mixed comparisons. There are exactly $`2n`$ **list entries** across all data links, including two for each mixed AND and zero for each mixed OR. Each is a label occurrence with a pair of physical endpoints and a pair of old endpoints. The entry is active when both physical sites are in the chosen clique. Two entries can have the very same activation bits.

For each old $k$-set $S$ take all internal pairs and sample fillers uniformly without replacement to reach $b$ from the $`(v-k)(k-3)`$ possible additions used in the exchange test, with no test vertices excluded. The sampled fraction is eventually at most $`9/10`$ since its limiting upper bound is $`5/6`$. Each of $`2^h`$ site patterns fixes the list of induced entries. If at least $`8h`$ distinct labels in that list are exterior to $S$, all of them are present with probability at most $`(9/10)^{8h}`$. The union bound is less than one. Choose a filler avoiding all those events and a physical clique for each $S$. Each internal label has an active entry and fewer than $`16h`$ active entries are exterior, counting both occurrences of a label. Call the exterior entries errors.

For clarity, the [conditional count](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/cover.md#a-conditional-count-of-extra-site-bits) applies as follows. Take $S$ uniform, partition first by the $s$ cover bits and within each cell let $`p_i=\Pr[i\in S]`$. Call $i$ uncertain for $`p_i\le1-\varepsilon`$, where $`\varepsilon=z^2`$, and put $`r=\lceil z^{-7}\rceil`$. For an outside site with activity bit $Y$, inspect the entries to currently active cover sites. Split on $Y$ if $`u=\Pr[Y=1]\ge\varepsilon`$ and at least $r$ distinct uncertain endpoints on these entries have $`\Pr[Y=1,i\notin S]\le\varepsilon^2/2`$. Choose the first eligible site in fixed order. Each such endpoint has conditional membership at least $`1-\varepsilon/2`$ in the one cell. By conditional variance the expected gain in $`\sum_i p_i^2`$ is at least $`r\varepsilon^3/4`$ per split. The sum is bounded by $v$, so the expected number of extra transcript bits is at most $`4v/(r\varepsilon^3)\le4vz`$.

In each terminal cell, for its uncertain set $D$,

```math
\mathbb E\binom{|S\cap D|}{2}
\le 2n\varepsilon + 32h/\varepsilon^2 + 2(h-s)\binom r2
=O(v^2z^2).
```

Each counted pair has an active entry. Outside sites with $`u\lt\varepsilon`$ contribute at most the first term by total entries. Entries with error probability greater than $`\varepsilon^2/2`$ cost at most the second by the error bound, including those inside the active cover with uncertain endpoints. Every other contributing outside site has fewer than $r$ qualifying distinct endpoints, and each old pair has at most two entries. This gives the third term even with shared links.

Thus the complement of $D$ predicts $S$ with $`O(vz)`$ expected disagreements by the second moment bound and at most $`v\varepsilon`$ expected false positives. At least half of all sets have total extra bits and disagreements $`O(vz)`$ by Markov. Count transcripts and binary Hamming balls around their predictions to obtain $`\binom vk/2\le2^{s+O(vz\log(2/z))}`$, proving (7) since $`\binom vk\ge 2^v/(v+1)`$ and $`h\ge v`$. For bipartite eligible supports with subquadratic larger side, the other side therefore needs size $`v-o(v)`$ or more. The [two-copy placement on two sides of size equal to the old order](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/cover.md#complete-bipartite-supports) remains available with self-comparisons and padding space.

## Matching upper bound

Choose $`V=\lceil C v\sqrt{\ln v/\ln\ln v}\rceil`$ with a sufficiently large fixed $C$. Self-comparisons give two copies and allow the [construction testing both copies](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#matching-upper-bounds-with-both-copies-live). More generally fix **any** partial matching in which every label has a raw output, counting self-comparisons as raw. The following variant gives the same order for the whole class. It does not require both outputs to participate in the clique test.

1. Reserve $`2v`$ physical vertices as a separate group. At this scale $`|R|=O(V^2/(\ln V)^2)=o(v^2)`$, so even an arbitrary such group contains at least $n$ eligible links eventually. Place one designated raw output per old pair outside the group as described below. Place all $n$ remaining outputs inside the group on distinct eligible links, including both outputs of every mixed comparison. Set all links leaving the group low. Its internal links count toward weight, and $`2v\lt K`$.
2. Split the remaining vertices evenly into left and right sides. Discard from consideration right sites missing more than $`8C_0 V/(\ln V)^2`$ left neighbors. At most $`V/8`$ are discarded. Both sides have order proportional to $V$ and every kept right site misses at most a fraction $`f=24C_0/(\ln V)^2`$ of the left, which has size at least $`V/3`$ eventually.
3. Put $`u=\lceil\sqrt{8\ln V/\ln(1/f)}\rceil`$. Select $`2v`$ disjoint uniform groups of $u$ left sites by permutation. Each has expected fraction at most $`f^u`$ of kept right sites with no neighbor in the group. By Markov and averaging, for some selection at least $v$ groups have this fraction at most $`f^{u/2}`$. Keep $v$ of them. A uniform disjoint selection of $v$ groups of $u$ kept right sites now misses adjacency for a given group pair with probability at most $`f^{u^2/2}\le V^{-4}`$. Fix a choice with all group pairs adjacent. The groups fit since $`u=O(\sqrt{\ln v/\ln\ln v})`$ with absolute asymptotic leading coefficient independent of fixed $C$.
4. Color one group on each side by each old vertex. For $`i\lt j`$ place the designated raw output on a link from left group $i$ to right group $j$. These links are distinct and use at most $`2uv`$ sites. As in the [record construction](exchange.md#records-for-a-guessed-graph), count the $v$ membership bits to $k$. Give each used site a part with an actual vertex requiring its color present and a dummy requiring it absent. Use the designated output between the corresponding actual vertices, which have different colors and thus no conflicting common bit. Other cross-part links check consistency and all within-part links are absent. A transversal tests precisely the internal pairs of the chosen $k$-set.
5. The parts use at most $`37v+4uv`$ vertices. Take $C$ large enough for $`V\ge64(37v+4uv+2v)`$. Apply [padding](exchange.md#padding-to-the-physical-threshold-and-promise) with $`a_0=2v`$. Any physical vertices unused in the choices so far are available for records or padding since only variable links have eligibility constraints.

The placements are fixed nonuniformly after the support and matching are known. The wiring is exact on all old inputs as a native HC representation. Only the constants for the shift change between blocks.

## Conditional circuit budget

Keep the sprint's assumption of ordinary size at most $`n^A`$ eventually, $A$ fixed. For the following implication additionally assume that for **each sufficiently large** $v$ at the chosen $`V=V(v)`$ there is one signed HC circuit of size at most $`N^B`$, $B$ fixed, with the stated support bound. It must agree with physical HC on **every** graph throughout $`D=D(V(v))\to\infty`$ consecutive weights $`[w,w+D-1]\subseteq I_N`$. Negative occurrences are input negations. Size counts binary AND and OR and unary NOT in one DAG with free constants, wires and fan-out, no depth bound. All comparisons are positive and negative positions, including those also read positively, are tied consistently to constants.

For old weight $t$ in a block starting at $a$ the physical weight is $`w+2(t-a)`$. Put

```math
d=\lfloor(D+1)/2\rfloor,\qquad M=\lceil n/d\rceil,\qquad
q=\lceil\log_2 M\rceil .
```

The exact span is $`2d-1`$. Split weights one through $n$ into $M$ consecutive blocks of length $d$, shortening the last as needed. Use one separately shifted positive source copy per block. If the fixed layer has $`\ell\le n`$ comparators, charge both binary gates even for self-comparisons. Their outputs are identical across the shifted copies and may be shared once. One exact output costs at most

```math
MN^B+2\ell+2n^2+4(2^q-1)+q+2M+1
\quad\text{gates, including at most }q\text{ NOTs}. \qquad (8)
```

Use the [ordered selector](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#native-threshold-shift-and-selector). Compute all positive prefix thresholds with one AND and one OR per entry, using the previous prefix thresholds at the same target and one less. Pad the ordered tree to $`2^q`$ leaves by empty blocks starting at $`n+1`$. At each depth OR the conjunctions of each active flag and the right half's starting threshold. Exactly one node is active. Invert this decision once and route each flag with the two polarities. This costs at most four binary gates per internal node plus one NOT per depth. Mask each real answer by its flag, OR them and require positive weight. This also covers $`M=1`$ and the zero input. Use constant zero off triangular lengths and handle the finitely many initial orders directly.

Here $`N=O(n\ln n/\ln\ln n)`$, so even the coarse $`O(n^{2B+2})`$ bound for $`B\ge0`$ uses one fixed degree. The saving over $`\lceil\log_2 n\rceil`$ is $`\log_2\min(n,d)-O(1)`$ under the extra premise. The one-weight star would use $`M=n`$ and $`N=O(n^2)`$, still one degree with no such growing saving. The proof does not infer the signed premise from ordinary size or rule out a different preprocessing map, a different signed circuit or a reduction preserving only the source answer outside its promise.

## Tests and prior work

* Run `python3 -B bounds.py` in this directory. [The finite controls](bounds.py) test (5) on two four-vertex examples, including coincident designations, across 65,536 and 16,384 combinations of frequent links and site sets. The second example includes a comparison with four distinct old endpoints, where the AND occurs too infrequently to designate. The script checks 55,640 selector cases including zero, odd and even widths and truncated final blocks, and 98,977 padding bounds for both parities. It tests patterns and arithmetic only. These checks complement the [exchange lemmas and finite tests](exchange.md#verification-and-comparison). The sampling, asymptotics, cover, placement and cost arguments here are hand proofs.
* Compare [Fountoulakis, Kühn and Osthus v1, Section 2](https://arxiv.org/pdf/0705.0325v1#page=4) ([journal](https://doi.org/10.1002/rsa.20215)) on disjoint candidate branch sets. Our required sets can overlap, some adjacencies can fail and one physical link can serve two labels. The probabilistic step uses the earlier [bounded-load count](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/patterns.md#missing-adjacencies-in-the-distributed-example) after deriving (6). The [previous cover test](https://github.com/amcnamara/research-complexity/blob/78991b4f6aba059782e4eb202b077ab34c4e867a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-repetitions/cover.md#what-remains-in-terminal-cells) counts entire links. Here the exchange lemma licenses counting individual entries, including two that switch together.
* The program, history and public indexes were queried for comparator circuits, weight conservation, clique projections and exchanges. The historical vectors were stale. Academic coverage includes the CS citation snapshot of 2026-11-10 with citing years since 2020, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Reference and citation checks included both identifiers for the comparator, odd-cycle and minor comparisons and the Kardeş preprint. The CS index lacks full coverage, including missing resolution of the incidence journal DOI and no CS links for the Kardeş preprint. The comparisons refer to the cited versions. Edition differences, priority and independent review remain open.
