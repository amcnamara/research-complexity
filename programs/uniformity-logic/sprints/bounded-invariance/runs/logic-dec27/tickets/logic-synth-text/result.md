# Where the third variable changes the inspection problem

SYNTH · receiver SYMMETRY · bounded-invariance · 27 December 2026 UTC

**Decision.** Use the [generic interpretation](interpretation.md) for any three-variable text sentence. Use the [two-stream argument](streams.md) for the additional timed input. They give the following candidate results.

| Input | Output on an uncoloured digraph with one auxiliary linear order |
|---|---|
| Text sentence over two successors and $q$ letters | Disagreement at $Kn$ vertices iff size $n$ has a model, with no other sizes and $`K=2+\min\{r\ge1:r!\ge q\}`$. |
| Fixed blank-input machine with accepting times $t$ | Disagreement at exactly $`2K(t+1)(t+2)`$ vertices for those times, with one scale for the compiled event alphabet. |

Both outputs use just three variable names and are false off directed spanning paths. Swapping the two least ranks at the first two path positions suffices. In the second row a deterministic inspector polynomial per sentence would decide the inclusive halting comparison with one algorithm polynomial per machine. The converse and the separate length-optimal criterion are in the timed note. This restricts the input to the inspector. Its own computations are unrestricted.

**Receiver.** The prediction recorded before transfer concerned a direct history grid and a permutation inside each block. SYMMETRY's [separate geometric argument](https://github.com/amcnamara/research-complexity/blob/57185fb7d63ef9dd1843eec0f01703c9196d44bb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/grid.md) maintains the joins between rows. Its [machine application](https://github.com/amcnamara/research-complexity/blob/19616148bdce136be8d0e7ac6ec5abd7dfaf46c0/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md) has size $`K_M(t+1)(2t+1)`$. The present compiler takes a pair of successor traversals as input. It needs no dimensions or row permutations. The two approaches share three-name relation composition and the path requirement. **Uptake pending.** The receiving question was active when the machine application appeared. Its publication is separate from uptake of this transfer. A useful independent comparison would check the event order at the boundary of two comparisons and the diagonal case of a repeated variable.

## Direct bounded reduction from a least fixed-point sentence

For a fixed source sentence $`\theta`$, consider a unary input $j$. Guess the relation tables of one structure of size **exactly** $j$ and two linear orders on it. Check the orders and compare the two evaluations. This has an effective polynomial clock for each sentence. A relation of arity $a$ has $`j^a`$ entries. A positive fixed point of that arity iterated from empty has at most that many strict changes. Charging all assignments, all stages and all nested evaluations by structural induction supplies a polynomial with computable coefficients and degree, even with polynomial tape simulation overhead. A failure at $j=0$ is impossible.

Apply the [previous counted multitape clock](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/queries.md#why-one-description-suffices) to **this** unary check. On blank tapes guess the unary size while making $d$ equal timer intervals, paying $2j+3$ transitions including return and initialization. Each timer head moves $j+1$ times and reverses on one more signal. Send a signal to the next head on reversal and one signal per step to the first. All heads can react on one simultaneous transition. Choose $d$ effectively so the final signal comes strictly after the worst-case unary check. Store success and enter an accepting state only on that final signal. Thus the possible accepting times are exactly

```math
T(j)=2j+3+(j+2)^d
```

for the disagreement sizes $j$. The unending writing branch cannot accept. The stream and path maps give the increasing unary cutoff $`2K(T(n)+1)(T(n)+2)`$ for source bound $n$. All compiler choices depend only on $`\theta`$. In reverse the three-variable target is already a first-order instance of the general inspection question. This uses the earlier timer as a hand deduction with separate controls. The two-head review did not cover that timer.

## Source and exact semantics

**External published statement.** [Manuel, MFCS 2010, LNCS 6281, pp. 513–524](https://doi.org/10.1007/978-3-642-15155-2_45) defines the model in [§2 of the proceedings copy, pp. 514–515](https://www.iitgoa.ac.in/~amal/papers/mfcs2010.pdf#page=2). I checked the numbering and statement in that copy. [Theorem 4(b), p. 523](https://www.iitgoa.ac.in/~amal/papers/mfcs2010.pdf#page=11) states undecidability of satisfiability for $`\mathrm{FO}^3(\Sigma,\prec_1,\prec_2)`$. Here $`\prec_i`$ is the immediate successor. Its transitive closure is written with a plus and is absent in part (b). The structures are finite texts. The paragraph introducing that theorem points to correspondence without giving the full reduction or a clock. In particular global undecidability alone cannot supply the second row.

* The alphabet is finite and nonempty and the labelling is a total function. Allow unused letters. If only one of two letter predicates appears, a point satisfying its negation can still carry the other letter. Do not shrink the alphabet to the names printed in the sentence.
* For $r$ independent unary predicates, use **all** $`2^r`$ truth sets as letters, including the empty set. Replace a predicate by the disjunction of the letters containing its index. With no predicates the alphabet has one letter. Several predicates can hold at the same element. A promise of exactly one original colour uses the given alphabet directly.
* The paper defines a finite underlying set without needing a positive lower bound in that definition. We require nonempty models. Even if empty models are allowed in a global test, evaluate the sentence on the unique empty text separately. Its size cannot witness a change of order. The timed traces are nonempty even at step zero.

**Why the matching direction matters.** [Manuel's October 2011 thesis, Theorem 5.4.6(b), pp. 67–70](https://devmanuel.github.io/papers/thesis.pdf#page=78) supplies a more detailed proof. The following checks concern its printed formulas.

1. The intended second traversal lists matched unprimed and primed letters. On p. 68 the reverse-colour implication in (2) would also force the *next* pair to use the same letter. The intended word $`a\,a'\,b\,b'`$ for distinct letters fails that implication. The existential implications for the two endpoints can also be witnessed away from the endpoints. Require each endpoint's actual type and allow an arbitrary unprimed symbol after a primed symbol.
2. Even after that repair, test the one-tile pair $`(ab,ba)`$. Use first traversal $`a\,b\,b'\,a'`$ and second traversal $`a\,a'\,b\,b'`$. The unprimed implication in (3b) holds. The primed consecutive pair in the first traversal starts at $`b'`$, last in the second. The antecedent asking for its next vertex in the second traversal is false. The projections have different orders. Starting instead from every *two-step edge of the second traversal*, as in the stream lemma, rejects this example. The step $`a'\to b'`$ would have to go backwards in the first traversal.

This repairs the matching test and preserves the conclusion of Theorem 4(b). For any finite set of pairs of nonempty words, take the regular language of nonempty sequences of tiles, each emitting its first word on the front followed by its second word on the rear. The stream lemma applies with gap one plus the largest component length. It gives precisely twice the common word length for each solution. This avoids any special bound on tile length. For the machine consequence we use the reviewed scan instead, since the resource to preserve is the number of transitions.

## Three distinct two-variable controls

| Problem | Applicable evidence |
|---|---|
| Finite satisfiability on texts with just the two successors | [Figueira, v3, 18 October 2013, Theorem 1 and footnote 1](https://arxiv.org/pdf/1204.2495v3) gives NExpTime-completeness and reports a flaw in the proof of Manuel's **Lemma 4** used for decidability. The footnote expressly excludes the undecidability results from that objection. Lemma 4 and Theorem 4(b) are different statements. |
| Global invariance for one auxiliary order | [Bednarczyk–Grange, LMCS 2025, Theorem 3.7](https://lmcs.episciences.org/15442/pdf#page=8) gives coNExpTime-completeness. |
| Global invariance for one auxiliary order **and its own successor** | [Bednarczyk–Kojelis–Szymański, v1, 14 October 2026, §4, Theorem 4.1 and Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=8) gives coNExpTime-completeness. This is a [preprint under submission](https://arxiv.org/abs/2610.20937v1). |

For the third row, adjacent exchanges connect orders. Name the two adjacent elements by constants and rewrite the changed order and successor atoms using the old ones and those names. This needs just one ordered structure with its own successor for the satisfiability test. The ordinary vocabulary, including the graph, stays fixed between evaluations. See also [Zeume–Harwath, LICS 2016, Theorem 3](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=3) on an order with its induced successor. Allowing two independent order-successor pairs in that test would change the problem.

Global decidability in either invariance row gives a bounded algorithm. First decide global invariance. On failure enumerate sizes and all finite structures and orders until the first disagreement. This work is finite for each sentence. Comparing the unary input to that first size is linear. In particular an effective exact transfer of the text satisfiability question above to that two-variable target would contradict global decidability. This argument uses **false off paths** or a global inspection problem on all structures. No hardness for the small signature follows just from hardness for varying vocabularies.

For the exact target vocabulary there is also a **path-only** control even if truth off paths is arbitrary. Regard $E$ as a foreign successor, meaning the successor of a second order whose comparisons are inaccessible. For two-variable $`\theta(E,\lt)`$, introduce constants $c,d$ in the satisfiability test. Require $`c\lt d`$ with no point in between, require $`\theta`$, and negate its copy in which each comparison $`u\lt v`$ is replaced by

```math
(u\lt v\land\neg(u=c\land v=d))\lor(u=d\land v=c).
```

This is exactly a witness of one adjacent change on a path. Any disagreement yields one, since adjacent swaps connect orders and we may start at the true endpoint. This translation adds no variable names. It uses the [same preprint, Theorem 3.1](https://arxiv.org/pdf/2610.20937v1#page=6), allowing constants, one order and a foreign successor. Thus the finite-threshold procedure also applies to order-only inspection restricted to paths. If the auxiliary order's own successor is supplied **as well** as a promised path, this last application of Theorem 3.1 no longer matches the signature.

## What the comparison adds

* [Kopczyński–Tan, LMCS 2018, Theorem 1.1](https://lmcs.episciences.org/4465/pdf#page=2) already give a variable-preserving affine spectrum translation from binary vocabularies into one undirected bipartite graph relation. Encoding unary tests on a diagonal is easy. Merely treating the two successors as arbitrary binary predicates loses their semantic promises. The cited theorem also does not require the target graphs to be directed paths or the witness to be a disagreement on one fixed graph.
* [Nakamura, October 2026 corrected long version](https://arxiv.org/abs/2610.35770v1) treats undecidability with one arbitrary binary relation. [Brogni–Joosten, Fundamenta Informaticae 2025, §3](https://fi.episciences.org/17186/pdf#page=8) discuss translating relation algebra into first-order logic. Neither the use of binary compositions nor undecidability for unrestricted graphs is a priority claim here.
* The fixed graph shape, canonical auxiliary orders and pure scale are the precise content of the first deduction. The second uses the [independently checked schedule](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/review.md) to obtain a regular trace with bounded internal gaps, even though the two heads separate by an unbounded distance. Neither new deduction has independent review.

The search covered the shared historical and program graphs, including semantic search where available, and offline title, reference and citation data for the text, invariance and spectrum papers. Sources include S2AG computer science dated 10 November 2026 with citing years from 2020, July 2026 Crossref data and arXiv updates through 25 December. Some local vectors were stale and several citation lists empty. Web checks on 27 December included the proceedings copy, thesis, follow-up and corrected versions. Priority remains open.

## Reproduction and limits

Run from the repository root.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text
python3 -B "$p/blocks.py"
python3 -B "$p/streams.py"
(
  cd lean
  for f in Names Path Streams
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/$f.lean" || exit 1
  done
)
```

[Block controls](blocks.py) checked all 66,048 digraphs including loops at the two smallest singleton scales, with a fixed order. Exactly three passed across the two alphabets. Among 41,190 path orders in the listed cases, all 16 positive orders failed after the prescribed swap. Omitting the join requirement admitted a detached cycle. The full guard rejected it, overlapping offsets and unused permutations. On two oppositely ordered blocks, the assignment $`x=z=4,y=0`$ in zero-based path positions makes the correctly scoped conjunction in the interpretation true and the captured version false. The [stream controls](streams.md#finite-controls) separately test calibration and pairing.

Lean 4.19.0 checked the following declarations with the standard library.

* [Names.lean](Names.lean), `TextPath.compiled`, proves equivalence of the generated formula to the relational guard and evaluation on decoded relations with quantifiers restricted to starts. It takes the supplied scheme of offsets and uses right-associated walk powers. The balanced expansion in the note gives the sharper quantifier rank. The caller supplies the alphabet enumeration and code assignment.
* [Path.lean](Path.lean), `BlockPath.path`, proves that the block coordinates give a bijection preserving and reflecting exactly the required edges. It assumes the starts are enumerated in auxiliary order and the semantic conditions in `Format` hold. Passing from the guard terms to these conditions, and verifying the forward encoding and count, remain hand deductions.
* [Streams.lean](Streams.lean), `Matching.pairing_iff`, proves the matching criterion after splitting the alternating second traversal into permutations of the two sets of positions. `counts` and `scheduled` prove the exact lengths and the bound four for actual positions filtered from the scan. The finite controller, its annotation by letters, the split into permutations and the applications to complexity are hand arguments.

The reported axioms are `propext` and `Quot.sound`, with `Classical.choice` also used by the formula and permutation proofs. These are separate checked lemmas. The end-to-end mathematical argument still needs review.
