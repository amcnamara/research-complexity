# Exact controls at loads one and two

For a finite task with legal triples exactly $`P(x,z)\land Q(y,z)`$, take Boolean answers $`D_1(y,z)=D_2(\beta(x,y),z)`$ on those triples, with a single bit $`\beta`$. Let $w$ be the minimum weight of a fractional cover of $P$ by complete rectangles. A cover gives each incident pair weight at least one. Write $`W_2`$ for the minimum with the additional constraint of total weight at most two on all terms mentioning each fixed $z$. The actual budget is always $`p=\lfloor w^{3/4}\rfloor`$. Write $`q_*`$ for the minimum report length in $`D(B(A(x),y),z)`$ with this first budget. All lengths are fixed, including control. Descriptions and work are free.

## Load one

If a cover has load at most one then for every incident question **every** positive term mentioning it contains its entire supplier support. This follows by summing the incident inequalities at one supplier at a time. Thus each distinct nonempty support consumes at least one unit, from disjoint sets of terms. One ordinary rectangle per distinct support suffices. Under the total budget $`2w`$ the [ordinary cover estimate](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/integer.md) gives $`q_*=O(w^{1/4})`$. Here and below, when the first budget covers all ordinary memberships we can instead send them. The observer then knows the supplier supports of all possible questions, and one representative with this membership pattern gives its one-bit label.

For a tight control take even $h$ and $`t=h^3`$ rows of ordinary indexing with a dummy in each row. A question names a row and a nondummy group from $`[h]`$. A supplier word admits it just when its value in that row is that group. The observer knows the row and an arbitrary binary table on the groups. Return the table entry at the question's group. The row match is $Q$. A word admitting a single question exists for each question, so the weight is $`th`$, attained with load one. A nondummy word sees weight $`t=p`$ in this cover. The [projection and bin proof](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/examples.md#equal-size-measures) gives $`q_*=h/2`$.

## Endpoint example

There are tasks with the following simultaneous properties as even $`h\ge4`$ grows.

* $`W_2=w+h^2=(1+o(1))w`$, with $`w\sim4h^4`$. At every unrestricted optimum each merged term has weight at most $`4/n`$ for $`n=2^{h^2}`$. The integer count divided by $w$ diverges.
* $`q_*=\Theta(h)`$. On the same incidence an easy output has optimum one.
* A first map using $`o(p)`$ bits permits $h$ report bits when given to the reader for free. With only the report and question, the **same map** requires $`\Theta(h\log h)`$ bits even with all report bits free to depend jointly on both observer inputs.

This combines the [balanced cut example](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/examples.md) and the [pair conflicts](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/pairs.md). We remove the exclusion from the pair questions themselves. We also keep a component forcing a lower bound against the optimized map.

### Incidences and answers

Use disjoint components for both the suppliers and the questions, with no cross incidences. The observer supplies the matching component and row, as required by $Q$.

1. In the first component use $`t=h^3`$ rows. A supplier has one group and one color $`(i_u,s_u)\in[h]\times[n]`$ in each row. It admits a question $`(u,i,v)`$ if $`i_u=i`$ and $`s_u\ne v`$.
2. In the second component use a single row with $`H=h^2`$ groups and $n$ colors. A supplier is $`(i,s)`$. It admits the analogous singleton exclusions $`(i,v)`$ for $`v\ne s`$. It also admits every unordered two-group question containing $i$, whatever the color.

The observer has an arbitrary table of bits on the requested row's groups. For a pair require the table to be constant on the pair. Return the value on the singleton or pair. Taking the actual supplier's group gives the one-bit witness with $`D_2(b,z)=b`$. Default to zero when the component tags mismatch. For the easy control use the first table entry everywhere, with the same promise. Some fixed singleton has both answers as the table varies.

### Cover prices

Write $`c=4(1-1/n)`$. For singletons the [area and sign calculations](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/examples.md#incidence) give exact costs $`cth`$ and $`cH`$, with every merged weight at most $`4/n`$. Extend each balanced cut rectangle of the second component to all pairs containing its group. This is complete and covers each new incidence to weight $`c/2\ge1`$. Restricting any optimum back to the singleton subproblem must preserve its full weight and optimality. The bound on merged terms thus also holds before restriction. Consequently

```math
w=c(th+H).
```

Already the first component has $`(hn)^t`$ distinct incidence rows. In an ordinary cover each row is specified by a subset of the rectangles, so the count is at least $`t\log_2(hn)`$.

The second component's extended optimal product cover loads each pair to $`2c`$, exceeding two. Instead keep balanced cuts just for singleton questions, at load $`c/2`$. Add one unit rectangle for each large group, with all its suppliers and all pairs using it. This gives $`W_2\le w+H`$. In the first component every supplier sees total weight $`ct/2=\Theta(p)`$. In the second, the two unit portions of a pair are disjoint, and no first supplier for that pair has positive shared weight with every supplier admitting it.

Here is the matching lower bound for $`W_2`$. Work in the second component alone. Normalize the singleton area of each nonempty rectangle by $`n^2/4`$, calling the result $e$. We have $`e\le1`$, since singleton incidences in one rectangle are confined to one group and the two color sets must be disjoint. Thus $`\sum\lambda e\ge cH`$. It remains to charge at least $H$ to $`\sum\lambda(1-e)`$.

For each pair $z$, divide its terms into pure terms on just one of its groups, and mixed terms using both groups. Each mixed term mentions only that pair and has $`e=0`$. Let $`M_z`$ be their weight. For each pure term let $s$ be its fraction of the group's colors. Then $`e\le4s(1-s)\le4(1-s)`$. Average incidence coverage over colors and sum over the two groups. Together with load at most two this gives

```math
2\le\sum_{\mathrm{pure\ at}\ z}\lambda s+2M_z,
\qquad
\sum_{\mathrm{pure\ at}\ z}\lambda\le2-M_z,
\qquad
\sum_{\mathrm{pure\ at}\ z}\lambda(1-s)\le M_z .
```

Therefore pure terms at $z$ contribute at least $`2-6M_z`$ to the sum of weighted deficits $`1-e`$. A pure term can be counted at most $`H-1`$ times. Summing and adding back the mixed terms once gives

```math
\sum\lambda(1-e)\ge
H+\left(1-\frac6{H-1}\right)\sum_z M_z\ge H .
```

This proves the claim. It also forces zero mixed weight at equality for $`H\gt7`$. In particular allowing the extra weight in the ticket makes a difference even for a vanishing relative increase over the unconstrained optimum.

### Optimized cost

The first map can identify the component and, in the second component, the group. This uses $`1+\lceil\log_2 H\rceil\le p`$ bits. In the first component send the whole table of length $h$. In the second send the answer and pad to $h$. The question identifies the mode.

For the lower bound restrict the first component to color one in every row. Under any first map one class has at least $`h^t2^{-p}`$ such words. Some row projection has at least $`h2^{-p/t}=\Omega(h)`$ groups since $`p/t`$ is bounded. Varying the table on these groups forces distinct reports by singleton questions with exclusion two.

### A costly fixed map

Use one class for the first component. For the second, choose for each group $i$ a surjection from the colors to all $h$-subsets of $`[H]`$ containing $i$. The bound $`n=2^H`$ suffices. Send the resulting set, with a component tag. The cost is at most $`1+\lceil\log_2\binom Hh\rceil=o(p)`$. Every such class projects onto exactly its indicated set.

With the first message free at the reader, send the table on the projection, in increasing order. On pair questions either projected endpoint suffices when both occur. The first component already requires $h$ bits for this map. With the usual private first message the report can name the set and send its $h$ entries. This costs $`O(h\log h)`$ including control.

For the converse divide $`[H]`$ into $`h/2`$ blocks of $h$ ordered disjoint edges each. Select one edge independently per block. Its endpoints over all blocks specify one class. In each block set the table equal to one on earlier edges, zero on later edges and zero then one on the selected edge.

Any two different selections have a block on which the selected edges differ. Use the zero endpoint of the earlier selected edge and the one endpoint of the later selected edge as a pair question. It is permitted for both tables, which are respectively zero and one on it. Each class contains an admitting supplier, so the required reports differ. This gives $`h^{h/2}`$ pairwise conflicts. No part of the report was required to be independent of the first message.

Unlike [the earlier example testing the entropy inequality](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/tight.md), this fixed map is tested only for its first length and its cost with a free name. No claim about that stronger inequality is needed.

[The finite replay](controls.py) checks the two constructions, the pair conflicts, and the deficit inequality for small color sets with half-unit terms subject to the two averaged incidence constraints. It uses exact integer or rational comparisons. The asymptotic statements use the proof above.
