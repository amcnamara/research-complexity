# Reusing partial cuts across arbitrarily many groups of scales

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · extension of [the bin argument](bands.md) at `816fcc04bc5ffeac936b2e12d58f6c9ba3289599`. Its depth bound counts **all** occupied positive bins. Here the exponent need only count a bounded number of bins **at a time** when the possible partial cuts induce sufficiently few distinct readings on the remaining labels. This includes both of [the geometric families](tiers.md) at `df67f2b8aba40f11d42243405a7b66c8bc488557` without a search for uniform filler laws. The extra hypothesis is observable. The number of groups and the ratio of the largest to smallest nonzero pair are unrestricted.

## Statement and parameters

Take a rank cap $h\ge1$. Use the same exact pair decoding, disjoint pivots, assignment of pivot sites and exception guesses as in [the matrix step](bands.md#getting-a-matrix-and-the-uncertain-labels), without a global bin limit. Run a separate test for each possible deletion of at most $h-t$ additional labels after $t$ pivots. At least one deletion test must succeed. Inside one test all assignments of the deleted and pivot sites, and all score patterns described below, must pass. Use the original loss everywhere.

The remaining rational completion is $M$, with diagonal $`D_i`$. For this test, divide its positive sites into a sequence of disjoint groups. A deterministic division may depend on the pair data. For each group $G$ write $T$ for the union of all later groups. Choose constants or supplied integer caps $b,u,g\ge1$. Allow either of the following:

* At most $g$ labels in $G$.
* At most $b$ positive dyadic bins in $G$, and $`\sum_{j\in T}D_j\le u\lambda_0`$, where $`\lambda_0`$ is the smallest bin's lower endpoint **in** $G$.

Use score resolution $1/L$ with integer $L\ge2$. Let $P$ cap the number of retained partial cuts per boundary within one score pattern. A deletion test fails if the grouping is inadmissible or this cap is exceeded. The bound for the lift, gate count, bit lengths and generation, apart from generating the tested groupings, is

```math
                     \mathrm{poly}(k,W,P)\,(Lk+1)^{\mathrm{poly}(h+b+u+g)}.    \qquad (1)
```

Use any deterministically generated family of candidate groupings, accepting a successful one and paying for each. So polynomial $L,P$ and constantly bounded other parameters still give polynomial price for polynomially many polynomial-cost groupings. Polylogarithmic $h+b+u+g$ and quasipolynomial remaining costs give quasipolynomial price. Always reject negative entries and accept zero. On the remaining inputs the test excludes **all violations**. It includes every genuine input with a successful observable grouping and count of retained partial cuts within the budget. A sufficient separation condition below bounds that count in advance.

## One score pattern throughout

As before use a global minimizer $S$ of smallest size, now breaking remaining ties by the first binary word in label order. Let $H_0$ denote all selected pivot and deleted sites. Write $x$ for the remaining indicator. On the entire remaining matrix the loss has the expression

```math
        F(H_0)-c^\top x+x^\top Mx/2,\qquad
              c_i=p_i-z(i,H_0)+D_i/2 .
```

Use $w=Mx$. The original forced decisions leave uncertain only those sites with $`-D_i\lt c_i-D_i/2-w_i\le0`$. These sites have $D_i\gt0$. Make all forced decisions at the outset, taking these sites out of their groups. On every uncertain site further record an interval of width $`D_i/L`$ for $`w_i`$ within the indicated range.

Optionally record more scores **in the same pattern**. For every nonzero signed difference vector $a$ with at most $g$ nonzeros in $`\{-1,1\}`$, define

```math
               D(a)=a^\top M a,\qquad v(a)=a^\top(c-w).
```

Record the signs, including equality, at both thresholds $`\pm D(a)/2`$. When $D(a)\gt0$ subdivide the interval between thresholds into $L$ equal subintervals. Use a singleton report at endpoints. All the reports are affine comparisons in at most $h$ parameters. They are generated just once per assignment to the initial sites. The [bounded intersections procedure](bands.md#precision-and-physical-cost) applies to equality as well by using both strict signs and clearing their denominators. With at most $`O(L(2k+1)^g)`$ comparisons, this costs $`(Lk+1)^{O(gh)}`$ times polynomial factors. No hidden value is supplied.

## Generating one group of choices

Start a pattern with the already chosen labels $H$, including forced selections even in later groups. Denote the still undecided sites of the current group and the later groups by $G$ and $T$ again. A partial cut is specified by its chosen labels, all past omissions being implicit. Check the ordinary loss at every prefix. Work separately for every retained prefix. The task in this paragraph is to give a bounded list containing the decisions of $S$ on $G$ if the incoming prefix agrees with $S$ and the checks pass.

For a small group list all subsets at once. Otherwise follow the [high-score argument](bands.md#paying-for-high-scores) **within this group**. Keep $T$ undecided in every union inequality. At entry remove the components with large internal edges in each current bin as there, trying both decisions for each such component. At every step include the option of omitting all remaining sites of $G$, leaving $T$ untouched. Otherwise guess the largest selected diagonal **in the remaining group**, dropping larger unselected sites there. Use (4) of that argument on the union of the remaining group and $T$.

Here are the changes to the estimates. In a correct continuation let $U$ be **all** remaining selected sites including the selected part of $T$. Choose a current bin with $n$ selected sites maximizing $`n\lambda`$ within the group. In the nonempty branch $n\ge1$, and

```math
       \sum_{i\in U}a_i\le (2b+u)n\lambda,\qquad
                    D_{\max}\le (2+u)n\lambda
```

where $`a_i`$ denotes deletion cost. This uses nonnegativity of the positive diagonal on $T$ and $`u\lambda_0\le un\lambda`$. Take

```math
 C=8(h+1)^2,\qquad J=C(2b+u+h(2+u)+4),\qquad K=8(h+1)J^2 .
```

If $n\gt K$ and $J$ high sites in this bin are omitted, the same score excess (7) exceeds $`hD_{\max}/8`$, a contradiction. In detail their cross sum against $U$ is at least $`Jn\lambda/C`$ while twice their addition cost plus their internal sum is at most $`K\lambda`$. All low-score selected sites left behind in that bin have small interaction with its whole selected population at the step, as their deletion costs are positive and all remaining pair readings are nonnegative. The same representative argument bounds the depth by $b(h+1)$ within the group. Allow the empty continuation at this last depth too. If a true path there still had current selections, the next true step would exceed the per-bin bounds. Thus every correct group output is retained at the claimed generation price.

## Filtering and retaining prefixes

For an output $A\subseteq G$ compute the contribution to $w$ from all now decided sites in the original matrix domain, counting selected sites only. In particular $H_0$ is absent here. At row $i$ the future contribution is between zero and $`\sum_{j\in T} M_{ij}`$ for $i\in G$. Discard the candidate if this range after translation misses the recorded interval. A true continuation is never discarded.

For each recorded contrast $a$ supported in $G$, apply the analogous check for $v(a)$. Each undecided site contributes either zero or $`-a^\top M_{\cdot j}`$, so lower and upper endpoints are given by summing negative and positive parts. Also, whenever $`\mathbf1_A-a\in \{0,1\}^G`$, changing to that decision costs exactly $`v(a)+D(a)/2`$ at the true word. Require nonnegative cost, ruling out equality if the change improves the size or tie order. These comparisons are fixed by the pattern. They use every possible local alternative of the stated difference size, even if it was absent from the generated list.

The **profile** of a resulting prefix $H'$ on $T$ is the vector $`(z(j,H'))_{j\in T}`$. Merge all prefixes with identical profiles. Keep the one with least $F(H')$, breaking ties by size then by label order. For any $`U\subseteq T`$,

```math
           F(H'\cup U)=F(H')-p(U)+P(U)+\sum_{j\in U}z(j,H').
```

Thus exactly the same future choices give the same incremental cost. On a correct path the true prefix wins any such tie comparison, since otherwise replacing it would improve the canonical global minimizer. This holds even if other prefixes passed the filters without being extendible in this score pattern. Fail this deletion test if more than $P$ profiles remain. After the last group check the final ordinary losses.

A putative negative minimum in a passing test therefore follows a surviving path to a negative checked cut, which is impossible. A genuine array with an admissible test and no overflow passes every genuine inequality. Filters only discard candidates, and the list need not remain nonempty for arbitrary patterns. Generation per group is paid for at most $P$ times per pattern, with at most $k$ groups. Comparing all the generated profiles before pruning is polynomial in their number. All new rational expressions use the same cleared pair data, simple sums over a subset and ratios with the supplied $L$. The comparisons, fixed loops and tests give (1), using the same ordinary $2N+4G'$ inequalities for $G'$ AND gates and the input cube.

## Sufficient conditions with no dependence on the number of groups in the exponent

Use the whole group and tail before forcing decisions in this paragraph. Suppose any two binary settings on $G$ with different effects on $T$ have difference $a$ satisfying at least one of the following conditions.

* Some row $i$ in the support of $a$ has

```math
           |(M a)_i|\gt D_i/L+\sum_{j\in T}M_{ij}.                 \qquad (2)
```

* The contrast is recorded and either $`D(a)\le0`$ or

```math
             \sum_{j\in T}|a^\top M_{\cdot j}|
                     \lt (1-1/L)D(a).                              \qquad (3)
```

Then **one** outgoing profile suffices per incoming prefix. Indeed, if two settings survived, their difference is supported on uncertain sites of this group. At row $i$ in (2) the two translated ranges cannot both touch the same interval of width $`D_i/L`$. For the second criterion orient $a$ from the second setting to the first. The two opposite local comparison tests require $`v(a)\ge-D(a)/2`$ and $`v(a)\le D(a)/2`$ in this pattern. This is impossible for $D(a)\lt0$, and at zero only one setting wins the canonical tie. Otherwise the two ranges for $v(a)$ have displacement $D(a)$ and width at most the left side of (3). Again they cannot touch the same recorded interval. Removing forced sites can only decrease the tail sums.

This is a sufficient promise. It does not cost an exhaustive check for a large group, since the actual list is filtered and the actual profile count is capped. When all groups obey it, take $P=1$. One can also allow a bounded number of arbitrary groups, budgeting the entire number of children at each of those groups in the cap. In particular even a large first group is harmless at polynomial cost if its $h,b,u$ are constant.

### Application to the two families with geometric levels

Try a first group consisting of the marker and fillers with positive diagonal, then the remaining bins in decreasing order. One can try all prefixes in decreasing singleton mass to locate this first group. Use all the deletion guesses, so in the proof take the one agreeing with the completion in [the example](tiers.md). Initial site removals and forced decisions can only reduce the indicated group sizes. Here each subsequent bin contains at most two labels. In the first group the marker is just one site, and all filler diagonals are within constant factors of $`X^2`$. Indeed before the bias their values are the common filler pair reading. With bias use the same conditional pair formula also on the diagonal by inserting the same label twice into that formula. The relative change per stratum is at most $`4f/B`$, since $`0\le b-d\le b`$ in that notation. The last stratum alone gives each filler diagonal at least $`X^2`$ and the total is below $`2048X^2`$. For the marker the original diagonal is at least $`q^2\ge X^2/4`$ and the correction vanishes. The tail diagonal sum is at most $`2\sum_i x_i^2\le 3X^2`$. These ratios survive the common clearing factor. Thus one may use $b=16$, $u=24$ and $g=2$. An empty first group is simply skipped.

After this first group, any two settings of an endpoint pair with the same count have identical effects on later endpoints. Different counts displace the reading on the changed site by at least $`x_i^2`$ in the original units, whereas the entire later contribution is at most $`2x_iT_i\lt2x_i^2/(4r-1)`$. Thus (2) holds with $L=4$. Budget the polynomial first group and use one further profile per incoming prefix at every subsequent group. This covers all levels and both variants without knowing any mask law.

### Limit of the separation criteria

The conditions are not automatic from rank, even at rank one. For a pair of nearly equal factors $x,x+\epsilon$ in a group, with later factor sum $s$, changing which one is included displaces the two row scores by $`x\epsilon,(x+\epsilon)\epsilon`$. The contrast has diagonal $`\epsilon^2`$ but tail width $`\epsilon s`$. For $`0\lt\epsilon\le s`$ neither criterion applies. Such pairs occur on the [full-support products](views.md#a-positive-product-on-the-full-grid). This is a limitation of the criteria only. The [first omission proof](prefix.md) still settles every rank-one case. For higher ranks we have no general bound on how many different profiles can survive across many boundaries.

## Evidence

[profiles.py](profiles.py) checks 181 geometric group boundaries including an instance with 128 levels. It tests both row and contrast criteria. In one two-dimensional example the contrast succeeds when the two individual score intervals fail. Shrinking the difference by a factor of ten makes both criteria fail. [Profiles.lean](Profiles.lean) proves the interval separation arithmetic, the opposite-sign test, the switch expansion, the absolute tail bound and the identical-profile comparison. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The assembly with the earlier union inequalities and the price proof are manual. Priority and independent review remain open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/profiles.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Profiles.lean")
```
