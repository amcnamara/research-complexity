# A majority selector still costs square-root communication

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-majority · Candidate, 27 December 2026. [Proof](majority.md) · [Finite check](check.py) · [Lean](Ties.lean)

**Decision.** Retain the deadline separation for majority. Perfect balance after every incomplete inspection is unnecessary. Take one row, no supply, $`h=2^n-1`$ arbitrary binary entries, $`n\ge3`$ and a reader with any ordered pair of addresses. The reader must learn the bit at the address selected by strict majority. With at most $n$ reader bits and all visible control charged, the least worst-case observer traffic in an exact deterministic tree satisfies

```math
\sqrt{h/2}-2\lt q_*
\le 1+\left\lceil h/\lfloor\sqrt{h+1}\rfloor\right\rceil
```

when reader bits must precede inspection of the last distinct entry. The order of individual probes, private rereads and public turns are unrestricted. Without this deadline the optimum is two observer bits. The upper bound with a deadline uses a fixed hint, so even adaptive requests and early majority certificates cannot improve its asymptotic order.

## What changed from parity

[The earlier proof](https://github.com/amcnamara/research-complexity/blob/f54a0b4c57a232bb18f836f266e592ab3b928c1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/probes.md) obtained exact parity costs on an even budget grid with a power-of-two table. It balanced the selector on incomplete probe histories. Majority can already be forced after $`(h+1)/2`$ equal observations. Even at the first probe its conditional bias can be nonzero.

Instead, use the uniform law on the two middle layers solely to count exact executions. For each fixed pair, reading in the protocol's adaptive order and appending missed entries permutes these layers. In a fraction $`(h+1)/(2h)`$ of the runs the last bit breaks a tie. Flipping it preserves the full set of pairs compatible with the reader decisions, even when it changes the final observer messages. Exactly half of these runs therefore select the larger address projection, with ties between projections settled toward the first. The reader budget forces its mean size, clipped at $`(h-1)/2`$, to be at least $`\sqrt{h/2}`$. On that side each observer transcript fixes many table entries through the common decoder. The layer count in (5) of [the proof](majority.md#count-from-each-side) then gives the bound.

**Review first.** Check the flip with a different probe order for every pair, including when the protocol omits probes or sends a variable number of final bits. In particular, the first restriction to tied executions does not give a new product domain. The common decoder must still work for every pair in the original transcript. The two-bit protocol below breaks this inference as soon as the reader can reply after full access.

## Comparison with prior results

* **One address.** At the same reader budget, a reader knowing the relevant index can send it immediately and receive one bit. In the [one-address tabulation control](../../../../../../TRANSFER.md#two-controls-before-investing-in-an-extension) the observer's replies to all reader scripts recover an entire table. Here $`2^n q\ge h`$ alone gives just one bit after rounding. The question is how to charge for choosing between two indices when the choice depends on the table.
* **Indexed membership.** Miltersen, Nisan, Safra and Wigderson, [STOC 1995](https://doi.org/10.1145/225058.225093) and [JCSS 1998](https://doi.org/10.1006/jcss.1998.1577), [authors' manuscript, `3.2, Theorem 7](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=8), give the prefix protocol and a randomized tradeoff for one address. Their protocol includes a final answer back to the table holder. Here only the reader outputs. Their [Lemma 2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=5) tabulates replies. In the [lift before Lemma 13](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=13), taking two copies of membership gives the related input shape. Our selector is constrained to majority, the observer lacks the preceding indices and its access is restricted during the exchange. The lemma requires at least $`20(a\ln 2+\ln 5)/\epsilon`$ copies for opening length $a$ and target error $`\epsilon`$. This fails at two copies for any useful error.
* **Eliminating the opening message.** Sen and Venkatesh, [September 2003 v1, Lemma 4](https://arxiv.org/pdf/cs/0309033v1#page=17), [JCSS 2008, same lemma](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf#page=15), incur additive error $`\sqrt{a\ln 2/(2m)}`$ for $m$ copies. Even for a fixed first message with $`a=n`$, $`m=2`$, this exceeds one half. The [CSLib Frontier deterministic declaration](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Communication/Asymmetric/RoundElim.lean#L157) assumes $`2^a\le m`$. These statements also concern a free selector, without a deadline on privately chosen reads.
* **Evaluating a threshold.** [Gkenosis, Grammel, Hellerstein and Kletenik, v3, January 2022, Theorem 3](https://arxiv.org/pdf/2111.08793v3#page=9), [journal record](https://doi.org/10.1016/j.dam.2021.12.001), approximate expected test cost under independent bits with factor $`B-1`$ for $B$ constant blocks of the symmetric profile, hence factor one for a threshold. Here tests are free, the count uses dependent layers, and the quantity charged is worst-case traffic. The [formal majority depth statement](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/DecisionTree/Symmetric.lean#L164) gives a worst-case full read. That alone yields no mass or pattern bound.

**Search coverage.** Starting revision `2bdc7e5793bdd8511ee11bfc1ce26654c440600e`. Searched program notes, project history, formal declarations and public papers under adaptive probe order, last reader bit, indexed membership, round elimination, asymmetric communication, average-case query complexity and stochastic evaluation of symmetric functions. Program and paper semantic search ran with some stale local and DOI vectors. Checked primary statements online and followed references and citations in the [academic index](../../../../../../../../graph/knowledge/README.md#academic-graph) using S2AG CS dated 10 November 2026, arXiv 316 with changes through 25 December and July 2026 Crossref links. The two membership DOIs gave 69 S2AG citations for the conference version and no journal match. The Sen–Venkatesh preprint gave 23 and its journal DOI no match. The symmetric evaluation preprint and DOI reached the same 11 citations and 23 references. Also checked its earlier preprint. Coverage of older outgoing references is limited by the 2020 citing-year floor. No edition-completeness or priority claim. The proof uses no external research premise.

## Verification

Run at the repository root. The Lean invocation uses Lean 4.19.0 and compiled Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the adjacent checkout.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-majority"
python3 -B "$dir/check.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" "$dir/Ties.lean"
)
```

[Python](check.py) checks all $`128\cdot49`$ inputs per protocol for $`n=3`$, including the public speaker, local choices, reply caps, transcript rectangles and one decoder. It tests the layer and clipping estimates through $`n=11`$. These are illustrative protocols, with no optimization claim for the finite samples.

| Protocol | Observer bits | Tied executions | Changed transcript after flip | Changed reader set | Selected designated side on ties |
|---|---:|---:|---:|---:|---:|
| Fixed blocks | 5 | 1,960 | 1,960 | 0 | 980 |
| Early certificates and adaptive order | 7 | 1,960 | 1,924 | 0 | 980 |
| Full access, then request | 2 | 1,960 | 1,960 | 1,960 | 0 |

The adaptive example leaves the last entry unread in the other 36 tied runs. The last row deliberately violates the deadline.

[Lean](Ties.lean) checks `MajorityDeadline.switch` and `MajorityDeadline.majority_cost`, using only `propext`, `Classical.choice` and `Quot.sound`. It pairs opposite selectors, bounds the area by projection sizes and sums local budgets to obtain $`2k+1\lt 2(q+2)^2`$. It uses a rational support line at $`q+2`$ in place of Jensen's inequality. The formal index $I$ consists of tied runs. In the declaration, $V$ counts middle-layer tables. The inputs include their tie count $`|I|=(k+1)(2k+1)V`$, the flip preserving the reader set, the sizes of both padded key spaces and two local bounds. At each table and padded reader word the tied inverse areas sum to at most one. At each pair and padded observer word the designated contributions $`2^a`$ sum to at most $V$. The proof that protocols provide these inputs, including (2) and (5), and the upper constructions are handwritten. No independent review yet.

**Scope and next decision.** The result answers the order question. It leaves the leading constant open and makes no unrestricted lower-bound claim. For a distinct test of the principle, determine which selectors admit a common distribution with a positive fraction of opposite-selector completions for every adaptive order and with small probabilities of prescribed projection patterns. Check both conditions before transferring the proof. No further assumption on the original class problem follows.
