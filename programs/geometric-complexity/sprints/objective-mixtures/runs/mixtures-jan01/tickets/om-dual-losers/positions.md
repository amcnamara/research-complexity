# Polynomial width on the entire face that defeats long prefixes

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author result for the fixed reversed-slot [SWITCH body](../om-switch-local/local.md), under the [retained zero-function comparison premise](../om-switch-local/checks.md). Keep all [direct prices and words](../../../../MODEL.md) and their fixed zero winner. Use [the conventions and scope checks](payment.md), $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$.

**Result.** Write $M$ for normalized pair mass and $`p_i`$ for a singleton reading, as in [the conditional argument](conditional.md#1-bound-and-coverage). Fix $`0\le u\le k`$. Keep every vertex $z$ of $H$ whose normal cone contains at least one point with

```math
   M(y_0)=1,\qquad \#\{i:p_i(y_0)\lt1/9\}\le u .                     \qquad (1)
```

The point can differ for each vertex. It need not be a price. Pay all these vertices simultaneously, with **every word on every actual mixture** at one finite $`\gamma\ge1`$. The nonnegative rank required is at most

```math
            \mathrm{poly}(k)\exp(O(\sqrt{u+1}\log(u+2))).             \qquad (2)
```

In particular the entire joint cost is polynomial for $`u=O((\log k/\log\log k)^2)`$. This includes every vertex on a common face with superpolynomial standalone and prefix-restricted cost, even with all but $`O(u^2)`$ rounds supplied free to the extra test. Section 3 gives the shared face. Neither restriction on the extra test is imposed in (2).

## 1. Changing the positions of the trace tests

Use the [terminal test](terminal.md) at `702be900fc84a5eea8983aada04ef3fec5f1b41f`. For each copy and possible length keep the same cone of representatives (1) there. Its binary data fix the signs of all direct words and the comparisons below across all representatives, by [the integral tail bound](conditional.md#3-one-representative-at-termination). At a graph contact require nonnegative pair entries and the homogeneous [Fréchet inequalities](conditional.md#1-bound-and-coverage) directly in the contact vector $y$. This costs only polynomially many inequalities and admits every actual row. Every nonzero contact has positive mass and can be normalized.

Consider polynomially many lists of $m$ positions, $`m\ge4`$, each with distinct assigned labels and possibly some empty places. Assignments may depend on the binary terminal data by polynomially many Boolean relations with forced outputs there. Suppose that whenever a retained vertex wins at a nonzero contact violating a direct sign, some mode $01$ violation is supported on one such list in the genuine terminating copy. This coverage hypothesis only concerns geometric contacts. Every genuine actual row must still be admitted.

The joint width then costs at most $`\mathrm{poly}(k)m^{O(\sqrt m)}`$ for $`m\le k+20`$. Here are the details needed to put the ambient $k$ outside the exponent.

* Use one root for each list, with the $m$ positions as the label set of [the trace test](terminal.md#2-applying-both-trace-counts), cap $`s=\lceil\sqrt m\rceil`$, and depth $`\lceil7m/s\rceil`$. Missing positions are always absent. For any endpoint choice admitting a positive multiple of a true mixture, its mask projects to the subset of positions hit by that mask. Its size need not be fixed. The original proof only uses the counts of mandatory and optional hits within the current list.
* At each ordinary leaf use **one local ambient** array $Y$ in the terminal cone with $`Y\ge0`$. Write $`I_{ai}`$ for the binary choice of label $i$ at position $a$. Introduce separate variables for the projected marginals and distinct pairs by

```math
      p'_a=\sum_i I_{ai}p_i(Y),\qquad
      Y'_{ab}=\sum_{i\ne j}(I_{ai}\land I_{bj})Y_{ij}\quad(a\ne b).   \qquad (3)
```

The constant reading stays $M(Y)$ even on an empty list. Use the projected variables in (4) of the terminal proof. Conjunctions of assignment flags are separate binary outputs. All coefficients in the leaf feasibility system are then affine in its binary inputs, including the optional flags. In particular there is no product of two free real coordinates. Apply the same primal and alternative systems as in that proof with finite witness caps across the binary inputs. The other Boolean operations use the same scaled inequalities. A forced true output on binary data gives all specified word signs, since evaluating at the occupied positions just evaluates those words on $Y$. Distinct leaves can use distinct representatives.

* The leaf uses at most $`\sum_{j\le s}\binom mj`$ trace slots. The constraints (3), the terminal cone, both alternatives and the links to the inputs cost at most $`\mathrm{poly}(k)m^{O(s)}`$ inequalities **per occurrence**. Each internal occurrence has at most $`m^2`$ child occurrences, using $m$ deletion rounds over $m$ possible children. Unused children can have their own forced outputs with their inputs restricted to disjoint sets, for example by supplying empty sets to disabled children. Only their output bits feed back into the deletion rule. The ambient systems are local costs added over the tree. They never multiply the branching factor.
* For a true multiple of a mixture use that multiple in every ordinary test where this witness certifies acceptance. The [charge argument](../om-switch-outer/charges.md) at `59c81672946b11d903fca46c8842c83dd92fe508` applies with $m$ positions. Explicitly a failed ordinary test forces $`T\gt sG`$ by splitting the optional traces, where $T$ counts oversized optional misses with their sizes and $G$ counts masks with at least three mandatory hits, both weighted by probability. This uses just the projected marginal and pair identities. On a stable path the [charge invariant](../om-check-depth/review.md#a-deletion-invariant-for-the-exact-recursion) at `38884242a408962919eee6d5a1d405f4110156ae` gives $`sP\le2m`$ on active charges and $`RT\le mG`$ on cleared charges. The incidence average is over at most $m$ positions, each lost position costs at most two in shortfall, and each charge counts at most twice while active and thrice overall. Thus a path of length $h$ would have $`sh\le s(2P+3R)\lt7m`$. This excludes root rejection. Conversely acceptance covers every subset of positions by the first deleted label or the final ordinary test.

This proves the per-list bound by summing the local prices over $`m^{O(\sqrt m)}`$ occurrences. Take their intersection on the terminal data. The [single activation per copy and length](terminal.md#activation-without-repeating-a-lift-on-the-cells) admits all true rows, including arbitrary behavior of inexact copies, by interpolation. A nonzero retained contact forces the test at a genuine terminal system. Thus the coverage hypothesis precludes a negative reading there. The [restricted contact implication](refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses) gives the asserted joint width, with arbitrary optimizer changes and a common dilation paying the actual positive gaps.

For instance one may take all [conditional threshold lists](conditional.md#2-two-conditional-marginals-and-a-cover) at `f7042b78f0331f6d33998cf18176194b7d09e632`. Under its hypothesis (3) the same $m$ now costs $`\mathrm{poly}_b(k)m^{O(\sqrt m)}`$ for fixed $b$. The earlier bound used the entire subset rank on these positions.

## 2. A test using only one point per vertex

At any nonzero contact normalize $M=1$. The comparison $`10p_i-M`$ has fixed weak sign on each normal cone. Indeed after multiplying by $`L=r(r-1)`$ it is integral of one-norm at most $`10r(k-1)+2d\le2dU_0`$, so the [uniform orientation proof](payment.md#2-one-orientation-per-word-on-each-normal-cone) applies. Its sign is also determined by the first nonzero pairing in a genuine terminal system, with equality if all pairings vanish. For every index with $`p_i(y_0)\ge1/9`$ in (1) this form is strictly positive there. Consequently at every normalized contact where $z$ wins,

```math
                        R=\{i:10p_i\lt1\},\qquad |R|\le u .
```

At a violation only mode $01$ can fail. Take an inclusion-minimal violating set $S$, write $`F_S=1-\sum_{i\in S}p_i+\sum_{\{i,j\}\subseteq S}y_{ij}`$. Singletons and pairs satisfy the signs by the imposed inequalities. Counting deletions gives

```math
        0\le\sum_{i\in S}F_{S\setminus\{i\}}
            =(|S|-2)F_S+2-\sum_{i\in S}p_i.
```

Hence $`|S\setminus R|\le20`$. Take one list for each fixed set of at most twenty labels. Use the first $u$ rare labels in order and append the fixed labels skipping repetitions, padding to $m=u+20$. On arbitrary binary inputs truncate even when there are more than $u$ rare labels. First nonzero comparisons and prefix counts have polynomial cost as in [the conditional lists](conditional.md#4-imposing-the-test-in-one-cone). Thus some list covers $S$ at any violating retained contact. This proves (2).

## 3. The same face on both sides

Take $`u/\log r\to\infty`$, $`u=O((\log r/\log\log r)^2)`$. In [the long prefix](prefix.md#2-a-long-sequence-of-fixed-normalized-directions) at `ba7cafe066ab78ca3b4d938cdc600990621c5666` keep the pins $p,q$, the variable labels $U$ of size $u$, and fillers $F$. One may also keep the [spare-label version](subface.md#1-keeping-a-spare-label) at `23592392f06aefd2b6837bc74bede8bfadf30163`. In that case reduce $`h=d-1-u-\binom u2`$ by one. Change just the first direction.

Take the same sum of $h$ common tight basis masks. Use $3h$ copies each of the two one-pin masks meeting in just the two fillers $a,b$. Their union covers $2r-4$ fillers, so the number of fillers left over is $`r-u+2\le r-1`$. Add $h$ copies of one mask containing $p$, all uncovered fillers and enough further fillers to reach size $r$. The spare restriction is respected since this last mask has no variable labels. Normalize the pair counts to maximum one.

The new direction is still in the relative interior by the positive basis weights. The pivot $ab$ has count at least $6h$, all others at most $5h$, the denominator at most $`8h\le8d`$. Every fixed label, including each pin, occurs at least $h$ times among $8h$ masks. After normalization to mass one these frequencies are at least $1/8$. The rest of the affine section is unchanged. It preserves frequencies above $1/9$ for all fixed labels uniformly on the actual bounded tail by choosing the perturbation sufficiently small. In particular the shared centre $`w_0`$ satisfies (1).

For the lower bound the only precision change in [the prefix proof](prefix.md#3-which-comparisons-can-still-change) replaces $1/(5d)$ by $1/(8d)$ at this direction. Every shift remains below $1/(10d)$, and $`1/(2N)\lt1/(8d)`$ since $N=16dU_0+1$. Thus both the strict digit interval and exact leading cancellation persist. Later pivots, bounded tails, the polynomial number of affine tests and the sparse-check comparison are unchanged. The centre is chosen after those tests as before. The same [local segment](prefix.md#5-charging-arbitrary-extra-lifts) and [standalone argument](subface.md#3-simultaneous-payment-and-the-two-rank-comparisons) give $`2^{\Omega(u)}`$ costs already on the boundary-only vertices of $`H^{w_0}`$. For the prefix bound the extra test sees all true prefix comparisons in all copies and the raw vector. It does not see height or suffix signals.

By (1)–(2) **every vertex of this very face** is jointly paid at polynomial width over the entire simplex. Allowing all signals and new factors thus changes the width from superpolynomial to polynomial for this family at the indicated size. The same proof pays strict losers satisfying (1), independently of whether they lie on a face exposed by an actual mixture. A vertex with many small frequencies at every incident point need not satisfy (1).

## Scope and checks

The [nested trace](../om-switch-outer/trace.md), [short depth](../om-switch-outer/charges.md) and the [independent depth check](../om-check-depth/review.md) supply the counting argument. [KERNEL's restricted estimate](../om-kernel-radial/restricted.md) at `0aaaf83118b75bba474c3058d7ef322c44ae4523` counts positions in fixed subsets, for a centered body with a restriction on words or on laws. Here the lists vary with the terminal bits, the ambient size contributes only a polynomial factor, and the restriction is on vertices of the given uncentered body. The [prior comparisons](terminal.md#3-verification-and-scope) and [prefix premises](prefix.md#checks-and-limits) apply. Additional program and paper index comparisons included terminal positions, rare labels and face restrictions. The offline academic title scan has partial coverage through December 2026. Priority is open.

[Positions.lean](Positions.lean) checks the deletion identity and bound, finite set cover by twenty added labels, weak orientation implication, pivot and digit inequalities. All six declarations passed with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](positions.py) verify six leading directions, including the spare version, and 61,236 projected readings with empty positions and arbitrary deletions. These are fixed-mask checks. No evaluation of the physical graph, formal proof of the full transfer or independent review of (2) is claimed. The full polynomial question stays open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/positions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Positions.lean")
node graph/github_math.cjs "$d/positions.md"
```
