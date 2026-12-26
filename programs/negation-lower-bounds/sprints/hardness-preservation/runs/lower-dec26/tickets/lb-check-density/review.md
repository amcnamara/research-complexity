# One star per matching copy in native HALF-CLIQUE

**Confirmed for the assigned statement** at [lb-native-density, 4843c98a](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md). The finite projection holds for every stated host. The exact and pointwise randomized size conclusions both follow **under the stated three-slot matching premise**. This review supplies a direct vote argument in addition to checking the cited transfer. It leaves the premise itself and all other parent results outside the verdict.

Write $`k=\lceil v/2\rceil`$ and $`n=\binom v2`$, with $`v\ge12`$. The native predicate $F$ accepts exactly when the labelled graph has a clique of size at least $k$. The size claim for both models is

```math
 \log_2(s+2)=\Omega\!\left(\max\{\log_2 n,\min\{v,n/2^q\}\}\right)
```

uniformly for all sufficiently large $v$ and integers $`q\ge0`$. Charge every binary AND or OR and every unary NOT, including an input complement, once per gate. Nonuniform single-output DAGs may have arbitrary depth, sharing and redesign, with free constants, wires and fan-out. Randomized means a finite input-independent distribution, size at most $s$ and at most $q$ NOTs on **each** draw, success at least $`2/3`$ on each input.

The [freeze](../../results/lb-check-density.json) records earlier exposure to the host premise, selectors, previous block bounds and rank arguments. Before disclosure I tested whether mixed selectors or panels could pass with all blocks losing. I also challenged the use of essential inputs when a different draw can ignore each one. I began the list-based clique proof independently before the pin.

## Finite projection

Let each shore have $`1\le h\le\lfloor v/12\rfloor`$ vertices. The simple host has maximum degree at most three and a perfect matching. Delete all edges outside the union $E$ of perfect matchings of the full host. Every perfect matching of any subgraph already uses only edges of $E$, and deletion creates none. Thus $`h\le e=|E|\le3h`$. Put

```math
 a=\lfloor v/4\rfloor,\qquad t=\lfloor v/(12h)\rfloor,\qquad
 b=k-1-h,\qquad B=at.
```

Take $a$ independent selector vertices and $t$ panels of $e$ vertices, one per retained edge in each panel. Give two edge vertices a constant one precisely when they are in the same panel and their two left and two right endpoints are respectively distinct. The pair from selector $i$ to the vertex for edge $w$ in panel $j$ reads $`x_{ijw}`$. Join $b$ padding vertices to each other and to all selectors and panels. Isolate the rest, with all unspecified pairs zero. The count works at both parities since $`b\ge0`$ and $`a+te\le v/2`$, hence $`a+te\le\lfloor v/2\rfloor`$. The two vertex types distinguish the ends of a labelled unordered pair. Its endpoints recover all three indices, so all $`Be`$ positive wires are distinct, each used once. Each block is a star at its selector.

A clique of size at least $k$ avoids isolates. Project its vertex list onto the three remaining types. The lengths are bounded by $b$, one and $h$, the last by distinct left endpoints. As the caps sum to $k$, each length attains its cap. The first edge vertex fixes the panel of every other one, including the singleton case $`h=1`$. The $h$ edges have distinct endpoints on both shores and are enabled by the same selector. This gives a perfect matching in a single block. Conversely that matching, its selector and the padding form a clique. These arguments allow unrelated settings of all other blocks. For any flag, turn on just one perfect matching containing its edge in its block. Deleting that flag leaves fewer than $h$ enabled edges and all other blocks empty. This proves essentiality on the product cube.

The floor losses also give

```math
 B\ge (v/8)(v/(24h))=v^2/(192h)\ge n/(96h),
```

since both quantities being rounded are at least one. This counts actual edges of one graph on $v$ vertices.

## Two ways to check the size transfer

Write $g$ for the pruned matching bit on $e$ flags. It rejects zero. If the hypothesized host requires more than $`2^{\lfloor3h/c\rfloor}`$ positive gates on its $`3h`$ slots, the same bound holds for $g$. Wire each pruned input to its original slot. The other slots are irrelevant on **every** input, so this produces an exact circuit on the larger cube at no additional cost. Choose the host, order and substitution before any draws.

### Direct test on one fixed block

Substitute the projection into an arbitrary circuit or each draw. Order a draw's $`j\le q`$ NOT gates topologically and read their **input** bits as an integer $R$ with the first most significant. On an increasing input pair, before the first differing bit all previous NOT outputs agree. The circuit giving that bit with earlier NOTs fixed is positive. Thus the first difference is an increase and $R$ is nondecreasing with at most $`2^q-1`$ strict changes along a chain.

For comparable words $`X\le Y`$, freeze the outputs of every NOT to their values at $X$, and evaluate the remaining DAG on $Y$. OR its output with the recomputed input of each NOT whose input was zero at $X$. This positive test has size at most $s$, since the gates that fed the NOTs are shared and each removed NOT funds at most one OR. Its answer is

```math
 [R(Y)\gt R(X)]\ \lor\ C(Y).
```

If the transcripts differ, the first changed input is recomputed correctly and forces acceptance. If they agree, all recomputations are exact and the extra disjuncts vanish. Later NOT inputs need not be monotone before freezing.

Start with all blocks zero. Process them in any fixed order. At each step let $X$ be the current word and $`X[z]`$ replace the next zero block by $z$. Choose a losing $z$ maximizing the probability that the transcript changes, and make that replacement. This defines one chain for the distribution, common to all draws. Along each draw at most $`2^q-1`$ steps change the transcript. Thus the sum of the stepwise maximum probabilities is at most $`2^q-1`$. Fix a step attaining their minimum and its preceding background. Now vary only this block. The correct answer on $`X[z]`$ is exactly $`g(z)`$.

**Exact circuits.** With a single exact draw and $`B\ge2^q`$, the selected maximum is zero because it is an integer strictly below one. Replay computes $g$ exactly. This also checks the conclusion of the [Cruz extraction as reproduced in the earlier audit](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#removing-nots-and-rounding-the-bound).

**Randomized circuits.** With $`B\ge6\cdot2^q`$, every losing block word has change probability at most $`1/6`$ at the chosen step. Its replay acceptance probability is therefore at most $`1/3+1/6=1/2`$. Every winning word is accepted with probability at least $`2/3`$. No independence between the error and the transcript is required.

Take $`T=84(e+1)`$ independent draws of the replay test. Accept at $`7T/12`$ or more ones. For a losing word apply Markov's inequality to $`(4/3)^Z`$, with $Z$ the number of ones. For a winning word use the same expression with $Z$ the number of zeros. Independence across draws bounds the two respective error probabilities by

```math
 \left(\frac{(7/6)^{12}}{(4/3)^7}\right)^{T/12},\qquad
 \left(\frac{(10/9)^{12}}{(4/3)^5}\right)^{T/12}.
```

Both bases are below $`9/10`$, whose seventh power is below $`1/2`$. A union bound over $`2^e`$ inputs gives one fixed list correct everywhere. Thresholding needs at most $`2T^2`$ positive gates. For each prefix and required count, OR the previous test for that count with the last bit AND the previous test for one less. Start with constants at count zero and impossible counts. Thus an exact positive circuit for $g$ costs at most $`Ts+2T^2`$. Sampling occurs **after** a common step has been chosen.

### Check of the imported vote

The [pinned randomized argument](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/result.md#a-separate-consequence-for-pointwise-randomization) instead uses Artsemyeu's [`Packs`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L74-L78) and [`not_bound_of_packed`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L208). I compared the three relevant files in the local cache byte for byte with Cslib Frontier revision `377e003c2f0a2316cacab66131eab604dc40ad76`. Index the $B$ blocks and $e$ retained flags by finite ordinals. The theorem allows precisely this substitution, a zero-rejecting seed, pointwise success, and separate size and NOT bounds on each outcome. Two shared constant gates cover the difference from the free-constant convention.

If there were no [zero-NOT test](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/MonotoneTest.lean#L25-L28) at the vote cost, the theorem would give $`B\le6(2^q-1)`$. Our randomized block count violates this, so the test exists. The [trial count](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedSampling.lean#L91) uses the native input length $n$ and the value two. With the two extra constants the price is

```math
 D(s+q+3)+40(D+1)^3+6,\qquad D=1024(n+1)2^q.
```

A test counting constants also qualifies when they are free. I checked the interface and arithmetic without rebuilding the library. The direct test above avoids relying on this imported theorem.

## Uniformity in the NOT budget

Every native edge has two inputs differing only there with opposite correct answers. Use a $k$-clique containing it, with all other vertices isolated, and delete that edge. A common draw succeeds on both with probability at least $`1/3`$ and must then read that input. A connected output cone with $l$ distinct input variables, $w$ binary gates and $z$ unary gates has at least $`l+w+z-1`$ wires and at most $`2w+z`$, even allowing shared gates. Hence $`l\le w+1\le s+1`$. Summing read probabilities gives $`n\le3(s+1)`$ for randomized circuits, and $`n\le s+1`$ for exact ones. No single random draw has to read all edges.

Use $`\lambda=1`$ for exact computation and $`\lambda=6`$ for randomized computation. Put

```math
 h=\min\left\{\lfloor v/12\rfloor,\left\lfloor n/(96\lambda 2^q)\right\rfloor\right\},
 \qquad L=\min\{v,n/2^q\}.
```

For $`h\gt0`$ the block count gives $`B\ge\lambda 2^q`$. At every budget, including $`h=0`$, we have $`L\lt96\lambda(h+1)`$ by considering which floor attained the minimum. Once $h$ reaches the fixed seed threshold, the direct extraction (padding the exact case with the same vote if desired) gives

```math
 2^{\lfloor3h/c\rfloor}\lt Ts+2T^2\le 200000(s+2)^2
```

since $`e\le n\le3(s+1)`$ gives $`T\le252(s+2)`$. The imported cost also suffices since $`2^q\le n`$ here and its price is $`O((s+2)^6)`$. Taking logarithms bounds $h$ by a constant times $`\log_2(s+2)`$. Below threshold $L$ is bounded by an absolute constant for the fixed premise. Together with the input count this gives the required maximum with constants independent of $q$ and $v$.

## Replay and coverage

* [Stars.lean](Stars.lean) proves `StarTest.stars` in both directions on arbitrary vertex lists, for any set of edge names with two endpoint maps. It filters and counts the three vertex types. A matching is a list of $h$ enabled edges with pairwise distinct endpoints on both shores. Unused vertices are omitted, justified by $`k\ge2`$. The allocation of native vertices, flag indexing and pruning are by hand.
* [Replay.lean](Replay.lean) proves `FrozenTrace.bounded`, `change` and `positive` for the ordered NOT inputs, assuming each query is increasing in the original inputs with earlier NOT outputs fixed. Replay positivity also uses the same assumption on the final output. Topological traversal justifies the assumption for the given DAG basis. The sharing cost, selection over draws, concentration and asymptotics are hand arguments.
* Run `LEAN_PATH='' lean --trust=0 -DwarningAsError=true PATH` from the repository's `lean` directory with Lean 4.19.0. The three reported declarations of `Stars.lean` used `propext`, `Classical.choice` and `Quot.sound`. The first two of `Replay.lean` used `propext` and `Quot.sound`, the third only `propext`. I also ran the pinned [Star.lean](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/Star.lean) and [Counts.lean](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/Counts.lean) via `git show REV:PATH` piped to the same command with `--stdin`. Their five reports used only the same standard axioms.
* Run `python3 -B stress.py` here. [The independent tests](stress.py) construct the native graphs at $`12h,12h+1,24h-1,24h,24h+1`$ with shuffled labels. They include every host admitting a perfect matching through $`h=3`$ and selected hosts through $`h=6`$. Enumerating maximal cliques with every flag on, including the actual padding and isolates, gave no clique above threshold. The threshold cliques gave exactly the expected support families. This suffices on each tested cube because every clique with fewer flags enabled is contained in an all-on maximal clique. The 1,335 graphs included 1,025 with pruning, 128,326 essential flags and 51,753 distinct supports summed across instances. There were 47,640 floor checks, including 14,625 zero-side choices.
* The same script tested 147,436 comparable extensions with cyclically shifting sets of marked inputs, including 5,062 with multiple transcript changes. It tests the queries and vote probabilities, without synthesizing their gate implementations. The three-bit projected OR illustrates how a two-thirds mixture can omit a different edge on each draw. I also ran the pinned [checks.py](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/checks.py) via `git show REV:PATH | python3 -B -`. It reproduced 510 host and parity comparisons, 65,536 truth rows, ten fault witnesses and 37,545 integer capacities.

## Prior work and boundary

I checked the selector construction of [Bodlaender, Jansen and Kratsch, Theorem 7, pages 13–14](https://arxiv.org/pdf/1206.5941#page=13), the matching compatibility construction of [Claude, Corollary 5.1](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf) and [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31). The last assumes polylogarithmic input length per block. Here the compatibility edges are fixed, each availability flag labels one selector edge and the matching side can grow linearly in $v$.

For the budget arguments I checked [Thompson, Lemma 5, crediting Cruz](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) and [Nunley v1, rank cuts and common choices](https://hexagonmath.org/pdf/2612.04373v1#page=18). The original ECCC download was unavailable on recheck. Compare also [the related rank vote](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/signed.md#choosing-a-block-before-sampling), which uses majority with a smaller allowed rise probability. Here taking a minimum of maximum change probabilities and using a shifted threshold handles the sixfold capacity directly.

The comparison used programs and public semantic searches, title queries and references and citations for the cross-composition, matching and sunflower records, with preprint and journal identifiers where available. S2AG CS v2 is dated 2026-11-10 with citing CS works since 2020, Crossref links through July and arXiv metadata through 2026-12-25. Some artifact vectors were stale. The Nunley source is the Hexagon PDF in the [source ledger](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/metrics/2026-12-25-circuits/documents.tsv). The same number on arXiv denotes a different work. Priority remains open.

The only hardness premise needed by this review is the stated slot lower bound for one fixed positive integer $c$ at every sufficiently large side. A result only on a subsequence would require an additional length argument. The projection by itself gives no such lower bound. This verdict concerns native ceiling HALF-CLIQUE only.
