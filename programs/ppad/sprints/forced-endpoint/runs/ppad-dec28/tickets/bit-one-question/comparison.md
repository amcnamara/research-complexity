# What can one NP question do without the endpoint bit?

[Ordinary criterion](pairs.md) · [Mixed graphs](marked.md) · [Query order and the converse](order.md)

**Finding for alternative and uniform.** There is an exact separation test for removing the bit on total languages. With one shared recursive Boolean oracle the bit cannot be removed, even allowing an arbitrary new question and a different decoder. Already a unique endpoint can help. Allowing mixed endpoints and a question chosen **after** the reply can help further, even against a default with NP certificates for both values. These strict comparisons are relativized. The ordinary equality remains open here.

## Ordinary computation

Use $`T=\mathrm P^{\mathrm{NP}[1]}`$. In $`E_1`$ one uniform polynomial-time constructor first prints a valid-source End of Line graph on **every** input. Only the first bit of an arbitrary nonzero degree-one vertex is supplied. The single NP query may depend on it. Every obtainable bit must give the right decision. All widths, circuits, wiring, query lengths and all deterministic histories have polynomial bounds. No randomness, advice, or endpoint address is available. Write $`S_1`$ for the [single-valued strong class](pairs.md#conventions-and-comparisons), $U$ for total languages mapping to graphs unanimous on all inputs, and $`E_{\parallel}`$ for fixing the NP question before the reply.

```math
\begin{aligned}
 T&=\mathrm P\triangle\mathrm{NP},\\[0pt]
 E_{\parallel}&=U\triangle\mathrm{NP},\\[0pt]
 S_1&=(\mathrm{NP}\cap\mathrm{coNP})\triangle\mathrm{NP},\\[0pt]
 T&\subseteq E_{\parallel}\subseteq E_1\cap S_1
 \subseteq E_1\cup S_1\subseteq\mathrm{DP}\cap\mathrm{coDP}.
\end{aligned}
```

Here $`\triangle`$ combines one language from each class by symmetric difference. For $T$ simulate the decoder on no for the default, then flip on a positive answer only if it changes the decision. The parallel identity uses [both columns of the decoder](order.md#an-ordinary-equality). If each column distinguishes the two replies, agreement forces unanimity. In the other cases a default computed directly from the table and one NP event suffice. This inference fails when those replies can lead to *different questions*.

For $`E_1`$ take any [four-set partition](pairs.md#four-descriptions-using-the-same-partition) of the universe, returning $i$ on $`F_i\cup C_i`$. The $`C_i`$ are NP corrections. The $`F_i`$ are coNP sets mapping as a pair to the [canonical End of Line pair](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md). Only on $`F_i`$ must every eligible endpoint have bit $i$. These are exactly the total decisions in $`E_1`$. From the graph reply $z$ ask for $`C_{1-z}`$. Conversely relabel by the default on each branch and use positive, output-changing queries witnessed together with an endpoint as the corrections.

**Criterion for arbitrary redesign.** For this fixed partition the decision belongs to $T$ if and only if there exist NP sets $`X_0,X_1`$ such that

```math
 X_i\cap C_{1-i}=\varnothing\quad(i=0,1),\qquad
 (F_0\setminus X_0, F_1\setminus X_1)\ \text{is P-separable}.
 \qquad (1)
```

A separator $d$ supplies the new default. For $`i=1-d(x)`$ the new question tests $`C_i\lor(X_i\land\neg F_{1-i})`$. Conversely any representation $`d\oplus J`$ yields $`X_i=J\cap[d=1-i]`$. See the [two directions](pairs.md#proof-of-the-fixed-partition-test). Hence $`E_1=T`$ exactly when every such partition passes (1). A polynomial separator for the original common bit suffices by taking both extra sets empty. When corrections are empty, universal extra sets work regardless of the cost of that separator. This is why refuting just one way of choosing the graph reply does not settle removal.

## Three obstructions in one oracle

Both the deterministic and the nondeterministic machines, including explicit gates in the printed graphs, can ask the same Boolean oracle. The [joint construction](order.md#simultaneous-consequences) yields the following total tally examples.

| Language | Positive simulation | What every attempted simulation misses |
| --- | --- | --- |
| $K$ | A unique path endpoint bit XOR a separate mark test lies in $`E_{\parallel}^O`$. | For $`T^O`$, complete the path against the computed default, pin a necessary positive path, then mark a fresh cell. |
| $M$ | A path bit overridden by a mark in either bank lies in $`E_1^O`$. The mark permits arbitrary graph rows. | For $`S_1^O`$, the two certified defaults would yield a shallow tree for the terminal colour. |
| $H$ | The bank of a unique mark XOR an independent mark test lies in $`S_1^O`$. | For $`E_1^O`$, pin a legal endpoint on the auxiliary blank, force a positive question at that endpoint, then change the independent mark. |

In particular $`T^O\subsetneq E_{\parallel}^O\subsetneq E_1^O`$, and $`E_1^O`$ and $`S_1^O`$ are incomparable. Even their union misses some languages in $`\mathrm{DP}^O\cap\mathrm{coDP}^O`$. Prefixing $M$ and $H$ gives an example. This rules out a proof of universal elimination that works unchanged for this shared access. Each tally example is easy with one advice bit per length.

The key distinction from [the earlier total-verifier argument](https://github.com/amcnamara/research-complexity/blob/7e28ea9cc699f5d9aa1b2ab24c943473dc2db950/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/total.md#which-old-bound) is the domain on which disagreement is forced. In $M$ the unmarked inputs need only be paths. A fresh mark first forces the default to equal the bit on each such path. A second use of the marked domain lets one **combine compatible transcripts** from opposite paths on an otherwise arbitrary table. Thus the transcripts must disagree at a shared row. When bank capacity exceeds the sums of relevant read bounds, [the argument](marked.md#one-finite-block) gives

```math
 w_0w_1\ge2^{m-1}-2
```

for default-verifier widths $`w_0,w_1`$ on $`2^m`$ vertices. Paths of the **same** colour may overlap. The proof does not assume disjoint accepting paths on all completions. The earlier endpoint-address adversary also needs strengthening to leave two possible **colours**. In the other direction $H$ preserves only one obtainable reply. The machine must still succeed on it even if new replies appear.

## The signed grid at one question

Take $j=1$ in the [address-free grid](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/grid.md#promise-and-exact-charge) compared in the [eighth review](https://github.com/amcnamara/research-complexity/blob/c778d8436131bed4706c9030f114189a2401dd62/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-103248-hour-08.md#the-price-of-the-starting-vote). Use its exact exterior, sign, half, diagonal, charge and coverage conditions and the shorter length $N$. There is no supplied face. For $`p(N)=\lceil\log_2(N+2)\rceil`$, fixed integer $`b\ge3`$ and the stated nonnegative polynomial-time integer $`D(N)=\Theta(p(N)^b)`$, require

```math
 \frac{2e}{F}\le 2^{-(N-D(N))/6}
```

with $F$ full faces and $e$ minority votes. The vote is the right-half bit XOR the negative orientation bit. This is an exact majority decision on a promised family.

**Total reducing languages.** By the [two directions of the earlier grid construction](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/grid.md#statement), the count of positive levels is $`\lfloor3j/2\rfloor=1`$. The total languages mapping into the two promised sides by deterministic polynomial-time many-one reductions are exactly $`E_1`$. Thus one ordinary NP query suffices for every such language exactly under the universal form of (1). Two parallel NP queries suffice unconditionally by the difference bound. The [old supplied formulation](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/comparison.md#when-the-old-description-suffices) has a short query branch. Coincidence with that class would already require $`\mathrm P=\mathrm{NP}`$. A promise-preserving conversion of this entire unsupplied decision to the original common-bit promise would imply $`\mathrm{NP}=\mathrm{coNP}`$, since every NP language reduces to the grid and [an endpoint certificate](https://github.com/amcnamara/research-complexity/blob/859628ee8495bbc88271a49909d0d9dbc79f85e8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model/proof.md#total-verification-and-the-separator) for the required colour exists on each side of the common-bit promise.

**One extension on raw prints.** The following separate test avoids assuming that individual simulations combine uniformly. Use the universal input consisting of a valid graph and two explicit existential circuits, with $`R_i`$ meaning some eligible endpoint has bit $i$ and $`C_i`$ meaning circuit $i$ accepts some word. Require either exactly one $`C_i`$, which fixes the answer to $i$, or neither and exactly one $`R_i`$, giving that bit. In the first case impose no colour agreement. This is precisely the [one-positive-level promise](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/levels.md#equivalent-description-by-levels). On valid syntax put

```math
 F_i=\overline{R_{1-i}\cup C_0\cup C_1}.
```

The two grid constructions map promised prints to this promise and back. The forward map prints the compact graph with the label encoded literally and the two class-size threshold tests. The reverse map magnifies the graph in the bottom band and gives each positive test its own stripe. The proofs use only the highest occupied level on the particular input. Bounded exceptional lengths can be evaluated directly. On malformed syntax supply a fixed output. No membership test for the promise is required.

Consequently a **single** total $T$ extension for the grid exists exactly when (1) holds on this **one promise**. Quantify over ordinary total NP sets and one polynomial-time separator on all strings, imposing avoidance and separation only on promised strings. Indeed the [pointwise proof](pairs.md#proof-of-the-fixed-partition-test) needs the partition identities only there, and $`\neg F_i`$ on valid syntax has the displayed NP test. A total extension composes with any promised reduction. No converse from separate algorithms for every reducing language to this single extension is used.

## A relativized grid with an explicit print

For the oracle implication the following modification matters. Ordinary binary gates cannot read an extra oracle. Allow a one-output oracle gate, supply **all** ordered input indices, and charge its arity in unary with a terminator. Use one type bit per gate. Reductions, graph circuits and verifiers use that same $O$. Keep the earlier numerical header, unary counts, output names and two constant wires. For $`W=tS`$, radius $R$, binary lengths $`\ell(0)=1`$, $`g_B`$ ordinary gates and oracle gates indexed by $a$ of arity $`r_a`$, write $g$ for total gates. The new length is

```math
\begin{aligned}
 i&=\ell(2W)+\ell(W),\qquad w=\lceil\log_2(i+g+2)\rceil,\\[0pt]
 A&=2(\ell(S)+\ell(t)+\ell(R))+3,\\[0pt]
 N&=A+i+g+2+g_B(5+2w)+\sum_a(2+r_a(1+w))+2w .
\end{aligned}
```

This charges repeated pins as well. Evaluate the same margin at this $N$. For this syntax the total reducing languages are exactly $`E_1^O`$.

* **Upper bound.** Let $h$ count distinct raw coordinate bits named anywhere. Then $`h\le i`$ and $`hw\le N`$. If $`h\ge\sqrt N`$ then $`w\ge(\log_2 N)/2`$, so in either case $`h=o(N)`$. The [projected cover](https://github.com/amcnamara/research-complexity/blob/df35a69cc019fb2419b18b548ba5caa7be1fcd77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/projection.md#sectors-and-projections) uses only dependence on these bits and the exterior override. The telescope and class-count arguments are unchanged. There are at most $`2^u`$ classes for $`u=h+10+2p(N)`$. Their union omits equal numbers of either vote. Testing a class at a given threshold is in $`\mathrm{NP}^O`$. Guess the sector, retained step, other dyadic block, trailing ones, fixed projected digits and triangle, allowing the separate last-step case. Verify the retained rank and multiplicity by the earlier formulas on at most $N$ bits, and evaluate the circuit on the four projected corners. An ordinary polynomial bound suffices. The [compact graph](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/locations.md#shorten-both-axes-for-the-converse) uses a constant number of such labeller copies plus polynomial arithmetic and still returns a genuine vote.
* With $`B=\lfloor(N-D(N))/6\rfloor-u=N/6-o(N)`$ and $`q=2^B`$, eventually $`q^2\gt6W`$ by $`4\log_2 W\le N`$. Use the threshold $q$ for level one. The seam bound and margin give $`6W\ge F\ge2\cdot 2^u q e`$. If a wrong vote occurs at level $`a\in\{0,1\}`$, then $`e\ge q^a`$. At least $`F-2e\ge2^u q e`$ correct faces remain in the covered union. Some class therefore has at least $`q^{a+1}`$ correct faces. This precludes any wrong vote at level one and forces a correct vote there for every wrong graph reply. Small lengths have bounded cost.
* **Lower bound.** Compile polynomially clocked oracle computations into explicit circuits with polynomially many gates and pins. At each possible query step one may evaluate a gate for each allowed length, using a multiplexer on the actual length. Pad the time bound, hardwire the input, and leave nondeterministic bits as witness wires. In the [one-level placement](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/grid.md#from-levels-to-the-grid) take the common padded width $`\nu\ge m+9`$ for graph width $m$, $`L\ge2\nu+1`$, $`\rho=L+5`$, $`W=72\cdot2^\rho`$, $`S=W/2`$, $`t=2`$ and $`R=0`$. Only fixed copies of the graph, label and predicate circuits are needed. Coordinate truncations and phase taps are wire choices. Thus $g$, $`\sum_a r_a`$ and $`\nu`$ have polynomial bounds in the original input length independent of $L$. The same pointwise incidence proof and vote counts give $`2e/F\le2^{-(L-2\nu)}`$. Now $`N=4L+O((g+\sum_a r_a+1)\log(L+g+2))`$. A sufficiently large polynomial $L$ pays for all names and $`12\nu`$ so $`N-D(N)\le6(L-2\nu)`$. Every promised level instance therefore maps to a promised grid of the same bit.

For the particular oracle above, the reducing language $K$ rules out a single ordinary $`\mathrm{NP}^O`$ query for this modified grid. Language $M$ rules out even a single-valued strong query. Both conclusions depend on shared oracle access.

## Prior work and scope of the comparison

I previously worked on the [address-free estimate](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/comparison.md), the canonical pair and the total-verifier comparison. Before the literature comparison I recorded the prediction that fixing the default on no, then forcing a positive witness on a path of the opposite colour and changing an untouched flag would defeat every ordinary one-query machine in a shared oracle. That is example $K$. The marked row product, the reverse use of an auxiliary blank and the parallel identity address the additional cases. This comparison is independent of the separate review process. It carries no review verdict and makes no priority claim.

* [Glaßer, Selman, Sengupta and Zhang, 17 February 2003, Definition 2.1](https://cse.buffalo.edu/documents/selman/NPpairs.pdf#page=5) and the [conference record](https://doi.org/10.1109/ccc.2003.1214430) concern disjoint NP pairs. [Pudlák, 2017](https://doi.org/10.1017/bsl.2017.32), [v2, Definition 8, equation (7) and Lemmas 5.4–5.5](https://arxiv.org/pdf/1601.01487v2#page=26), supplies the canonical coNP pairs and the all-witness reduction. Freely choosing a total verifier for the forced pair gives the entire complementary difference class by [the partition calculation](pairs.md#four-descriptions-using-the-same-partition). The graph restriction matters. In the oracle of [Egidy, Glaßer and Pleyer, v1, Theorem 58](https://arxiv.org/pdf/2612.11447v1#page=15), all disjoint coNP pairs are P-separable while some total polynomial search escapes FP. In that different oracle (1) holds with empty extra sets. This observation identifies no hard PPAD relation there.
* [Hemaspaandra, Hemaspaandra and Hempel, June 1998](https://doi.org/10.1007/s002240000090), [v1, Definitions 2.1–2.2](https://arxiv.org/pdf/cs/9910003v1#page=4), insist on a single-valued query and table in the strong class used here. [Corollaries 3.5–3.6 and the discussion immediately after Corollary 3.7](https://arxiv.org/pdf/cs/9910003v1#page=9) already give the two query orders for this class and note oracle strictness over one ordinary NP query. [Theorem 3.8 and Definition 4.1](https://arxiv.org/pdf/cs/9910003v1#page=10) distinguish guarded complementary verifiers and specify full relativization. Their Section 4 studies completeness. Here $K$ specifies a unique path witness for strictness, and $M,H$ compare the graph model in both directions. A mixed endpoint response need satisfy neither single-valued generation nor a guarded complementary pair.
* [Beigel, 1991](https://cis.temple.edu/~beigel/papers/queries-SAT-tcs.html) and [Buss and Hay, pp. 12–13](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/ttreducecs/paper.pdf#page=13) provide the bounded-query and difference background to the [earlier level conversion](https://github.com/amcnamara/research-complexity/blob/d3706f5b97d468da6daa3ad73a1f2155d7fafec3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/levels.md#removing-the-graph-call). The graph-dependent branch is the issue left after the two-query bound. The extra bit in [Buhrman, Chang and Fortnow, 5 September 2002, pp. 1–2](https://userpages.cs.umbc.edu/chang/papers/np1/np1.pdf#page=2) is advice shared across a length. The present reply can vary even on one input.
* [Buhrman and de Wolf, Corollary 2](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf) and [Drucker, v3, Theorem 4](https://arxiv.org/pdf/0808.2662v3#page=9) are earlier certificate arguments. [The partial-promise calculation](marked.md#from-conflicting-certificates-to-reads) uses the same successive restriction method. The marked completions establish its specific hypothesis for these possibly ambiguous verifiers. The [earlier single-oracle argument](https://github.com/amcnamara/research-complexity/blob/7e28ea9cc699f5d9aa1b2ab24c943473dc2db950/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/total.md#one-boolean-oracle) provides the freezing method, including all evaluation and decoding costs.

I checked public program and cumulative records, lexical and semantic searches, primary texts, titles and citation directions for the pair, bounded-query, certificate and oracle comparisons. The local graph and DOI vectors warned of staleness. Offline coverage used S2AG CS v2 of 10 November 2026, citing years from 2020 and abstracts from 2018, arXiv release 316 through 25 December and Crossref-to-arXiv through July 2026. On S2AG the preprint and journal identifiers for the strong class yielded the same single citing item. Pudlák's two identifiers yielded 29 each and one Crossref citation. The disjoint NP conference identifier had 12, Beigel and Buss–Hay journal identifiers 9 and 29, and both Drucker identifiers zero. These resolved seeds supplied no outgoing S2AG references. The December preprint on disjoint coNP pairs had no resolved S2AG identifier. These are partial searches with overlapping records.

## Verification and remaining decision

The [partition tests](pairs.md#verification), [marked-product tests](marked.md#coverage) and [order tests](order.md#verification) give the replay commands, Lean axiom reports and finite counts. The checked parts include the pointwise criterion, the tree bound with explicit replay premises, and the decoder cases. Extraction from oracle machines, uniform clocks, diagonalization and the grid transfer remain hand arguments. The ordinary grid consequence also depends on the cited geometric candidate.

For the unrestricted decision, the missing step is proving (1) for all graph partitions or giving an ordinary counterexample with **all** eligible extra sets excluded. A narrower next test is whether $`E_1^O\cap S_1^O\subseteq E_{\parallel}^O`$ holds for every shared oracle $O$. This asks whether two different successful descriptions, one with a mixed graph and one with a certified default, can always be combined into a unanimous graph and an independent question. None of the three examples distinguishes those two classes.
