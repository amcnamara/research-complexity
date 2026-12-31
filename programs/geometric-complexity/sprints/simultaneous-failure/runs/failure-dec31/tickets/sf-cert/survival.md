# Can a change of prices itself force more products to disappear?

**CERT · continuation of [the contact argument](retention.md).** The [joint record proof](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6` allows a product to disappear on the left when the final prices are reoptimized. This is stronger than asking whether it vanishes on all the selected columns. Here the whole price map may change with the restriction.

**Result.** For any one restriction retaining at least half the labels, this extra freedom still gives an exact obstruction on simple positive bodies after standard padding. The best signed charge for disappearing products equals the number of original facet rows with zero slack on the selected points of both blocks. This holds even at the exact sum of separate widths. There is also a simultaneous bound for families, without a common retained column. The restriction on the number of simultaneous maps is given in (18). No assertion of simplicity at minimum cost is made.

## 1. Allow both maps

Write $`D=n(n+1)/2`$, $`C=C_n`$ for the hull of the singles and distinct pair products of binary words, $Q$ for any nonempty polytope and $R=C+Q$. As in the [brief](../../../../SPRINT.md), $a,b$ are the respective minimum numbers of inequalities in the two real lifts for $Q,R$, with free equations, arbitrary affine outputs, arbitrary sharing within each and possibly unbounded fibers. Both bodies are fixed for all prices. Use the [full joint slack table](../sf-matrix/proof.md) with both blocks. Its canonical rows are facet normals of the positive body. Each column is a generating point of one of the two bodies, including all their vertices.

For the moment take any nonnegative matrix $M$ with at most $D$ zeros in each column. For each of $h$ restrictions in a law $`\mu`$ let $`P_f,B_f`$ be arbitrary nonnegative matrices with

```math
 M_f=P_f M B_f,\qquad
 A_f=\{i:(P_f)_{*,i}\ne0\},\qquad J_f=\{j:(B_f)_{j,*}\ne0\}.
```

Assume $`J_f\ne\varnothing`$ and let $`I_f`$ be the source rows zero throughout $`J_f`$. Write $`g'_f(X)`$ for the indicator of $`P_f X B_f=0`$. For a nonzero product, survival requires both a positive row factor in $`A_f`$ and a positive column factor in $`J_f`$. Allow any real linear $L$ with

```math
 L(X)\le\beta+\mathbb E_\mu g'_f(X),\qquad
 X=uv^\top\le M,\quad u,v\ge0,\quad\beta\ge0.
```

This also describes additive certificates for savings on **all** subcollections of products measured by the nonnegative rank of their summed contributions on the final table. A single nonzero surviving image has rank one, and counting disappeared terms never overstates this saving. The argument requires every dominated product as a challenge, as in [the right-coefficient test](retention.md) (17). If the argument only applies to products coexisting in a particular small factorization this implication need not hold.

Write $`\tau(M)`$ for the [signed unit test value](pullback.md), and $r$ for the width allowance. Set $z=hD$. Under the two numerical hypotheses

```math
 \min_f |A_f|\ge 4z,\qquad
 2r\ge 3\big(\tau(M)+z\big),                                      \qquad (18)
```

every test satisfies

```math
 L(M)-\beta r\le \frac32\,\mathbb E_\mu |I_f|.
 \qquad (19)
```

For $h=1$ the bound is $`|I_f|`$. If $`\beta=0`$ the second hypothesis of (18) can be dropped throughout. The first uses the number of distinct original rows still read by the maps, regardless of how small their coefficients are.

## 2. One surviving challenge

Consider a dominated product $X$. Suppose that for every $f$ in a subfamily $G$ we are given an index $`k_f\in J_f`$ such that every active row of $X$ has strictly positive cap in column $`k_f`$. Then

```math
 \tfrac23 L(X)\le\beta+\mu(G^{\mathrm c}).                          \qquad (20)
```

This is immediate for the zero product or for empty $G$. For each $f$ in $G$ choose a row uniformly among rows of $`A_f`$ having positive cap in **all** the chosen columns. At most $hD$ rows have been excluded from each set, leaving at least $3hD$. For every fixed column $j$, the probability that all chosen rows are positive there is at least $2/3$ by the union bound.

Let $`a_j`$ be the score of column $j$ of $X$ in $L$. Keep the column factor only where $`a_j\gt0`$ and every chosen row has positive cap. The resulting product $Y$ has expected score at least $`(2/3)\sum_j\max(a_j,0)\ge(2/3)L(X)`$. This is why negative weights do not spoil the averaging.

For each outcome keep all positive factors unchanged. Give any missing row factors at the chosen rows and any missing column factors at the chosen columns a common arbitrarily small positive value. The new entries are positive only at cells with positive cap. For old active rows and new columns this follows by hypothesis, for new rows and old columns by the column selection, and for new rows and new columns by the initial exclusions. All newly positive entries tend to zero, so a sufficiently small choice is legal by finiteness. This product survives both maps for every $f$ in $G$. Taking the limit gives $`L(Y)\le\beta+\mu(G^{\mathrm c})`$. Averaging proves (20).

## 3. Accounting for the width

Choose any one column in each $`J_f`$. Let $E$ be the union of the zero rows at the chosen columns. Then $`|E|\le z`$ and every $`I_f\subseteq E`$. On the complementary row block, (20) applies to every dominated product with $G$ the entire family. The score on that block is at most $`(3/2)\beta\tau(M)`$. Indeed restrict a product to those rows before applying the functional and normalize the resulting test, or at zero allowance use the single rows.

For each exceptional row $i$, challenge by the whole row alone. Now take $G$ to consist of precisely those $f$ for which $`i\notin I_f`$. Choose the columns afresh for this row, using its nonzero entries in $`J_f`$ for that subfamily. Thus (20) bounds the row score by $`(3/2)(\beta+\Pr_\mu(i\in I_f))`$. Summing gives (19) under (18). For a single restriction, use the direct allowance $`\beta+1`$ on the tight rows instead. All remaining rows have zero probability of tightness. This proves the sharper bound.

## 4. Applying both bounds under the same padding

Fix any simple $R$ and take $`Q_t=Q+tR`$, $`R_t=(1+t)R`$ at a sufficiently large scale $t$, depending only on the bodies. The two bodies have the same normal fan as $R$. Indeed the maximizing faces of $R$ already determine those of both summands, and adding $tR$ to $Q$ retains this common refinement. Thus the canonical joint table $M$ at this scale has at most $D$ zeros in each column. All original and extra prices are allowed. If a larger table is $`UMV`$ as in [the pullback proof](pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`, pull the functional back and replace the final maps by $`P_fU`$ and $`VB_f`$. This leaves the final readings exactly unchanged.

Use any sequence of common exposed faces and linear images as in [the joint report](../../reports/2026-12-31-070739-joint.md). The final target is a translated $`C_{n-d}`$, and $`M_f`$ contains the full final positive slack table. Let $`b_f`$ be that positive body's extension complexity. Then

```math
 |A_f|\ge b_f,\qquad b\ge b_f.
```

The first bound holds because the positive block factors through the active source rows and contains a full slack matrix. The second follows by taking faces and images in the positive lift. Thus if every $`b_f\ge4hD`$, the first hypothesis of (18) holds. In particular the [reviewed positive lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` applies to every final body. It gives $`b_f=\Omega(D\log D)`$ uniformly when $`n-d\ge n/2`$. This covers a single restriction and every fixed number of simultaneous restrictions at all sufficiently large sizes.

**Separate width.** Denote by $F$ the signed unit test value of the original positive slack matrix $A$. For all sufficiently large $t$,

```math
 \tau(M)\le F+1,\qquad b+F-1\le r_t\le a+2b,                         \qquad (21)
```

where $`r_t`$ is the actual minimum separate cost of the padded pair. The first estimate is the paired-vertex proof of (2) with $`1+t\ge a`$. For the second, the padded negative table on the paired list divided by $`1+t`$ is bounded entrywise by $A$ and tends to $A$. A **fixed** unit test on $A$ scoring more than $`F-1/2`$ remains valid on this table and eventually scores at least $`F-1`$. Its value lower bounds the negative cost. Scaling the positive body leaves its cost $b$ unchanged. The other inequality is the standard padding budget.

Now $`F\le b`$, $`b\ge4z`$ and $`z\ge5`$ imply $`3(\tau(M)+z)\le2r_t`$ by (21). The second hypothesis of (18) follows at exact separate cost. Neither the final prices nor the preimages enter the choice of $t$. An assumed subcubic budget would survive this padding.

**Size of the loss.** Every row of $`I_f`$ is tight at all selected positive preimages. Their affine dimension is at least $`(n-d)(n-d+1)/2`$ by projection. Simplicity gives $`|I_f|\le dn`$ by the [incident facet argument](retention.md). For one restriction equality with $`|I_f|`$ in the test bound is attainable by the diagonal test of (14). Indeed these rows lie among the incident facets of one vertex and a product surviving both maps must vanish on them. In an expanded list the original facet rows and positive vertex columns are available, and tightness holds on every retained source column by nonnegativity. Hence, for a single restriction with $`b_f\ge4D`$ and $`D\ge5`$,

```math
 \boxed{\displaystyle\sup_{L,\beta}\big(L(M)-\beta r_t\big)
 = |I_f|\le dn.}                                                   \qquad (22)
```

Thus pricing the final restriction again cannot by itself give the desired $`\Omega(dn^2)`$ charge uniformly. The law bound (19) has the same consequence at its stated coverage. This does not show that an actual record has simple positive body, that padding keeps a record, or that every large law can be reduced to the number of maps in (18). A proof using only products available at a smaller joint width, compulsory interaction across an actual subset or numerical losses **within** surviving products can escape (22). The unrestricted cubic decision stays open.

## Verification

This continues [the single-face calculation](retention.md) at `de3495b9f0af30bcaf9de9f3e2640aabefcf14cf`. The rank comparison in the [joint report](../../reports/2026-12-31-070739-joint.md) uses all retained right rows or their actual contributions. Here arbitrary changes of both maps enter the one-product challenges. The [contact proof](contacts.md) isolates a row with unconstrained off-contact values. In (20) the price and column perturbations instead obey every original cap. The same local and external search limitations as in [the first calculation](retention.md) apply. No priority or independent verdict is claimed.

[Survival.lean](Survival.lean) checks the finite signed averaging inequality assuming the survival probabilities and per-outcome bounds, the numerical implication of (21) for (18), and the two score deductions. The four axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The union bound, perturbation and geometry are hand proofs. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-cert
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Survival.lean")
node graph/github_math.cjs "$d/survival.md"
```
