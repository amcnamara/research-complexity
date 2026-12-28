# Keeping the mixed obstruction under enlargement

There are tasks satisfying the [contract](controls.md) with $`W_2/w\to1`$ and $`q_*=\Theta(w^{1/4})`$ such that even after **any single enlargement of the incidence relation preserving disjoint question supports**, the mixed cost defined below divided by $w$ diverges. Here $w$ always prices the original relation.

Specifically, in the enlarged relation first choose any partition of the questions into blocks with pairwise intersecting supplier supports within each block. Then allow ordinary rectangles of cost one crossing any blocks and weighted rectangles each confined to a single block. Require an ordinary rectangle or at least one unit of fractional weight at every incidence. We allow any enlargement keeping each originally disjoint pair of question supports disjoint. This is a valid preprocessing step for one-bit tasks. At a fixed observer input, opposite forced labels have disjoint supports, so after enlargement every supplier still sees at most one forced label, which it can use.

The [first separation](threshold.md) could be removed by this step. The [earlier simultaneous restriction proof](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/separation.md) uses two sets of the same size in a disjointness predicate. Here one of them has just one element. This lets two different sampling densities achieve load two. A common random partial choice on the other side still forces many simultaneous omissions. The comparison with the ordinary cover-free family theorem in [Hajiabolhassan and Moazami, v2, Theorem 1, pp. 3–4](https://arxiv.org/pdf/1008.3691v2#page=3) uses one singleton against a set of size $d$. The additional requirements here are one missed completion at both endpoints and one block per weighted term.

## A relation with protected pair questions

Take growing even $g$, $`H=d=g^2`$ and $`n=\lceil g^{11/2}\rceil`$. The principal suppliers are $`(i,A)`$ with $`i\in[H]`$ and $A$ a $d$-subset of $`[n]`$. There is one further supplier $`a_v`$ per element $v$. Use the following questions.

* A pair $`(e,v)`$ with $`e\in\binom{[H]}2`$ admits precisely the principal suppliers with $`i\in e`$ and $`v\notin A`$.
* A group question $`G_i`$ admits all principal suppliers in group $i$ and no others.
* A membership question $`C_v`$ admits $`a_v`$ and all principal suppliers with $`v\in A`$.

No principal incidence at a pair question can be added under the allowed enlargement. For a supplier in a wrong group use its group question. For a supplier with $`v\in A`$ use $`C_v`$. In either case the question witnessing the obstruction has support disjoint from the pair question and already contains the supplier.

## Cover respecting the cap

The $n$ pairs $`(a_v,C_v)`$ require disjoint units of weight in the original relation. Cover the last two types by one ordinary rectangle per question for weight $`n+H`$ and load one.

For a fixed group take a random subset $T$ of $`[n]`$ by independent inclusion with probability $b$. Take principal suppliers of that group with $`A\subseteq T`$. On the right take pair questions using that group with $`v\notin T`$. The same construction works simultaneously on both groups of a single fixed pair, restricting the right side to that pair. To cover an incidence to weight $u$, multiply the finite distribution by $`u/(b^d(1-b))`$. Every relevant question has load at most $`u/b^d`$.

For individual groups use $`b=1-1/(gd)`$ and $`u=1-4/g`$. On each pair use $`b=1-1/(4d)`$ and $`u=4/g`$. The two lower bounds on $`b^d`$ are $`1-1/g`$ and $`3/4`$ by Bernoulli's inequality. Consequently the load and total weight of the pair part satisfy

```math
\ell\le2\frac{1-4/g}{1-1/g}+\frac{16}{3g}\le2,\qquad
W_{\mathrm{pair}}\le Hgd+\binom H2\frac{64d}{3g}\le12g^5.
```

Thus $`n\le w\le W_2\le n+H+12g^5=(1+o(1))n`$. With no load cap the pair part alone costs $`O(Hd)`$, by taking $`b=1-1/(2d)`$ at unit demand separately for each group.

## Lower bound for all mixed representations

We show that the ordinary count $m$ plus total blocked fractional weight $F$ must be $`\Omega(H^2d)=\Omega(g^6)`$. Restrict all terms to the principal suppliers and pair questions, discarding empty terms. Completeness there uses the original incidence by the protection argument. Blocks may originally contain other questions. Within each block all occurring group pairs still intersect, since originally disjoint group pairs have disjoint supports.

For each term let $T$ be the union of its suppliers' sets $A$. Every exclusion on its right is outside $T$. Write $`m_i`$ for the number of remaining ordinary rectangles using group $i$. Each uses at most two groups so $`\sum_i m_i\le2m`$. If $`m\ge Hd^2/512`$ the claim follows since $H=d$. Otherwise at least half the groups have $`m_i\le d^2/128`$. Call these groups small.

Choose a uniform $`s=d/2`$ element subset $`A_0`$, then a uniform $`v\notin A_0`$. Call a term surviving if $`A_0\subseteq T`$ and $`v\notin T`$. For a fixed $T$,

```math
\Pr[\text{survival}]\le\frac{1}{s+1}\le\frac{2}{d}.
```

Indeed, conditional on the union of the sampled elements, exactly one must lie outside $T$ and it must be the distinguished one.

Fix a pair $`e=\{i,j\}`$ of small groups. The expected number of surviving ordinary terms using either group is at most $`d/32`$. The probability that more than $`d/2`$ survive is at most $`1/16`$. A second obstruction would be a term with $`T=[n]\setminus\{v\}`$. The probability that any ordinary term using either group has this form is at most $`d^2/(64n)`$, by the uniform marginal of $v$. Hence with probability at least $`3/4`$ both obstructions are absent.

In this event for each surviving ordinary term using either endpoint, put one element of $`[n]\setminus(T\cup\{v\})`$ into the partial set $`A_0`$. Repeated choices are harmless. Pad to a $d$-set $A$ avoiding $v$. Both incidences of this **same** $`(e,v)`$ at $`(i,A)`$ and $`(j,A)`$ are uncovered by ordinary terms. Any such term covering one would have survived, but the extension makes $`A\not\subseteq T`$. Each of the two incidences thus requires one unit of surviving fractional weight in the block containing that question.

Use the same $`(A_0,v)`$ for all pairs of small groups. The extensions can depend on the pair. In any one block consider the distinct successful pairs. They form a star or part of a triangle, so at least as many different groups as pairs occur. Each such group requires one unit of surviving terms using that group. A term can pay at most twice since it uses at most two groups, and it belongs to just one block. Taking expectations therefore gives

```math
\frac34\binom{H/2}{2}\le2\sum_t\lambda_t\Pr[t\text{ survives}]\le\frac{4F}{d}.
```

This proves the lower bound. It is attained in order without enlargement by using one block per group pair, with $`b=1-1/(2d)`$ and unit demand on that pair, plus the group and membership rectangles. The mixed representation itself has no load cap.

## Exact communication control

Append a disjoint ordinary indexing component with an even number $`h=2\lceil n^{1/4}/2\rceil`$ of groups and $`h^3`$ rows as in [the first control](controls.md#load-one). Its weight is $`h^4`$ at load one. Use matching component tags in the observer promise. On indexing take the hard table answer. On the first component any one-bit factorization will do, for example a table on the groups requested on pairs with equal entries and on individual group questions, with a separate all-zero observer value permitting all questions. Use the table at the supplier's group on table inputs, with arbitrary labels for suppliers admitting no such question.

The combined weight is $`\Theta(n)`$ and the load-two price divided by that weight still tends to one. The lower bound on mixed cost still applies by restriction, so its ratio to the combined weight is $`\Omega(g^{1/2})`$. The first component's supplier name takes $`O(d\log n+\log H)=o(p)`$ bits. Send it when appropriate with a component tag. Its separate bit suffices on that component, and the requested table suffices on indexing. Pad to $h$ bits. The [projection lower bound](controls.md#optimized-cost) on nondummy words is $`h2^{-p/h^3}=\Omega(h)`$. Thus $`q_*=\Theta(w^{1/4})`$ with both maps optimized.

For another way to locate the difference, apply [the exception criterion](exceptions.md) with any fixed $`0\lt\delta\le1`$ to the displayed cover. Only the pair questions can have exceptions, and their entire subrelation costs $`O(Hd)=O(g^4)`$ at unrestricted weight. Consequently (1) attains the target despite the universal obstruction to the mixed representation. The test is for one enlargement on the entire question set. Processing separate question types under different enlargements is outside that lower bound.

[The finite replay](protected.py) checks every excluded principal addition on four groups with three-subsets of seven elements, the survival bound for every subset of seven elements at restriction size two, two simultaneous extensions with the singleton obstruction separated, and exact bounds on the two sampling densities. It does not enumerate large mixed representations.
