# The price of moving the right load through two

For an incidence relation let $`W_\ell`$ be its minimum fractional weight subject to load at most $`\ell`$ on every question. Let $M$ be the minimum cost of the following [mixed representation](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/mixed.md). Partition the questions into blocks in which any two questions have intersecting supplier supports. Ordinary rectangles can cross blocks and cost one each. Weighted rectangles must stay within one block and cost their weight. Every incidence needs an ordinary rectangle or at least one unit of weighted coverage. This test puts no load bound on the mixed representation.

On a family below the three costs on the original relation satisfy

```math
w=\Theta(H),\qquad W_2=\Theta(H^{3/2}),\qquad M=\Theta(H^2).
```

[Adding an indexing component](#meeting-the-total-budget) gives examples with $`W_2\le2w`$, even $`W_2/w\to1`$, while $`M/w\to\infty`$. All optimal unrestricted weights are tiny. The actual optimized report has order $`w^{1/4}`$. Thus the separation concerns a proposed sufficient representation, and survives both the load and the total budget test. It does not survive arbitrary enlargement of the incidence relation.

## The core

Let $`H=g^2`$ for integers $`g\ge8`$ and take $`n=2^{H^3}`$. A supplier is a group and color $`(i,s)\in[H]\times[n]`$. A question is an unordered pair of distinct groups $e$ and an excluded color $v$. An incidence means $`i\in e`$ and $`s\ne v`$. These are the pair questions in [the earlier construction](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/pairs.md) without the singleton questions. The two-group feature is essential to the load analysis.

The unrestricted minimum is $`w_0=cH`$ for $`c=4(1-1/n)`$. Use the [balanced cuts](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/examples.md#incidence) in each group, with all pairs containing it and exclusions outside the cut. Conversely a nonempty rectangle with one group on the left has area at most $`(H-1)n^2/4`$. With two groups it has area at most $`2n^2/4`$ since the pair is fixed. These follow by separating the union of left colors from the exclusions. There are $`H(H-1)n(n-1)`$ incidences. The area bound gives the claim and forces full one-group balanced cuts at every optimum, with exact coverage. At each group and any fixed incident pair the [sign calculation](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/examples.md#no-optimum-avoids-tiny-weights) therefore bounds every merged weight by $`4/n`$.

## Two densities give the load upper bound

For a fixed group choose a random color set by including each color independently with probability $b$. Use that group with colors in the set and questions containing the group with exclusion outside the set. To cover each incidence of the group to weight $u$, scale this distribution by $`u/(b(1-b))`$. This works by independence for distinct colors. Its contribution to load at each relevant question is at most $`u/b`$. The same construction can cover **both groups of a single fixed pair** at once, using the same color set on both groups. Empty rectangles can be discarded.

* In each group take $`b=1-1/g`$ and $`u=1-4/g`$.
* For each pair take $`b=3/4`$ and $`u=4/g`$ on both groups at once.

Each incidence receives one unit. The load and weight respectively are at most

```math
2\frac{1-4/g}{1-1/g}+\frac{16}{3g}
=2-\frac6{g-1}+\frac{16}{3g}\le2,
\qquad
gH+\binom H2\frac{64}{3g}\le12g^3.
```

The pair-specific weight supplies the missing coverage without using an entire unit for each pair.

## Matching bounds on both sides

Uniformly for $`0\le\epsilon\le1/2`$ one has

```math
W_{2+\epsilon}=\Theta\left(\frac{H}{\epsilon+1/g}\right),
\qquad
W_{2-\epsilon}=\Theta\left(g^3+\epsilon H^2\right). \qquad (4)
```

For positive $`\epsilon`$ an upper bound at $`2+\epsilon`$ follows also from the pure group construction at $`b=2/(2+\epsilon)`$ and $u=1$. Its cost is $`O(H/\epsilon)`$. Take the cheaper of this and the preceding upper bound. At $`2-\epsilon`$ mix the load-two cover with the pair-specific construction at $`b=3/4`$ and $u=1$, giving the latter coefficient $`3\epsilon/2`$. This meets the load bound by convexity.

For the lower bound write the cap as $`2+\tau`$. Each term is either pure in a group or mixed on one pair. At a question $`(e,v)`$ let $`m_v`$ be its mixed weight, suppressing the pair in this notation. For a pure term $t$ at the question let $`d_t`$ be its number of left colors divided by $`n-1`$. Average the coverage inequalities over the $`n-1`$ permitted colors in each group. A mixed term contributes at most its weight to each group. Hence

```math
2\le\sum_{\mathrm{pure}}\lambda_t d_t+2m_v,\qquad
\sum_{\mathrm{pure}}\lambda_t(1-d_t)\le\tau+m_v. \qquad (5)
```

At $`\tau=-\epsilon`$ this forces at least $`\epsilon`$ mixed weight per pair. Mixed terms are disjoint across pairs. Together with monotonicity and the lower bound at two proved next, this suffices below two.

Set $`\tau=\epsilon\ge0`$. Write $`U_i`$ for total pure weight in group $i$. At a pair containing $i$, let $m$ be the average of $`m_v`$ over the $n$ exclusions. Let $`f_t`$ be the fraction of these questions in pure term $t$ of group $i$, zero if absent. For $`f_t\gt0`$, completeness gives $`f_t\le1-d_t+1/n`$. Averaging (5), and using the single-group demand as well as the load bound, gives

```math
\sum_{t\text{ in }i}\lambda_t f_t\ge1-m,\qquad
\sum_{t\text{ in }i}\lambda_t f_t^2
\le\epsilon+m+\frac{2+\epsilon}{n}.
```

Consequently for $`m\lt1/g`$, Cauchy–Schwarz gives

```math
\frac14\le(1-m)^2\le U_i\left(\epsilon+m+\frac{2+\epsilon}{n}\right)
\le2 U_i(\epsilon+1/g).
```

If at least half the groups have $`U_i\ge1/(8(\epsilon+1/g))`$, their sum suffices. Otherwise at least half the groups fall below this threshold and all pairs between those groups have $`m\ge1/g`$. Their mixed weights total $`\Omega(H^2/g)`$, which also suffices. This proves (4).

## Why mixing ordinary rectangles with blocks still costs more

The following uses the simultaneous obstruction in [the disjoint subsets comparison](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/separation.md#forcing-the-weighted-part-to-pay-separately-for-many-pairs). Here a single excluded color can witness the obstruction for every pair.

If there are at least $`H^2`$ ordinary rectangles there is nothing to show. Otherwise each group has at most $`2^{H^2}`$ colors whose membership pattern in the ordinary left sides occurs only once within that group. Since $`n\gt H2^{H^2}`$, choose one color $v$ with a nonunique pattern in **every** group. In group $i$ take a different color $`s_i`$ with its pattern. For any pair $e$ containing $i$, the incidence of $`(i,s_i)`$ at $`(e,v)`$ has no ordinary rectangle. Such a rectangle would also admit $`(i,v)`$.

In a block take just the selected questions $`(e,v)`$. Their group pairs are pairwise intersecting. The union of their groups has size at least their number of pairs. Indeed a pairwise intersecting family of distinct two-sets is a star or is contained in a triangle. Each represented group requires at least one unit of weighted terms using that group for its uncovered incidence. A nonempty term uses at most two groups and belongs to only one block. Summing gives cost at least $`\binom H2/2`$. Conversely, partition by pair and apply the pair-specific construction with $`u=1`$ at constant cost per pair. Thus $`M=\Theta(H^2)`$.

## Meeting the total budget

Append a disjoint [balanced indexing component](controls.md#incidences-and-answers) with $h$ groups, $`h^3`$ rows, singleton exclusions only and the same $n$ colors. Take $`h=2\lceil g^{7/8}\rceil`$. Use matching tags on the observer and question, with no cross incidences. Since nonempty rectangles cannot meet both components,

```math
w=c(H+h^4)=\Theta(g^{7/2}),\qquad
W_2\le c h^4+12g^3\le2w,\qquad
W_2/w\to1.
```

The second component attains its optimum with load $`c/2`$. Every term of every unrestricted optimum on either component has weight at most $`4/n`$. The integer count divided by $w$ diverges by distinct rows in the indexing component. Each indexing supplier sees weight $`ch^3/2=\Theta(p)`$ in the displayed cover. Restriction to the core shows $`M/w=\Omega(g^{1/2})`$. Even at any fixed margin below load two, (4) precludes a cover of weight $`O(w)`$ for the combined task.

Give the observer the requested row's arbitrary table, with constancy on a permitted pair. The output is the indicated entry. One separate bit evaluates the table at the supplier's actual group. For a chain identify the core group with a component tag on the first link, fitting $p$ eventually. In the core send the corresponding bit with padding. In indexing send the full $h$-bit table. The question distinguishes the components. The projection lower bound on fixed colors is $`h2^{-p/h^3}=\Omega(h)`$. Thus $`q_*=\Theta(w^{1/4})`$. The same incidence and observer promise allow the easy first-table-entry output at cost one.

The [exception criterion](exceptions.md) also works. Under the displayed load-two cover use $`\delta=1/2`$. In indexing, the weight shared with any other supplier admitting the same question is at least one half by conditioning a balanced cut to include one color and exclude another. The entire core suffices as $`P_E`$, at cost $`cH=o(w/J_+^2)`$. This yields the target for any one-bit factorization on this relation. Here one can also separate the components by question and use the previous general estimate on the core.

The test has a real scope limit. In the core one can drop all color exclusions without making any previously disjoint nonempty question supports intersect. The group pairs already determined their intersections. A one-bit factorization extends by giving each supplier the unique required forced label at any fixed observer input, defaulting when unused. After this change ordinary group rectangles suffice for the core. Thus the lower bound on $M$ concerns the given incidence matrix. It does not obstruct every implementation or every permissible enlargement.

[Finite checks](threshold.py) verify the two cut densities and their loads, the interpolated caps, the excluded fraction estimate and the block count on all intersecting subfamilies of the edges on six groups. The next test is whether the separation can persist when extra incidences are allowed.
