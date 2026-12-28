# What can be charged to ambiguity at the fixed cap?

**REVERSE · reuse · candidate.** The packed upper on the **whole requested union** remains open. A bound on the number of true pairs fails to justify two particular ways of attaining it. First, exposing even a single local ambiguity bit at each vertex after a large fixed collection of tests can cost too many NOTs on inputs with a **unique** pair. Second, attempting to reduce the *true count* to one by a list of short local restrictions can require superpolynomially many tests. There are cheap decisions for both counterexample families. Both controls matter for a claim about shared gates.

## The price and the open implication

Use the [fixed word promise and cost](price.md) with $P=16v$ and $`\ell=\log_2 P`$. All $U$ are positive. On the negative side keep all $`Z_G`$ and add the words of $V$ with at most $P$ true odd pairs, for the same graph, labels and singleton charge. Membership is tested on the input itself. No pair, cover, filter, rank or column index is supplied. No new closure is taken. At size **at most $`P^8`$**, for every sufficiently large order,

```math
 \ell-\log_2\ell-O(1)\ \le\ K_8(Y)\ \le\ \lceil\ell\rceil-6 .
```

The lower is [by inclusion](price.md#at-the-literal-cap) under exactly the three pinned assumptions there. The upper uses the [reviewed any-matching grouping](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md#arbitrary-matching) for all $V$. This conservative ceiling needs no choice of a new labelling convention. Additional hypotheses on the order of labels and parameters matter for the [ordered savings](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/checks.md#answer-at-the-fixed-cap). No change of host is used to improve a bound. Every binary AND or OR and every unary NOT, even on an input, costs one gate. Fan-out, wires, depth, constants and inputs are free. A shared producer counts once. Decisions are deterministic and exact on the two sets. Gap values and rewiring are unrestricted.

Let $E$ be the part of $Y$ covered by the combined [sufficient conditions](merge.md#the-remaining-words-at-cap-eight), and $`R=Y\setminus E`$. The conditional sharp answer on $E$ is $`\ell-\log_2\ell+O(1)`$. All these upper constructions are structural and require no external lower theorem. The displayed bounds on the full $Y$ differ by $`\log_2\ell+O(1)`$.

| Test or comparison | Result and limitation |
|---|---|
| [Two joint charges](price.md#one-charge-for-many-correlated-labels) | A total component excess or an ordered sum of conditional local dimensions up to $`CP/\ell`$ suffices for any fixed positive $C$. A strict fall on imposing a functional gives the missing rail at the attained rank. Only one joint network is charged. |
| [Projected forest count](quotients.md#claim-at-the-literal-cap) | One NOT for a whole list. For instance a single fixed projection with kernel dimension at most $`3\ell`$ can handle up to $`2^{\lfloor(3-\eta)\ell\rfloor}`$ surviving projected forest assignments for any fixed $`0\lt\eta\lt1`$. The input need not specify the assignments. |
| [Actual pairs](isolation.md) | With $`2^d`$ odd pairs and constant local bounds, isolating one by that method takes $`d\log_2(P/d)+O(d)`$ bits to index a sufficient list in the worst case. The physical lower requires sound reporting flags. On the matching example and at $`d=\lfloor\ell\rfloor`$, the largest necessary observation certificate for a polynomial list of increasing images has order $`P/\ell`$. Arbitrary depth remains free. |
| [One bit per site](switches.md) | Under the host packing premise, even a unique pair on affine lists of size at least four allows $`\Theta(P)`$ locally ambiguous sites. For the stated fixed catalogues the exposed bits force $`2^k,m=\Omega(P/(\log_2\ell)^2)`$ in the respective models, even when selection varies freely. This exceeds the packed rank count by a diverging factor. |
| [Input-dependent control](adaptive.md) | One shared NOT suffices on the entire switched family including address translations. Reading the local layout makes the relevant projections depend on the input. This control rules out a decision lower bound from that chain alone. |
| [Mixed comparison](merge.md) | Combine $m$ exposed ranks with an arbitrary serial $k$-NOT circuit by $`L=\lceil\log_2(2^k+m-1)\rceil`$ NOTs and $L+1$ traversals of its binary gates. The first network is paid once. A packed residual decision at size $`P^8/(4\ell)`$ would suffice at the original cap. |

The [full downward closure](merge.md#the-remaining-words-at-cap-eight) adds precisely higher-nullity words outside $`Z_G`$. In fact [closing the unique promise](isolation.md#first-separate-the-closures) already covers every nonempty-star negative, and the empty stars are cheap. Thus any inference from a separator on the unique words to one on their entire downward closure would be significant. Its gap values have no required monotonicity.

## Effect of the unique-witness dependency

I used the [supervisor comparison](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md) and the [subsequent independent review](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/review.md). Put $`H=P/(\ell^3(\log_2\ell)^{10})`$. With the reviewed quantitative binary full-rank hardness, bounded-degree minor and simultaneous packing inputs, [leaving the root full](merge.md#a-lower-bound-after-excluding-the-translated-family) still forces at least $`\log_2 H-O(1)`$ NOTs at the literal cap, even after deleting the whole translated union from the unique affine negatives. The bound persists after removing any further family handled by a polynomial-size joint DAG of $o(H)$ ranks. It need not persist after removing all of $E$. In particular a low-NOT separator for **every** genuine unique input would contradict the reviewed implication. The packed target remains above that lower bound.

The [later rank-source candidate](https://github.com/amcnamara/research-complexity/blob/ef5068b3f9efa78a410043d3f4b77a20debd8f39/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source/result.md) gives a stronger rate under additional quantitative inputs. Its written promise closes the unique words downward. Its single-deficiency substitutions and full-rank saved blocks explain how the argument can apply on the original promise. Inclusion by itself would go in the wrong direction. I do not use its stronger estimate in the claims here.

For the reuse obligation, the examples reject charging for each remaining local alternative without specifying which signal the circuit has to emit. The open step is a decision on $R$ independent of such reporting, or a necessity argument that applies to every such decision. A concrete next test is to allow increasing changes of the input with long certificates, and price the **joint reached answer** on all the resulting images. A fixed catalogue of local restrictions and an implementation that outputs success flags impose different requirements.

## Comparisons and priority

The following are comparisons with published arguments and public manuscripts. The new arguments here are author deductions pending independent review.

* [Mackworth, §7.5](https://www.cs.ubc.ca/~mack/Publications/AI77.pdf#page=13) supplies the path consistency precedent. [Atserias and Dalmau, definition before Theorem 2](https://www.cs.upc.edu/~atserias/papers/width/ccc03.pdf#page=3) use restriction and extension of partial positions. [Schoenebeck, Theorem 11](https://schoeneb.people.si.umich.edu/papers/LasserreNew.pdf#page=7) gives the width and unforced-variable precedent for random parity equations. [Neuen and Schweitzer, Lemma 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol087-esa2017/LIPIcs.ESA.2017.60/LIPIcs.ESA.2017.60.pdf#page=7) connect the odd-neighborhood condition to full binary column rank. In [the regular list](blocks.md) both the zero global kernel and freedom after arbitrarily prescribing many marked variables are needed. The single-edge obstruction, physical subdivisions, address tests and chain of switches place further conditions on that same list.
* [Carter and Wegman, Proposition 9, p. 151](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2020/10/CarterWegmanJrCompSci1979UniversalHashClasses.pdf#page=9) give the binary linear hash family. [Kschischang, Frey and Loeliger, pp. 502–503](https://www.cise.ufl.edu/~arunava/Teaching/cap6617sp21/Readings/frey2001factor.pdf#page=5) describe both directions of the messages on a tree. Here we count differences in an affine projected forest, compute coordinate sets in every bucket, and charge a common linear section, all kernel lifts and a single guard. The [earlier history method](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/histories.md) instead counts a family of possible prefixes.
* The exponential moment in [the true-pair test](isolation.md#a-counting-estimate) is the prefix-weight consequence of [Paturi, Pudlák and Zane, coding lemma in §2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf#page=4). Compare also [Mossé, Sha and Tan, Theorems 5 and 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol236-sat2022/LIPIcs.SAT.2022.9/LIPIcs.SAT.2022.9.pdf#page=2). The added argument hides the unknown free coordinates inside a larger set while preserving the positive observations responsible for individual exclusions. The matching upper at larger observation size uses the [splitter condition of Naor, Schulman and Srinivasan](https://users.cms.caltech.edu/~schulman/Papers/splitters.pdf#page=1) with balanced classes. We only need existence.
* [Markov](https://doi.org/10.1145/320941.320945) and [Fischer](https://doi.org/10.1007/3-540-07407-4_9) are inversion precedents. [Blais et al., Theorem 1.1](https://arxiv.org/pdf/1410.8420#page=3) give the alternation description. [Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) use clipped weight windows with a size dependence on the width. Compare [serial conversion](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md) and [joint addition and blocking](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md) in this run. In (1) of [the asymmetric comparison](merge.md) one rank has all increasing cuts supplied. The other is a serial computation used once per threshold query, by testing a variable boundary up to the first discrepancy. The logarithmic overhead in size matters at this literal cap.
* [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) would improve the marked count to order $`P/\log_2\ell`$. This is optional for the ambiguity-bit and surviving-label bounds. It is an input to the separate reviewed rank comparison, along with the inequality from [Cavalar et al., v1, Corollary 4.15 and the proof of Theorem 4.16](https://arxiv.org/pdf/2512.19515v1#page=30) at the [reviewed parameters](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/sizes.md#quantitative-rank-input).

I searched the program and cross-source index for affine uniqueness, local consistency, ambiguity, shared ranks, negation counts and serial comparisons on 27–28 December 2026. The local searches included lexical fallback for stale vectors. I checked titles, reference and citing records in the available academic index, including the indexed conference identifiers for the parity, coding and splitter results, the journal records for hashing and tree messages, and preprint and DOI queries for the negation and minor results. Coverage was partial. S2AG CS v2 is dated 10 November 2026 with citing years from 2020 and abstracts from 2018. Crossref to arXiv is from July, arXiv metadata runs through 25 December, with selected later updates. Several older entries had no indexed references and the ESA DOI did not resolve in that index. I checked the primary texts linked above for the indicated comparisons. I have not reconciled every publisher version or established priority.

## Verification record

Run these commands in the ticket directory. The Python programs use only the standard library. The replays used Python 3.14.0 with assertions enabled.

```sh
for f in charges.py incidence.py forest.py merge.py matching.py
do
    python3 -B -Werror "$f" || exit 1
done
```

| Replay | What was checked |
|---|---|
| [Local scores](charges.py) | 140 affine samples on the complete graph of order five, 110 negatives including seven unique. Of 10,500 functional probes, 7,018 caused loss. The ordered score exceeded true dimension on 36 samples. All strict-drop and component comparisons agreed. |
| [Incidence example](incidence.py) | The 30 lines on 25 points had rank 25. There were 55,455 domains and 1,488 projection checks. Four 930-site variants tested one pin and the minimum list size change. All had one odd pair and no one-edge discrepancy. This uses a small auxiliary host. |
| [Forest projections](forest.py) | 100 inputs, including 14 unique and two with empty pruned lists. The message sets agreed on 485 maps including 289 with collisions. All 196 injective cases recovered the exact witnesses. Mixed buckets were checked for their coordinate sets only. |
| [Merged ranks](merge.py) | All truth tables on earlier serial outputs at a fixed input through three cuts, one to seven exposed ranks. There were 3,892 complete searches and 45,276 separate threshold comparisons. Also 500 larger random searches and 304 local occurrence and flip cases, including the anchored coset test. |
| [Actual isolation](matching.py) | All 243 matching words with five possible free edges on ten sites. The direct counting test used 43,008 filter and face combinations with 8,986 successes and 141,606 sensitive triples. The weighted bound was evaluated numerically. The triple comparison was integral. |

For Lean use the repository's Lean 4.19.0 toolchain and the compiled mathlib packages at mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the checkout root, with `MATH_PROJECT` naming the local mathlib project containing these packages, the commands are

```sh
d="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity"
export LEAN_PATH="$(printf '%s:' "$MATH_PROJECT"/.lake/packages/*/.lake/build/lib/lean)"
cd lean || exit 1
for f in Chain Cube Drop Extension Merge
do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -R "$d" "$d/$f.lean" || exit 1
done
```

All eleven lemmas checked. The axiom reports used only `propext`, `Quot.sound` and `Classical.choice`, with the following scope.

* [Drop](Drop.lean) proves the kernel loss for nested pairs with unchanged second projection, and strict decrease after minimizing sums.
* [Extension](Extension.lean) proves the empty, restriction, step and extension claims under the stated support expansion, cancellation and evaluation assumptions on sums of equations.
* [Chain](Chain.lean) turns the existence of an available disappearing bit into the rank count. [Cube](Cube.lean) proves the minimum degree size bound and the existence of a low-degree point.
* [Merge](Merge.lean) proves the fold with an unrestricted suffix beyond a first discrepancy and exact supply on a tie.

The regular incidence existence proof, embeddings, distributions, interpretation of local tests, circuits, gate bounds and transfers are hand arguments. None of the replays proves a lower premise, verifies the full asymptotic constructions or serves as an independent review.
