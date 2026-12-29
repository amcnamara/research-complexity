# Linear advice for deep masked forests

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** The five-symbol private forest admits $O(r)$ common bits and a constant number of full old-role probes per proposal at unrestricted depth. The proposals are reciprocal, with one genuine old answer left over. Their joint physical implementation costs $O(r^2+N)$ binary gates including preprocessing, role computations and the entire simulation. This resolves the depth question on the specified family. The unrestricted separator obligation stays open.

## What changed

The [fixed-depth construction](../bit-overlap-summary/profiles.md) passed lists of ancestors and spent a number of tests depending on height. My initial prediction was that local tables could replace those lists by testing constraints with a constant set of simultaneous masks. This works for [short windows](windows.md) at `98a54d21c3e833eccbf9a00b4237ded8e9c35dec` even in a deep forest. It fails for independent transmission on a chain, and the number of required templates can grow exponentially with the depth of a branching example. I also considered a message lower bound from those rare path contexts.

The [two-permutation example](separation.md) at `195c639fd2376053d3ce1190a9f626ce9faea02a` separates this prediction from rematching. A direct prefix test needs $\log_2(n!)-O_h(n)$ shared bits at $r=3n$ slots and $h$ role probes. Signed records on terminal leaves suffice for a linear-bit matching there, even with both directions locally checked. This rules out a transfer charging every matching for implementing that prefix test. It also rules out treating the failure of independent masks as a lower bound for arbitrary proposals.

The [main construction](deep.md) at `6767829fb67dc164ece3a5aa980aaefdfe1c2a2e` instead selects normal rows while scheduling simultaneous tests. The tests expose arbitrary conjunctions at edges that vary on the chosen parent row. Every remaining edge takes the child's normal state on that row. Fixed fillers handle weak rows. Exact row labels in the bank handle the other hidden slots. The important ordering is to change the labels **from the right end first**. A trial change at a slot can then perturb later slots on the new side only where the relevant new label is already present. Finally, deterministic completions at exposed positions have jointly checkable partial records. A second bank path checks both proposal computations and exchanges their completed records.

The same width accommodates both constructions within the main proof, with $191r$ bits sufficient for the largest index and at least $270r$ available in the ordered compiler layout. The two-permutation control uses its own alternative design. No table address is obtained as a post-scan primitive. The incoming row flag, the functions to test, panel offsets, templates, table fields, fixed fillers, distinguished positive word and colour inputs all fit $O(r)$ bits. The probe bound is an absolute constant, with large slack. For example, in the main construction even $500000$ old roles per local proposal suffice. At most $40$ completed or partial vectors each need one batch costing at most $10240$ roles, plus at most four batches to extend one hole. Fewer than $100$ other roles cover the transcript replies and starting-name checks. No attempt was made to minimize this constant.

## Why linear order is necessary

The lower bound is inherited from [the one-transcript argument](../bit-matching-redesign/balance.md) at `bb0b6b0f54540deccb537fb2a86407de253a87dc`. Here is the specialization, including why its address padding can be dropped. Restrict to roots and fix the colours. With arbitrary computation, a complete role on any name is computed by public syntax and sign plus at most one membership query for an independent-row product. Erasing a constraint by replacing its row with $D_3$ preserves positive membership. One nonerased offending slot certifies each negative reply. These are the only input observations used below.

Take a uniformly chosen set of $\lfloor r/2\rfloor$ stars in the eventual input $Y$ and independent uniform other rows from $0,1,2$. Replace a random $s$-subset $S$ of these stars by independent uniform nonstars to make $Z$. Given $Z$, the erased positions are uniform among its $n\ge r/2$ nonstars. Given $Y,S$, the $s$ restored states are independent uniforms. Fix the random seed if used. For any proposed message on any intermediate product there is still at least one unmatched name, by the excess of one and the fixed bank. Follow the check of one such name in a fixed order, including both proposals, role checks and testing its projection. At most $Q=2h+3$ offending slots must be protected. Any further erasures missing them preserve every reply.

For fixed $Z$ and any supplied message, branch on erasing one of these offending slots and repeat at each new product. A given path of $j$ erasures uses distinct positions and lies in $S$ with probability at most $(s/n)^j$. A union bound over paths and messages gives $2^b(2Qs/r)^j$ for any such path with $b$ message bits. If there is no path of that length, follow available erasures with the message of $Y$ until none is available. The selected name is still free at $Y$ and its projection status replays. On success the projected word therefore violated at most $j$ of the restored rows at $Z$. This conclusion concerns one of at most $R$ words fixed by $Y$ alone. Each has independent violation probabilities at least $1/3$ on the $s$ restored rows. Writing $H$ for their violation count and using $\Pr[H\le j]\le 2^j\mathbb E[2^{-H}]$ gives

```math
\Pr[\mathrm{success}]
 \le 2^b(2Qs/r)^j+ R\,2^j(5/6)^s .
```

Take $s=\lfloor r/(8Q)\rfloor$ and $j=\lfloor s/8\rfloor$. For bounded $h$ and $R=O(\log(m+1))$ this forces $b=\Omega(r)$ at fixed positive success probability. It applies even if arbitrary redesign is chosen after observing the whole print through the one common message. All genuine projections are permitted. For sufficiently large fixed probe budget the worst-case message price on the family is consequently $\Theta(r)$. The hypothesis that every survivor projects genuinely matters to this lower bound.

## Separator implications and the adverse control

Keep the one-based locality-two print, $m=\Theta(r)$, $N=\Theta(r\log(r+1))$, and a joint fan-in-two DAG with free fan-out. The message estimate prices information available to proposals after the scan. It does not price an arbitrary DAG by the number of uses of a wire. The upper bound pays for actual physical reads in the scan and each implemented role. If raw access to the full verifier is allowed throughout, all parent addresses can also be passed along wires. The [known-address last switch](../bit-overlap-summary/controls.md#known-parents) already gives polynomial physical cost.

On this family the forced bit is available from the colour inputs, and one positive legal word is computable in the scan. A label of one or more answers can be evaluated on copies of that word. Its value is permitted on mixed calls and forced on unanimous ones. Any transfer requiring hardness for every completion on just these labels must survive this rule. On recognizable exact marked prints the same patch as in [the observation comparison](../bit-overlap-summary/production.md#which-observations-are-being-priced) can charge verification and regeneration explicitly, with a hypothesized full separator elsewhere. We infer no restriction on arbitrary new prints, unrecognizable label sources or mixed answers. In particular neither the message lower bound nor the prefix obstruction implies a superpolynomial separator cost.

In the [seven-symbol family](../bit-overlap-summary/cuts.md) the two disjoint rows already permit a private permutation obstruction at depth one. That argument uses a complete role as an equality test of a whole preimage. Here every pair of rows admits a common positive. Without that property a single receiver or aligning position can fail, and the update padding cannot be justified. Conversely overlap alone does not give the special missing-positive tests or the small exceptional set of these five symbols.

A distinct next decision is whether **every** fixed signed alphabet with row excess one and pairwise intersecting rows has the same linear-bit arbitrary-depth upper bound. The first missing step would replace the two-positive identification and the common padding for a hidden table that is constant on a normal row but takes more than two other values outside it. Neither the present proof nor the disjoint example decides that case.

## Exposure and comparisons

At the starting revision `10e4249589a5d133931420e9d25d7fcddf9b4aae` I knew the fixed-depth proof, the first-switch failure and the bank method. I authored [the overlap result](../bit-overlap-summary/evidence.md) at `a89549076ac04496e30b4ba14af4962949e608e0` and the independent product work above. My first prediction and the competing rare-context obstruction were recorded before comparisons. The later prefix separation and the ordered update are new deductions in this investigation. This is an author check.

* [The fixed bank](../bit-paired-agreement/bank.md) at `ec4bed5d04b931fa4f0b88ee57220096652af982` gives the matching target with arbitrary redesign. [The ordered compiler](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6` and [the mask specialization](../bit-overlap-summary/print.md) give the layout and role equivalence. The information comparison depends on invisibility even at malformed names. I reused these proofs.
* [Lee, version 1.0.0, Lemma 3.4 and Theorem 4.1, pages 10–12](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives shifted re-evaluation and exact locality-two compilation with a quadratic width bound. I used the indexed page text. The direct file was inaccessible to the web reader. This does not supply the linear template or the hidden-row argument.
* [Bessiere and coauthors, version 2, Section 2, page 4](https://arxiv.org/pdf/2003.06649v2#page=4) and [the related journal text, page 5](https://cgi.cse.unsw.edu.au/~tw/aij2023.pdf#page=5), [journal record](https://doi.org/10.1016/j.artint.2023.103896), distinguish complete membership from testing violations within a partial assignment. On ordered prefixes the latter would expose the expensive operation in the separation. Here a hole completion has to be paid for via full-role observations and local records. No network identification is required.
* [Göös and coauthors, version 3, Lemma 5, pages 23–24](https://arxiv.org/pdf/2205.02168v3#page=23), [conference](https://doi.org/10.1109/FOCS54457.2022.00111) and [journal](https://doi.org/10.1145/3663758), give inner and outer signed matchings for a formulation from unary Nullstellensatz. The present construction operates on the prescribed old endpoints and their bank, with a common scan and restricted role queries.

I searched published programs and cumulative research history by shared messages, hidden parents, matching, prefix queries and signed lifting. Some local and DOI vectors were stale. I used the offline academic graph and external searches for partial queries, hidden hypergraphs, constraint acquisition and total search. I sampled citations and references under both preprint and published identifiers where available, including both Zenodo records `25293697` and `25293698`. The snapshot included S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv 316 through 2026-12-25, Crossref links to arXiv through 2026-07 and selected OpenAlex updates through 2026-12-26. No S2AG match resolved for the Zenodo records. Earlier edges, recent work and edition links are incomplete. The mathematical claims are distinct from priority, which remains open.

## Reproduction

From the checkout root with Python 3.14, Node 25, pinned Lean 4.19.0 and local Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-deep-masks"
for f in windows layers panels core transcripts
do
  python3 -B "$T/$f.py"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Layers Hybrid Completion
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean"
  done
)
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
```

* [Window checks](windows.py) compare every question with direct evaluation on all $18750$ word and prefix pairs for a five-slot forest at both window lengths, then check long paths, branches, exceptions and the adverse controls.
* [Terminal checks](layers.py) include $19200$ prefix questions. Each pair of two-element permutations has $81979$ tested ports, with $41335$ in a separate repeated-parent example with stars. All give a single survivor and at most twelve complete role calls per proposal there.
* [Panel checks](panels.py) include all $1024$ tables at a root with the full row and forty random forests. [Core checks](core.py) compare record validity with the direct private rule, including $67176$ invalid record endpoints among $68250$ in the first exhaustive example. Four small exhaustive examples each have one genuine survivor. Four mixed forests of length $55$ include between $32$ and $34$ saturated slots and test sampled valid and corrupted labels and reciprocal links. The mixed samples do not enumerate their survivors.
* [Transcript checks](transcripts.py) cover $40$ core starts and $11360$ single-step extensions, including wrong digits and answer bits, with final transcript exchange checked both ways. The Python checks use whole-word membership and the old sign. The mathematical argument covers the physical trace compiler and gate counts.
* [Layers.lean](Layers.lean) checks the terminal mode shapes, safe padding, signed one-field involution and the middle-value obstruction. [Hybrid.lean](Hybrid.lean) checks both local padding implications under their stated placement hypotheses, the row and exceptional tests, index order and the reciprocal path after identifying unique valid records. [Completion.lean](Completion.lean) proves extension, uniqueness on the checked prefix, independence of future entries and grouping of simultaneous tests assuming the template equivalence. The axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. Template construction, global assembly, counting, communication and physical bounds remain mathematical proofs.
