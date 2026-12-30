# Incident pair inequalities and the cost of reusing one section

BOOLEAN · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author candidate

**Decision.** With independent origins for extra gradients, the individual endpoint inequalities let the same two fractional blocks serve every matching price. Adding those blocks preserves *all* optimized matched correction ranks of the core. Beating the counting scale on this test is equivalent to beating that scale for the **scalar value of a dense directed minimum cut**. No such lower bound or matching cheap upper bound is assumed. A stronger, still inexact condition on selector overlap forces large correction rank at a single price. A conditional bound below reaches the [stretch scale](../../../../SPRINT.md#what-would-change-the-program).

## What the individual inequalities buy

Use the [original prices](../permutation-masks/local.md#1-a-tractable-binary-reference) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`, with $b$ selectors and $b$ labels on each side, $`D=3b(3b+1)/2`$. Fix one all-real convex polyhedral support with a single signed affine and binary maximum graph. Charge each physical maximum once, with arbitrary depth, constants, fan-out and skips. No randomness or error is needed. For bounded absolute error globally, apply the exact tests to the recession graph. A finite price window alone does not justify that step.

Let $`P(b)`$ be minimum size under [the contract](product.md#the-contract). Keep all original words, tested values, winning vertices and hence individual slacks across prices. At every test require **each incident full-dimensional gradient**, including every extra one, to satisfy $`\max(0,x_u+x_v-1)\le z_{uv}\le\min(x_u,x_v)`$ on each same-side pair with $`x_u,x_v\in[0,1]`$. The origins of endpoint singles and selector readings on extra gradients can differ. Write $`M(b)`$ for minimum signed scalar cost of directed minimum cut with $b$ internal vertices and arbitrary nonnegative real capacities on a fixed complete digraph. Then

```math
b^2+M(b)\ \le\ P(b)\ \le\ O(D\log D)+2M(2b).
```

* [Lower bound](cuts.md#a-compulsory-subproblem) · At just one primary price every right subset occurs. The right projection of the exposed face lies between the binary and McCormick hulls. On any such body a linear restriction gives the cut value by common threshold rounding. The tied gates compute its support by differentiation. On an open weight patch at least $`b^2`$ other gates are strict. No charges are added over different faces.
* [Control](product.md#proof-of-the-cost-comparison) · Remove both groups of payload singles and within-side pairs from the parent guarded support. Add two independent complete McCormick bodies, priced by classical doubled-literal cuts. This gives a global support for every real input. It permits an extra vertex combining a zero selector-right column with a unit right single, and even a fractional triangle whose sum of disagreements exceeds the binary maximum. The requirements hold on **all** incident gradients. If the exact convex face were required, restriction to the right would already recover the smaller correlation support.
* [Transfer](product.md#the-contract) · Padding the cut topology with zero capacities gives $`P(b)=\omega(D\log D)`$ exactly when $`M(b)=\omega(b^2\log b)`$. The two lower bounds at order $`b^3/\log^k b`$ also transfer both ways for fixed $`k\ge0`$. The known polynomial upper bound on cuts excludes a superpolynomial conclusion from this contract alone. It leaves the counting threshold open.

For a vertex difference $x$, write $u$ for an actual difference of backward gate coefficients. A section $S$ linearly lifts raw gradients to coefficients. The correction is $`u-Sx`$. Its rank on a list means the dimension spanned by the corresponding columns.

1. For the [matched comparisons](../permutation-masks/trim.md), the missing singleton increment is a fixed linear reading of the core increment. [Restriction and extension](product.md#optimization-of-corrections) therefore preserve the feasibility of every simultaneous list of correction rank caps on all sublists. The active tables and both of their ranks are unchanged as well. This is an exact comparison between the disjoint composition and its core, allowing mixed sections. The scalar cost bounds permit arbitrary redesign.
2. Even for [all vertices](gates.md), adding $`O(b^2)`$ maxima to any supplied complete McCormick support permits one choice of actual open continuation per vertex at zero. One common section has **zero** correction on every binary difference and rank at most $b$ on all differences together. Over both blocks this costs at most $`2b`$ extra ranks beyond the core. For $`b\ge4`$ no graph permits rank zero on all fractional and binary vertices together. This statement chooses executions. It does not control every execution yielding a given gradient.

## What changes when the endpoints must share selectors

[Selector overlap](nested.md#a-linear-strengthening-and-a-counterexample) requires $`g_{uv}\le\sum_i\min(g_{iu},g_{iv})`$, where $i$ is a selector and $u,v$ are labels on one side. Even keeping the true joint projection after deleting same-side pairs leaves a counterexample. Average two winners with different selectors, one carrying each right singleton, and raise just their pair to one half. This preserves the individual bounds but the required overlap is zero. Conversely the one-selector fractional triangle satisfies overlap. The condition lies strictly between the individual inequalities and the exact face.

Fix a primary price, its tied gates $T$ and **any** section after seeing the graph and price. The [secondary tests](nested.md#second-prices-on-both-sides) vary $`N=(2-o(1))b^2`$ cells independently. Corrections must now come from continuations through the specified further exposures. At $`G=O(D\log D)`$ almost all arrays force rank $`(1-o(1))N`$ on $T$ under overlap, simultaneously for all realizing patches and compatible executions of each such array. The exceptional arrays can depend on the section. The [sparse version](sparse.md) uses a fixed family of extra conditions chosen before the primary matching. Just $`O(D)`$ extra comparisons on a proposed gradient force typical rank at least $`(1-o(1))N/\log_2\log_2 b`$. These are costs to check the conditions on a gradient.

### Conditional stretch bound with the logarithm retained

Suppose one fixed section admits rank at most $r$ for some patch and compatible continuations per array on a fraction at least $`\eta\gt0`$ of the secondary arrays, with $`\eta`$ fixed. Each of the following sufficient hypotheses gives $`|T|=\Omega(b^3/\log b)`$, hence $`G=\Omega(D^{3/2}/\log D)`$.

* Full overlap, [nested test](nested.md#count-and-cost), $`r=\lfloor N/2\rfloor`$.
* [Preselected groups](sparse.md#two-prices-for-the-extra-hypothesis) of size at most $`\lceil4\log_2 b\rceil`$ with two prefix labels per group, $`r=\lfloor N/(2\log_2 b)\rfloor`$.

Indeed, let $m$ count length choices per cell and $h$ count independent weights. Put $d=h+r$. The counts in [the nested test, (4)](nested.md#count-and-cost) and [the sparse test, (2)](sparse.md#one-list-for-every-partial-permutation) give

```math
\eta m^{N-r}\ \le\ \sum_{l=0}^{d}\binom{2|T|}{l}\ \le\ (2e|T|/d)^d .
```

For large $b$ the left side exceeds $`2^d`$ in both cases, so $`d\lt2|T|`$ follows from the first inequality before using the second. Thus $`|T|\ge d\eta^{1/d}m^{(N-r)/d}/(2e)`$. Under full overlap $`m=\lfloor b/\log b\rfloor`$, $`h=O(N/\log b)`$ and $`(N-r)/d=1-O(1/\log b)`$. The power of $m$ is therefore $`\Omega(b/\log b)`$ and $`d=\Theta(b^2)`$. For the sparse list take $`L=\log_2 b`$. Here $m=2$, $`h/N=1/(2L)+O(1/L^2)`$ by the explicit group and cell counts. Hence $`d/N=1/L+O(1/L^2)`$, $`(N-r)/d=L+O(1)`$ and $`d=\Theta(b^2/L)`$. This proves the stated order in both regimes.

**First missing implication.** Large ranks on the tied gates can live in a common kernel. Nothing above forces either small-rank hypothesis or pays again for reuse at another price. The original exact face meets overlap, but the rank cap is open even there. A distinct test would bound the rank needed by **all** compatible second exposures in a single McCormick block, allowing every graph and section at a given budget. The vertex certificates in [the construction](gates.md#4-the-common-linear-section) control only selected open regions. A separate way forward is a size bound on the cut **value** with unrestricted signed reuse.

## Dependencies and prior work

* The [guarded support](../permutation-masks/local.md#5-one-global-support-retaining-the-tested-binary-vertices), [linear sections](../permutation-masks/sections.md) and [rank refinement](../permutation-masks/trim.md) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117` supply the core and earlier comparisons. The [ordered residuals](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` give the two slots of each gate. The [many executions example](../gradient-fibers/result.md) at `62128dd487eb4b6660a7ef5fbc253ca7c6578e19` explains why choosing representatives can lose information. Here the new restrictions act on whole incident faces. The secondary count repairs an arbitrary section on the tied derivative and uses four-word differences to remove the target-pair coordinates.
* The [earlier joint-feature control](../joint-feature/controls.md) at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3` prices one section of the [McCormick constraints, Gupte et al., v3, equation (2)](https://arxiv.org/pdf/1702.04813v3#page=2), [journal](https://doi.org/10.1016/j.disopt.2020.100569). Optimizing the support over **every** completion incurs the separate cut comparison. The fractional relaxation and doubled literals are classical. See [Hammer, Hansen and Simeone](https://doi.org/10.1007/BF02612354) and [Kolmogorov, v2, (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7), [journal](https://doi.org/10.1016/j.dam.2011.10.026). [Lindgren, Dimakis and Klivans, ICML 2017, Theorem 5](https://proceedings.mlr.press/v70/lindgren17a/lindgren17a.pdf#page=5), [preprint Theorem 6](https://arxiv.org/pdf/1703.02689#page=9), characterize the fractional vertices and cite [Padberg](https://doi.org/10.1007/BF01589101) for half-integrality. The switch coefficients, common section and two-level obstruction are derived in [the vertex proof](gates.md).
* As in [the terminal comparison](../terminal-cuts/comparison.md) at `9f79cd182d00c5b8c04990623a33008c4d5d4d91`, [Hertrich and Sering, v5, Theorem 2](https://arxiv.org/pdf/2102.06635v5#page=4), [journal](https://doi.org/10.1007/s10107-024-02096-x), gives a network for maximum flow on a fixed topology. It gives $`O(b^6)`$ maxima here by summing the source flow. A fast branching flow algorithm alone would leave the scalar circuit question open. The new comparison uses an arbitrary sandwich body in the lower direction and the complete fractional body in the upper direction.

**Priority open.** On 30 December 2026 the academic searches used S2AG CS v2 of 10 November 2026, Crossref-to-arXiv July 2026, and arXiv snapshot 316 with selected updates through 29 December. S2AG has CS-to-CS links from citing year 2020 and abstracts from 2018. Citation and reference checks used preprint and publication identifiers where available. Flow had 13 local citations and 73 references, while the fractional vertex preprint had two citations and no local references. The roof-duality preprint had no S2AG citation trail here. The linked versions and theorem numbers above control the comparison. Live OpenAlex requests for the linked families remained pending at handback. The journal coverage and external priority of the section and rank arguments remain unresolved.

The [sprint comparisons](../../../../PRIOR-ART.md) and older closeouts linked in the [brief](../../../../SPRINT.md) concern counting, signed reuse and transfer across models. The later lexical and vector searches on the programs index (digest prefix `fd9d9c4d4e4a47`) included `minimum cut McCormick`, `roof duality`, `affine section`, `backward coefficient` and `fractional vertex pair`. Leading nonself hits included `comparison-scope/groups.md`, `face-reuse/result.md` and `gradient-fibers/result.md`. Terminal graph size and affine sections of old faces measure different resources. No conclusion about priority follows from an index miss.

## Verification

The general reductions, execution arguments, counting and asymptotics are hand proofs. There is no independent verdict. The five notes give exact finite checks and the scope of the 19 Lean lemmas. All reported axioms are among `propext`, `Classical.choice` and `Quot.sound`. Replay from the repository root with the pinned sibling Mathlib build.

```sh
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/incident-pairs
for test in cuts product gates nested sparse; do python3 -B "$ticket/$test.py" || exit 1; done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Cuts Product Gates Nested Sparse; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$ticket"/*.md
```
