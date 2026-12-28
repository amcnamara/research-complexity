# Evidence for the short-prefix comparison

Use the [shared-negation brief](../../../../SPRINT.md) and [counting test](../../../../CONTROL.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The question here concerns the proof method on the fixed split family. The two extremal results reverse the order of different choices.

| Quantifiers | Conclusion at $`P^8`$ | Local evidence |
|---|---|---|
| One separator, then **all** eligible products, greedy minima, arbitrary short scores | Effective count $`O(P/\ell+2^j)`$ on the actual positives. Any uniformly guaranteed improvement at $`2^j=O(P/\ell)`$ fails. | [Proof](prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` and [Lean checks](Prefix.lean) at `03dc9b36c0d8d6c3f7437f0304558f2d53f66900` |
| Same separator, **one** product, change only the selection rule | The largest positive below the negative maximum can attain $`\Theta(P)`$ with one short prefix. The matching direct-product lower comparison and both hard installations retain the three Lift2 premises. | [Choice](switch.md) at `86776e03576e6c0ac760925189493f018671a5f0` |
| Any bounded menu of products **first**, then one separator, then any strict descending selection with at most one change per fresh block | Effective count $`O(P/\ell+2^j)`$ again. More generally (6) pays for the menu size. | [Converse](menu.md) at `ddaa00813d6ea76f65071e01ae413d937232889c` |

Here $`\ell=\log_2 P`$. The first and third rows require only the supplied host, the indicated block hardness hypotheses and the elementary selector and coverage arguments. The first row answers the assignment for the specified rule before the hour-three decision. For larger $j$ the $`2^j`$ term can dominate, even on a single observed word. No result changes the optimal number of NOTs, excludes a growing saving, or counts a prescribed auxiliary output as a cost of arbitrary redesign.

## Comparison with work in this run

* [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` derives essentially the same affine hitting argument for hardness at $`P^8`$ and a sharper numerical spacing there. [SPREAD](../l3-spread/spread.md) and its [pruning extension](../l3-spread/pruning.md) at `832998e5be7cc736ec4e835b4f3d9bde3e58fa16` address a saturated selector and retention under some redesigns. Count the affine obstruction once. Here the smaller support count suffices for the actual charged size of the specified triangular-table implementation at all depths.
* [CERT](../l3-cert/fixing.md) at `76a9baa73ea4489176acb441eccb718af303cc1d` gives a cost $`L_B`$ to retain an interval of $B$ prefixes by fixing whole blocks. On the first-row circuit, if $M$ blocks were available, then $`M-L_B+1\le1+\lfloor(B2^{k-j}-1)/h\rfloor`$ using (1)'s spacing on the remaining product. Indeed consecutive bins span just $`B2^{k-j}-1`$ units. In the second row only the successive **chosen** words need agree. The same claim on the entire positive product would contradict the first row.
* [WINDOW](../l3-window/proof.md) at `eeb35dde75116c6810c5b5b0054146a5b5e6c319` supplies the conditional width-seven variant only. The [ordered signs report](../../reports/2026-12-28-ordered-signs.md) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce` counts required answer changes across all promised words. Here even the alternative walk visits a single fixed hard projection.
* The [startup report](../../reports/2026-12-28-233129-startup.md) at `0ebdf248c14eca18bab1cefa94935b734a6037f2` records the independent review target. [CHECK](../l3-review-scores/review.md) at `e8713b59ef213d360fcd3c6f27811af71c4006ab` confirmed the initial minimum obstruction. That verdict covers only the first proof and replay at `77502b1a38b160fc759a7eb50fb447cf271af927`. The change of selection, fixed-menu converse and later formal checks are outside it.

## Prior work and coverage

* [Ying Xie, section 9, Lemma 17 and proof of Theorem 4, pp. 11–12](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=11), after [Cruz TR26-361](https://eccc.weizmann.ac.il/report/2026/361/), compares the actual NOT inputs followed by the output and increases rejecting records on independent OR copies. I used Xie's indexed record `10.5281/zenodo.25224353`. The ECCC page returned temporary unavailability and the live Xie PDF was inaccessible in the browser search. The [earlier Lift2 guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) at the brief's pin already gives the exact-size positive descent and common-prefix count. The [moving supports review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-transcripts/review.md) there uses probability gaps on separate laws and finite voting. Only its voting implication is needed for identical partial tasks. A prediction on typical inputs gives no lower bound on visits by the chosen sequence.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) give a monotone clipped Hamming interval at cost $`n^{d+O(1)}(s+1)`$ for width $d$, and a construction with a fixed saving. The size exponent may depend on the saving. The grouped rank and explicit eighth-power accounting are inherited from Lift2.
* [Bishnoi, D'haeseleer, Gijswijt and Potukuchi v3, proof of Theorem 1.1, p. 11](https://arxiv.org/pdf/2301.09457v3#page=11) use random points to hit all binary affine spaces of codimension $d$. The probability argument is classical. Here the ambient space is conditioned on a fixed positive top, and only the bounded-group configurations with small relative rank loss matter.
* I searched the programs, history and public indexes by negation limits, rank loss, transcripts, monotone queries and affine blocking, including semantic retrieval and title searches. Both citation directions were queried for `2301.09457`, `10.1112/jlms.12938`, `2612.00464`, `10.48550/arxiv.2612.00464` and both Zenodo identifiers ending in `25224352` and `25224353`. The local snapshot reports S2AG CS v2 on 2026-11-10, citing years since 2020, Crossref links through 2026-07, arXiv changes through 2026-12-25 and partial OpenAlex updates on 2026-12-26 for the recent records. Some local and DOI vectors were stale. The recent preprint references were not resolved in S2AG. The Zenodo records and newer editions have incomplete coverage. No priority conclusion follows.

## Verification boundary

Run from the repository root with the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
s=programs/complexity-transfer/sprints/shared-negation
t=$s/runs/lift3-dec28/tickets/l3-prefix
python3 -B "$s/control.py"
for file in check switch menu; do python3 -B "$t/$file.py"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for file in Prefix Switch; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$file.lean" || exit 1; done)
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

[Prefix.lean](Prefix.lean) verifies the translated subspace intersection bound, halving and the existence of a hitting list given cardinality bounds, interval rounding, bucket occupancy and the nonnegative score sum. [Switch.lean](Switch.lean) verifies the arithmetic of the successor choice, staying in the bin and charging gaps. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The Python controls check the finite cases recorded in their respective notes. The physical circuit, interpretation of the subspaces, count of configurations, wiring and asymptotics are hand deductions. No Lean theorem instantiates the graph or proves a new unconditional circuit lower bound.

**Next decision.** For a circuit-dependent choice of product, test (5) on a separator assumed to have a growing saving. Control how often the negative maximum or a missing positive predecessor forces a large jump. A fixed menu of independent tests is insufficient by (6). This is a separate question.
