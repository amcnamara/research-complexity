# A price for exceptional rows and changing translations

**ENTROPY · [cover](../../../../../../OBLIGATIONS.md) · author candidate.** [Sprint](../../../../SPRINT.md) and starting revision `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`. The conditional price survives substantial row loss. The unrestricted existence step remains open. No independent check of this ticket is claimed.

## Decision

Suppose each group has a single point per column across its rows, with true support slacks divided by positive row scales. On disjoint pairs and single hits let the values in row $A$ be $1+\delta_A,\delta_A$, respectively, with $0\le\delta_A\le1$. The shifts may differ between groups. For the best estimate here, use [the sharp price (23)–(24)](sharp.md) at $\epsilon=1/2$. In the notation there set $`q=z_*/2`$ and $\kappa=F/\ln2$. Let $\eta$ be the probability of retaining a row when the bits are included independently with probability $q$. Then for $L$ groups of width at most $b$,

```math
 \boxed{Lb\ge\eta\,2^{\kappa k}},\qquad
 q\simeq0.26334963,\qquad \kappa\simeq0.10771120\gt3/28 .
```

This is a biased row probability. The empty row may be omitted. Its probability is $(1-q)^k$. Count a copy of every group width used in this bound, even when the same physical inequalities supplied the copies. A fractional cover works with total weight $L$. A random group chosen conditionally on the row can use the **actual** conditional information cost in [equation (28)](sharp.md#retaining-arbitrary-rows-and-groups). No free randomness is required of the lifts.

For sufficiently large $n$ either line below forces $b\ge D^{3/2}$, with $D=n(n+1)/2$.

| Number of positions | Group budget | Retained mass |
| --- | --- | --- |
| $\lceil14\log_2 D\rceil$ | One group | All nonempty rows |
| $\lceil24\log_2 D\rceil$ | $L\le D$ | $\eta\ge D^{-1/14}$ |

Indeed $14(3/28)=3/2$ and $24(3/28)-1-1/14=3/2$. The strict inequality in the rate absorbs rounding and omission of the empty row. The earlier [reference calculation](menu.md) uses a different law and gives a weaker rate. Use each rate with its own law.

### When the shifts vary by cell

* For disjoint entries constant per row, the exponential score in (24) uses actual normalized singleton averages and allows larger losses on some rows. For a shift bound $\rho-1$, take $\epsilon=1/\rho$. For perfect singleton zeros, use the limiting statement or the stronger known zero-pattern test.
* For unbounded disjoint entries use [the fixed-size price (30)](sharp.md#fixed-sizes-with-arbitrary-disjoint-heights). With both sizes nearest $qk$, let $\bar h$ be the uniform disjoint mean clipped at one and $\bar d$ the uniform single-hit mean clipped at the combined factor budget. Include missing rows as zeros. With $\bar d\le\bar h/2$ the same two lines apply using $\bar h$ in place of $\eta$, up to a polynomial divisor in $k$ absorbed by the strict rate. Assign each retained row to one member of the menu. The full cost is the sum of the selected groups' widths. This slice test needs only **mean** control on the indicated layer. The uncapped hit mean is also safe.
* [The direct change of measure (1)–(3)](bound.md) handles variation on the disjoint entries without restricting sizes. It charges the mean disjoint column size and the relative entropy of the actual column weights. [The comparison proof (9)–(11)](caps.md) explains why clipping individual products avoids paying for the number of possible prefixes, even with unbounded heights.
* For one common translation or one per column at original supports, [equations (20)–(22)](menu.md#best-translations-in-two-numerical-tests) express the best respective tests using the support function of the added body. Apply the substitutions after (28) and in (29) for the stronger rate. The column formula permits different translations by column with each translation serving all rows of its group.

## What transfers to lifts

Choose a pair $Q,R=C_n+Q$ with real lifts of sizes $a,b$ before the prices. Free equations, affine outputs and unbounded fibers are allowed. In a given group use one polytope $T$ with lift $Fy\le g', Hy=d$ and affine output $Py+p$, and one preimage $y_B$ per column. For any price $w_A$ the support is attained. LP strong duality gives a nonnegative vector $\mu_A$ of inequality multipliers and unrestricted equation multipliers. The latter cancel on evaluation, so the normalized slack is

```math
 \lambda_A^{-1}\mu_A^{\mathsf T}(g'-Fy_B).
```

This uses at most $b$ products for a lift with $b$ inequalities. There is no extra padding term. For the brief's simultaneous tightening take $g'_i=\max_B(Fy_B)_i$ using the same preimages of the embedded columns plus a fixed translation. The body remains inside $R$ and retains those columns. Use **fresh** supports on $T$. Every retained nonempty row has a column meeting it once, so the common row shift is nonnegative. If a face or projection is used first, expose at the same price in the three summands and project by the same map. Restricting by a supporting equality and composing affine outputs require no inequalities. Verify the normalized embedding on those bodies.

Any other construction must charge its full new width. A menu with group costs $b_g$ uses $\sum_g b_g$ in the integral count test. Groupwise choices of columns and objectives are allowed. Neither the positive nor negative physical cost can be summed over different experiments without proving distinct use.

**First gap.** Starting from an arbitrary pair below the target combined cost, no argument here supplies one of these witnesses after optimizing the embedding, common preimages, simultaneous bounds, new support optima and possible lift replacement. The [counting benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` is unchanged. Retain the conditional tests. Discard any inference from a small unconditioned error frequency or from the number of optimizer changes alone.

**Separate network consequence.** The [triangular comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` gives $a+b\le4(G+1)$ for the pair from $G$ physical binary maxima. For such a pair with a witness forcing $b\ge D^{3/2}$ one obtains $G\ge D^{3/2}/4-1$. This remains conditional. No new unconditional network bound or complexity-class separation follows.

## Failure tests

**All errors on single hits.** Of the $4^k$ independent uniform row and column pairs, precisely $k3^{k-1}$ meet once. If the required entries are one at disjointness and zero at a single hit, the all-ones rank-one completion has every promised error on that exponentially small layer. Counting the empty row here only specifies the sampling law. For an actual geometric version use the ordinary prices, $Q=[-1,0]^k$ on singles and $q_B=-1_B$ on those coordinates. The true support on the box is zero. For every nonempty row the slack in the sum becomes

```math
 (1-t)^2+t=1+2\sum_{i\lt j}1_{\{i,j\}\subseteq A}\,1_{\{i,j\}\subseteq B},
 \qquad t=|A\cap B|.
```

Thus all promised disjoint entries are exact and all promised single hits lose the entire gap with width at most $1+\binom{k}{2}$ for this table. Higher intersections are free in the promise. The same box admits the good choice $q=0$. More generally high singles and low pair coordinates work for any axis-aligned box. The zero summand also recovers the ordinary test.

**A disjoint spike with no entirely clean row or column.** Put $k=4l$ and restrict both sizes to $l\ge2$. Fix a column $B_0$, take the same box and add the segment $[0,Hg]$ for arbitrary $H\gt0$ with

```math
 g=p(1_{B_0})-\frac1l\sum_{i=1}^k e_i,\qquad
 q_B=-e_{\min B}-e_{\max B}+H g\,1_{\{B=B_0\}}.
```

Here $e_i$ are single-coordinate vectors. The ordinary row price gives $`w_A\cdot g=-(1-|A\cap B_0|)^2\le0`$ on this size. Disjoint entries are one except at $B_0$ where they are $1+H$. Conditional on a single hit at any fixed column the segment contributes zero, and the hit lies at an extreme of $B$ with probability exactly $2/l$. Thus each column has hit mean $2/l$ and has a unit error. Each row also has such a hit. Choose an element in it and place the other $l-1$ elements of the column outside the row on one side of that element, possible among $3l$ outside positions. No bound on $H$ is needed in (30). This example tests the height and singleton treatment, with no cheap positive lift assumed.

**Every translation at selected prices.** The [joint table construction](translations.md) gives width $1+2n+3\binom n2$ on all ordinary rows and all points of the sum for the moving cube. Moving each reward to a pair with an outside pin repairs that cube. The same file then gives one addition with $2n$ inequalities covering every unsigned pin split and another with at most $40n(n-1)$ inequalities for all signed rows (12). Both have joint width $O(D)$ for the indicated original supports and **every** feasible column. Against any existing pair the latter addition costs at most $40n(n-1)$ new inequalities per side and gives joint width at most $a+O(D)$ on that price family. The addition can be removed in a product presentation by fixing its parameters on all columns and tightening both bounds, even after arbitrary rescaling. This upper bound concerns selected supports only. The [coupled presentation example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/result.md) at `98948fca54c44492611951aa68aab0071368596e` also cautions against treating a fixed presentation as a lower bound under redesign.

## Attribution, novelty and verification

**Closest results.** [Braun and Pokutta, ECCC TR13-056 revision 5, Theorems 4.1 and 4.4 and Proposition 4.3](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=11) give the selector and product method, the shifted rank bound and the symmetric seed construction. See also the [journal record](https://doi.org/10.1007/s00453-016-0132-0) and [Lemmata, CommonInfoSubmatrixUDISJ](https://lemmata.iol.berlin/common-information-unique-disjointness/) for removals. The [original report, Theorem 5.13](https://eccc.weizmann.ac.il/report/2013/056/download/#page=22) already permits binary flips under separate restrictions by total size, coordinate and local bit settings. Its hypotheses exclude erasing the entire single-hit layer. The theorem numbers refer to the indicated versions. [Sergeev, v1, Theorems 1–2](https://arxiv.org/pdf/2607.27014v1#page=3) studies partition and cover upper bounds for the Boolean matrix. These differ from pricing a numerical gap after addition.

The candidate refinement here is [plane (25) and its consequence (26)](sharp.md#supporting-plane-for-a-nonnegative-product). It makes the published seed construction optimal for the indicated conditional information over completions, and also handles positive diagonal scaling on both sides. Changing the free-bit law and retaining the full selector cost gives (24) and (28). The threshold and prefix charge in (11) then gives the same exponential rate on two equal sizes up to an explicit polynomial. The project already has [variable gaps](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) at `35eee18e0d32c7a92fa00fa2791ce2462f291a23` and [clipped product comparisons](caps.md#relation-to-earlier-corruption-bounds). The links there identify the exact earlier estimates. For a different projected experiment with one factorization on all translated columns, compare [the mixed-faces construction](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch/result.md) at `8fe07c16c5203e572210159bdb762edbc49b1ff4`. Here (13)–(15) concern the correlation body itself and a specified family of prices. The formula descent has earlier uses, cited in [the proof](translations.md#comparisons-and-checks).

**Search limits.** Searched shared semantic and research history and the offline academic graph for shifted unique disjointness, conditional information, Hellinger bounds, varying gaps, comparison rectangles and formula protocols. The graph snapshot was S2AG CS v2 dated 2026-11-10, CS to CS with citing years from 2020 and abstracts from 2018, arXiv 316 through 2026-12-29 and Crossref to arXiv 2026-07 with selected updates. Reference and citation lookups included `1204.0957` and `10.1287/moor.2014.0694`, `10.1007/s00453-016-0132-0`, `1609.03737`, `1604.07062` and `10.1137/16M109884X`. The journal selector record returned eight incoming S2AG matches and no outgoing ones. Local matching was incomplete for `10.1109/FOCS.2013.79`, `10.1137/0403021` and `10.4086/toc.2018.v014a014`. Checked external primary statements and versions cited above and in the proofs. Conference, preprint and journal reconciliation and citation coverage remain incomplete. **Priority is open.**

**Formal coverage.** The pinned Lean 4.19 run with trust zero and warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound` for all nine printed declarations. [Sharp.lean](Sharp.lean) proves (25). [Corner.lean](Corner.lean) proves (4), its finite sum and optimization given the entropy inequality. [Pivot.lean](Pivot.lean) checks (13) before collecting opposite pair directions, the pivot coefficients, the signed margins given the reading bounds and the three-product reserve. The information argument, conditional distributions, asymptotics, geometric construction, reading bounds, rectangular descent and lift transfers are hand proofs.

**Finite checks.** [stress.py](stress.py) tests the original bound and the adverse examples, including 3,361,584 spike cells at $H=10^{30}$, 14,461 conditional products and 2,671 conditional prefix laws. Pooling selectors broke the product identity 418 times as intended. [menu.py](menu.py) checks the first selector refinement and the support formulas, including 7,776 simultaneous column choices. [sharp.py](sharp.py) checks conditional equality and perturbations under the stronger law. [translations.py](translations.py) checks the payments on 37,448 triples per pivot variant, 163,904 word scores, 257,856 literal certificates and 123,264 charged cells. Counts are finite checks. Rational and integer comparisons are exact. Entropy and exponential calculations use floating tolerances given in the scripts.

### Replay from the repository root

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy
for f in stress translations menu sharp; do python3 -B "$d/$f.py" || exit 1; done
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 for f in Corner Pivot Sharp; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
