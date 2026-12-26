# Rank bounds that hold across redesigns

On each middle weight we can fix **one distribution of no graphs before the circuit is chosen**. Every small exact circuit is very unlikely to visit its own bottom $`\Omega(N/\log N)`$ attained transcript values there. A distribution of yes graphs gives the dual assertion about the top values. After [a change of circuit with no extra NOT](chain.md#one-positive-test-on-a-downward-closed-region), the first assertion forces a large reversal packing for every polynomial list of relabellings, despite the fact that the second assertion alone need not do so.

## Quantifiers

Use [the same native model and notation](chain.md#model-and-assertion). Include the topological order as part of a circuit $C$. Replace its numerical transcript $`R_C`$ by its **index among its distinct attained values on the entire cube**, starting at zero. Call this index $`r_C`$ and the number of values $`M_C`$. This removes every unused position in the order, including internal gaps. The index is nondecreasing in the graph because the numerical rank is. All logs are binary.

Fix any positive integers $A,a$. At every sufficiently large graph order, for each $`t\in I_N`$ there exist vertex-invariant probability measures $`\mu_t^-,\mu_t^+`$ on no and yes graphs, respectively, of weight $t$. Each atom has mass at most $`2^{-b}`$, with $`b=\lfloor N/64\rfloor`$. There is a power of two $`D=\Theta_{A,a}(N/\log N)`$ such that **simultaneously for every** exact circuit $C$ of size at most $`N^A`$,

```math
M_C\gt D,\qquad
\Pr_{\mu_t^-}[r_C\lt D]\le N^{-a},\qquad
\Pr_{\mu_t^+}[M_C-1-r_C\lt D]\le N^{-a}. \qquad (1)
```

There is no restriction on the number of NOTs in (1) other than the size cap. Every copy with a fixed relabelling is another circuit under the same cap. The measures need not be uniform on layers or computable. The constant in $D$ can depend on both exponents. The proof uses an external formal lower bound, specified below. A separate argument using only a published monotone bound gives a weaker form sufficient for the positive obstruction.

## Two smaller graph cubes

Take $`u=\lfloor v/64\rfloor`$ free vertices, $`Q=\binom u2`$ data edges, $`p=\lceil u/2\rceil`$ and $`c=k-p`$. Join a fixed clique of $c$ new vertices completely to the free vertices. The remaining vertices form an independent set with optional edges **only** to the new clique. A clique meeting one has at most $c+1$ members, strictly below $k$ since $p\ge2$. Otherwise a clique reaches $k$ precisely if the free graph contains a $p$-clique. This applies to either parity and every setting of the optional edges.

The fixed-one count $B$ and optional slot count $S$ satisfy

```math
B=\binom c2+cu,\qquad S=c(v-c-u),\qquad
B+Q+b\le N/3,\qquad B+S-b\ge 2N/3 . \qquad (2)
```

Indeed $`(B+Q)/N\to(65/128)^2`$ and $`(B+S)/N\to1-(65/128)^2`$. We have $`S\ge2b`$ eventually. First work on two fixed embeddings, one with all slots zero and one with all slots one. A word in the first can be increased to any middle weight, and one in the second decreased to it, while preserving the answer. In both cases allocate $b$ pairs among the slots, choose exactly one edge per pair and fill a fixed initial segment of the remaining slots to reach $t$. By (2) there is room for every choice of the pairs at every source weight. This uses the geometry of [the LIMIT embedding](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#native-hc), the [native restriction](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md#shifting-a-band-without-ignored-coordinates) and [the supervisor's disjoint images](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md#many-disjoint-images-of-the-same-band). Here the smaller free edge cube still has $`Q=\Theta(N)`$ bits.

## What would cover an end of the order?

**External input.** Use Uladzislau Artsemyeu's [`halfClique_negations`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L221-L232) in CSLib Frontier, pinned 25 December 2026 at `377e003c2f0a2316cacab66131eab604dc40ad76`. For either rounding at each length and any natural exponent $E$, some $`d_E`$ satisfies, eventually on the $Q$-edge instance,

```math
\lfloor\log Q\rfloor
\le \#\mathrm{NOTs}+\lfloor\log\lfloor\log Q\rfloor\rfloor+d_E
```

for every exact circuit of size at most $`Q^E`$. This is the point-mass special case of the per-draw size and NOT bound under pointwise two-thirds success. Charge both shared constants when applying it. I checked the pinned statement and [the local specialization and build report](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#verification-and-replay). The external result was not rebuilt here.

Take $`E=A+a+6`$ and let $`D=2^d`$ for

```math
d=\lfloor\log Q\rfloor-\lfloor\log\lfloor\log Q\rfloor\rfloor-d_E-1 .
```

This is positive eventually, and $D$ has the claimed order. Each comparison $`[2r_C+F\ge 2j+e]`$ with $`e\in\{0,1\}`$, $`0\le j\lt M_C`$ costs at most $`4N^A+1`$ positive gates. Use the [address lemma](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) at the actual numerical transcript in position $j$. The circuit is nonuniform and needs only the addresses used in the tests. If $`M_C\le D`$, reading those indices by $d$ binary decisions padded with empty ranks, then testing the answer at the resulting index, contradicts the bound on either smaller cube. The price is included below.

Take any nonempty list of at most $`T=\lceil(N+1)N^a\rceil`$ designs. They may have completely different gates, orders and rank counts. Use $`r_i,M_i`$ for their compressed ranks and counts. Put

```math
m=\min_i r_i,\qquad z=\min_i(M_i-1-r_i).
```

For **the bottom**, AND the list of comparisons at each $`2j+e`$ for $`0\le j\lt D`$. This gives the comparison for $2m+F$. For **the top**, instead OR the comparisons at $`2(M_i-D+j)+e`$. This last bit is precisely

```math
[2z+2j+e+2\le 2D+F].
```

In either construction, use even cuts at $`1\le j\lt D`$ for the $d$ rank decisions, and the odd cut at the recovered index for the output. Comparing the two constructions gives

| Operation | Index recovered | Answer |
|---|---|---|
| AND at the bottom | $`\min(D-1,m)`$ | $`F\lor[m\ge D]`$ |
| OR at the top | $`\max(0,D-1-z)`$ | $`F\land[z\lt D]`$ |

The bottom circuit is exact if every no word has **some** design in its first $D$ positions. The top circuit is exact if every yes word has some design in its last $D$. Neither circuit needs to choose the design explicitly. Use all fixed cuts positively and [the binary decoder](chain.md#one-positive-test-on-a-downward-closed-region). With $T'$ entries the cut tables cost at most $`(2D-1)T'(4N^A+1)`$ gates. Combining and decoding take at most

```math
(2D-1)(T'-1)+4(D-1)+2D-1
```

additional gates including all $d$ NOTs. The internal nodes use one AND per active test, an OR tree per level, one NOT per level and two flag gates per node. These sum to four gates per internal node. The leaf gates give the final term. After restriction and two constants the total is at most $`Q^E`$ eventually since $`Q=\Theta(N)`$. Thus **no** such list covers every no word on the all-zero-slot cube at the bottom, or every yes word on the all-one-slot cube at the top.

## Fixing the measures before the designs

Use the finite zero-sum game on no words of the first cube and the above designs, paying the design one if its rank is in the bottom $D$. For any distribution on designs, some no word has hit probability at most $`N^{-a}`$. Otherwise $T$ independent draws miss a fixed word with probability at most $`\exp(-T N^{-a})`$. A union bound over at most $`2^Q`$ words would produce the forbidden list. By finite minimax some distribution on no words has hit probability at most $`N^{-a}`$ against **every** design. If there are no designs, any distribution suffices. The top assertion on the second cube is dual. Compare [Fathi v1, section 10, p. 12](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) for the related minimax argument with positive tests. Here the events are transcript tails, with one-sided coverage converted to a cheaper signed circuit.

Fill the pairs uniformly and independently, with the remaining slots set as in (2). The rank is nondecreasing because every even comparison is positive. Increasing a no graph preserves avoidance of the bottom. Decreasing a yes graph preserves avoidance of the top. Each image word has probability at most $`2^{-b}`$, since conditioning on the original word still leaves $`2^b`$ distinct equally likely images. Finally apply a uniform vertex permutation. Every labelled copy of a design was already in our game, with unchanged index ordering and count. This last averaging makes the distributions invariant without increasing the bound on any atom. This proves (1).

In particular for **each** orbit $O$ with positive mass its conditional law is uniform. For a fixed circuit let $`p_O`$ denote the fraction of labellings hitting the forbidden end. The **weighted** mean of $`p_O`$ is at most $`N^{-a}`$. Except on orbits of total mass at most $`N^{-a/2}`$ we have $`p_O\le N^{-a/2}`$. This allows exceptional orbits, and says nothing about a uniform draw from all labelled graphs of a given weight. Since $`v!\le 2^{o(N)}`$, mass bounded away from zero here requires exponentially many orbits.

## The unchanged-budget obstruction

Start at **any** attainable polynomial size and NOT budget. Apply the $L=0$ transformation of (2) in [the construction](chain.md). Charge its polynomial cost in $A$. On every middle layer at least $`2^b`$ yes words have rank zero in every column, for every relabelling of the resulting circuit. This remains true after fixing dispensable NOTs to constants. Arbitrarily many redesigns can be normalized this way with the same degree bound for a common starting degree.

Fix a list of at most $`N^s`$ such columns for any fixed $s$, even using several normalized designs. Use (1) with $`a\gt s+1`$. By the union bound, at least $`(1-N^{s-a})2^b`$ no words on that layer simultaneously have compressed rank **at least $D$ in every column**. The yes set can be fixed independently of the list. This gives all the following consequences.

* Every nonempty order statistic from one design reverses at least $`2^{b-1}`$ disjoint pairs at each middle weight. Each reversal spans at least $D$ attained-index steps in each column. This refers to the columns' indices before taking the statistic. A sum with nonnegative coefficients of positive total mass gives the same strict ordering.
* Every yes word just specified has score one throughout the list. Every no word just specified has scores at least $2D$. Thus **any** positive function of the full array of score comparisons, even with arbitrary weight information and unlimited gate count at the readout, errs on at least $`2^{b-1}`$ words. The conclusion allows changing the function and the list by layer. A positive address logic circuit on the score interface is included.
* For $`K=O(N/\log N)`$ the difference is a constant fraction of the available width for each fixed pair of degree bounds. The [reversal transfer](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md) needs at most $`2^{\lfloor N/128\rfloor}`$ disjoint reversals per useful layer. As $`b-1\gt\lfloor N/128\rfloor`$ eventually, none qualifies by this route.

All three bounds in (1) apply before normalization. **The reversal does require an extra fact about the yes ranks.** In particular (1) allows all ranks to be equal within a layer, away from both ends. No impossibility for the best redesign follows. The normalization only establishes that an arbitrary witness at any feasible budget can be replaced by a bad one at that very budget. It does not preserve the exact number of binary gates.

## A proof without the formal NOT lower bound for positive readouts

For the last obstruction only, replace $D$ by one. AND together the first odd cuts in the compressed orders of any polynomial list of designs. This positive circuit accepts every yes graph. Put $`p=\lfloor(v/64)^{1/4}\rfloor`$, $`u=p^4`$, $c=k-p$ in the smaller cube above. The estimates (2) still hold for large $v$ by $`u\le v/64`$ and $`c/v\to1/2`$. With optional edges low the target now computes $p$-CLIQUE on $u$ vertices. By [Cavalar, Kumar and Rossman, v2, Theorem 3.23, p. 20](https://arxiv.org/pdf/2012.03883v2#page=20), at $`\delta=1/12`$ positive size is $`u^{\Omega(p)}`$. See also [the journal version](https://doi.org/10.1007/s00453-022-01000-3). Thus the AND must falsely accept some no graph. Use the odd cut at the smallest attained rank in each design, so acceptance on a no graph means strictly positive index. Filling its slots gives $`2^b`$ no graphs per layer still accepted by every first cut. Every rank is positive on these graphs, sufficient for the positive readout obstruction. The same argument even allows a list of $`2^{N^{1/9}}`$ polynomial-size sources because $`p=\Theta(N^{1/8})`$. This deduction uses the published monotone bound and does not give the full width-scale claim (1).

## Verification

[Ends.lean](Ends.lean) proves the AND and OR comparison identities and both clipped index and answer rules from the stated minima. All four axiom reports on Lean 4.19.0 are contained in `propext`, `Classical.choice` and `Quot.sound`. [Finite replay](ends.py) checks 192,144 decoder cases with nonconsecutive codes and unequal rank counts, 2,320 smaller graph tests at both slot endpoints and 99,745 capacity calculations. Run `python3 -B ends.py` here and the following command from the repository root.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/Ends.lean)
```

The embeddings, circuit counts, minimax argument, probability estimates and asymptotics are by hand. The imports of lower bounds are separate from the seven local checks in this note and [the chain result](chain.md). Independent review and priority are open.
