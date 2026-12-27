# Handback for GAME on the charged component

**Decision.** Known simultaneous reversals restricted to implications leave precisely the full one-bit product vertex problem on the charged component, within a universal factor. This holds at every list length, even if other components or the discarded edges are much larger. It takes no assumption about the enforcer assignments or a protocol transcript.

Use the four-occurrence family $R(N)$ with singleton charge and its original grouping and padding. Delete from the raw graph each edge with a named implication port, and let $C$ be the component of the charge. Write $n$ for its order, $w$ for its treewidth and $P(C)$ for its optimum binary covering DAG for a defective vertex. Count all physical nodes including sinks. Let $S$ be the corresponding optimum for any violated clause on the original full private inputs restricted just by the named misses. Then

```math
2n-1\le P(C)\le S\le1024P(C)\le1024(3n-2)2^{2w+3}.
```

For an absolute constant $b$ the published lifting and grid theorems suffice to give

```math
\log_2(2S)=\Omega\left(\log_2(2n)+\frac{w^{1/36}}{\log_2^b(2+w)}\right).
```

Thus a polynomial power of treewidth in the exponent survives arbitrary sharing and subdivisions. The power improves to $1/9$ with the fixed-range external degree release and to $1/6$ if one also uses the sixth-power excluded-grid preprint. The logarithmic powers can change. With that degree release and a fixed excluded minor, the logarithm of twice the cost is $`\Theta(w+\log(2n))`$.

| Record | Main step |
|---|---|
| [Component comparison](local.md) | Lower by duplication and zeros. Upper by checking just the reported star, using an oriented copy discrepancy or a forced bad helper. |
| [Tree decomposition](upper.md) | Split by Alice's new boundary bits. Bob's side imposes a single parity equation per state. |
| [Planar crossing](crossing.md) | Six vertices exchange two arbitrary products by local XORs. A border path brings the singleton to the intended terminal from any grid-model entry. |
| [Two lower-bound routes](lower.md) | Price the full Index source, the subcubic routing graph, the square **side** needed for its layout and the excluded-grid theorem separately. |
| [Matched instances](families.md) | Two planar spanning residuals have identical order and cycle rank. One costs linear size. At wall parameter proportional to the WIDTH side the other exceeds polynomial size even using only published inputs. |

## Transfer to the separator

Keep [the original product ports](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/receivers.md#a-smaller-product-separator) for all clauses. Each port tests all required ones on both sides and divides the required zeros between them. Alice's positive bit is her test result and Bob's negative bit complements his test result. Take only the images of the two sides satisfying the respective named misses. The sides are independent. Every forward difference decodes a failed clause, and any common failed clause on a rectangle has a common forward coordinate. Indeed each required zero has a side that is always zero there by crossing. Reversals give no extra information beyond these promised side restrictions.

The [two gate conversions](https://github.com/amcnamara/research-complexity/blob/f4a807302bbf9d9db9d8b1365f8577299579111a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/consequences.md#promised-monotone-gate-counts) therefore apply on the nose. The minimum $G$ of binary AND and OR gates with free inputs, constants, fan-out and arbitrary redesign equals the minimum **internal** count. Pull back the gate rectangles in one direction and use a common forward port per whole sink in the other. Since a reachable binary graph has at most one more terminal than internal nodes,

```math
(S-1)/2\le G\le S.
```

These implications concern the monotone promise. With even one named reversal, negating that coordinate gives unrestricted separation for one gate. No distribution, distinct-image sampler or lower bound on unrestricted circuits is needed.

## Verification record

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component
for f in local states layout families
do
  python3 -B "$d/$f.py"
done
for f in Local Crossing
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d"/*.md
```

* [local.py](local.py) checks every helper assignment at zero switch, using all six output labels. Across private copy and switch strings it checks 576 directed disagreements and finds 190,464 descent-helper exits, 65,536 named-source exits and 63,488 direct implication exits. Each named source is tested individually, since an arbitrary list may select any one such witness per edge.
* [states.py](states.py) constructs the shared states for a path, a subdivided star the complete graph $`K_4`$ and the complete bipartite graph $`K_{3,3}`$. It checks the root, every reachable binary cover and full terminals by input masks. On the latter graph there are 262,144 input pairs, 388 reachable states and test nodes including leaves, and 74 nodes with multiple parents. This checks the DAG for given vertex trees. The tree extraction is a hand argument.
* [layout.py](layout.py) uses full two-address Index on $`K_4`$ minus an edge with singleton charge at a degree-two vertex, giving a 72-vertex, 105-edge guest. Alice factors are truth tables on all 32 address words. Bob factors are affine forms on the ten private bits. Comparing all coefficients for every Alice word checks all 32,768 input pairs at once. Two edge orderings in squares of side 1,512 give 1,630 and 5,629 crossings and 159,672 and 228,159 used vertices. The test checks the wire geometry, degree, and parity identities at **every** used position including the terminal and the selected and unselected tuples. The extra input at the north access point is the incoming constant one. No asymptotic lower bound is inferred at range two.
* [families.py](families.py) builds the two matched spanning graphs on the actual shear hosts at sides $75,101,127,151$. It checks connectivity, membership of every used edge, equal edge counts, ranks $4,9,16,25$ and the square-grid contractions. The largest pair has 182,408 vertices and 182,432 retained edges apiece.
* Lean 4.19.0 checks [Local.lean](Local.lean) for the local misses, paths, enforcer and price arithmetic, and [Crossing.lean](Crossing.lean) for the switch, entry split, parity identities and layout budget. The crossing identity uses no axioms. The files report at most `propext` and `Quot.sound`. Remaining graph arguments and the composition of the maps are hand deductions. The external proof release has not been rebuilt. No independent review is claimed.

## Related results and first gap

This extends [the small-support component criterion](https://github.com/amcnamara/research-complexity/blob/f4a807302bbf9d9db9d8b1365f8577299579111a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/components.md) in the special case of implication labels. The general-list criterion permits other types of ports. Here the number of marked raw edges has no smallness hypothesis. In the hard direction the raw source, address routing and gate transfer are credited in the proofs. The added crossing argument is specific to independent product maps with separate local functions, including constant bits.

[De Colnet and Mengel](https://arxiv.org/abs/2103.09609) and [Itsykson, Riazanov and Smirnov, SAT 2022](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SAT.2022.6) relate treewidth to regular resolution on Tseitin formulas. A regular resolution lower bound alone does not bound the size of an arbitrary overlapping product-rectangle DAG. The [earlier local-treewidth comparison](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/sharp.md#comparison-with-local-treewidth) addresses a different public restriction of Index columns.

Searches used the shared semantic index with stale local vectors, the program records and primary papers on Tseitin width, grid minors, lifting and crossings. The local S2AG CS snapshot is dated 2026-11-10, with citing years from 2020 and abstracts from 2018. Crossref-to-arXiv coverage runs through July 2026 and arXiv metadata updates through December 25. Bidirectional probes included arXiv 1901.07944, 2611.16755 and 2103.09609 and the CCC 2025 and SAT 2022 DOIs. The journal DOI for Chuzhoy and Tan and the November 2026 preprint lacked resolved S2AG IDs in these queries. Older references and later revisions may be missing. Priority remains open.

The remaining quantitative question is a linear lower exponent in treewidth on arbitrary charged components. The present layout uses a grid minor whose side can be much smaller than the treewidth. The matched comparison gives no extremum over lists of a fixed length.
