# Checks of the segment payments

Author checks of [the exact segment argument](rays.md) at `085f5cfe2e55d3828a3af5c5ac3b2fb0cb0eb5aa`. See [the separate checks](checks.md) for the all-mixture contact construction.

## Direct evaluation

[Exact arithmetic](rays.py) uses mask bit sets and the direct hit formula. It enumerates the following tests.

* On $`m=2`$, $`h=1`$, each of the eight signed matchings generates 16 equally weighted masks of size eight. All 40 projected moment blocks agree, including the diagonal value $`1/2`$ on a nonedge. The smaller-bank payment matches the mode $01$ loss for all $`3^8`$ selections with at most one sign per slot per matching, giving 52,488 entries and 1,024 zeros.
* For the coupled support take $`m=h=1`$, $`r=4`$, $`k=12`$. Use both pure edge signs, their equal mixture and a three-to-one mixture. Let $H$ be the mean edge sign. To exercise **both** moving optimizers use background readings $`pH`$, $`p\in\{-1,1\}`$, realized by $p$ times the product of the two slot signs in one replica, with each sign the difference of label bits. This adds a two-point choice to the zero-body background example. Its deficit is $`|H|-pH`$. For the tips use all 4,096 predictions of the cube in Section 2. Take four pure tips, including masks violating slot constraints, one word per tip and background weights $`0,2^{-160},1/3,1-2^{-160},1`$. The 16,384 pure payments match direct evaluation.
* The two extracted scalars are the background mass and that mass times $`(1-H)/2`$. In the trace-one two-dimensional test, $`0\le Z_{11}\le1`$ and $`-1\le2 Z_{12}\le1`$ describe the ternary bounds exactly. The check uses all four corners for each block. If $g$ is a cube prediction and $e$ counts its selected labels outside the slots, its score at a normalized background is $`-ke`$. The scaling factors in (1) are therefore $`k^2+4-p-ke`$ and $`3+2p`$. The test reads the scores from the actual masks before maximizing, then compares the proposed support and decomposition with each reading. All 10,485,760 lifted choices agree, including 721,256 zero contacts. Each of the 80 cases has multiple winning preimages. Preimages can coincide after projection.
* At $`l=4`$ use all 245,025 ordered pairs of four-subsets of 12 active labels. For the readings $`2^{16}(t-2)^2+1+\mathbf1_{0\in A}+7\mathbf1_{\{1,3\}\subseteq A}`$, normalize by the column mean. The conditional means interpolate as in Section 4 and satisfy the bound on the disjoint mean. For $`4\le l\le14`$ the doubling test checks all 27,296 padded intersections. This checks the layer calculation, without positing that the sample readings come from an efficient polytope.

## Formal scope

[Lean](Rays.lean) checks the attained minimum at every mixing weight, the finite sum identity for joint loss assuming the reconstructed score difference, nonnegativity of the matching residual for integral slot counts, vanishing of the orbit quadratic and the layer interpolation bound. Lean 4.19.0 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound` for all five declarations.

The block construction, lift projection, duality, combinatorial and probability arguments, group averaging and the use of the cited rectangle results are hand arguments. No independent verification of these conclusions is claimed.

```sh
R=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape
python3 -B "$R/rays.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/Rays.lean")
node graph/github_math.cjs "$R/rays.md" "$R/ray-checks.md"
```
