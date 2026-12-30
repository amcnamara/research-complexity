# Many contractions in a tractable matching control

**BUILD · [signed](../../../../../../OBLIGATIONS.md) · author candidate.** The proposed count of ancestors of contracting comparisons can be nearly cubic on complete perfect matching, even for **one source and one opposing price**. The physical charge obtained here is additive. The gap is how often different contractions can reuse a single earlier comparison. [Statements for review](statement.md) separate the claims. [Dependencies and prior comparisons](prior.md) record the proof scope and unresolved priority.

## What the moving facet does

Fix an arbitrary signed scalar graph for exact support of perfect matching on even $N$ labels. Set $`D=\binom N2`$. Count $G$ physical binary maxima once each, with free affine operations, unrestricted reuse and one graph on all real prices. For bounded absolute error on the whole space use its homogeneous limit. Write $g$ for the exact minimum.

In the [pinned triangular pair](../uniform-cost/cubes.md) at `4448b49025b64b90868e8493df51e546f64e0346` each comparison chooses a fraction of the available interval. Use one set of compatible fractions for both lifts and every path. Moving the final facet out by one changes earlier widths by the backward coefficients $`\lambda_i`$. A contraction means $`\lambda_i\lt0`$. An opposing price has a strictly positive row factor at a negative endpoint coefficient, as defined in [the model](statement.md#model).

[The common projection test](faces.md) recovers the entire exposed matching face by containment after addition of the exposed face of $Q$. The two image fans coincide. The target fan can be coarser. Arbitrary differences of maximizing points or arbitrary masks on a boundary can give false vertices. Every compatible fractional choice on a full-dimensional open comparison cell gives the true unique winner, including at persistent ties.

* Subtract the average matching to contain zero, or use $`(N-1)P-\mathbf1`$ for integral coordinates. The minimum triangular dimension is exactly $g+1$ for any nonvertex shift and lies between $g$ and $g+1$ for a vertex shift. The two lifts each have $2k$ inequalities in dimension $k$, evaluated with $k$ common comparisons.
* [Physical cost](charge.md) gives $`g\ge D-N+\lfloor N/6\rfloor`$ by a perfect matching application of [full-reading](../full-reading/strict.md). One nonnegative resolution per vertex across all rows would already imply an ordinary lift with $2G$ inequalities, forcing exponential size by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3). The signed control has a polynomial upper bound under [V3 or separately V4](charge.md#separate-upper-bound-premises). Neither compilation premise is used for any lower bound.

## Which resources survive redesign?

Assume polynomial $G$ and exact homogeneous evaluation. For all but a vanishing fraction of matching vertices, each has an open cell on which **every** compatible mask satisfies the corresponding requirement below. Different rows of the table can use different cells. The two product bounds hold together.

| Requirement | Lower bound and scope |
|---|---|
| Simultaneous negative coefficients | [Weighted coverage (38)](coverage.md) gives $`\Omega(N\log\log N/\log^2 N)`$. |
| Large individual preactivation rank | [Product (46)](product.md) gives $`\Omega(N\log\log N/\log^5 N)`$ contractions each with $`D-O(D/\log N)`$ distinct proper ancestors across pieces. |
| One common opposing price | [(47)](product.md) gives $`\Omega(N\log\log N/\log^6 N)`$ of these high-rank comparisons hit together. [Actual contributions (52)](active.md) additionally counts distinct raw origins surviving signed path summation on the opponent. |
| A separate physical unit per forced contraction | [The wall argument (50)](wall.md) gives one compatible mask whose strict comparisons with nonnegative coefficient span the raw input rank $r$. Thus $`G\ge r+\Omega(N\log\log N/\log^2 N)`$. At $r=D-N$ the earlier block bound is stronger. The two surplus terms may overlap. |

The [basis can retain any prescribed direction](wall.md#a-prescribed-direction-can-be-retained-by-that-basis) in the cone of the strict magnitude gradients. The choice of resolution may depend on the direction. This is a local statement on one cell.

There is also a [finite test](coverage.md) with $O(N)$ integer bits per price coordinate, allowing arbitrary biases and unit absolute error just on its support. For a polynomial budget the fixed-list exception has exponent of order $`N\log\log N/\log N`$. [A single opponent](crossing.md) meets $`\Omega(N\log\log N/\log^3 N)`$ listed indices outside the exceptional set. The opponent can depend on the mask. [A matching graph within constant-factor overhead](exception.md) attains the exceptional exponent up to constants under every mask. This is sharpness for this distribution and budget range. It does not bound the typical count from above.

The [sensitivity bound (8)](penalty.md) and [union count (21)](directions.md) use the additional Sinha approximation premise. [The arbitrary witness test (20)](every.md) bounds the union of input directions for almost every matching even if the witness can choose its own region. These separate estimates are unnecessary for the table.

## Failed stronger implications

* [Doubling (23)](directions.md) permits fixed width-change signs at each gate even on formal suffixes. [Four comparisons per hinge (45)](crossing.md#strictness-at-the-source-can-disappear-at-every-price) permit a policy with every contraction at a source tie. Strictness at the opponent survives.
* [A neutral chain](charge.md#a-strict-common-opposing-price-at-twice-minimum-cost) gives quadratic ancestor incidence in $g$ using only $2g$ comparisons, with one common strict opponent, the same winning matching and zero target slack. It can be deleted. This leaves open the best incidence bound at exact minimum size.
* [The structural transfer (36)](transfer.md) proposes $`\Omega_a(n/\log^2 n)`$ simultaneous negative gates each of height $`\Omega_a(n/\log n)`$ in any polynomial graph of budget $n^a$ for correlation support, on a suitable cell for almost every word. The matching construction does not transfer. Shared paths still prevent a stronger unrestricted scalar count.

**Next decision.** Review the joint resolution in (50) and the tightly conditioned rectangle estimate in (48) separately. A distinct follow-up is to bound, in a minimum graph, how many hit preactivations at one opponent can use the **same signed raw contribution** after summing paths. It must survive the neutral chain test or explain exactly where minimality excludes it. The present results do not establish a superpolynomial bound, an arbitrary lift-pair obstruction or a complexity-class conclusion.

## Replay and limits

The ticket includes eleven finite Python checks and seven Lean files. From the checkout root with the sibling math workspace built, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/triangular-matching
for f in "$d"/*.py
do
  python3 -B "$f" || exit 1
done
for f in "$d"/*.lean
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[The face check](faces.py) includes 72 extraneous binary masks, 40 at a unique target. [The tie check](ties.py) tests (45) on 15,625 ordered price pairs for four labels, with 4,000 pairs exhibiting negative terms. [The projected-column check](restriction.py) tests 58,620 row-column pairs with varying exterior completions. [The exceptional example](exception.py) evaluates all 10,395 twelve-label vertex scores per price tested. These are local tests. No small experiment reaches the parameters of the asymptotic rectangle lemma.

The fourteen printed Lean declarations use `propext`, `Classical.choice` and `Quot.sound`. They cover slack algebra, local clipping, penalty arithmetic, one exposure inequality, finite errors, likelihood truncation and comparison, the directed intersection count step and the fixed-point alignment under explicit hypotheses. The graph and distributional arguments, global asymptotics, external results and full theorems remain hand proofs. No independent verdict is asserted.
