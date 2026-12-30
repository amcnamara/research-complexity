# What the exceptional products must pay

**Candidate for [faces](../../../../../../OBLIGATIONS.md), 30 December 2026.** After arbitrary addition, $`o(n^3)`$ equivariant slots force $`\Omega(D\log D)`$ exceptional products if the exceptional contribution is itself one fixed polytope's slack, or more generally if its changes of columns have small rank modulo linear functions of price. The unrestricted width question remains open. A sharp obstruction rules out deriving that width just from the translated prefix tests, even on entire normal cones of a single positive lift.

## Model and bound

Write $D=n(n+1)/2$ and let $`C_n`$ be the binary singles and pair product hull. Choose any added polytope $H$ and any exact positive system for $`X=C_n+H`$. In [identity (6)](count.md), use fixed columns at all prices including ties. Count each positive inequality once. Of the $`|J|+e`$ nonnegative products, the $J$ products admit equivariant row coefficients under the full label group. The $e$ others form $F$. No symmetry is required of the columns or output. The argument permits arbitrary sharing, new choices of both terms, real coefficients, free equations and unbounded fibers. It uses no randomness in the observations. There is no premise that an arbitrary lift supplies any good slots.

For $`|J|=o(n^3)`$, take the following measure of the given exceptional contribution. Regard each difference $F(w,x)-F(w,x')$ as a function of $w$, and identify functions differing by $`w\cdot v`$ for a fixed vector $v$. Let $k$ bound the dimension of the resulting span. [The proof of (12)](width.md) needs only finitely many prices chosen **after** $H$ and the coefficient system, and differences along specified chains on one maximizing face. For $`t,m=\Theta(n)`$ it gives

```math
                     e+k\log_2 m\ \ge\ t\log_2(m!).
```

Thus $k=o(D)$ suffices even when the total size is already much larger than $`D\log D`$. Every term of the form $`h_B(w)-w\cdot b(x)`$ has $k=0$, regardless of ordinary rank. A sum of such terms has the same property, with no assumption that $B$ can be removed from $H$.

**Mechanism.** Use a paired circle of labels and choose independent price perturbations inside one region of constant maximizers of the addition. On changes for which $F$ is linear in price, four relabeled rows per pair show that the good part has no variation on almost all pair contrasts. The remaining graph of observable products is dense. A binary address chooses a selector, and threshold bits let the payload include every prefix of a different order at each selector even when some pair entries are absent. This also gives an ordinary $`\Omega(N^2\log N)`$ lower bound after arbitrary addition on graph correlation displays where every vertex misses $o(N)$ neighbors.

Within each common support of the exceptional coefficients, the exceptional products vanish across all the optimizing columns of one reference order profile. The good readings of successive column differences recover the competing orders through at most $k$ independent coordinates. This bounds the class size by $`m^k`$. There are at most $`2^e`$ classes. The proof uses one rank bound per class and never adds ranks of overlapping images.

## Controls and first missing implication

| Test | What survives |
|---|---|
| [No good slots](count.md) | All the ordered-prefix faces must be distinguished by $F$, so $`e=\Omega(D\log D)`$ with no restriction on its column changes. |
| [Tree dilution](../broken-symmetry/addition.md) | The exceptional permutahedron table on $M$ edges has rank $M$ and width $`\Theta(M\log M)`$ by its own vertex count and sorting. Its fraction of the total can tend to zero. |
| [Prescribed integer rays](grid.md) | For all rays of height at most $B$ together, one addition achieves $e=0$ on those rows with $`O(D\log^2(2B))`$ equivariant products. This is subcubic for $`\log(2B)=o(\sqrt n)`$. The addition may depend on the menu. [Rational folds](folds.md) handle variable denominators. |
| [Continuous price families](cones.md) | In one system valid on all real prices, every balanced prefix row can be an actual facet normal, with an entire associated normal cone of dimension $`1+\binom t2`$ for $`t=\lfloor n/2\rfloor`$. On their union and the signed coordinate rays the good slots cost $`O(D\log D)`$, sharp in order for total width. Exceptions may vanish there, or a fixed box gives rank $D+1$ at width at most $2D$. The unrestricted slots needed elsewhere are still charged and can be large. |
| [Split box](split.md) | An extra $O(D)$ products can supply the maximum possible rank modulo linear functions on the measured chains by splitting inactive box slacks. The compared systems have the same output, price coefficients and zero patterns. These copies can be recombined. |

For unrestricted remainder functions the [earlier rank theorem](../broken-symmetry/circle.md) at `99aafda93981300a3951a9304f5c920f38526d2a` gives $`e\ge(1-o(1))D`$. To reach the larger width for every system one must still exclude cheap representations with large nonlinear column changes or charge them by another argument. The grid example explains why primary prices and perturbation sizes must be allowed to respond to the addition. The split box explains why the raw dimension can overstate a necessary cost.

**Next decision.** Independently check the four-row identity, the passage to the dense graph and the support-class restriction in (12). For a further test, allow reassignment of exceptional products whose row coefficients are nonnegative combinations of existing good coefficients. Merging their column values into the corresponding good slots is free. Ask whether the remaining products can still attain nearly full rank modulo price-linear functions on nearly every order profile for $`e=o(D\log D)`$. The split example alone does not answer this question.

## Dependencies and coverage

The [previous support reduction](../broken-symmetry/descent.md#3-spend-the-original-pair-multiplicity) at the revision above uses [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15). It is the external group input. The strongest all-price claim here changes the earlier ordinary rank charge to a support and dimension count. [The earlier prefix proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` charged total size. The [graph comparison](width.md#comparisons) records the connection with Aboulker et al. and the earlier signed response argument. [The finite control](grid.md#what-this-rules-out-on-the-binary-display) compares the one-split results, and [the scalar comparison](folds.md#prior-comparison) distinguishes prior integer distances and reflection relations from the tilted rational table. These claims have author proofs. Independent review and priority remain open.

Searched the program and historical index, including semantic searches for translated order tables, partial equivariance, finite prices, rank and the dense graph transfer. The academic snapshot includes arXiv 316 through 29 December 2026, S2AG CS v2 from 10 November 2026 with CS citing papers since 2020 and abstracts since 2018, Crossref to arXiv from July 2026 and selected updates. Primary statements were checked against direct texts. The following are partial discovery counts. The two numbers in the S2AG column are incoming citations and outgoing references.

| Source identifiers checked | S2AG | Coverage gap |
|---|---|---|
| 0911.3712 and 10.1137/110839813 | 0 and 0 on the preprint, 2 and 0 on the journal record | 25 incoming on OpenAlex, local text available |
| 1806.00541 and 10.1016/j.orl.2018.12.001 | 3 and 0 on the preprint | Journal DOI has nine incoming on OpenAlex but no resolved core S2AG entry |
| Hrubeš, 10.1016/j.ipl.2012.02.009 | 12 and 0 | Author text inspected, further OpenAlex request pending |
| 1011.3597 and `10.1007/978-3-642-20807-2_23` | 8 and 0 | Text and citation refresh pending |
| 1401.8138 and 10.1007/s00454-015-9682-1 | 2 and 0 | 12 incoming on OpenAlex, local text available, S2 update incomplete |
| Shitov, 1607.08097 | 6 and 0 | One Crossref reference, journal matching unresolved in this screen |

At comparison time the shared local text requests for 1806.00541, 1011.3597 and 1607.08097 were pending. The incomplete citation and edition coverage precludes a novelty conclusion.

## Replay

From the repository root with the pinned sibling mathlib build available, run

```sh
set -e
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/exceptional-width
for test in grid cones width split
do
  python3 -B "$d/$test.py"
done
node graph/github_math.cjs "$d"/*.md
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Grid Cones Width
do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
done
```

* [Grid](grid.py) checked 134,169 tilted entries, 76,832 cube entries and 9,216 entries at four-label order profiles.
* [Cones](cones.py) checked 464 profiles, 1,408 ranks of tie equations, 436,736 column comparisons and box ranks 11 and 16.
* [Width](width.py) checked 33,366 ordered placements, the marker sets on a graph with two cyclic distances missing, 4,608 scores and 7,776 consecutive readings.
* [Split](split.py) checked 90 price comparisons and 72 panels, with rank six on each.

Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed all 13 lemmas with only `propext`, `Classical.choice` and `Quot.sound` reported. [Grid.lean](Grid.lean) covers the reflection algebra and the slack split. [Cones.lean](Cones.lean) covers consecutive scores, normal restrictions and the equal-norm identity. [Width.lean](Width.lean) checks the mixed scalar reduction, diagonal dimension bound, rank reading and class code. The geometry, existence arguments, group actions and application of the kernel bound remain hand proofs.
