# What a positive jump address must already compute

**ROOT · family · conditional.** For the fixed K3 seed the cost of the target rank is already present in the [previous one-child model](https://github.com/amcnamara/research-complexity/blob/adc9e4a5005e57bb8727e6e6ff69c016edaac90d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed/fixed.md#exact-hypothesis). A polynomial supplier for **one** reduction from span $`r=\Theta(\log n)`$ to any smaller span, even by one, already pays for a single rank of width $`O(m/\log n)`$ under eventual ordinary K3 size. The child can be ideal in the premise. The extracted rank uses no child calls.

Here the retained word and the head in the interval are independent of the start except for the child's address. A required low reply retains a true witness. For a single deletion that itself reads the address, a different proof gives the rank under a quantitative loss bound on either side. Without a loss bound, one child call on a sparse set of weights suffices. Its polynomial price in the full range remains open. **Ordinary size alone has not supplied the positive step.**

## Model and conclusions

Use [Kardeş v1, Section 3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=6) at $`\varepsilon=1`$. Write $`L=\log_2 n`$, $m$ for the least prime at least $`L^2(\log_2 L)^3`$, $`\tau=\log_2\log_2 m`$. Keep all polynomial choices fixed. The Harnik–Raz seed $h$ tests containment of an eligible image from $`k=\Theta(\sqrt m)`$ evaluations. All that is used about those images is the witness bound $k$. A positive rank of width $W$ means one integer $`0\le \rho(x)\le W`$ with **all** cuts of $`2\rho+h`$ computable by positive circuits at a common price. This is the convention of [Fathi v1, (6)](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). We pay for a joint DAG for the cuts. Count binary AND and OR, and unary NOT including input negations in ordinary circuits. Constants, wires and fan-out are free. All answers are exact and nonuniform.

For unary $`0\le u\le m+r`$ the full comparison is

```math
 B_r(x,u)=[|x|+u\gt m+r]\lor([|x|+u\ge m]\land h(x)).
```

At each tuple the supplier computes the child data, all unary address wires and a positive head reading the child replies. Each actual reply has one binding, even under arbitrary fan-out. The local tests are acceptance on every true word at $`u=m-|x|`$ and rejection on every false word at $`u=m+r-|x|`$. The head is then clipped at the parent. Require these tests at all local inputs, including the new ones used when applying the supplier repeatedly. Put $`s\lt r`$ for the largest child span.

| Scope | What the supplier gives | Price or remaining condition |
|---|---|---|
| [Unchanged data, direct child](envelope.md#one-step-as-a-family-of-separation-tests) | With increments at most two, a threshold at start $t$ separates true weight $t$ from false weights at gaps $`s+1,\ldots,2r-s-1`$. The max in (3) gives the converse. | The [six-bit example](envelope.md#a-single-threshold-can-be-wrong-in-both-directions) gets both interior answers wrong. A chain covers the union of the gaps, and a terminal supplies the remaining short gaps. |
| [All starts on the seed](envelope.md#one-step-on-the-seed) | Even just gap $r$ suffices. For $`t\ge k`$ a true word of weight at least $t$ contains a true $t$-subset. A prefix AND of tests catches every negative weight in the target block. | With slope at most two the block contains $2r-s$ weights. Buy singletons for the first $k+s+1$ weights. Total price $`O(m(T+S)+m^3)`$ for supplier size $T$ and ordinary seed size $S$. |
| [Positive deletion independent of start](retain.md#when-the-extra-condition-is-automatic) | Iterate the deletion on the data, preserving unresolved minimal true sets. Rank by the resulting fixed word's weight block. The same thresholds work there. | Width $`W\le k+s+\lceil(m-k-s)/(2r-s)\rceil`$ in the one-child model with increments at most two. The [multi-child extension (2)–(4)](retain.md#supplier-model) allows some additional loss on fixed negatives. |
| [Deletion depending on start, one child](repeat.md#one-child-and-an-arbitrary-positive-deletion) | With $`d=\lfloor r/(r-s)\rfloor+1`$, feed the next copy the retained data and address plus $r-s$. The sum increases by at least $r-s$ on each undecided true step until the address reaches the sparse range. | The full comparator costs $`dT+T_{\rm small}+O((d+1)m^2)`$. The single last comparison needs only retained weight at most $k+s$ and address at least $m-k$. This is affordable for $`s=O(L/\tau)`$ by the earlier short intervals. |
| [Branching with bounded loss on low proofs](repeat.md#many-children-and-a-single-low-subset) | Mark up to $B+1$ deleted positions per child before choosing one true low subset. Its successful replies give progress on the larger word. | With $M$ child bindings and loss at most $B$ per used reply as in (2), $`d\log_2 M=O(L)`$ and $`(d+M)(B+1)=O(m/\tau)`$ suffice for the rank. Charge all $`\sum_{i=0}^d M^i`$ nodes, or a proved compatible DAG. |
| [Unrestricted deletion, necessary escape](move.md#conditional-statement) | For one child even a bound $`O(m/(d\tau))`$ on address increase or deletion **only at upper negatives** suffices for the rank. | Failure forces many dense starts with hard true and false classes. At a common step and address both lose $`\Omega(p/d)`$ positions and advance that far for original start $p$. Both the returned data and the terminal words must still resist small positive tests. |

The increment condition on $`a(x,u+1)-a(x,u)`$ controls the extra range through gap $2r-s-1$. The rank implication at span $r$ itself and the last three rows work for arbitrary positive unary addresses. A large displacement $`a(x,u)-u`$ is possible even with zero increment.

## One exponent and application to the root

Assume $`C(F_n)\le n^A`$ for fixed $A$ and every sufficiently large K3 length. Fixing opposite siblings gives $`S\le n^A`$ at the current length by [ROOT's restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md). This buys singleton simulations. For the bounded-loss construction, the low range in [repeat (3)](repeat.md#two-consequences) costs $`O(m/L)`$ blocks by using [ROOT's earlier short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) at span $`\lfloor L/\tau\rfloor`$. At the current length their joint seed price is at most $`n^{A+5/2+o(1)}`$ by (1) and (3) there.

For example suppose the supplier, including all ports and additional maps used, costs at most $`n^P`$ and the number of bindings in the expansion is at most $`n^H`$. Include any required sparse circuit in the price bound $`n^P`$ when using that sufficient condition. In the direct constructions one exponent $`C=\max(A+4,P+H+2)`$ covers all cuts together for all large lengths, since polynomial factors in $m$ are $`n^{o(1)}`$. The indirect [upper-negative criterion](move.md) also gives one degree by contradiction using fixed constants throughout.

Let $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$, $`j=\lfloor\log_2(Q/m)\rfloor`$, $`N_h=2(2^j-1)`$. With a rank as above, the two recursive branches have $`N_h W+1=O(n/L)`$ available levels together. For a **separately supplied** exact native HALF-CLIQUE circuit of size $`S_G`$ and $q$ NOTs on these $Q$ edge bits, $`2^q=O(n)`$, the [SYNTH combination (3)–(5)](https://github.com/amcnamara/research-complexity/blob/fc76f87beb67becb79a098dd13a2f02f6ce22b98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address/result.md#feeding-the-smaller-tables-to-the-same-graph) gives

```math
 t=\left\lceil\log_2(2^q+N_h W)\right\rceil,\qquad
 \text{size}\ \le (t+1)S_G+N_h n^C+O(n L^2).
```

Indeed sorting and reversing use only the even rank thresholds. Mask each odd cut by the complement of the next even cutoff at the recovered sum. The same recovery works for the retained-word rank, then evaluates the original two majority trees once. Keep the ignored bits. This application credits the existing [ROOT assembly](https://github.com/amcnamara/research-complexity/blob/2d0b9c7e499708cb701612d8e34bad7e18708b70/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/result.md#what-the-new-construction-buys) and SYNTH's use of the native DAG. At a polynomial native price with $`2^q=O(Q/\log Q)`$ this preserves the scale $`2^t=O(n/\log n)`$. It supplies no native saving from the ordinary-size premise.

## Prior work and status

* [Kardeş v1, 30 November 2026, Section 3 and Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives the family and a recursion using smaller intervals on restrictions. [Fathi v1, 23 December 2026, (6) and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies the rank context. Both are used as preprints. I checked the local PDFs against the [recorded digests](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/metrics/2026-12-25-circuits/documents.tsv). The single-weight argument is standard, see [Valiant, SIAM J. Comput. 1986](https://doi.org/10.1137/0215037) and [Jukna on Berkowitz's observation](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html).
* [The preceding ROOT example (7)](https://github.com/amcnamara/research-complexity/blob/adc9e4a5005e57bb8727e6e6ff69c016edaac90d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-addressed/fixed.md#a-jump-of-two-is-a-real-boundary) paid for its span-one answer. Its fixed-point argument used the sign direction at slope one. The new proof extracts many directed gaps from slope two and uses short true subsets across the actual seed. [BAND and SYNTH's endpoint uses](envelope.md#one-step-on-the-seed) concern optional fillings. [SYNTH's two-position implication and gluing](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications) enter the large-deletion test. The new part there is the common large transition, its address change and the sparse endpoint inherited by both classes.
* Priority is open. I compared the public checkout starting at `09d2aaa29` with the shared program index, historical results, semantic and Lean search, the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and current primary texts. Terms included slice functions, monotone windows, paired layers, address shifts and fixed points. I checked references and citations under the Kardeş arXiv and DOI identifiers, Fathi's version DOI, Valiant's DOI and both identifiers for [Cavalar, Kumar and Rossman](https://arxiv.org/abs/2012.03883v2). The November 10, 2026 S2AG CS subset has incomplete references and citing years from 2020. Crossref links are from July 2026 and arXiv additions run through December 25. The Kardeş and Fathi records lacked local S2AG matches. Historical vectors were stale on some searches. There is no independent review of these new deductions.

## Verification and next decision

Run from the repository root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps
for f in envelope retain repeat move
do
  python3 -B "$p/$f.py" || exit 1
done
for f in Envelope Retain Repeat Move
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/$f.lean") || exit 1
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

The four finite replays include actual positive gate computations, failure examples and integer checks. The four Lean 4.19.0 files check 24 local lemmas with axiom reports using at most `propext`, `Classical.choice` and `Quot.sound`. These include both gap inequalities, the fixed-word iteration, the progress calculation and the crossing and alignment estimates. The full circuit constructions, cardinality estimates, probability argument and asymptotic assembly remain hand proofs.

**Next decision.** For a genuinely varying deletion at $`s=r-1`$, test positive separation only on the [joint classes after a large common shift](move.md#force-the-same-large-drop-at-a-fixed-address). An inverse-polynomial directed gap there for every pair of laws, at one fixed polynomial price, removes that escape by the stated gluing argument. Whether the ordinary premise provides any such supplier or separation remains open.
