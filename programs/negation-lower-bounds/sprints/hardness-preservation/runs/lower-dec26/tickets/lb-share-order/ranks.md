# Simultaneous constraints on several groups of tree weights

Keep the [recovery notation and hypotheses](inversion.md). The following conclusions are necessary at every sufficiently large K3 length. Take any disjoint nonempty groups of tree positions $`S_1,\ldots,S_d`$ with $`n_i=|S_i|\ge w^{1+\epsilon}`$ for fixed $`0\lt\epsilon\lt1`$. They may cover all tree bits. Put $`\sigma_i=\sqrt{n_i q(1-q)}`$ and let $`H_i`$ be independent $`\mathrm{Bin}(n_i,q)`$ variables. Choose any integer rank box $`[l,u]=\prod_i[l_i,u_i]`$ with
```math
\Pr(H\le l)\ge w^{-\epsilon/4},\qquad
\Pr(H\ge u)\ge w^{-\epsilon/4} . \qquad (8)
```
All inequalities on vectors are coordinatewise. For example, the box can include all ranks within $`\gamma\sigma_i\sqrt{(\ln w)/d}`$ of each mean simultaneously for $`1\le d\le c\ln w`$, with sufficiently small positive $`c,\gamma`$ depending on $`\epsilon`$. Indeed a binomial point at distance at most $`B\sigma_i`$ for $`1\le B\le 3+\sqrt{\ln w}`$ has mass at least $`\exp(-O(B^2))/\sigma_i`$. Start at the mode by Stirling and sum the log adjacent ratios of size $`O((B+1)/\sigma_i)`$. Include another standard deviation beyond each endpoint in the corresponding tail. Each product is at least $`\exp(-O(d+\gamma^2\ln w))`$.

Sample a chain independently in each group by a uniform random ordering. Draw the outside tree bits independently at bias $q$ in the zero convention. For a rank vector $h$ use the union $`Y_h`$ of the first $`h_i`$ zeros in each group with the outside zeros. Write $`b_h=b(Y_h)`$. Then $`Y_H`$ has the original product law.

**Claim.** Fix $`A\gt0`$. Uniformly at *every* $`h\in[l,u]`$ and $`|s-s_0|\le A\sqrt w`$,
```math
\Pr(b_h\le s)=a(q)^2+Dp_s+O_A(D/\sqrt{\ln w}). \qquad (9)
```
Furthermore put $`L=\sqrt{w/\ln w}`$. Every integer interval $J$ of length $`\lceil K L\rceil`$ within this graph window, for a sufficiently large fixed $`K=K(A)`$, satisfies
```math
\Pr\left(b_h\in J\ \text{for all } h\in[l,u]\right)
=\Theta_{A,K}(D/\sqrt{\ln w}).\qquad (10)
```
If all groups are in leaf seeds and $`\sum n_i\le w^{2-\epsilon}`$, the event in (10) can additionally require identical cutoff throughout the box. The cutoffs between the two endpoint tree sets obey the same bounds on each event, by nesting. This includes **all** intermediate subsets of the free positions, even off the sampled chains.

For example with a partition of all tree bits, a single fixed vector of simultaneous ranks in the box requires $`\Omega_A(\sqrt{\ln w})`$ distinct central cutoff values. The same separated intervals of values are required at every other vector, with entire subcubes joining them. An arbitrary list of $`o(\sqrt{\ln w})`$ possible central labels at even one such vector fails. This allows the list to depend on the vector and does not restrict the number of labels outside the window.

## Comparing two random ranks

Define $`f(h)=\Pr(\mathrm{Bin}(Q,q)\ge b_h)`$ on each sampled product of chains. This lies in $`[0,1]`$ and is increasing in each index. Let $`H'`$ be an independent copy of $H$, using the **same** outside bits and orderings. We prove
```math
\mathbb E|f(H)-f(H')|\le C\sum_i q(1-q)G_{S_i}/\sigma_i .\qquad (11)
```
Here $`G_{S_i}`$ is the sum of the pivotal probabilities of those tree bits at common bias $q$.

For a binomial variable $X$ of mean $`\mu`$ and standard deviation $`\sigma=\sigma_i`$ and an independent copy $`X'`$, take any nondecreasing function $g$ on its support. Then
```math
\mathbb E|g(X)-g(X')|\le (C/\sigma)\,\mathbb E[(X-\mu)g(X)].
```
It suffices to check $`g(x)=[x\gt j]`$. A constant cancels, and absolute differences add for the nonnegative linear combination of such steps. For $`j\ge\mu`$ the conditional mean of $`X-\mu`$ above $j$ is at least a positive multiple of $`\sigma`$, whenever the event is nonempty. This holds above $`\mu`$ by the binomial mass one to two standard deviations above the mean and conditioning further can only increase the mean. For $`j\lt\mu`$ use the conditional mean of $`\mu-X`$ on $`X\le j`$ instead and the zero mean of $`X-\mu`$. Either estimate dominates the required multiple of $`2\Pr(X\gt j)\Pr(X\le j)`$.

Change the independent coordinates of $H$ to those of $`H'`$ one at a time, conditioning on the other ranks and the chains. The triangle inequality and this one-dimensional bound give the sum of the corresponding covariances divided by $`\sigma_i`$, times $C$. Averaged over the chains the covariance in coordinate $i$ equals $`q(1-q)G_{S_i}`$. Indeed $`H_i`$ counts the zeros in that group. Each zero indicator has covariance with rejection equal to $`q(1-q)`$ times its pivotal probability, by conditioning on the indicator. This proves (11).

Now fix the chains and $H$. When $`f(u)\ge f(H)`$, conditioning $`H'\ge u`$ realizes at least this increase. For the opposite direction condition $`H'\le l`$. Both arguments work at either endpoint. Hence (8) gives
```math
\mathbb E R\le 2 w^{\epsilon/4}\mathbb E|f(H)-f(H')|,\qquad
R=|f(u)-f(H)|+|f(l)-f(H)| . \qquad (12)
```
This controls the maximum difference from $`f(H)`$ anywhere in the box. Since $`\sigma_i=\Omega(w^{\epsilon/2})`$ and $`q G_T=O(jmD)`$ for the full tree by (4),
```math
\mathbb E R=O(jmD w^{-\epsilon/4}).
```
For leaves we use the [sharper derivative estimate (16)](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md#2-how-much-tree-movement-the-pins-allow), $`G_{S_i}=O(m n_i D/w)`$. It follows from the same recursion with just the initial seed derivative and equivalence of the leaf bits. Condition (8) implies $`d=O(\ln w)`$ since on each coordinate at least one of the two tail probabilities is at most $`(1+O(1/\sigma_i))/2`$. Thus under the additional leaf hypotheses,
```math
\mathbb E R\le O\left(w^{\epsilon/4}mD \sum_i \sigma_i/w\right)
\le O\left(mD \sqrt{\ln w}\, w^{-1/2-\epsilon/4}\right).
```

## Comparing cutoffs

Moving a cutoff by one in the graph window enlarged by $`2\sqrt w`$ changes its rejection probability by at least $`c_A/\sqrt w`$ by the binomial estimates. If $`b_H\le s-\lceil L\rceil`$ but any $`b_h\gt s`$ in the box, or $`b_H\gt s+\lceil L\rceil`$ but any $`b_h\le s`$, then $`R\ge c_A L/\sqrt w`$. By (12) such events have probability $`o(D/\sqrt{\ln w})`$. Apply (2) at the two shifted indices, using the upper graph increment bound (1) for the intervening $`p_s`$. This proves (9).

Shorten $J$ at each end by $`\lceil L\rceil`$. By (1) the nominal mass in this inner interval is at least $`c_A(K-3)D/\sqrt{\ln w}`$, and the two errors in (2) have constants independent of $K$. Thus for sufficiently large fixed $K$, $`b_H`$ lies inside with probability $`\Omega_{A,K}(D/\sqrt{\ln w})`$. Leaving $J$ anywhere in the box would again require the exceptional change in $R$. This gives the lower bound in (10). The upper bound follows from (9) at a single rank and (1). For leaves with the size cap, even $`R\ge c_A/\sqrt w`$ has probability $`o(D/\sqrt{\ln w})`$, so the cutoff can be held exactly fixed. Finally $`Y_l\subseteq Y_u`$ and $b$ is antitone. The endpoint conclusion holds on their entire order interval.
