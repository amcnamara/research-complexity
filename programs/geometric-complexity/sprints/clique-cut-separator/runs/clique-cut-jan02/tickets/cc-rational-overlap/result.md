# Choosing overlapping supports from the coefficients

**RATIONAL · author candidate · 2 January 2027 UTC · [slack](../../../../../../OBLIGATIONS.md)**

There are polynomial lists on several overlapping families without private variables. The strongest positive example needs long signed terms in every explanation, has exact cancellations and a visible off-diagonal minor of half the ambient size. A second example has strictly positive pairs and admits no direct split of **any** genuine law, yet six overlapping continuous components suffice. Both readouts are generated from the entries.

There is also a limit on using numerical comparisons to select the list. It allows arbitrary postprocessing of the answers. It applies even with a large specified set of raw bits. **Polynomial or quasipolynomial coverage by unrestricted bit circuits on the [whole grid](../../../../MODEL.md) remains open.** This is a method result. There is no change to the standing of the unrestricted obligation.

## Main obstruction

Use mask size $R$, field width $w$, bit count $N$, cutoff $b$ and $P$ support positions. A position proposes a subset of labels. Its nonnegative mass and pair variables must meet the [continuous slot conditions](slice.md#lift-price) with one common sum equal to the decoded input. A positive position has normalized singletons at least $`1/b`$ on its support and zero elsewhere. Pure masks are allowed. Extra positions may be unused. The conclusions allow one valid representation of the selector's choice.

Choose $`m,l`$ tending to infinity with $`2ml\le R`$. Give the selector the signs including zeros of up to $`2^{l/32}`$ fixed real polynomials of degree at most $`\lfloor l/16\rfloor`$ in **all unsigned field values**. Library coefficients have no precision restriction. The signs can be used adaptively at arbitrary depth. One fixed positive center has identical signs throughout an integer box containing a copy of the entire smaller signed grid. On a family at the center's mass and singleton profile, it follows that
```math
                   P\ \ge\ \frac{3^m-1}{\sum_{j=0}^{\min(2b+1,m)}\binom mj2^j}.
```
These are genuine inputs. The restriction is on the observations selecting the list, with unrestricted real witnesses allowed afterward. This does not bound the degree of the output bits.

* For $`m=l=\lfloor\sqrt{R/2}\rfloor`$ the same bound holds with adaptive inspection of fewer than $`w-4R^6`$ entire bit levels. One level shows that bit on every edge and side. See [the comparison proof](blind.md) at `f6a20d21ab213853f5d30e6d08e5a158de8574c4`.
* For $`m=\lfloor R^{1/4}\rfloor`$ and $`l=\lfloor R/(2m)\rfloor`$, allow individual bit inspections. On each input the selector's entire path must fit inside one member of a fixed family of at most $`2^{cm}`$ bit sets, each omitting at least $`N/m`$ bits, for a small absolute $`c\gt0`$. The bound still holds. See [the individual-position proof](unread.md) at `32485f8bccfcb22de24d4b112e989ebc8cfa6e1d`.
* Both bounds exclude quasipolynomially many positions at polylogarithmic cutoff under their respective observation restrictions. Unfolded adaptive probes count against the library. Reading all bits has polynomial cost. This explains why the unrestricted price does not follow.

The proof uses a partition into repeated copies of opposite literals. Randomly reversing each copy leaves a substantial coefficient of every nonzero probe on the common tight span with high probability. Interpolating on a large grid of integer weights then makes all signs stable at once. One unseen level, or disjoint cycles of unseen individual positions, carries the changing trades. The prior [fixed-list count](../cc-rational-ordered/boxes.md#lower-bound-for-a-fixed-list) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf` applies only **after** proving that the selector receives the same transcript. Neither a supplied partition nor access to hidden assignments is free.

## What can be generated

| Evidence | Coverage and limitation |
| --- | --- |
| [Signed embedding](slice.md) · `9e3983e47149ebcb1f23c48878231af3604f2ef2` | Two saturated labels transfer the whole smaller promise to the ternary cone. Fields grow by $`O(\log s)`$ bits per coefficient at source size $s$. Negative entries and every negative cut have exact witnesses. Exposure recovers a genuine smaller law from any ternary explanation. |
| [Binary identities](blocks.md) · `00e57a2600183aa64700843be5300e0a1589ceee` | Compute simultaneous eigenspaces on the visible moment range. Each group needs one continuous slot if its floor is large enough, otherwise at most $`2^j`$ masks in dimension $j$. The criterion is visible on genuine inputs. |
| [Signed identities](signed.md) · `99622e018c52872a72f65e592ea04648b571c4bd` | Disjoint pivots bound a missing-diagonal enumeration. Cubic identities at unbounded rank yield individual lines on repeated signed pairs and triples. A final coefficient check can certify the orientation masses. The more general rank premises are conditional. |
| [Column scores](scores.md) · `39f12b9327153cfe3268ad1422c40bb86b2bac81` | Fixed signed score gap gives quasipolynomial lists, polynomial with a bounded sum of squared column entries relative to squared support size. On the saturated data example the cap is four. All candidate slots are charged, including unused ones. |
| [Complement mixtures](short.md) · `564a438a0532301bcc562f3cd055e12ec9eef412` | For length $`k\gt r\ge3`$ the exact threshold for shortening a term mixed with its complement is $`2(k-r)/((r-2)k(k-3))`$ on the smaller weight. Zero centered slopes permit triples throughout the cone. Averaging an arbitrary input first can hide a strict loss. |

The positive lists use polynomially generated bounded fan-in gates per listed attempt and exact common coefficient or slot equations. All small-cut inequalities are included in the stated prices. Arbitrary field cancellations, the zero name and the common winner are retained. No choice is made separately for each tested word. Short-list coverage of a box includes the common base and correction masks of the cited prior construction.

## Why the visible tests stop

* [Three scale-separated matrices](rigid.md) at `340d4ecd25f5606a1a6afeee88a940a0aee84d1d` retain the entire smaller grid on an image with fixed profile. Even choosing a different genuine law cannot partition its positive masks into two nonempty groups with disjoint spans. The proof also excludes bounded-height projections of symmetric component matrices. Overlapping spans still work on examples.
* [Proper presence and absence patterns](cylinders.md) at `cc2ac3166171049854f4068daedb1d9ad564d356` give one affine signed full-mask law even on the forbidden images of another whole-grid embedding. Every pattern on fewer than $R$ labels dominates $`R^{-26}`$ times its uniform probability. Only a single fixed mask can be negative. This extends the shorter-prefix comparison in a different direction from [MOMENT's fixed incident multisets](../cc-moment-selective/twins.md) at `9ccd8d4c2640cc24fa8310055422ac755ff03c4e`.
* [The symmetry consequence](orbits.md) at `564980317d3ae1055cd3a3abe79ca93d7addf6f4` rules out equivariant pure lifts through cones generated on fewer than $R$ named labels. A decoded affine test whose chosen pure slack functions are closed under even relabeling needs exactly $`\binom{3R}R`$ inequalities for large $R$, attained by the full mask list. The signed combination uses decoded integers. It need not match a given vector of input bits.

## Controls and first gap

Two disjoint parity laws have identical pair data. The signed 16-axis test covers two explanations with 129 proposals after restoring an isolated sign coordinate. It detects a unit decrement at their common zero even when the proposals stay the same. The two-control map preserves the tie at block size two, the $`-2^{-j}/8`$ neighbor through $`j=2048`$, and the free $`5/2`$ example with minimum $`1/16`$. A support slot at cutoff four covers the tie and can admit the free point by the checked nonnegative losses and singleton floors. The strict neighbor fails. The [four-bit change at fixed mass](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc` gives the true zero and the strict signed loss after transport. The earlier fully pinned list pays for the genuine ties and positive neighbors. Every complete fixed complement-averaging test with a shorter cap can admit the defect. These are controls on individual branches.

**Next decision.** Retire universal coverage by the numerical comparison library or by a first direct split. A distinct test is to let the generator use low digits from **every** edge to infer the unknown pairing of repeated labels. The single-level examples reveal their changed fields if that location is known. Test whether a genuine decomposition can still be localized when several levels have overlapping trades and unrelated cancellation digits. The missing implication is a paid choice covering one representation of arbitrary genuine arrays while keeping every negative word excluded. No transition on a hidden completion law is assumed.

## Attribution, coverage and replay

The closest internal sources and primary comparisons are linked in each proof. The two controls, exposed face, tight span, repair trades and fixed-list count are inherited. Rank recovery uses the disjoint-row principle of Anderson and Rubin. Kueng and Tropp concern binary identifiability. The separation construction uses the sampling idea of Arora and coauthors. The signed orbit test follows the classical extension method of Kaibel, Pashkovich and Theis and Braun and Pokutta, with the small-index theorem of Dixon and Mortimer. The integer interpolation estimate is proved directly. These comparisons do not settle novelty.

On 2 January 2027 UTC the [shared academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph), local semantic and literal search, current records and public sources were compared by operation. Searches included binary component decomposition, disjoint rows, overlapping groups, direct sums, hypermetric cuts, small-index symmetry and discrete Remez bounds. Citation and reference lookup included the available forms of `0911.3712`, `1206.6318`, `0911.1937`, `1112.1831` and `1907.13603` and corresponding publication identifiers where found. The snapshots included arXiv release 316 with dated supplements through 2026-12-29, July 2026 Crossref to arXiv and S2AG CS v2 dated 2026-11-10 with citing years from 2020. Some DOI searches and reference lists were empty. The local semantic search flagged stale data, so recent files were read directly. Older books and journal editions, alternate identifiers and work outside those collections remain incompletely covered. Priority is open.

The Python checks use exact finite examples. The 36 Lean declarations verify only the indicated identities and finite implications. At trust zero the only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. The general existence, separation, bit-cost and impossibility arguments are hand proofs awaiting independent review. Replay from the checkout root with the pinned Lean 4.19.0 environment and existing Mathlib build.

```sh
set -e
S=programs/geometric-complexity/sprints/clique-cut-separator
D=$S/runs/clique-cut-jan02/tickets/cc-rational-overlap
python3 -B "$S/controls.py"
for f in "$D"/*.py; do python3 -B "$f"; done
node graph/github_math.cjs "$D"/*.md
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in "../$D"/*.lean; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
 done)
```
