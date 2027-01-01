# SQUARE · Separate extensions can fail to compose after every common map

[Tensor prices](../../../../SPRINT.md#two-independent-receiving-tests) · [transfer](../../../../../../OBLIGATIONS.md) · 1 January 2027 · candidate method obstruction

**Decision.** Large row spaces that pass every individual exterior length equation do not force simultaneous norm composition, even if the analyst can first change the output while preserving all observed lengths. The obstruction holds for a single cheap vector against every common linear map. A second family bounds even arbitrary functions of the output. No example here separates monotone structured circuits from compatible squares.

## Main candidate for review

On $n$ Boolean bits let $`f(x)=4^{|x|}`$ and use the $`n+1`$ signed unary products

```math
 z(x)=\frac{2^{|x|}}{\sqrt{n+1}}(1,1-2x_1,\ldots,1-2x_n).
```

This is one vector on any common tree. The source takes linear size, and $`O(n^3)`$ edges suffice for all explicit squares and their sum. For every block $A$, the joint rows across all exterior words and output coordinates span $`|A|+1`$ dimensions. Every row combination has squared length at each exterior word proportional to the prescribed exterior factor, with a single constant for that combination. This holds at every cut simultaneously.

Choose **any** real matrix $M$ such that $`\|Mz(x)\|^2=f(x)`$ for every observed word, then any partition. Multilinearly extend the mapped table on the block word spaces. Even after arbitrary linear substitutions into the mapped row spans, the resulting vector cannot have squared norm a positive constant times the product of local squared norms with two or more local dimensions above one. The obstruction also holds for independent left and right substitutions in the polarized test. The real proof needs only that two weighted sums can be made zero, on two sites, forcing every amplitude term to vanish. It imposes no agreement on tuples mixing synthetic and observed inputs. [Proof, operation costs and two-cut controls](kernels.md).

The [earlier projection escape](https://github.com/amcnamara/research-complexity/blob/4b53cc4cbac92bb7dfb66882789361bf9322734c/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square/mixed.md#escape-by-changing-the-output-map) restores a single large space while losing the other. The example above already passes all the separate tests before the map. It rules out the stronger simultaneous conclusion even with that advantage. The [earlier obstruction](https://github.com/amcnamara/research-complexity/blob/4b53cc4cbac92bb7dfb66882789361bf9322734c/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square/result.md) applied to general positive tables with an initial solution but required agreement at observed exteriors. That broader source quantifier is lost here.

## Where the result extends

These are separate designs. In each case just one design faces all the maps and cuts in its claim.

* [Positive tilted factors](kernels.md#two-directions-attainable-three-impossible) give rank $`2(k+1)`$ on each $k$-bit factor, with the whole row space passing separately on both sides of every product cut. Every linear map leaves at most one block able to exceed two dimensions in real composition. One paid projection attains two everywhere. The factors can even require exponential size for signed scalar roots, using the [earlier generic tilt argument](https://github.com/amcnamara/research-complexity/blob/0669c5d9937e94db635d4e95c3d74c44fa842342/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/tilt.md#scalar-roots-behave-differently).
* [A weight and group sum](slots.md) give individual ranks at least $`|A|+1`$ at every cut even after pins. Every common function of the output alone, regardless of cost, satisfies $`\prod_{i=1}^s q_i\le2^s(n+1)^4`$ on any $s$ tested blocks. This includes independent polarized slots. The bound precludes polynomially growing common dimension on an unbounded number of blocks.
* [Rigidity](rigidity.md) addresses the possibility that compression is essential. On a positive product law over bits suppose length preservation at the words forces every linear readout to be isometric on the span. If all but $b$ bits pass the whole-space tests in both directions, the output dimension is at most $`2^{b+1}`$ and $`\prod_i q_i\le2^{s+b}`$ on $s$ blocks avoiding those exceptions. The dimension bound is sharp for every $b$. If only the singleton direction is required, an unbounded rigid example passes it and all payload cuts yet blocks real composition on three planes.
* [Padding](padding.md) starts with any nonnegative structured source, including zeros. Enlarge it so every product partition keeps its original bits together and every compatible solution restricts to one for the original source. **Given** an initial solution, a polynomial-cost enlargement defeats large simultaneous tests outside that one block. One version allows arbitrary output functions and leaves at most one outside block with real dimension above one. It uses support constraints and makes no whole-space extension claim. Polynomial compatible size of the enlarged family is equivalent to that of the original family.

## Price and remaining implication

Polarization on $s$ blocks of dimension $q$ would give $s$ equality pairs in $`2^s`$ orientations, each of cut rank at most the output span on its own cut crossing every pair. Conditional on [G379, 24 November 2026](../../../../SOURCES.md#euclidean-prices), for large $q$ with $`2s\le(\log_2 q)^{1/3}`$ this would require span at least $`q^{\sqrt{s}/2}`$. The obstructions to obtaining the identity are unconditional. They use exact lengths, real coefficients, no randomness and no approximation. The negative claims grant the analyst even expensive output maps of the stated type. The [edge conventions](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing) include signs, basis changes, allowed sharing, the common target tree, self-products and output links.

The next discriminating test is an **unchanged** positive source with many multiplicatively indecomposable factors and only one supplied compatible solution on an interleaved tree. Can one redesign that solution at polynomial cost to block simultaneous composition on the original factors against every exact linear readout? Pinning recovers solutions factor by factor, but multiplying their output counts can exceed the budget. The tilted example avoids this problem using supplied pairs of real coordinates. The padding argument lets all original factors hide in a single block. Neither step resolves this test.

A proof in the other direction still needs a first compatible solution at polynomial cost in the monotone source. The Boolean case of [Loconte, Mengel and Vergari, Section 6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) remains open here. No change to the geometry bound or decision claims follows.

## Prior comparisons

The [AAAI edition](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) poses the simulation question. The comparisons with geometric rank, XOR matrix rank and the external price are linked at the relevant proofs. The [Li–Tam projector criterion](https://people.wm.edu/~cklixx/corr.pdf#page=2) and [Prakash–Varvitsiotis, Lemma 2.1 and Theorems 2.2–2.3](https://arxiv.org/pdf/1702.06305v2#page=7) already detect quadratic identities from extremal correlations. The additional steps in the rigidity argument use equality on both sides of Boolean cuts, propagation around faces, and a count of independent plane energies from the exceptional assignments. [Skew doubling](rigidity.md#a-rigid-example-blocking-even-three-planes) and the Fourier identities are standard ingredients.

The program and historical searches covered compatible squares, orthogonal multiplication, composition formulas, products of subspaces and restrictions. The local index flagged staleness. Academic searches included geometric rank, XOR functions, Fourier sparsity, extreme correlation matrices and multilevel Toeplitz matrices. Coverage was S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, arXiv metadata through 29 December and selected OpenAlex and S2 updates. Both editions of the circuit paper were checked. The graph showed 23 incoming and 59 outgoing S2AG edges for `2408.11778` but no such match on `10.1609/aaai.v39i18.34100`. OpenAlex showed 33 incoming links per identifier on 26 December.

The comparison covered the preprint and published identifiers for geometric rank, Shi–Zhang and the Toeplitz paper. The graph had 25 incoming and 19 outgoing S2AG links for geometric rank, no outgoing S2AG links on the XOR or Toeplitz comparisons, and only three incoming S2AG links for Li–Tam. The edition match for Montanaro–Osborne was incomplete. For Prakash–Varvitsiotis, the preprint and `10.1080/03081087.2018.1529136` gave partial Crossref links without a joint S2AG record. These searches do not settle priority.

## Reproduction

| Checkpoint on main | Evidence and exact controls | Local Lean lemmas |
|---|---|---|
| `abd49d800` | [Linear maps](kernels.md) · [replay](kernels.py) | [4](Kernels.lean) |
| `f434f1f23` | [Arbitrary functions](slots.md) · [replay](slots.py) | [2](Slots.lean) |
| `f7ad5756b` | [General source as restriction](padding.md) · [replay](padding.py) | [4](Padding.lean) |
| `fbb52f810` | [Rigidity](rigidity.md) · [replay](rigidity.py) | [4](Rigidity.lean) |

The four exact scripts and sprint controls passed. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The notes specify the local statements checked. The general theorems and circuit cost arguments are hand proofs awaiting independent review.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map
python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py
for script in "$ticket"/*.py; do python3 -B "$script" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for src in "../$ticket"/*.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src" || exit 1; done)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
