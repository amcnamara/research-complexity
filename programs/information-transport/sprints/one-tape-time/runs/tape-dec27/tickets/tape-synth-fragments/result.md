# Arbitrary balanced fragmentation still forces superlinear NO price

**SYNTH · online · candidate.** Take $`M=2^m`$ positions in increasing binary address order, $s=m^2$ and $`L=s\log_2 s`$. YES means a circuit of at most $s$ binary AND, binary OR and unary NOT gates, at one gate apiece with inputs, constants, fan-out and output wire free. The NO price is the negative binary log of the best minimum hit on the actual NO words. One draw chooses its own partition **and** an all-NO product on that partition.

| Allowed splits in one law | Result for the full predicate | Evidence |
|---|---|---|
| Any sets of exactly half the positions | $`\Omega(m\log_2 m)`$ to $`L/2+O(s)`$ bits | [Common distribution, (1)–(10)](scatter.md) |
| Even any sets with both sides of size at least $`M/3`$ | Same bounds | [Orientation and tail](scatter.md#a-tail-bound-without-summing-over-the-possible-splits) |
| Any exact halves with $`o(L)`$ adjacent changes of owner | $`(1/2+o(1))L`$ bits | [Reordered positions, (14)–(16)](runs.md) |

The first row answers the assignment. No $`O(m)`$ charge is possible. The sharp unrestricted order remains open. Every row allows any nonempty subfamily of its indicated menu, with the switch budget in the last row fixed per length.

## The common witness

The [previous half-interval placement](../tape-synth-adaptive/halves.md) at `9342ef8c25173ac93811a923494710f60b69a020` has opposite positions paired. A balanced set can take **both** ends of every active pair, fixing the rest outside it. One product then covers every NO word of the old cube. Neither this single cube nor a hard word chosen separately for each split proves the new result.

The new source samples a placement before filling the cube. It uses $`t=\Theta(m\log m)`$ independent address labels, with the same shifts reused across many blocks. A split reading only low bits defeats a version that randomizes only the high bits. Translating the low bits as well gives independent uniform addresses in each fixed layer before collision conditioning. For any one balanced set, failures of the minority count occupy only $`2^{-\Omega(t)}`$ probability. On every other placement, the [dictionary and fiber argument](../tape-synth-cover/reject.md) at `4edf9918ee77be0b0288ed0419c700c711a0c77c` bounds every compatible safe product by $`2^{-\Omega(L)}`$ mass. The larger dictionary blocks leave a fraction approaching $`1/144`$ of the gate budget available. Sharing equality tests on chunks makes the placement decoder fit. Conditioning on NO and averaging the sampled rectangles proves the result without adding the number of partitions.

The [coarse-group control (13)](frames.md#a-ceiling-for-the-randomized-source-alone) gives $`O(t)`$ bits on **the support of this source** even with only $`O(t)`$ switches. Thus this particular source cannot improve the first row beyond order $t$. The stronger third row uses another source. Two short lists of permutations mix rows and block indices separately, so long stretches of one color cannot accumulate on the same logical blocks. Both lists are paid for by the circuit.

## What survives on the receiving tape

The [stack record](../tape-online-stack/frontier.md#a-record-without-dormant-words) at `2a0dcc6368294749aab6d84ac6b025cc29a43f48` already determines which visits supplied which intervals of a submission. Those lengths leave **zero extra bits** for the ownership label. A stand-alone arbitrary half would take $`M-O(\log M)`$ bits to specify in general. Products on another split need not preserve the recombined reply.

There is a further restriction on stack fragmentation. For any $`f\ge1`$ submitted frames with both owners, let $`c_i`$ be the switches within frame $i$ and $J$ the chronological visit junctions. Then

```math
\sum_{i=1}^f(c_i-1)\le J-1 .
```

[Delete a deepest selected frame first](frames.md#a-joint-bound-on-switches). Its own appends are contiguous in the remaining sequence. A common turn can pay one switch per frame, while extra switches are jointly limited. An indexed device can violate this bound. With exact halves and given lengths and first owners, each frame's last switch is determined by its earlier ones. [Equation (12)](frames.md#counting-fragmented-labels-jointly) counts the resulting descriptions including the choice of how many switches each frame gets.

**Receiving status.** Before publication I recorded the [ring ownership test](../tape-online-ring/links.md#one-charge-per-distinct-submission) at `7fde29964d8c7adadf17590e1f3d3e6dab48b5ed` and [ONLINE's planned reverse-order stack test](../tape-online-stack/reverse.md#a-batch-with-one-common-turn) at `39d4c7620eab7014c578f7978b7f078270a79344`. That example puts one forward payload on each of two passes, reversing the order of whole frames. The [stack handback](../tape-online-stack/result.md) at `aca53898d3fe5f1f48771b46183b2bf2216777c1` uses a synthetic predicate, and its active levels are tracked with visit minima. It supplies no independent prediction or decision about the new arbitrary-set NO obstruction. The earlier [ring receipt](../tape-online-ring/receipt.md) applies to the fixed split only. Uptake here remains pending.

The counting distribution is external to the machine. The proof neither charges a sampler nor assumes free changes of position. One submitted word may span many visits. No multiplication of single-word lower bounds is justified on correlated calls or on a record already restricted to a cheap subfamily. The same static calculation applies to private guesses, stationary reuse and free table transitions. It forces no deterministic update or typical movement for a single delayed verdict. The online obligation remains open.

## Consequence for decomposable representations

[Bova, Capelli, Mengel and Slivovsky, IJCAI 2016, `2 and Theorem 6](https://florent.capelli.me/publi/kc_meets_cc.pdf#page=4) convert a decomposable negation normal form (DNNF) to a cover with at most its gate count in rectangles. Each rectangle may use a different partition with both parts of size at least a third. The extra width range in (1) is needed for this comparison. The result here implies

```math
\mathrm{size}_{\mathrm{DNNF}}(E)\ge 2^{\Omega(m\log_2 m)}
=M^{\Omega(\log_2 m)}
```

for accepting the NO language $E$ at the specified threshold. Use fan-in two AND and OR with literals at the leaves, disjoint variable sets for children of every AND and no disjointness requirement on OR. No restriction to one variable order or one tree of partitions is needed.

Here is a direct check allowing an extra polynomial factor. For a DNNF of size $C$ add missing variables by tautologies at the root. On each edge into an OR, conjoin tautologies for the variables present in the parent but absent from that child. These wrappers use fresh gates and keep decomposability. The resulting circuit has size $`O(M(C+1))`$, with equal variable sets across an OR. Trace an accepting proof tree by selecting one true child at each OR and both at each AND. Descend to a gate with between $`M/3`$ and $`2M/3`$ variables by following a larger child at each AND until first reaching the upper bound. The root has all variables and leaves have one. For each such gate combine any satisfying assignment of that gate with any accepting outside context reaching it. At every sibling used by this context the variables are disjoint from the chosen gate, so substitution preserves acceptance. This gives one safe rectangle per gate, covering all NO inputs. By (10) their number is at least $`2^{\Omega(m\log m)}`$. The extra factor $M$ costs only $m$ log bits.

The same size order follows for acyclic **syntactically read-once** nondeterministic branching programs accepting NO, counting nodes and edges. From a node, OR over its outgoing edges, each term the edge literal AND the continuation, or just the continuation for an unlabelled choice. Remove unused paths. The tested variable is absent from that continuation by the syntactic condition. Terminal constants can be simplified. This gives a linear-size DNNF. The argument does not extend by itself to a semantic restriction only on consistent paths.

## Prior comparisons and evidence status

* [Ďuriš et al., `2](https://citeseerx.ist.psu.edu/document?doi=60e3b31ecbf16d41e80d854f8a38f50c5e9d045c&repid=rep1&type=pdf#page=6) use multi-partition integral covers. [Karchmer, Kushilevitz and Nisan, Definition 2.3](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3) give the fractional convention. Normalizing by total weight or dividing by a positive minimum hit gives the equivalence here. The common NO distribution applies directly to fractional covers.
* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Corollary 7](https://d-nb.info/1366627113/34#page=5) address the co-nondeterministic polarity. Their nearly exponential statement cannot be specialized unchanged to this quadratic threshold. There is a deterministic prefix tree of size $`O(MK)`$ for either answer, with $`K\le2^{L+O(s)}`$ by (8). Use one node per prefix of a YES table and a default NO exit. [Glinskih and Riazanov's read-once result as formalized in CSLib](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/MCSP/ReadOnceBranchingProgram.html) uses YES and the threshold one below the arity. [The exponential-threshold comparison, v3, Theorem 4.1](https://rstation.ai/api/v1/papers/p_vs_np_2/versions/3/download) concerns YES with a fixed positive threshold exponent. [Li v3, Propositions 1–2 and Lemma 4](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) supplies the counting precedent and a family depending on the partition. A separate family per cut cannot justify (10).
* [Aehlig, Cook and Nguyen, Definition 4](https://arxiv.org/pdf/1204.5508#page=5) use a constant-height oracle stack and different restrictions on private decisions. Only the nesting property enters (11). [Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2) describe the comparison with sampling with replacement used in the direct permutation estimate.
* Searches covered arbitrary partitions, fractional rectangles, DNNFs, read-once programs for both polarities, changing ownership and stack visits. The programs index was available, with stale historical semantic vectors. Academic searches used S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 with updates through 25 December and July 2026 Crossref links. Incoming and outgoing checks included [the multi-partition paper](https://doi.org/10.1016/j.ic.2004.05.002), the DNNF record, the [read-once](https://doi.org/10.1007/978-3-031-20624-5_38) and [one-tape](https://doi.org/10.1007/s00224-022-10113-9) results, [fractional covers](https://doi.org/10.1109/SCT.1992.215401), and preprint and journal identifiers for [sampling](https://doi.org/10.3150/14-BEJ605) and [stack access](https://doi.org/10.1007/s00037-015-0113-8). Several lists were empty. The STACS, [fractional journal](https://doi.org/10.1137/S0895480192238482) and [ordered-width deposit](https://doi.org/10.5281/zenodo.24054553) identifiers did not resolve in the local graph. The full ECCC revision and journal text were unavailable in the fresh one-tape lookup. Comparisons above refer to the linked versions. Edition equivalence and priority remain open.

## Replay

Use Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-fragments
for t in check frames runs; do python3 -B "$d/$t.py" || exit 1; done
node graph/github_math.cjs "$d/"*.md
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for src in "$f/Fragments.lean" "$f/Frames.lean" "$f/../tape-synth-cover/Fibers.lean" "$f/../tape-synth-adaptive/Adaptive.lean"; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$src" || exit 1
 done)
```

* `07d25e963fb54e1747d45f95113e40b6b45b246a` · [Fragments.lean](Fragments.lean) proves the integer moment and complete minority tail before conditioning, for any permutations of the address alphabet indexed by layer. The weights are 6 for a match and 9 otherwise. For $t$ divisible by four the exponential ratio per four slots is $`8^4/(6\cdot9^3)=6144/6561`$. [check.py](check.py) covered 364 split and width cases, 1,490,944 draws, 2,184 exact moment checks and six integer gate budgets. It tests the low-bit failure without translations.
* `1f03df0cca7c1860283644ea6f5eef6e9f0f33b4` · [Frames.lean](Frames.lean) proves (11) for the stated deletions. [frames.py](frames.py) exercised 18,084 complete traces through 13 actions and 393,820 owner assignments. Of 93,984 assignments with at least two split frames, 8,046 attained equality. It also checked 66,196 balanced descriptions and 560 coarse-group ratios.
* `94104d9aa0b65de55caeac2e9e373442745ef653` · [runs.py](runs.py) tested the product discrepancy, inversion and owner counts from (14)–(16) on five layouts with 544 addresses and 105,844 balanced labels. The asymptotic argument is in [runs.md](runs.md).

The earlier [fiber selection](../tape-synth-cover/Fibers.lean) and [averaging](../tape-synth-adaptive/Adaptive.lean) replayed as well. Printed axioms in all four files are subsets of `propext`, `Classical.choice` and `Quot.sound`. The finite checks do not decide circuit membership. Gate compilation, dictionary existence, conditioning and the asymptotics, the permutation construction, transfer from actual visits and the decomposable consequence remain hand arguments. Independent review is pending.

**Next decision.** Use (11) to separate highly fragmented frames from those with few switches. The first missing implication for a time charge is whether typical complete records must preserve the expensive replies for their final verdict. For a larger unrestricted static lower bound, test a source escaping the coarse-group capture (13).
