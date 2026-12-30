# All splits at once for one-coordinate witnessing prices

**COVER · exact positive control and its boundary.** Restrict only the **witness** in (2) of [Components](components.md) at `9ad12e88382b12e530f2f103ed7931586eb3ae2a` to prices supported on one outside coordinate. This may be a single or a pair, with either sign. Keep all splits, every tied optimizer, arbitrary integer orders, the entire set of real row prices and one column per distinct sum. An addition of cost $`O(D)`$ to both sides gives (3) of Components for **all** the resulting changes simultaneously. A second nonzero price coordinate, however small, can invalidate this construction.

## 1. A cube and its axial points

Start with $`C_n+Q=R`$, positive budget $b$ and any $Q$. Take $`L\gt1+\mathrm{diam}_\infty R`$ and use

```math
       H=\mathrm{conv}\left([-L,L]^D\cup\{\pm(L+1)e_c:1\le c\le D\}\right).
```

Use an output $`u+(L+1)\sum_c(\lambda_c^+-\lambda_c^-)e_c`$ with $`\lambda^\pm\ge0`$, $`\alpha=1-\sum_c(\lambda_c^++\lambda_c^-)\ge0`$, $`|u_c|\le L\alpha`$. This costs $4D+1$ inequalities. Add $H$ to both sides, so the positive budget is at most $b+4D+1$ and any supplied negative budget increases by the same extra amount.

At witnessing price $`\sigma e_c`$ with $`\sigma\in\{-1,1\}`$ the added winner is uniquely $`\sigma(L+1)e_c`$. Any separated target word for this primary must have the losing bit value on coordinate $c$, since otherwise it would itself belong to the winning face. This applies to the product coordinate as well. The gap in $`\sigma e_c`$ score is exactly one. For each signed coordinate take a fixed $`r^*\in F_R(\sigma e_c)`$ and a positive preimage. Every separated sum with this witness has form

```math
        S=r+\sigma(L+1)e_c,\qquad r\in R,\qquad r_c=r^*_c-\sigma.
```

The signed coordinate is determined by $S$. Its $c$ entry is outside the old projection interval at that end, and all other entries are in their old intervals. In particular if two such sums agree on all coordinates displayed on $B$, their witnesses for $B$ use exactly the same signed coordinate, since both witnesses are supported on $`J_B`$.

Assign $`r^*`$ to the old term, $`\alpha=1`$, $`\lambda^\pm=0`$ and $`u=S-r^*`$. The $c$ entry of $u$ is $`\sigma L`$ and all others have magnitude below $L$. This is a single preimage for each point even when there are several splits or originating decompositions. Assign arbitrary fixed preimages at all remaining sums.

On every tested edge only the two interval slacks per changed coordinate vary. Use the two price parts on those inequalities, followed by optimal multipliers for the remaining linear objective on the simplex of weights. These give exact payments for every row. Changes in the intervals are the same signed coordinate differences on every edge, irrespective of which signed coordinate was fixed. Thus even signed mixtures across splits satisfy the absolute payment rule.

## 2. An arbitrarily small second price

Use the same construction starting from $Q=0$, $`R=C_n`$, with the supplied simplex budget $`2^n`$. Take outside labels $`h,i`$ and free labels $`j,k`$. For $`0\lt\epsilon\lt1/L`$ the primary $`e_h+\epsilon e_i`$ still exposes only $`(L+1)e_h`$ on $H$, since $`L(1+\epsilon)\lt L+1`$. The target must have both outside bits on. Use only $h$ on outside in the column words, which makes every column separated independently of the code order. Add that same negative winner. Take the two free words with all bits zero or only $`j,k`$ on.

At the actual row $`w=T e_h+e_{jk}-e_j`$ with $`T\gt 2L+1`$, the same axial point wins since $`TL+2L\lt T(L+1)`$ and all other axial scores are lower. Both chosen target words attain the maximum $T$ because $`x_jx_k-x_j\le0`$. The two equal-outside sums have zero slack, hence zero payment vectors in **any** factorization. Yet the required absolute coordinate change is two. This uses only two individual columns. Taking $`\epsilon`$ arbitrarily small after choosing $L$ still gives the contradiction.

Thus the operator that supplies all the one-coordinate tests does not survive a refinement that makes a tied target bit decisive without changing the negative winner. The [wall tests](walls.md) address a necessary change of the negative faces at more general prices.

## 3. Verification

[Exact replay](axes.py) checks the superset of all losing-bit witnesses, including any that a code might exclude, on $`C_5+C_5`$ with 6,400 distinct sums and 201,600 equal-total pairs. Using a coordinate cube instead of the second target copy gives 30 sums with complementary decompositions. It also checks 32 positive perturbations and the two optimal columns of Section 2. [Lean](Axes.lean) checks the redirection, identification and price inequalities with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The lift argument and code claims are by hand.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/axes.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Axes.lean")
```
