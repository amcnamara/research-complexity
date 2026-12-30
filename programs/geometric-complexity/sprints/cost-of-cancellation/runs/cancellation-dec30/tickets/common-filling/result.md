# One boundary for both observations

**FILL · Candidate for [fill](../../../../../../OBLIGATIONS.md).** Yes, if a mark reads one specified side of a filling. A bounded subdivision of the reviewed marked space suffices. One fixed simple boundary in a two-complex with $`\Theta(a^2)`$ triangles and coface degree at most three realizes the entire reading hull. Every filling uses half the triangles. The minimum *ambient* area of this boundary is itself $`\Theta(a^2)`$, even allowing the triangles outside the two-complex. This order is necessary under redesign for equal-area fillings projecting onto the full triangular dictionary.

The same cells give both matching winners at order four, the full correlation face, and the two port projections. The construction requires the distinction between the prescribed total boundary and the trace on a chosen sheet. Reading just the former would give a constant. The conclusions concern price transport and a restricted cost of representation. They provide no method to optimize an arbitrary instance.

| Question | Evidence | Limit |
|---|---|---|
| Can one filling model carry all the old marks? | [Construction and full inverse](common.md) · [seam equations](Pages.lean) | The PL construction uses the local incidence distances of the reviewed layout. No pre-existing selection of allowed triangles is assumed. |
| What happens to the ties? | [Two endpoint maps](faces.md) · [checks](checks.py) | The prefix weight keeps exactly the matchings avoiding edge $12$. Distinct covering classes can give a single filling. Deleted products can lose mixed points. |
| What survives a different implementation? | [Ambient lower bounds](ambient.md) · [formal steps](Classes.lean) · [finite controls](control.py) | Any face of an entire binary filling hull in a closed triangulated mod-two homology three-sphere and any fixed affine projection. The stronger dictionary bound requires its complete image. |

## The price that survives addition

Let $T$ be ambient tetrahedron count, $A$ the minimum ambient triangle count for the boundary and $`\Delta`$ the range of **unit** costs over all allowed fillings. If a fixed face projects onto $`C_a+Q`$ with any nonempty polytope $Q$, then

```math
\max(0,A-1)+\Delta+\log_2(T+1)\ \ge\ a .
```

The [stronger statement](ambient.md#quantifiers-and-costs) counts tetrahedra meeting an ambient witness and allows arbitrary positive reference weights. It permits unit error in the support difference on a specified integer box. The proof controls the number of affine cubes needed to cover the generating configurations. On the correlation price line every cube supplies at most $T+1$ pieces. There is no restriction on the number of vertices or cost of the subtracted summand.

For exact matching alone at zero spread the same geometric argument forces ambient area of order at least $`a\log a`$. This is a reason to keep the price distinct from running time. Signed affine postprocessing, an unrestricted lift or merely replying to one query need not expose any such simultaneous filling. The first missing implication would have to turn one of those representations into a fixed face and price map with a small *combined* geometric budget. Even polynomial cell count alone would not contradict the bounds.

**Next test.** Under a fixed local operation that replaces a filling by another one, bound both the area of a witness spanning the old boundary in the new ambient space and the spread over *all* the new fillings. Test the inverse on one subdivided disk and one pair annulus. A map only between selected minimizers does not justify the spread comparison. For review, test the PL seams and the arbitrary-face cube bound separately. Do not infer an unrestricted lower bound from either.

## Attribution

* The [host review](https://github.com/amcnamara/research-complexity/blob/bd8ae21306fee3b65393bfeaf35a3c0badacad3c/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md), the [old maps](https://github.com/amcnamara/research-complexity/blob/8e1ef549228e75845525898c0b52a5d73d57f770/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) and the [parabolic test](https://github.com/amcnamara/research-complexity/blob/bb5e533ce46c6439ec5c783fd82d2e5d04d83891/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) predate this ticket. Only the first supplies the reviewed simultaneous monodromy assertion. The other two supply prior arguments. The [two](https://github.com/amcnamara/research-complexity/blob/d4db31edbfa303d83a1a78e3e0998a5a488641fb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) [closeouts](https://github.com/amcnamara/research-complexity/blob/d4db31edbfa303d83a1a78e3e0998a5a488641fb/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) distinguish these inputs from the separate one-class theorem.
* [Rytíř, arXiv:1212.1056v1, Theorem 1.4](https://arxiv.org/pdf/1212.1056v1#page=3) characterizes binary codes representable by three-space triangular configurations with coordinate deletion and preserved dimension as graph cut spaces. Our abstract readings are exactly the cut space after adjoining a reference vertex adjacent to all bits. Thus realizing this binary code abstractly, even with a unique preimage after deletion, is a baseline. We also require the prescribed geometric loops and local sides, a balanced affine translate with one simple boundary, and costs on the full real hull.
* [Borradaile, Maxwell and Nayyeri, arXiv:2003.02801v2, Lemmas 3.2–3.3 and 4.1](https://arxiv.org/pdf/2003.02801v2#page=7) supply the cut and thickening comparison. [Blaser et al., arXiv:2108.04563v2, Theorem 4.6](https://arxiv.org/pdf/2108.04563v2#page=14) is the unweighted spherical decision comparison. [The installation](common.md#closest-comparison) specifies the different costs. Neither hardness nor a new optimization algorithm is an input here.
* The optional positive-minima argument uses classical lattice structure. Compare [Picard and Queyranne](https://doi.org/10.1007/BFb0120902) and [de Berg, López Martínez and Spieksma, arXiv:2303.07290v3, p. 4](https://arxiv.org/pdf/2303.07290v3#page=4), including the earlier attribution to Escalante. The original report text was not fully accessible. The required uncrossing and implication descriptions are proved here. [Kaibel and Weltge, arXiv:1307.3543v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) is needed only for the positive-minima extension estimate with fractional images. The main area bounds are elementary given the stated geometry.

I searched the shared program and historical indexes, semantic index and academic graph for marked boundaries, dual cuts, binary geometric representations, minimum bounded chains, signed balance, minimum-cut lattices and parabolic projections. Coverage included arXiv metadata release 316 through 29 December 2026, S2AG CS v2 of 10 November 2026 with the 2020 citing cutoff and Crossref-to-arXiv July 2026. The local citation check included both directions for the two bounded-chain preprints and [SoCG](https://doi.org/10.4230/LIPIcs.SoCG.2020.21) and [Computational Geometry](https://doi.org/10.1016/j.comgeo.2024.102102) identifiers, the [correlation bound](https://doi.org/10.1007/s00454-014-9655-9) and its preprint, and the two lattice leads and Rytíř where indexed. The SoCG and Picard–Queyranne DOIs had no local citation match. The Rytíř preprint had metadata but no Crossref citing match. Missing text and citation updates were requested through the shared queue. Journal versions, older topology and later citations remain incompletely matched. **Priority is open.**

## Replay and status

Run from the checkout root with assertions enabled.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-filling
python3 -B "$d/checks.py"
python3 -B "$d/control.py"
for file in Pages Classes; do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Endpoint tests](faces.md#coverage-and-multiplicity) describe the surface model. The second script uses the boundary of a single four-simplex and all choices of at most two forbidden triangles. It checks $3584$ cases, including $1680$ where a reference filling uses forbidden triangles. It also checks $635$ local two-state families on three labels and $333$ strict midpoint gaps. These checks cover finite identities and examples.

Lean 4.19.0 reports no axioms for `trace`, `determined` or `crossing`, only `Quot.sound` for `exact_image`, `unique` and `separates`, and `propext` and `Quot.sound` for `square`, `midpoint` and `forest`. The last three are integer arithmetic checks. The geometric, real and asymptotic results are author proofs without independent verdict or complete formal verification.
