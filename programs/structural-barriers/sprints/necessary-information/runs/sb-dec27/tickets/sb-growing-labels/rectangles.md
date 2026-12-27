# A quadratic report at a fixed fraction of the rectangle count

Suppose $P$ in the [exact model](patterns.md) is a union of $m$ complete supplier–question rectangles. At any fixed fraction $`p=\lfloor\lambda m\rfloor`$, $`0\lt\lambda\lt1`$, there is a deterministic chain with

```math
q=O_\lambda(b^2)
```

for all $m,b$, with one private reader. In particular this gives the requested fixed-fraction bound for **any** $R$ when the integer rectangle count is at most $`C R`$ for fixed $`C\ge1`$. Use $`\lambda=\delta/C`$ in that case. It includes $`O(R)`$ distinct supports by taking one rectangle per nonempty support, but permits exponentially many supports. This theorem uses the integer count. A bound on triangular length alone does not give the required list of rectangles.

## Record the rectangles themselves

Index the nonempty rectangles by $`[m]`$. Empty ones can be dropped, using the reduced first budget. Write $`U_i`$ for the supplier side and $`T_z`$ for the indices whose question side contains $z$. Thus the suppliers admitting $z$ form $`\bigcup_{i\in T_z}U_i`$. No new questions or constraints on $`Q(y,z)`$ are introduced. The auxiliary incidence used in the construction is $`x\in U_i`$.

In the [two-price argument](majority.md#two-prices) replace length by the number $`m(F,C)`$ of indices in the current set $C$ meeting the current supplier set $F$. For $E$ a subset of those indices, write $`M_F(E)=F\setminus\bigcup_{i\in E} U_i`$. The drop inequality needed there holds since

```math
m(M_F(E),C)\le m(F,C)-|E|.
```

Admissibility now means $`\mu(M_F(E))\le2^{-\eta |E|}`$ for every such $E$. For sufficiently large $m$ depending only on $`\lambda`$, $`p\ge\lambda m/2`$. While a set $F$ meeting more than $`p/64`$ current indices has an admissible distribution at price $`\eta=p/(16m)`$, record and delete all those indices. There are at most $`64m/p`$ records. For smaller $m$ send one label per rectangle for a fixed supplier it contains. The reader can use any incident rectangle.

On the residue start with $F=X$. For counts above $`p/64`$ admissibility fails at the stated price. At smaller counts stop on an empty set or on admissibility at price two. Otherwise the [same minimax step](sampling.md#the-residue-fits-on-the-first-link), with payoff $`2^{\eta |E|}\mathbf1[x\in M_F(E)]`$ at the current price, gives a random nonempty $E$ of live indices. Restrict to $`M_F(E)`$. Charge $`\eta |E|`$. Total charge is at most $`p/16+2p/64`$, so each supplier reaches a random terminal class with probability at least $`2^{-p/4}`$. There are at most $`2^m`$ membership patterns. Thus $`2^{\lceil p/2\rceil}`$ independent terminal classes cover all suppliers with positive probability for sufficiently large $m$, since the failure probability is at most

```math
2^m\exp(-2^{p/4}).
```

Fix such a list and send the first containing index. At the selected class, price two gives a [majority list](majority.md#one-list-whichever-leaf-was-named) of $`O(b)`$ labels simultaneously for every live residual index. Indeed each index has mass at least $`3/4`$, and each label of mass at least $`1/(4K)`$ is absent from at most $`(b+2)/2`$ indices, $`K=2^b`$. This gives the same retained image VC bound. The reader uses this list if $`T_z`$ contains no recorded index. At least one live residual index then admits the actual supplier whenever needed. Its witnessed labels all give the true answer at $z$.

## Large records without a hash index

For a record on $F$, write $`A_i=U_i\cap F`$ for each recorded index and put $`\rho=1-2^{-\lambda/32}`$. Each $`A_i`$ has mass at least $`\rho`$. Choose a constant $d$ depending only on $`\lambda`$ with $`2^{-\lambda d/32}\le\rho/4`$, and let $`\theta=\rho/(4d)`$. Join distinct indices with $`\mu(A_i\cap A_j)\le\theta`$. There are fewer than $d$ neighbors per index. Otherwise the union of the $d$ intersections has mass at most $`d\theta`$, and the part of $`A_i`$ missing every neighbor has mass at most $`2^{-\eta d}`$. These bounds sum to less than $`\rho`$. Fix a public greedy coloring with $d$ colors.

For the actual labeling $`h(x)=\beta(x,y)`$ retain labels of mass at least $`\rho/(4K)`$ as in [the vote test](gates.md#one-large-record). Each retained label is absent on at most $`k=\lceil(b+\log_2(4/\rho))/\eta\rceil`$ **indices**. Therefore the family of retained image sets on the $`A_i`$ has triangular length at most $`k+1`$ and VC dimension at most this number. Send the same $`O_\lambda(b)`$ votes as there. Each index has witnesses in at least a $`5\rho/8`$ fraction of the list.

For each original question involving any recorded index choose one such index publicly and permanently. If the vote in its record has an answer with frequency above $`1-\rho/2`$, use that answer. Otherwise, when $Q$ holds, at least a $`\rho/2`$ fraction of positions carry labels absent from the chosen index. Counting over the list shows that at most $`u=\lceil 2k/\rho\rceil`$ distinct indices in this record can occur on such permitted undecided questions. Call them active for the following step.

For each color select a tuple of $`s=O_\lambda(\log(2b))`$ suppliers from $F$ hitting **every pair intersection** of active supports of this color, including repetitions. This follows by drawing from $`\mu`$ since there are at most $`u^2`$ pairs and each has mass at least $`\theta`$. For instance take $`s=\lceil(1+2\ln u)/\theta\rceil`$.

Send the tuple's $s$ labels and, for each active index of this color, its nonempty mask of tuple positions belonging to $`A_i`$, in arbitrary order. Use $u$ slots per color with all-zero padding. **No index names are sent.** On an undecided question the reader knows the public color of its chosen index. It evaluates the actual predicate $`D_2(\cdot,z)`$ on the tuple labels. Take the constant of any nonempty mask on which those votes agree, with an arbitrary default if none exists. Any two nonempty masks meet by the tuple choice, so all constants found agree. For a permitted undecided question the mask of its chosen index is present, and every position there gives the true bit by the product promise.

The additional repair fields cost $`d(bs+us)=O_\lambda(b\log(2b))`$. Including the votes, the bounded number of records and the one list for the entire residue proves the claim. All tuple choices are deterministic selections at the observer. The reader uses only the report and $z$.

The distinction from [the general repair](gates.md) is that the distribution controls the number of exceptional rectangle indices themselves. A block in the triangular proof can contain many different supports even when it has a common hitting representative. A bound on the number of such blocks alone would not bound the number of masks sent by this argument.
