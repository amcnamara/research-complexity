# How many comparisons survive finite integer prices?

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · Author candidate, open to independent review

**Yes, the bound survives arbitrarily thin activation cells.** For the correlation hull $`C_n`$ in $`D=n(n+1)/2`$ singles and unordered products, the [historical argument](audit.md) works as stated. There is a stronger finite test.

## Main statement

Fix $`0\lt\gamma\le1`$. On **every** integer price $w$ with $`\|w\|_\infty\le\lfloor n^\gamma\rfloor`$, approximate the scalar support $`h_{C_n}(w)`$ within absolute error one. Allow a different finite deterministic acyclic graph per length, arbitrary real affine gates and biases, signed reuse, skip wires and any depth. Count each physical binary maximum once. The same claim holds with any one finite convex function added to the target before testing. Then the number of maxima satisfies

```math
G\ge(\gamma/2-o(1))n^2\log_2 n .
```

In particular **linear radius** suffices for the leading coefficient $`1/2`$. This is an author proof. It needs neither a bound on internal precision nor a lift conversion. It calls no matching or optimization oracle.

1. [Counting lemma](reflection.md). On one weak branch, two centers with comparable slacks would force the reflected third probe to use the same affine function. The contradiction is visible in three values alone. A rank and normalized determinant argument controls arbitrarily small real slacks without charging the bits of a gate coefficient.
2. [Simultaneous ties and price size](groups.md). Data groups play different roles in different winners of one objective. The same price contains independent orders on almost every pair. The explicit integral coefficients, all ties and six-unit gap at reflections give the stated bound using step 1.
3. [Adverse change of coordinates](audit.md#what-survives-a-change-of-coordinates). For any prescribed radius a unimodular map can leave one maximum exact throughout the box. Transport the probes, the errors and the cost of the inverse.

**Separate consequences.** With scalar polyhedral value calls, [the combined inequality](calls.md) replaces $G$ by $`G+(\log_2\varphi)B`$, where $`\varphi=(1+\sqrt5)/2`$ and $B$ sums the inequality counts over physical evaluations. It uses McMullen's upper bound theorem. In particular an arbitrary convex negative term can be free if the one charged positive envelope approximates the sum. Separately, [the finite-depth restriction](depth.md) has an exponential ordinary envelope lower bound on a ternary terminal grid, using Braun et al., Lemma 4. The input box still pays the layer factor $`J^d`$. The explicit older base $`3/2`$ has a different sufficient radius. Neither consequence is an assumption of the main statement.

**Ceiling.** The log base two of the entire set of input prices is $`D\log_2(2\lfloor n^\gamma\rfloor+1)=(\gamma/2+o(1))n^2\log_2 n`$. The separated centers attain this scale even before counting branches. Distinguishing individual inputs by records alone cannot give a larger leading constant on this grid. It gives no corresponding upper bound on circuit size. To exceed this scale, the next test should constrain which *families* of real rows one physical gate can realize after different earlier choices. Counting each induced row as a distinct maximum fails for $`g=\max(0,y-\sum_{j=1}^r\max(0,x_j))`$. Its one final gate has $`2^r`$ different comparison gradients on open sets, and switches sign in each as $y$ varies. This control survives signed reuse and requires no hard target.

## Attribution and source coverage

* [The launch comparison](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` and [the overlapping orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` already give the grouped leading constant in the all-real model. Count that conclusion once. The historical [grid result](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/result.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` gives $`1/4`$ at a larger polynomial radius. The distinct claim here is the radius-dependent finite bound.
* [Castillo and Ferroni, v1, 27 August 2026, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) already obtain permutation facets via triangular heights in a specially constructed binary hull. [Cook, Hartmann, Kannan and McDiarmid, 1992, Theorem 2.1](https://doi.org/10.1007/BF01191202) already use dyadic reflecting sets, with rational inequality encoding length in the vertex bound. [Averkov et al., v1, 8 November 2019, p. 2](https://arxiv.org/pdf/1911.03511v1#page=2) give the flatness comparison for the historical proof. None of these results is needed as an external premise of the new scalar count.
* [Masden, v1, Theorem 14](https://arxiv.org/pdf/2207.07696v1#page=4) treats sign records of ReLU cells. [Montúfar, Ren and Zhang, v2, Theorem 3.12](https://arxiv.org/pdf/2104.08135v2#page=11) bound deep maxout regions. The issue here is how many integer order centers **within** a single weak branch can coexist. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) give a factor-four bound on virtual extension complexity from their exact network complexity. The finite-error promise here only constrains a specified grid.
* [McMullen, 1970](https://doi.org/10.1112/S0025579300002850) is an established input only to [the tighter call count](calls.md). [Braun, Fiorini, Pokutta and Steurer, v3, 16 May 2014, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) is an external published input only to [the ternary depth conclusion](depth.md), with the [journal record](https://doi.org/10.1287/moor.2014.0694). [Kaibel and Weltge, v6, 25 February 2016](https://arxiv.org/pdf/1307.3543v6#page=3) supplies the historical exact rectangle count. These external results were consulted, without independent reproof.
* Project and cumulative semantic searches used thin sections, grid activations, integer hulls, reflecting sets, ternary slacks, corruption and unbounded polyhedra. Title, reference and citation scans used arXiv release 316 with changes through 29 December 2026, S2AG CS v2 of 10 November with citing years since 2020, July Crossref links and partial dated updates. The Cook et al. DOI had 35 local S2AG citations and no outgoing matches. The maxout preprint had 48 incoming and 40 outgoing, with the SIAM DOI unresolved there. The Braun et al. preprint and journal DOI shared 17 incoming and zero outgoing S2AG matches. The McMullen DOI did not resolve in that index. The literature queue was asked for the Cook et al. citation update and arXiv pages 2104.08135 and 2006.10847. Snapshot gaps, editions and parallel work leave priority open.

## Replay and limits

From the checkout root run

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/thin-cells
python3 -B "$t/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Reflection.lean")
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

[Exact checks](checks.py) include a tilted lower-dimensional segment, 223 rank drops and four same-rank contractions, 867 changes up to relabeling, 3,984 tied prefixes on three groups of size 16 and 32, adjacent rank mistakes, invalid flags, partial banks, 16,049 unimodular pullbacks, 27,675 ternary row-column tests, 17 tied cones on an unbounded example and upper-bound arithmetic through 100 inequalities. The code exercises small instances and selected defects. It does not exhaust all competing words or prove a universal bound.

[Lean 4.19.0](Reflection.lean) verifies the affine gap, the scaled-minor estimate given a Bézout certificate, the volume contraction given the basis expansion and replacement bounds, an invalid-flag inequality, the ternary residual and the six-bit group bound. The six axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. Rank, determinant identities, geometry, group construction, global counting, LP duality and depth transfer remain mathematical arguments.

Historical replays used `probes.py`, `controls.py` and `Grid.lean` in the linked grid ticket and `integer_layers.py` and `IntegerLayers.lean` beside the [integer depth report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. They reproduced 660 order arrays, 2,640 midpoint tests, 1,440 tilted-plane cases, 43,435 matching midpoint pairs, 27,968 binary completions and 5,460 terminal pairs. The seven historical Lean checks passed under the same trust and warning flags. These replays supply no independent verdict.
