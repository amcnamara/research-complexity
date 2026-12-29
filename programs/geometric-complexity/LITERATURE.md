# What is already known

Literature review of 29 December 2026 · [Search and coverage](SEARCH.md) · [Decision](CONTROL.md) · [Sprint](sprints/cost-of-cancellation/SPRINT.md)

[Second review](SECOND-LOOK.md) adds the S, R, H and T7–T8 comparisons. Check these before opening work on sparse formulations, robust containment, covers or boundary tensors.

The most consequential prior work is **V4 §10.4**. It already spells out the lower-bound consequence for explicit binary families. V3 gives a second compilation theorem. Treat the connection as available infrastructure. The open work here is to construct the representations or find a geometric obstruction to both of them being cheap.

For the new Lean release see [G1–G3, including the classical six-label counterexample](GLN.md). It motivates a test of the proposed transfer without entering the proof as a dependency.

## Virtual formulations

These are the dependency identifiers for the opening argument. Publication refers to the linked edition. No external proof has an independent project verdict from this scan. Carry identifiers and hypotheses into dependent results. CLIQUE completeness, polynomial-time rational linear programming, elementary convex separation and LP duality are ESTABLISHED background.

| ID and status | Source and scope | What this changes |
|---|---|---|
| V1 · EXTERNAL-PUBLISHED | Hertrich and Loho, [SIAM J. Math. Data Sci., 9 Nov 2026](https://doi.org/10.1137/25M180130X), [v4, 28 May, Thm 4.1](https://arxiv.org/pdf/2411.03006v4). Their neural formulation bounds virtual extension complexity by four times network complexity in their model. | Use the virtual quantity when subtraction is allowed. Keep coefficient encoding and constructibility separate from counts. |
| V2 · EXTERNAL-PREPRINT | Black, Hertrich, Kober and Loho, [v1, 11 Oct 2026, Thms 1.1–1.3](https://arxiv.org/pdf/2610.15909v1#page=2). Exponential ordinary versus polynomial virtual size for their explicit odd-component family, existence of exponential virtual size for matroid base polytopes by counting, and extremal polygon bounds. | The [archive's charged-cut example](../../branches/charged-cut-proofs.md) already uses Thm 1.1. Counting supplies no explicit polynomially checkable hard family. Reproduce the easy cancellation before trying an invariant on $C_n$. |
| V3 · EXTERNAL-PREPRINT | Kolman, Koreček and Tiwary, [v1, 13 Dec 2026, Cor 1.5](https://arxiv.org/pdf/2612.21167v1#page=5). Nonempty rational families of polynomial dimension with a supplied polynomial vertex-coordinate bit bound have uniform polynomial-time integer-objective value evaluation iff rational extensions for $P_n+Q_n=R_n$ can be produced in polynomial time. In the integral case the equivalent max, plus and minus circuit characterization applies. | [Control](CONTROL.md#the-exact-implication) uses only the integral case. Their §1.2 distinguishes earlier integral results. Never charge for a separate LP per objective. |
| V4 · EXTERNAL-PREPRINT | Black, Hertrich, Kober, Loho and Stargalla, [Hexagon v1, 4 Dec 2026, Cor 1.4, §10.4](https://hexagonmath.org/pdf/2612.00451v1#page=5). For homogeneous continuous piecewise linear families with integral slopes of polynomial bit size under their indexing conditions, integer evaluation in FP/poly, polynomially encoded LP differences and polynomial-size binary max, plus and minus circuits with zero are equivalent. Their uniform versions require construction. | [§10.4](https://hexagonmath.org/pdf/2612.00451v1#page=25) includes the consequence for verifiable binary families. $C_n$ has integral slopes and dimension quadratic in $n$. Unrestricted real weights do not give the stated converse. |
| C1 · EXTERNAL-PUBLISHED | Kaibel and Weltge, [Discrete Comput. Geom. 53, 2015](https://doi.org/10.1007/s00454-014-9655-9), [v6, 25 Feb 2016, Thm 1 and proof](https://arxiv.org/pdf/1307.3543v6#page=3). Any rectangle cover of disjoint pairs avoiding singleton intersections needs at least $(3/2)^n$ rectangles. | This is the imported bound in the block argument. The ordinary correlation lower bound is already known. |
| F1 · EXTERNAL-PUBLISHED | Blaser, Brun, Salbu and Vågset, [Comput. Geom. 122, 2024](https://doi.org/10.1016/j.comgeo.2024.102102), [v2, 12 Aug 2021, Defs 2.1–2.2 and Thm 4.6](https://arxiv.org/pdf/2108.04563v2#page=14). Unweighted spherical minimum bounded chain decision is NP-complete in dimension at least two even at coface degree three. | Take dimension two over the binary field and allow all cycle inputs. This includes the hard instances. Treewidth and combined solution-size/coface-degree algorithms already exist. |

## Adjacent work and exclusion tests

The remaining entries are **comparators**. Their descriptions identify overlap, not imported proofs. Pin the actual theorem, version, date, assumptions and status before using any as a dependency. The [search record](SEARCH.md) distinguishes full statements from title and abstract screening.

### Circuits, geometry and signed decompositions

| ID | Closest work | Consequence for this program |
|---|---|---|
| C2 | [Rothvoß, matching](https://arxiv.org/abs/1311.2369), [Barez, Hexagon v1, Nov 2026](https://hexagonmath.org/pdf/2611.01434v1) and [V3, Cor 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) | Exponential ordinary formulation size coexists with efficient optimization and exact networks for matching. Use the same matching variant and objective domain in comparisons. |
| C3 | [Correlation polytopes of graphs](https://arxiv.org/abs/1806.00541) and [2026 hardness of other correlation problems](https://arxiv.org/abs/2605.02896) | Graph treewidth controls ordinary formulations in important regimes. Cone membership, sparse representations and support evaluation ask different questions. |
| C4 | [Brandenburg, Grillo and Hertrich, v2, Jun 2026](https://arxiv.org/abs/2410.04907v2) | Decompositions of piecewise linear functions on fixed complexes have a polyhedral theory. Counting pieces under a fixed subdivision needs a bound on arbitrary refinements and on lift cost. |
| C5 | [Braid compatibility](https://arxiv.org/abs/2502.09324), [discriminantal arrangements](https://arxiv.org/abs/2604.02480), [witnessing duality](https://arxiv.org/abs/2610.38281) | Check compatibility of intermediate fans, depth, and denominator restrictions. Depth obstructions for maximum alone do not address unbounded size versus polynomial size here. |
| C6 | [Jukna on tropical circuits](https://arxiv.org/abs/1406.3065), [monotone matching](https://arxiv.org/abs/2507.16105) and [binary-input ReLU depth](https://arxiv.org/abs/2606.18540) | Separating positive programs, monotone circuits or fixed depths must survive subtraction, unrestricted reuse and changing input domains. Test matching first. |
| C7 | [Björner, Goresky and MacPherson, PAMQ 2024, Thm 1.1](https://www.math.ias.edu/~goresky/pdf/BooleanPAMQ.pdf#page=2) and [topological bounds for arithmetic networks](https://arxiv.org/abs/1510.03387) | Boolean topological measures already multiply on disjoint inputs. Identify the diagonal map that reuses variables. Real semialgebraic membership bounds need a Boolean simulation. |
| C8 | [Compiled representations and width](https://arxiv.org/abs/1709.06188) and [optimal extended formulations from dynamic programs](https://arxiv.org/abs/2601.06947) | A structured decomposition theorem can power a restricted upper bound. Price the decomposition and check whether solutions or only values are preserved. |

### Filling and duality

| ID | Closest work | Consequence for this program |
|---|---|---|
| F2 | [Borradaile, Maxwell and Nayyeri, SoCG 2020](https://doi.org/10.4230/LIPIcs.SoCG.2020.21), [§4](https://arxiv.org/pdf/2003.02801v2#page=12) | Embedded unweighted 2-complexes in three-space already exhibit hardness. Separate APX-hardness from arbitrary constant-factor hardness under Unique Games. |
| F3 | [Black and Nayyeri, v3](https://arxiv.org/abs/2107.10339v3), [homology localization, journal edition](https://doi.org/10.1007/s41468-025-00212-0), [subsurface recognition](https://arxiv.org/abs/2203.07566) | Record exactly which graph carries treewidth. A homologous cycle, chain filling and homeomorphic surface allow different witnesses. |
| F4 | [Optimal homologous cycles and total unimodularity](https://arxiv.org/abs/1001.0338), [least spanning area and bounding chains](https://arxiv.org/abs/1012.3030), [multiscale simplicial flat norm](https://arxiv.org/abs/1105.5104) | Check integrality, coefficient domain and residual costs. A flat norm may pay for an unfilled remainder. A binary filling has no such option. |
| F5 | [Generalized flows and cuts](https://arxiv.org/abs/2106.14116), [homological hitting sets, ITCS 2023](https://doi.org/10.4230/LIPIcs.ITCS.2023.13) | Fractional duality can coexist with integral hardness. Hitting every representative differs from finding one cheap representative. |

### Scale, topology and rigidity

| ID | Closest work | Consequence for this program |
|---|---|---|
| T1 | [Obayashi on volume-optimal cycles](https://doi.org/10.1137/17M1159439), [minimal persistent cycles, SODA 2020](https://doi.org/10.1137/1.9781611975994.158), [geometric localization](https://arxiv.org/abs/2406.03183) | Distinguish lifetime, representative size, filling volume and enclosing radius. Name the exact quantity that tracks computation. |
| T2 | [Roos Hoefgeest and Slot, SoCG 2026](https://doi.org/10.4230/LIPIcs.SoCG.2026.87), [v1, Thms 1.6–1.7](https://arxiv.org/pdf/2602.23154v1#page=6) | Robustness of a bar against outliers already has a homological cut interpretation. The tractable degree-zero and hard positive-degree cases are useful controls. |
| T3 | [Interleaving distance](https://arxiv.org/abs/1811.09165) and [presentation distances](https://doi.org/10.1007/s00454-025-00744-3) | A proposed distance can itself require a difficult optimization. Computing the invariant cannot be treated as free in an algorithm. |
| T4 | [Morse matching inapproximability](https://arxiv.org/abs/2109.04529) and [Philip and Vågset, v2, Jun 2026, Remark 2 and main bounds](https://arxiv.org/pdf/2603.05406v2#page=3) | The latter gives a single exponential in $k\log k$ algorithm for regular CW complexes at Hasse treewidth $k$ with a conditional ETH barrier. Test preservation of boundary cost even when a matching is supplied. |
| T5 | [Quantitative PL bordism](https://arxiv.org/abs/2311.16389), [quantitative null-cobordism](https://arxiv.org/abs/1610.04888), [volumes of nullhomotopies](https://arxiv.org/abs/2510.00159) | Existence of small fillings under geometric hypotheses does not provide an efficient map inside a prescribed complex. Price the map and every intermediate boundary. |
| T6 | [Undecidable extendability](https://arxiv.org/abs/1302.2370), [robust satisfiability via sphere extension](https://arxiv.org/abs/1402.0858) and [noncrossing rigidity](https://arxiv.org/abs/2510.17737) | Check dimension, domain and witness encoding. A continuous realization or an undecidability theorem cannot be substituted for a polynomial Boolean witness. |

### Boundary compression and statistical mechanics

| ID | Closest work | Consequence for this program |
|---|---|---|
| B1 | [Krauthgamer and Rika, Thms 1.3 and 1.6](https://arxiv.org/pdf/1207.6246#page=4), [planar exponential examples](https://arxiv.org/abs/1706.06086) and [laminar terminal inequalities](https://arxiv.org/abs/2310.11367) | Distinguish any stored summary, a mimicking graph and a solver seeing the whole input. Exponential cost in terminal count may fit the input length. |
| B2 | [Sheng and Xiao, v1, Dec 2026, Thm 1.1](https://arxiv.org/pdf/2612.22821v1#page=2), [vertex variant, Nov 2026](https://arxiv.org/abs/2611.07880) | The first reports deterministic edge multicut compression to at most $\kappa^6+\kappa$ edges for total terminal degree $\kappa$ in undirected unweighted graphs. Terminal count, total degree, capacities and vertex deletion must stay separate. |
| B3 | [Jansen and Wulms on protrusion replacement](https://arxiv.org/abs/1609.09304), [spectral simplicial sparsification](https://arxiv.org/abs/2502.07558) and [spectral CSP sparsification](https://arxiv.org/abs/2504.16206) | Counting equivalence classes is an established technique. Specify additive offsets. Approximate spectral guarantees require a rounding and gap theorem for exact responses. |
| B4 | [Ground-state logic in Ising lattices](https://arxiv.org/abs/1204.1084), [universal classical spin models](https://arxiv.org/abs/1406.5955), [modular emulations](https://arxiv.org/abs/2407.13428) | Universal simulation already exists. Require one simulation for every boundary assignment and track degeneracy, auxiliary spins, precision and the cutoff. |
| B5 | [Tensor contraction and treewidth](https://arxiv.org/abs/quant-ph/0511069), [planar Holant dichotomy](https://arxiv.org/abs/1505.02993) and [Hamiltonian coarse-graining](https://arxiv.org/abs/2602.08502) | Separate exact counting from zero-temperature minimization. A selected contraction order or numerical renormalization is a comparison model. |

### Signed geometry inherited from PPAD

| ID | Closest work | Consequence for this program |
|---|---|---|
| P1 | [Friedl et al., §4](https://arxiv.org/pdf/quant-ph/0505185v1#page=5), [Chen and Deng](https://doi.org/10.1016/j.tcs.2009.07.052) | Signed incidence cancellation and planar Sperner complexity precede this program. |
| P2 | [Kontogiannis et al., v3, 26 Oct 2026, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) and [Ghosh, Goldberg and Hollender, v1, 8 Dec 2026, Thm 1.3](https://arxiv.org/pdf/2612.13114v1#page=3) | An endpoint correspondence with signs and a parsimonious equilibrium reduction already exist. Neither automatically implements a prescribed midpoint, vote multiplicity or charge promise. |
| P3 · excluded | [Chakraborty, withdrawal, 10 Sep 2025](https://arxiv.org/abs/2307.08724) | Do not use the analytic degree claim. A withdrawn record can still have an apparently affirmative abstract. |
