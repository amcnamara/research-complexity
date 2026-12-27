# Evidence and scope of the circuit handback

## Conclusions and checks

| Claim | Evidence | Status |
|---|---|---|
| Exact lower-bound direction under arbitrary sharing, gate and bit costs, converse at each block size | [Separator](separator.md), [Covers.lean](Covers.lean) | Hand proof with the local gate step checked |
| Directed terminal rule and impossibility of a fixed ordinary decoder for any local maps | [Terminal rules](terminals.md), [Decoding.lean](Decoding.lean) | Lean checked under the stated hypotheses |
| Optimal local conversion equals box generation, with bounds at every length | [Refinement](refinement.md), [Covers.lean](Covers.lean), [finite enumeration](check.py) | Equivalence checked, numerical bounds by hand |
| Each reversed tuple retains at least half the full search cost up to rounding | [Reverse promises](reverse.md), [Reverse.lean](Reverse.lean) | Ranked graph construction checked, cardinality by hand |
| Four-gate separator and two-bit protocol with hard residuals on all four transcripts | [Transcript test](reverse.md), [finite checks](parity.py) | Hand proof and finite replay |
| Conditional two-address exponent on every bounded-degree expander and a total monotone extension | [Tseitin comparison](tseitin.md) | External formal premise and separate graph reduction, no independent verdict here |

The first prediction, before synthesis, was lossless pullback for a monotone circuit counting used ports, a possible $`m^k`$ refinement per clause sink and a failure on reversed unit outputs. The first two prices hold, with an exact no-split alternative at greater length. The negative result strengthens the example to arbitrary fixed sign-specific decoders. On the tuple encoding it also prices further computation after the output. The [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md) changes the available source exponent. It requires the rational degree certificate, and does not change any decoding rule.

The [SYNTH restriction on the CCC 2026 statement](images.md) applies to exact uniformity on distinct output words with a finite fair seed. The same check on a four-vertex parity graph gives 16 pairs of colliding tables. All reductions here are distribution free.

## Two controls independent of the parity premise

**Width only.** For a Boolean relation of subcube width $w$, [de Rezende and Vinyals, full version, Theorem 2.1, equation (5)](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=6) allows any positive integer $`u\le w`$ and gives the rectangle lower bound

```math
D\ge\left(\frac{m}{2Au\log_2(mn)}\right)^u
```

with an absolute constant $A$ absorbing logarithm conventions. Compare the [CCC 2025 version, Theorem 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6) and the [GADGET restriction proof](https://github.com/amcnamara/research-complexity/blob/afe4882c62105ab56dceb7c681a52f3d5093f383/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget/width.md). At $`m=\lceil(\log_2 n)^3\rceil`$ and linear width, take $`u=\lfloor m/(4A\log_2(mn))\rfloor`$ for large $n$. The base is at least two. Thus even without the newer polynomial calculus premise, the clause separator for a CNF with this width requires $`2^{\Omega((\log n)^2)}`$ monotone gates. With polynomially many clauses of bounded arity the port length is polynomial in $n$. At fixed $m$ this estimate alone is vacuous.

**Supplied narrow proof.** The [reviewed partial-address construction](https://github.com/amcnamara/research-complexity/blob/0e1e260bc135f65c08cc0b1313c2f02e3d499c5e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check/review.md) already fixes the tuple at each axiom sink. There is no further $`m^k`$ multiplier there. In particular a binary resolution proof of width $w$ with $L$ inferences gives at most $`(2m-1)m^wL`$ internal gates on the full singleton promise. At each resolvent and each assignment of its addresses, split on at most $m$ pivot addresses then on the selected bit. This determines a falsified premise, whose addresses are already known. Ignore unreachable branches. Weakening can wire directly to the narrower premise. Apply the binary gate conversion. The [regular four-occurrence control](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) with $`\Theta(u^3)`$ variables and $`O(u^2)`$ inferences of width at most six therefore has singleton length $`\Theta(u^3m^3)`$ and a separator with $`O(u^2m^7)`$ monotone gates despite its large integer certificate cost.

## Prior methods and model boundaries

* [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, ``2 and 8](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=22) explain the rectangle-DAG correspondence and reduction via a monochromatic cover. [Pitassi and Robere, STOC 2018, Definitions 2.9 and 2.11](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6) already give the canonical tuple refinement and the positive and negative word construction. The [earlier field comparison](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/transfer.md) records the possible split of a partition summand. Here the cost concerns routing in a binary DAG.
* [Folwarczny, Definition 1](https://arxiv.org/pdf/2201.05662#page=4) uses the opposite orientation of the two parties and full coordinate feasibility at sinks. Swap the parties and enlarge a directed sink to its entire coordinate rectangle. Our requirement of rectangular feasibility at internal nodes matters. In the [CSLib Krajíček protocol translation](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/DagProtocol.html), $k$ inner nodes with local communication $t$ have an upper conversion price $`(k2^t+1)2^{t+1}`$. A bound on $k$ with $t$ free would change the model. [Saraiva and Haeusler, LSFA 2026, p. 203](https://arxiv.org/pdf/2607.20186#page=1) establish dependency propagation for given path assignments in compressed derivations. This does not supply a binary rectangle cover for every pair in a shared node.
* The [archived reverse restart](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/restart.md) needs an ordinary protocol valid on modified words of a total monotone function. Our constant-gate example separates two images and gives no such guarantee. The box-basis comparison is in [refinement.md](refinement.md). The binary span source, later degree release and host reduction are attributed separately in [tseitin.md](tseitin.md).

On 27 December 2026 UTC the local search covered the programs, historical, public, Lean and artifact indexes using rectangle DAGs, Karchmer–Wigderson, canonical search, reverse differences and set generators, including semantic matches. Some historical vectors were stale. The academic graph reported S2AG CS v2 from 10 November, citing years from 2020, Crossref links from July and arXiv changes through 25 December. Reference and citation checks included the STOC and journal identifiers for GGKS, the Pitassi–Robere DOI, and the Folwarczny and Ellis–Sudakov arXiv records. The journal lookup for GGKS and some reference lists were empty. The STOC record had citing matches. Direct public text checks supplemented the indexes. No exhaustive priority search or independent CHECK verdict on these deductions is claimed.

## Replay

From the repository root run

```sh
d="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game"
python3 -B "$d/check.py"
python3 -B "$d/parity.py"
python3 -B "$d/images.py"
for file in Decoding Covers Reverse
do
  (cd lean && "$HOME/.elan/bin/lean" "$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The three Python checks use only the standard library. They are exhaustive on their specified finite domains. Besides the counts in the linked notes, `check.py` tests all 3,712 pair and block-size cases on two formulas and finds 16 sound single-bit maps with signed decoder choices among the 256 choices for contradictory units. All sound choices have constant Alice bit and agree on both mixed columns. The three files use the project Lean 4.19.0 pin. The individual notes list the `#print axioms` results. No external development is imported.

**Next decision.** Prioritize independent review of the two-address routing premise. For a distinct circuit test, ask whether every low-cost ordinary protocol on these images must retain a large residual on each of its transcripts under an explicit balance condition. Without a condition one can isolate one input pair first. The result here concerns a particular two-bit protocol and arbitrary fixed reversed singleton outputs.
