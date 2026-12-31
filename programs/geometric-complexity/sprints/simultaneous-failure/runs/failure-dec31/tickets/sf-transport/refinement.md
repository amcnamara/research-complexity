# Can the negative multipliers be reassigned after refining the prices?

**TRANSPORT · Structural lower bound on the observations needed for reversal.** [Sprint](../../../../SPRINT.md) · [Slack obligation](../../../../../../OBLIGATIONS.md) · [Lean proof](Refinement.lean)

An unrefined split with positive gain already precludes reverse allocation by [the earlier support argument, Section 4](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md) at `86e6345adaa72ef9607c703d3154ba84b74c1f48`. A way around that argument would be to **break each column price into new pieces after seeing the split**. Reoptimizing separately can increase the available negative support. I bound what such a repair must cost.

For the uniform law in the brief, suppose the physical measurements and any supplementary nonnegative readings number $r$. Allow an arbitrary partition separately for each column, with weights in the cone spanned by **all pairwise products** of these readings. The weights may depend on the complete split, may use both lifts, and need only sum to one on the panel. We allow repairs without testing forward feasibility first. If every split of gain $`J\gt1`$ admits some such repair and reverse allocation, then $`r\ge D^{3/2}`$ for all sufficiently large $n$. The conclusion also holds with a fixed constant times $`D^{3/2}`$ as the threshold for $r$, for each fixed constant.

The hypothesis about repairs is essential. The published restricted-price control defeats this route for **every** small family of readings even with free support checks at every resulting price. The proof separates a cost of enforcing reversal from a cost of representing the two bodies. **The unrestricted cubic question stays open.**

## 1. Readings and the order of choices

Let $`C=C_n`$ be the convex hull of the singles and distinct unordered pair products $p(x)$ of $n$ binary variables. Put $D=n(n+1)/2$. For any nonempty real polytope $Q$ in this space set $R=C+Q$. Write $`h_X`$ for support. Count $a,b$ physical inequalities in fixed lifts of $Q,R$, allowing arbitrary real coefficients, free equations, affine outputs, sharing and unbounded fibers. The identities and optima are exact at all real prices.

Take $`k=\lceil24\log_2 D\rceil`$, $m=4k$, any $m$ data labels and a separate selector $z$. For each nonempty subset $A$ of the data labels let $`w_A`$ have score $`-(z-\sum_{i\in A}x_i)^2`$ on words. Then $`h_C(w_A)=0`$. Let $`\pi`$ be uniform over these rows. Keep all columns $`c_B`$ with selector one and data support $B$ of size at most $k$, other bits zero, and a separate origin $`c_\star`$. In particular $`c_\varnothing\ne c_\star`$. Write

```math
 H_B(A)=-w_A\cdot c_B=(1-|A\cap B|)^2\quad(B\ne\star),
 \qquad H_\star(A)=0 .
```

1. Fix a list of $r$ nonnegative functions $`u_i(A)`$, including the constant one. Its nonnegative span must contain the slacks $`h_R(w_A)-w_A\cdot y`$ for every $`y\in R`$. The condition holds for any optimal positive multiplier array by LP duality applied to one preimage per point. It also holds for the left factor of the [full slack matrix](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`, by convexity of its generating list. The negative slacks already occur at target zero on this panel. Include any further readings, such as the negative multipliers, before the split. An arbitrary common homogeneous system of linear equations and inequalities with chosen witnesses at the input rows may be tested by including its inequality slacks. Signed combinations preserve its equations.
2. The adversary gives signed masses $`f_B(A)`$ summing over $B$ to $`\pi_A`$, with $`\sum_A f_B(A)u_i(A)\ge0`$ for all $B,i$. Write $`p_B=\sum_A f_B(A)w_A`$ and $`J=\sum_B p_B\cdot c_B`$. These vectors extend by zero to any extra price rows, including every facet row.
3. After seeing the entire array, choose any finite partition of unity $`g_{B\ell}`$ for each $B$. Each function is a nonnegative combination of the products $`u_i u_j`$. Use the refined mass $`f_B g_{B\ell}`$ at the new price $`p_{B\ell}=\sum_A f_B(A)g_{B\ell}(A)w_A`$. The number of pieces is unrestricted. This includes two successive choices with weights in the original cone, even if the second choice depends on the outcome of the first. It also includes partitions formed from products of slacks of points selected after the split, whenever their sum is one.
4. Choose anew **any** negative lift. In that lift take arbitrary optimal multipliers at the refined prices. A reverse allocation would supply feasible dual multipliers for the demands $`\pi_A w_A`$ with the same sum on every physical inequality. Equation multipliers remain free. No common choice of optimum or lift across attempts is required.

**Claim.** For each fixed $`K\gt0`$, if $`r\le K D^{3/2}`$, then for every sufficiently large size, list and panel, there is a split with $`J\gt1`$ for which **every** such refinement satisfies

```math
 \sum_A\pi_A h_Q(w_A)-\sum_{B,\ell}h_Q(p_{B\ell})
 \ \ge\ \sum_{B,\ell} h_C(p_{B\ell})\ \ge\ J .                     \qquad (1)
```

It can be chosen optimal for the augmented tests below. It need not optimize the original unaugmented problem. For a fixed portfolio one split suffices for all its arrays on that panel. The split can change completely for another panel or a different portfolio.

## 2. Paying for all refinements

Let $G$ have one column per product $`u_i u_j u_l`$, so the width $L$ is at most $`r^3`$. The constant reading includes all lower degrees. These are analytical tests. No products of physical inequalities are billed as physical rows of the original lifts.

Consider the [common offset calculation, Sections 2–3](../sf-matrix/proof.md) restricted to the panel, with $G$ in place of its left factor. Its primal and dual values agree,

```math
 \min_{d,\ z_B\ge0}\ \pi^\top Gd
 \ =\ \max_{\sum_B f_B=\pi,\ G^\top f_B\ge0}
         -\sum_B f_B^\top H_B ,
 \qquad G(z_B-d)=H_B\ \text{in the minimum}.                     \qquad (2)
```

Here $d$ is signed. For feasibility take any one $`q\in Q`$ and use its positive slack and the slacks of $`q+c_B`$ as $`Gd,Gz_B`$. Each is in the original cone. The origin forces $`\delta=Gd\ge0`$ on the panel. Thus LP duality applies with attainment. The equation on $d$ first gives equality of the totals after applying $`G^\top`$. The difference can be placed on the origin since it annihilates $G$ and $`H_\star=0`$.

I show below that a primal value at most one would imply

```math
 \ln(L+1)\ \ge\ \frac{m}{12}
       \left(\frac12-\frac1{\sqrt m}-\frac{20}{m}\right).
                                                                    \qquad (3)
```

This exceeds $`\ln(1+K^3D^{9/2})`$ eventually, since $`m\ge96\log_2D`$ and $`4/\ln 2\gt9/2`$. Thus the gain still exceeds one even after testing every triple. This is where the proposed physical budget enters. The usual one-group estimate at $`D^{3/2}`$ does not pay for these products.

For every feasible split of (2), every $`B,\ell`$ and each $`u_i`$,

```math
 \sum_A f_B(A)g_{B\ell}(A)u_i(A)\ge0,\qquad
 \sum_{B,\ell,A} f_B(A)g_{B\ell}(A)u_i(A)=\sum_A\pi_A u_i(A).
```

The first follows by expanding into the tested triples, the second by summing the partitions first. Thus even when the partitions differ between columns they preserve the original physical totals. When the $`u_i`$ include optimal multipliers, the conditional vectors are dual feasible for the new prices by the same linear equalities, including the signed combinations of free multipliers. Optimality after conditioning is not assumed.

Apply the first inequality to the slack of any $`y\in R`$. Maximizing in $y$ gives
$`h_R(p_{B\ell})\le\sum_A f_B(A)g_{B\ell}(A)h_Q(w_A)`$. Sum and use $`h_R=h_C+h_Q`$ and $`\sum_\ell p_{B\ell}=p_B`$ to get (1). This uses support at the actual refined prices even when they lie outside the panel. The inequalities also persist under any further splitting of each refined price that preserves its vector sum and does not increase the total positive support, by subadditivity of $`h_C`$.

A reverse allocation in any negative lift gives the opposite weak inequality on $Q$. Center the lift at any feasible point of output $`q_0`$ with physical slacks $s$. A dual feasible multiplier at price $p$ dotted with $s$ is at least $`h_Q(p)-p\cdot q_0`$, with equality for an optimum. Take the dot product of the alleged common total with $s$. The centering terms cancel by conservation of prices. This contradicts (1) when $`J\gt0`$. Even pooling multiple panels on the same body with nonnegative weights cannot repair a positive weighted loss. Sum their support inequalities before comparing totals.

## 3. Rank at the uniform mean

Suppose $`\mathbb E_\pi\delta_A\le1`$. Start with the nonnegative factors of $`Gz_B=H_B+\delta`$ on the selector-one columns. Divide each nonempty row by $`1+\delta_A`$. Add the empty row with entries one using one extra product, and put $`\delta_\varnothing=0`$. For every missing column $`|B|\gt k`$ copy the selector-one empty column. The resulting $L+1$ products give a table on all subsets whose masses are one on disjoint pairs. At a single hit its deficit from one is

```math
 e(A,B)=\frac{\mathbf 1_{\{|B|\le k\}}}{1+\delta_A}.
```

There is no restriction at multiple hits. Let $P(A,B)$ denote the vector of individual product values. At disjoint pairs this is a probability vector. Use entropy $`\mathcal H`$ in nats.

**An averaging identity.** On every coordinate independently choose state $00,10,01$ with probabilities $1/3,1/2,1/6$ respectively. For each $j$ let $`\mathbb E_j`$ use these probabilities off $j$ and put $11$ at $j$. Then

```math
 \ln(L+1)\ \ge\ \frac1{12}\sum_{j=1}^m \mathbb E_j e(A,B).           \qquad (4)
```

To prove this, eliminate the first coordinate with three equally likely operations. Average the two row bits with column bit zero, average the two column bits with row bit zero, or fix state $10$. Each operation preserves products because it changes only one side. Disjoint masses remain one, and the remaining single-hit deficits are averaged by the same operations.

For fixed disjoint remaining coordinates let $a,x,y,z$ denote the vectors at $00,10,01,11$. The [reviewed four-entry estimate and its entropy consequence](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md#one-product-and-four-entries) at `b68593cc3391d01059190648b0045c729fdae37e` give

```math
 \frac{\mathcal H((a+x)/2)+\mathcal H((a+y)/2)}2
 \ \ge\ \frac{2\mathcal H(a)+\mathcal H(x)+\mathcal H(y)}4
       +\frac{1-\sum_i z_i}{8}.
```

Multiply by $2/3$ and add $`\mathcal H(x)/3`$. This gives exactly the stated disjoint law on the right and an entropy increase of at least the current deficit divided by twelve. Averaging over the tail gives the first term of (4). For each later marked coordinate the average of the three smaller-table deficits integrates the eliminated coordinate with the same disjoint law. Induction telescopes the entropy increases. Initial entropy is nonnegative and final entropy is at most $`\ln(L+1)`$. This proves (4) with the actual deficits, including zero on every oversized column.

**Converting the mean.** Average over the marked coordinate $j$ uniformly. The resulting row law has density $`2|A|/m`$ with respect to the uniform law on all subsets, since the other row bits are fair. Under that uniform law the mean of $`\delta`$ is at most one, so the mean of $`1/(1+\delta)`$ is at least $1/2$ by convexity. The expected absolute error of the density from one is at most $`1/\sqrt m`$ by its variance. For any marked coordinate the number of other column bits is binomial with parameters $m-1,1/6$. Its variance is at most $5m/36$, and overflow needs at least $k=m/4$ other bits, at least $m/12$ above the mean. Chebyshev bounds this probability by $20/m$. The reciprocal costs at most one on overflow. These estimates prove (3) with no independence assumption between the row loss and overflow.

## 4. What this rules out

**All prescribed supports and all negative choices.** For any one exact pair, let $s$ be the nonnegative rank of the positive slack table on the panel and all vertices. Suppose we give the repair $`r_0`$ nonnegative readings of its choice and impose, for free, the true inequalities

```math
 \sum_A f_B(A)h_Q(w_A)\ge h_R(p_B)
```

at every column price. These are precisely all positive slack tests on the signed portions. They imply the negative slack tests because $`0\in C`$. Use $s$ factor readings alongside the chosen readings in the proof. If $`1+r_0+s\le K D^{3/2}`$, the resulting high-gain split passes all the free inequalities. Even after every allowed refinement the corresponding inequalities still hold for each piece. The negative lift chosen to attempt reversal can be arbitrarily large. Thus any scheme guaranteeing a repair against **all** such splits requires $`1+r_0+s\gt K D^{3/2}`$ eventually.

For an actual adverse case use [the signed price control, (12)–(15)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b` as a prior author result. Its stated bound gives $s=O(D)$ on **all panels together** for a single negative body of cost $O(D)$. Indeed take the literal $1-z$ and the positive data literals of $A$, with no pins. If their sum is $t$, then $`2t-t^2=1-(z-\sum_{i\in A}x_i)^2`$, so the slacks agree after dropping the constant. This implication uses only their restricted bound. Consequently no small choice of additional readings, even chosen using arbitrary outside prices, forces the proposed reversal from these local constraints. The failure holds separately on every panel. A bound for an actual full positive lift is absent in this example.

**Replacements and padding.** For a hypothetical subcubic pair take both optimal physical lists, plus one, giving $r=a+b+1$. They can have disjoint coordinates. For [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` the corresponding count is at most $a+2b+1$. In the restricted control, scaling the positive body by two leaves the rank of its panel slack table unchanged. The proof requires no cost bound on a negative replacement used solely for reversal. For a small joint portfolio concatenate its input readings first. One must choose the split again if the list is changed beyond that portfolio.

**First missing implication.** To deduce the unrestricted lower bound by this test, one would need global positive-lift geometry to force a repair for every high-gain split on at least one panel, or to charge the lifts for avoiding such a repair. This result eliminates an inference from the panel support inequalities, small negative cost and a small list of measurements alone. It gives no method to force the repair using full facet interpolation. Conditioning on an arbitrary indicator selected after the split is different. For instance the partition into individual input rows permits a signed piece with negative mass, outside the positivity guarantee here. An argument choosing a special optimizer of the original problem need not encounter the optimizer of (2).

## 5. Comparison and verification

* [MATRIX](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and [its review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85` supply the initial offset test. [SYNTH, Sections 1–4](../sf-synth/prices.md) at `72334fc7699e5816daaaae853f14c071a04ad56e` distinguishes a split after a small list from an invalid uniform price ray. [BALANCE, Section 1](../sf-balance/orders.md) at `22c7ba44392c98c4e143d6642b008a3209c584f4` handles arbitrary prefix thresholds for its stated list and law. Here the new step is adaptive subdivision of the **prices**, with actual support reoptimization and conservation of the original multipliers. The cubic list pays for the resulting products. I do not assume closure under all nonlinear recalibrations.
* [Braun and Pokutta, TR13-056 revision 5, Sections 4–5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=11) give the selector argument and robustness comparisons. See also [the submatrix formalization](https://lemmata.iol.berlin/common-information-unique-disjointness) and [variable singleton gaps, (24)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/sharp.md) at `8a1d6272621f56399a4065160fe4970feead6460`. Equation (4) uses the internal four-entry lemma with an asymmetric three-branch law to keep the required uniform mean. The specialized external estimates are comparisons only. The pricing argument uses ordinary finite-dimensional LP duality.
* Searched the shared program and semantic paper indexes for redistribution, virtual extension complexity and slack matrices. Compared the academic graph for virtual extension complexity and references and citations for `arxiv:2411.03006`, `10.1137/25M180130X`, `10.1007/s00453-016-0132-0`, `arxiv:1204.0957` and `10.1287/moor.2014.0694`. Coverage was S2AG CS v2 dated 2026-11-10, arXiv 316 through 2026-12-29 and Crossref to arXiv dated 2026-07 with selected updates. Outgoing and journal records were incomplete. No priority claim.
* Lean 4.19 checks (4) as `rank_budget` on product tables, the cone calculation `conditional`, physical conservation `physical`, the summed inequality `loss` given the per-piece bound and the centered comparison `reverse_cost`. The five printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`. The sampling estimates, LP derivation, passage from lifts to readings, control and asymptotic comparison are hand arguments. No independent verdict on this refinement.

Replay from the checkout root. The imported `Entropy.lean` is the same file as at the review revision above.

```sh
d="$PWD/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-transport"
e="$PWD/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check"
(
set -eu
cd lean
out=$(mktemp -d)
trap 'if test -f "$out/Entropy.olean"; then unlink "$out/Entropy.olean"; fi; rmdir "$out"' EXIT
export LEAN_PATH="$out:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$e" -o "$out/Entropy.olean" "$e/Entropy.lean"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$d" "$d/Refinement.lean"
)
```
