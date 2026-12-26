# Tree order rules out every graph cutoff table for the K3 pins

**No, at every sufficiently large length.** This candidate [transfer result](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/negation-lower-bounds/OBLIGATIONS.md) rules out even existence at unlimited size. It covers the entire requested range $`r\ge1.99Q`$ without using that inequality.

Use [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) with the [fixed seed, labels, lengths and suffix](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The root takes majority of two disjoint tree votes and the existence of a clique of size $`\lceil w/2\rceil`$. There are $`Q=\binom w2`$ graph positions and $`r=2m(2^j-1)`$ tree positions. A match must have the same number of accepting words at every remaining weight after fixing any named position to either value, simultaneously on one cube.

There is no match of the form
```math
G(X,Z,P)=[\,|Z|\ge \tau(X)\,],\quad
\tau(X)\in\{0,\ldots,Q+1\},\quad
X\le Y\ \Longrightarrow\ \tau(X)\ge\tau(Y).
```
Here $X$ records the tree ones, $Z$ the graph ones and $P$ the ignored suffix. This includes every increasing function invariant under arbitrary permutations of graph positions. It permits completely new choices on **every** tree word.

## Decisive argument

The proof counts zeros and rejections. Set $d$ equal to the minimum number of zeros defeating a seed and $`L=jd\ln w`$. Draw the bits with a common zero probability just below the transition of the missing graph. Write $F$ for control rejection, $z$ for a labeled missing graph and $s$ for its weight. Given $z$ let the tree rejection probability be $`A(z)`$, and given only $s$ let it be $`A_s`$.

1. [Fixed-count variation](layers.md) and [the two graph deviations](deviations.md) bound the conditional mean number of missing edges on graph rejection. Four-vertex components can be paths or stars without changing the edge count. This gives a strict gap between that mean and the location of a binomial upper tail of comparable probability.
2. [Tree witnesses and entropy](exclusion.md#2-a-near-minimum-tree-cost) turn the pinned tree pivotal sum into $`\mathbb E_F\ln(1/A(z))\le L+o(L)`$. The subscript means conditioning on control rejection.
3. [The count bound](exclusion.md#4-fixing-only-the-graph-count) uses the pinned mean and monotonicity to force $`\mathbb E_F\ln(1/A_s)\ge L+\Omega(L)`$. An edge-count rule would give identical quantities. Thus no nested table exists. In fact the contradiction uses only the common-bias probability curve and summed tree and graph data.

The positive difference is a lower bound on the relative entropy within graph layers. [Charging the pinned influences of exceptional edges](exceptions.md) shows that even a match with arbitrary dependence on a fixed set of exceptional positions needs $`\Omega(w^{3/2}\sqrt d)`$ exceptions to complete edge symmetry. With adaptive choices, a positive fraction of rejections require $`\Omega(jd)`$ further graph bits to certify even after revealing the tree word and the graph count. The fixed-set and adaptive conclusions have different quantifiers.

## Existence and circuit cost

| Requirement on one output | Consequence |
|---|---|
| One cutoff per tree word, arbitrary between words | The [previous candidate](https://github.com/amcnamara/research-complexity/blob/1495c5ed58beca9432328d2be2aded57c793f831/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-gaps/result.md) gives an ordinary $`O(n^8)`$ circuit on the requested lengths. It has negative tree pivots. |
| One cutoff per tree word with tree inclusion order | No such output even for ordinary circuits of unlimited size. |
| Any positive circuit symmetric in all graph positions at the output | Impossible at any size since its output is increasing and hence a nested cutoff table. |
| Arbitrary asymmetric increasing control | Must meet the entropy and exception bounds. Polynomial positive size remains open. |

Charge one per physical binary AND or OR and per unary NOT, including input negations. Constants, wires and fan-out are free, depth and redesign unrestricted. A positive circuit uses no NOT gates. The exclusion concerns the computed function, so sharing and cancellations cannot repair it. K3 itself is an increasing asymmetric match with full label access. This argument increases no K3 negation budget and leaves the [signed-price transfer](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md) open.

**Next decision.** Independently check (14) and (21)–(29), especially the fixed-count lower bound (16), the pruned witness count, and the change of conditioning for (29). For further transfer, an asymmetric control would have to concentrate the conditional law on rare arrangements at fixed graph counts. Test whether the same modest positive circuit can do this across all required weights. An entropy gap alone does not price that circuit.

## Prior work and separate tests

The [single-pin identities](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/recovery.md), [symmetry tests](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md) and [ordered interval conditions](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md) supplied the starting point. The ordinary construction is used only for comparison. The contradiction can be read without it.

Three other tests here are independent of the decisive entropy comparison.

* [Complex tilting and smoothing](inversion.md) recover a central window of a hypothetical cutoff distribution. [Simultaneous rank constraints](ranks.md) extend that test to several groups of tree bits on the same chains.
* [Ordered trades](ambiguity.md) show why general pin equality does not imply exact equality at a fixed pair of ranks.
* [The minimum winning layer](swaps.md) forces $`n\exp(-O(\sqrt{\ln n}))`$ pairwise incomparable tree positions at one depth, even without the cutoff restriction.

For the classical influence bound compare [Ellis, Keller and Lifshitz, v2, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4) and [journal record](https://doi.org/10.1016/j.jcta.2018.12.001). For binomial smoothing of a different random graph statistic compare [Bollobás and Riordan, v2, `3](https://arxiv.org/pdf/1404.5887v2#page=10) and [journal record](https://doi.org/10.1017/S0963548315000309). For the swap relation see [Freixas and Kurz, v1, Definition 2](https://arxiv.org/pdf/1411.0944v1#page=3) and [journal record](https://doi.org/10.1016/j.ejor.2015.11.030). Locators are for the preprints. The conditioning comparison specific to the fixed K3 pins is a candidate deduction here. Priority remains open.

I checked the shared semantic index and academic graph under biased isoperimetry, symmetry, pinned influences and random graph smoothing, searched current sources and read the primary statements. The local snapshot reports S2AG CS 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv 2026-07 and arXiv metadata through 2026-12-25. Under both preprint and publication identifiers the three comparisons above respectively returned one, zero and five S2AG citing records and no S2AG references. Crossref citation/reference counts were 1/0, 3/5 and 0/1. The Kardeş preprint has no resolved S2AG record. These restricted searches leave gaps in citation coverage.

## Verification and replay

[Proof checks](audit.md) distinguish the hand arguments from local formal results and exact arithmetic. Nine Lean statements passed with reported axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The entropy recursion and finite gap inference are formal under their stated premises. The probability interpretations, uniform asymptotics, graph and witness estimates and conclusions for K3 remain hand proofs awaiting independent review. The arithmetic checks include a strict gap exceeding one bit for a separate finite ballot, plus examples of ambiguity. They do not enumerate the large K3 cubes.

Run from the research checkout with the existing pinned sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order"
python3 -B "$ev/audit.py"
python3 -B "$ev/ambiguity.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Entropy Gap Tilt
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
