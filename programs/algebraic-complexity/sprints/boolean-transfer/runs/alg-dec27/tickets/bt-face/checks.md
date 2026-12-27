# FACE verification and comparisons

The [face classification](faces.md), [fixed-dimension refinement](auxiliary.md), [matching obstruction](matching.md) and [two boundary reductions](boundary.md) are candidate hand arguments. The changes concern the `face` obligation only. The uniform ordinary lower bound required by [the register](../../../../../../OBLIGATIONS.md) remains open. No independent verdict or priority claim is implied.

## Replay from the repository root

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-face
python3 -B "$d/cube.py"
python3 -B "$d/fiber.py"
python3 -B "$d/matching.py"
for file in Perturb.lean Transition.lean
do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$file")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [Cube enumeration](cube.py) checked 508 ordinary and 18 oriented instances by exact arithmetic, including both Boolean traces and exact faces.
* [Lifted faces](fiber.py) checked all 14 nonconstant two-bit predicates with a single auxiliary variable. Lift the ordinary unit body by $`0\le u\le d_y(z)-1`$ for every reject $y$. With a common relaxation by $1/8$ the two diagonal predicates each retain a hidden diagonal. With successive powers of $1/8$ the only 0/1 face images are the predicted cubes. The test checks hull membership of every projected face vertex, allowing redundant fractional images.
* [Graph checks](matching.py) tested all 32,768 labeled graphs on six vertices. There are 27,449 edge covers, 27,289 graphs with even components, 1,024 odd factors, 15 perfect matchings and 16 maximal rejects for the even-component predicate. All 491,295 matching versus nonmatching pairs reconstructed at unit shift from the same 15 incidence features. Smaller shifts add a constant obtainable from a star. The test also checks parity factors on words through length seven, the masks for odd cuts, the two-triangle witness, sample edge-cover columns and choices of added and deleted edges. The fractional bridge checks include exact routing, parity mixtures and capacities on 6, 10 and 14 vertices.
* [Perturb](Perturb.lean) checks signed-digit noncancellation. [Transition](Transition.lean) checks the nonnegative local charge, telescoping, unit residual and exact-one star identity. All six `#print axioms` reports in Lean 4.19.0 list only `propext` and `Quot.sound`. The general polyhedral proofs, test-to-factor maps, costs, literature and quantitative conclusions remain outside these declarations.

## What is inherited

* [Hrubeš, 2020, Theorems 2.3, 2.5, 3.16 and Lemmas 3.3–3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf) give the established shift and separation comparisons. The implication used is from a small separator to low rank at **some** margin. Low rank need only give a small intermediate polyhedron in the reverse direction. We use no size upper bound for the largest body itself. The older [decision-face comparison](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/branches/decision-faces-for-the-public-clause-activations.md) used one-sided clause permissions and a precision restriction. Those are different inputs.
* The convex hull construction is the usual disjunctive formulation, as in [Angulo et al., September 2013, Section 2](https://www2.isye.gatech.edu/~sdey30/forbidden.pdf#page=2). [Rothvoß, journal version v4, 17 March 2017, p. 3](https://arxiv.org/pdf/1311.2369v4#page=3) supplies the established exponential lower bound in the number of vertices and states the perfect matching description. The odd-cut description of the join dominant and the hard matching face are standard, recorded by [Walter and Weltge, v1, 25 May 2018, equations (1)–(2)](https://arxiv.org/pdf/1805.10325v1#page=4).
* [Braun and Pokutta, v6, 5 August 2015, pp. 9–11 and Theorem 3.1](https://arxiv.org/pdf/1403.6710v6#page=9) give the established fixed-perturbation comparison. Their slack is half the shifted crossing count with the complementary parameter. [Part, v1, 31 October 2026, Theorem 4.2 and Appendix A](https://arxiv.org/pdf/2611.01055v1#page=48) uses the same oriented matching and odd-factor overlaps for a mixed-product **formula** test. The preprint also reports a sufficient range down to $`c\log\log m/\log m`$ for graphs on $2m$ vertices, $`c\gt8`$ fixed. We do not rely on this quantitative refinement, and it supplies no bound for arbitrary vanishing shifts.
* The supervisor's fixed-auxiliary control motivates [the simultaneous perturbation](auxiliary.md). The [published trace proof](https://github.com/amcnamara/research-complexity/blob/5f06a0e730b43a2d141e75dead024d5f45c34505/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/Factor.lean) already abstracts the price telescope. [The comparison](boundary.md#ordinary-distance-is-cheap-if-even-one-side-is-extreme) gives the column masks needed for one shared trace system. The claims tested here are the graph applications and restrictions. No positive edit budget follows from the root price one.

The 27 December 2026 UTC search included the program index, semantic search with lexical fallback for stale local vectors, direct historical and Lean source searches, and the local academic graph (S2AG CS 10 November 2026, arXiv 316 updated through 25 December, July Crossref). Terms included separating polyhedron, shifted Hamming, forbidden vertices, odd factor, odd cut and fractional perfect matching. Reference and citation probes included the Hrubeš DOI, arXiv 2105.11996, 1311.2369, 1403.6710 and the separate journal DOIs, plus 1805.10325 and 2611.01055. Some reverse lists were empty. Live primary-text checks supplemented the partial snapshots. No exhaustive priority search, reproduction of external proofs or independent Lean library audit was made.

## Decision boundary

Park an ordinary lower bound based on just the matching face, even with adaptive inequalities on a shared choice of lifts. For an increasing predicate, a new ordinary argument must account for reverse disagreements. For the even-component example, a separate **monotone** question survives. The full oriented optimum is within $2N$ factors of the shifted odd-factor versus odd-cut optimum, pointwise in the shift. A distinct subsequent test would bound that matrix below the published shift range or give a small factorization along a vanishing sequence. The ordinary flow construction does not do that.
