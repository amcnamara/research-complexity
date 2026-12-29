# Where the pointer comparison stops

**Finding for lift.** On the [same path family](access.md) at `d9de01f073c8ad443756a0ddb8a565b20819c977`, recovering one essential wire-name bit can require $h$ whole replies. At $r=1$, $`m=9\cdot2^h-3`$ and $N=\Theta(m\log m)$, one printed read decides the colour while any deterministic whole-reply tree needs $h$ queries. In the other direction, a whole lower bound for the **same decision** holds unchanged for single pointer-bit queries. Indeed a whole reply supplies the requested bit for free once the vertex has been queried. The cost of processing the observations remains open for unrestricted separators. The explicit separation completes this comparison early.

The prediction recorded at 02:36 UTC before comparison was that a small set of masks determines all bounded-locality maps, yet an essential name can expose colour sooner. A simple unknown projection fails this test. For a pointer bit $`x_j`$, one mask whose entries encode the requested bit of each name gives that bit of $j$. Two same-group parents combined by XOR defeat this test. The adaptive argument must also hide which copies have opposite evaluated values. Placing copies directly above two constants would let one whole reply reveal all those values, then another could evaluate every pair. The successive layers address exactly that failure.

## What a relabelling can do

The two layouts are instances of a more general rule. Let $F$ be any public balanced Boolean function on $h$ bits. Choose any one offset bit $s$ and let $u$ be the other $h$ bits in ordinary order, using the [same range of names](access.md#family-and-two-presentations). Give this position the group $F(u)$. The contiguous layout ignores the lowest bit and projects to the highest. The interleaved layout ignores the highest bit and takes parity. This puts exactly $n$ positions in each group. Fix any correspondence within groups. Write $d(F)$ for the ordinary deterministic bit depth of $F$. The printed depth becomes exactly

```math
D=r\,d(F).
```

Write $0u$ and $1u$ for insertion at the chosen bit. Their numerical order is fixed. For the upper bound, apply one optimal tree to the $u$ field of one name per pair. For the lower bound fix the evaluated copies to zero at $0u$ and to $F(u)$ at $1u$. Use the $r$ independent pairs $`0u_k,1u_k`$. Again each printed bit is fixed or one input bit of one block. At any transcript, the possible blocks form a product of subcubes. The XOR is determined only if every restricted $F$ is constant. Maintain the sum of the deterministic depths of these restrictions. A query in one block has an answer decreasing its depth by at most one, since otherwise asking this bit first would improve the optimal depth. Thus from initial sum $`r\,d(F)`$ at least this many queries are necessary. Taking parity of the first $j$ input bits realizes every multiplier $`1\le j\le h`$ without changing the costs in either semantic oracle. This uses a known layout at a given length. Computing or transmitting a private layout is outside this assertion.

## Which older statements apply

* [Göös et al., arXiv v3, 22 July 2024, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) price trees producing target bits and trees decoding whole answers on an earlier assignment, plus log size. The [Theorem 7 conversion, Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22) evaluates local charges using successor and predecessor values. Compare the [FOCS edition](https://doi.org/10.1109/FOCS54457.2022.00111) and [JACM publication](https://doi.org/10.1145/3663758). Locators here are for v3.
* In the repository the [pointer correction](../../../../../../../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/pointers.md) at `5b51ce16f677e9a161030ff6f415a34bef327772` and [later comparison](../../../../../../../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits/decision.md) at `39a6fa6eb9bf9db6b664061c1117c6ee3fa94d66` likewise distinguish the cost of **producing** a whole pointer from that of producing each bit. The [closeout](../../../../../../../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-122058-closeout.md) at `0b65520a256563ff61986e6c73acdeb2480c2bbc` treats the latter result as proposed. This ticket charges for **reading** a supplied map and deciding its forced bit. An arbitrary colour leaf need not return a single violated clause. None of those mass or decoder bounds is an input.
* [Liao, Sotiraki and Zampetakis, 8 December 2026, v1, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11), external preprint, already give the fixed-point guard used here. Their completeness statement concerns exact search at some constant locality. The prefix construction and the mask adversaries give the comparison here without using completeness.
* [Bshouty and Costa, 21 June 2017, v1, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6) present the universal-set bound as folklore. See also [ALT](https://doi.org/10.1007/978-3-319-46379-7_8) and [TCS](https://doi.org/10.1016/j.tcs.2017.12.032). Using the same set for all $2m$ outputs in parallel gives the whole-reply ceiling. All bounds in the proof are derived directly.

**Priority open.** Checks on 29 December 2026 UTC included the programs index, local history, paper and program vectors, academic title and citation searches, and external primary texts. Terms included pointer bits, covering arrays, exact learning of juntas, parallel pointer jumping and exact EOL locality. Some broad terms returned unrelated engineering work. The local history index warned of staleness, so the comparisons above use the source revisions. The 10 November 2026 S2AG CS slice returned 42 citations and 67 references for each Göös preprint, proceedings and journal lookup, and nine citations with no retained references for the Bshouty preprint and ALT lookups. The TCS DOI had no match there. The Liao preprint postdates that slice. The July Crossref links, arXiv release 316 with updates through 25 December, and selected 26 December OpenAlex links leave gaps. No identical numbering across editions or priority follows.

## What has been checked

The following Lean declarations passed 4.19.0 with trust zero and warnings as errors. The two games use `survives` for a quantified adversary. For each next probe there exists a reply such that, recursively, both answers have legal completions at the end. This suffices against every adaptive deterministic tree of the given depth.

* [Path.lean](Path.lean) proves `EndpointPath.initial` and `EndpointPath.edgeIff` for positive length and the stated prefix law. The latter is the exact equivalence of mutual edges and consecutive prefix states, including every inconsistent state. The prefix law follows by inspection of the gate order.
* [Masks.lean](Masks.lean) proves `EndpointMasks.wholeLower` at $L=h-1$ for every positive $L$. Parents in layer $j+1$ point into layer $j$ of width $`2^{j+1}`$. Use the false group up to the last layer, then both groups. Ignore extra entries of the reply. The first pair uses the selected group and every further pair repeats the supplied group-zero pair. Both XOR probes are included even for $r=1$. Projecting these replies supplies every unknown gate test on the restricted family.
* [Bits.lean](Bits.lean) proves `EndpointBits.bitLower` for $`k\lt rh`$ and $`2rh\le 2^h`$. It gives direct reads of final group-one copy values, with group-zero copies fixed at zero and the earlier wiring fixed. The value identifies which of two public parents was used, so any mask query to this copy can be answered. Each pair accepts arbitrary mask tests. Outcomes are all group-zero pairs versus exactly one group-one pair, hence opposite parities. The proof uses numerical signatures and includes queries interleaved across rows.

`#print axioms` lists `propext` and `Quot.sound` for `initial`, plus `Classical.choice` for the other three results. The correspondence of these experiments to the printed maps, the upper bounds, printed depths, padding, relabelling and transfer analysis are hand proofs.

[check.py](check.py) found exactly the predicted edges on 16,384 vertices over four small gate lists. It checked collisions for 65,552 single-group signature arrays at $h=2,3$ and round-tripped 354 padded examples through binary tables, checking the path, mask codes and printed columns on the two indicated subcubes. These finite checks do not exhaust the large instances or establish optimality.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-access
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/access.md" "$d/decision.md"
node --test graph/test_markdown_math.cjs
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Path Masks Bits
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
  done
)
```

**Next decision.** Retire a constant-cost recovery of arbitrary printed probes from vertex replies. A distinct question for review is whether single pointer bits require superlinear depth on the full fixed-locality promise. A public gate order caps this particular family's bit depth at one query per gate. Even the general upper bound is linear in printed length, so resolving that gap alone would still leave the unrestricted time implication open.
