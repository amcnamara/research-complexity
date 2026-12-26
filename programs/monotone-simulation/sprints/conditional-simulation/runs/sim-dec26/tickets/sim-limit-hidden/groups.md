# Signs within groups of no graphs

Use [the direct law and score](compression.md) and the $`2s=\Theta(R)`$ [addressed phases](phases.md) of length $`\Theta(N/R)`$. Reserve one forward phase and one reverse phase for each of $`s`$ rows. The row is a sign pattern. The phase address stays hidden. The population test sees only weight.

**Band premise for the HC construction.** At order $`V`$ assume exact positive circuits for native HC on every band of $`D`$ consecutive weights at a single polynomial size bound across lengths and starts, $`1\le D\le (\log_2 N)^{O(1)}`$. There is no restriction outside the respective bands. Put $`h=DR/N`$.

Take any even $`k\ge2`$ with $`2048k\le s`$ and any integer $`G\ge1`$ with $`3G`$ at most the available phase length. Put $`L=kG`$. There is **one** law, with worst-case polynomial costs, for which $`H=0`$ and simultaneously for all integers $`1\le r\le L/2`$,

```math
H_{L-r}=\Theta\left(\min\left\{h,\ \frac{\max(\sqrt r,r/\sqrt k)}{GL}\right\}\right). \qquad (8)
```

There are $`L`$ marked no types among all source graphs. Support $`L`$ gives zero score. Support $`L-1`$ costs order $`\min(h,k/L^2)`$. The change from $`\sqrt r`$ to $`r/\sqrt k`$ occurs at a group size.

## The matrix

There exist $`s`$ sign vectors $`\epsilon_j\in\{-1,1\}^k`$ such that for every real $`x\in\mathbb R^k`$,

```math
\frac1{100}\|x\|_2\le\frac1s\sum_{j=1}^s |\langle\epsilon_j,x\rangle|\le4\|x\|_2 . \qquad (9)
```

This is a standard Euclidean section of a finite $`\ell_1`$ space. Compare [Artstein-Avidan, Friedland, Milman and Sodin, Section 3, Theorem 9](https://arxiv.org/pdf/math/0601369#page=16) for a stronger aspect ratio and the discussion there of earlier results. For completeness choose independent fair signs. At a fixed unit vector a single inner product $`X`$ has second moment one, fourth moment at most three by expansion and $`\mathbb E e^{|X|}\le2e^{1/2}`$ by $`\cosh t\le e^{t^2/2}`$. Cauchy–Schwarz on the contribution to the second moment from $`|X|\ge1/\sqrt2`$ gives probability at least $`1/12`$. Except with probability at most $`e^{-s/96}`$ at least $`s/24`$ rows meet that threshold by the binomial lower tail. The probability of an average absolute value above three is at most $`(2e^{-5/2})^s`$ by the exponential moment.

Take a $`1/1024`$-net of the unit sphere of size at most $`2049^k`$ by packing disjoint balls of half that radius around a maximal separated set. The two failure bounds sum to less than one even after multiplying by this cardinality. For a good choice the supremum of the average on the sphere is at most three plus $`1/1024`$ of that supremum by the triangle inequality, hence at most four. The infimum is at least $`1/(24\sqrt2)-4/1024\gt1/100`$. This proves (9). The same fixed matrix will be reused for every group.

## Ideal core tests and a pair of controls

Use the [core decoder and markers (5)](../sim-limit-support/tags.md#decoding-the-joined-core-with-positive-gates) at `dc0dd2b6f272485182054974ce1132bb8d59c48a`. Here $`L=O(N)`$, well within the available $`\Omega(b^{35/8})`$ types. These facts will be used.

* The true joined core has size $`a=f+b`$. Positive tests on the data graph recover its induced edges in increasing vertex order except on probability $`e_V=2^{-\Omega(V)}`$ for each fixed source under safe filling and relabelling. The decoder uses a common-neighbor threshold of $`0.47V`$ with some other vertex. All core vertices pass, and the outside tail is bounded at the largest prefix even with the core completed. Once the number passing is $`a`$, the complement of a membership wire is the threshold for $`a`$ other marks. This permits positive routing. Work first with the true core, then charge the error in each mean.
* Write $`Q=\lceil V/2\rceil`$, $`u_*=Q-37`$. There are positive predicates $`T_i`$ for $`L`$ distinct sorted partitions of $`a-u_*`$ into 36 large near-equal parts, the smallest at least two below the floor of their mean. Each predicate asks for $`u_*`$ universal vertices and a disjoint clique of 36 vertices with degrees at least $`a`$ minus the corresponding part sizes. Every type occurs on a no source, using a complete multipartite graph joined to $`u_*-f`$ source universals. On any no graph the missing-neighbor sets of the tuple partition the remainder after the universals, since they cover it and their upper bounds sum to its size. They are independent classes, since an internal edge would complete a threshold clique. Each class is forced by the tuple in any proper 36-coloring. Thus the sorted type is unique. Write $`T_{\rm any}=\bigvee_i T_i`$.
* A positive test $`C`$ accepts every yes and rejects every marked no. Recursively require each clique prefix of length $`i`$ to have at least $`Q-i`$ successful common neighbors as extensions, ending at length 36 with a count of all common neighbors. On marked no graphs a successful extension outside the universal set would be required at each step, exhausting the 36 classes. The comparison yes $`Y_*`$ has the same universal join, perfectly balanced parts up to rounding and one extra edge inside a part. It passes $`C`$ and no marker since its nonuniversal degrees miss the required maximum.

We also need an unmarked no with $`C=1`$. Take as source $`U_*`$ a complete multipartite graph with $`\lceil b/2\rceil-1`$ parts of sizes two and three. Such a partition exists for large $`b`$ using one or two threes. The joined clique number is $`Q-1`$. Only the $`f\lt u_*`$ joined vertices are universal, so no marker fires. Each clique of size $`i\le36`$ in the core has at least $`a-3i\ge Q-i`$ common neighbors, so backwards induction gives $`C=1`$. These controls are actual source graphs, independent of weight.

## Two continuations of the same address

Divide the $`L`$ indices into $`G`$ ordered groups of size $`k`$. Trim each phase to $`3G`$ successive cells of equal integer length, taking the floor of the available length divided by $`3G`$ per cell. At least half the phase remains. Use its trimmed length for $`B_0`$ in [the main comparison (7)](phases.md#comparing-two-populations).

With equal probabilities choose the main continuation of (7) or the following marker continuation. In forward phase $`j`$, use three cells per group $`g`$ with these successive index sets.

1. $`A_g`$ contains all earlier groups.
2. $`B_{jg}`$ adds the indices of group $`g`$ whose signs in row $`j`$ are positive.
3. $`E_g`$ adds the entire group to $`A_g`$.

Use complements of the **sets of indices**, in reverse cell order, for the reverse phase of row $`j`$. Each resulting list is nested increasing. At a cell with set $`P`$, use an independent uniform index $`J_*`$ in the draw and output

```math
\left(\bigvee_{i\in P}T_i\right)\ \vee\ (C\wedge[J_*\in P]). \qquad (10)
```

Each term is enabled by a positive threshold at the first weight where it occurs, with absent terms omitted. Add a positive upper cutoff above the phase and use zero below. The reverse phase never needs a complemented marker wire. All thresholds can use polynomial binary monotone counting circuits. Tests on the decoded core have fixed tuple or recursion depth 36 and polynomial size. Together with (5)–(7) and the supplied band circuits this preserves the stated cost bounds, even charging every prefix. Only one set of guards is used. The address circuit, choice of continuation, uniform band choices and index all belong to one finite input-independent law.

## The population bound

Let $`z`$ be the no mass on marked graphs. For $`z\gt0`$ normalize that mass and write $`p_i`$ for its distribution by type. When $`z=0`$ take any point mass as $`p`$. Define

```math
x_i=1/L-p_i,\qquad d(P)=\sum_{i\in P}x_i .
```

In (10) every yes gets at least $`|P|/L`$ in expectation and every unmarked no gets at most that. A marked no gets precisely its membership bit. Thus the ideal conditional difference is at least $`z d(P)`$ in the forward cell and at least $`-z d(P)`$ at its reverse partner. This still holds when a yes graph activates several markers.

Pair weights at the same offset within the two cells. Let their address probabilities be $`\rho,\rho'\ge c_0`$. After hiding the draw, the two signed differences are at least

```math
\frac{\rho}{2}\left(\frac{1-z}{M_0}+z d(P)\right),\qquad
\frac{\rho'}{2}\left(\frac{1-z}{M_0}-z d(P)\right).
```

Keep the favorable one and lower bound the other positive part by zero. Their positive parts sum to at least $`c_0((1-z)/M_0+z|d(P)|)/2`$. This step requires no equality of phase probabilities. It uses a **common** $`p`$ across all cells and takes positive parts only after averaging the branches, addresses, data and source populations.

Let $`x_g`$ be the vector of the $`k`$ entries in group $`g`$. Earlier groups cancel in

```math
2d(B_{jg})-d(A_g)-d(E_g)=\langle\epsilon_j,x_g\rangle . \qquad (11)
```

Thus the sum of the three absolute discrepancies is at least half the absolute inner product. Average over the matched cells, using (9), equal cell lengths and a positive fraction of the weight interval covered. This gives the ideal objective lower bound

```math
F_{\rm ideal}\ \ge\ c_1\left((1-z)h+\frac zG\sum_{g=1}^G\|x_g\|_2\right). \qquad (12)
```

At support at most $`L-r`$ there are at least $`r`$ missing indices by uniqueness on no graphs. If $`r_g`$ are the missing counts in each group, then

```math
\sum_g\|x_g\|_2\ \ge\ \frac1L\sum_g\sqrt{r_g}
\ \ge\ \frac{\max(\sqrt r,r/\sqrt k)}L .
```

Use the sum of the squares for the first root bound and $`r_g\le k`$ for the second. The smaller charge in (12) now gives the lower bound in (8).

## Nearly full mixtures and exact zero

For comparison take $`Y_*`$ against the uniform distribution on one realized no per type. Every ideal difference vanishes at every weight. In fact for $`Y_*`$ against **any** mixture of just these no graphs the main difference is zero, and the marker differences equal the two signed discrepancies times their address probabilities before the factor $`1/2`$ for mixing.

For support $`L-r`$ pair the indices consecutively within each group. In the first $`r`$ pairs in group order replace masses $`(1/L,1/L)`$ by $`(0,2/L)`$. This preserves each group total. Hence $`d(A_g)=d(E_g)=0`$ in every row. By (11) and the upper side of (9), the objective is at most a constant times

```math
\frac1G\sum_g\|x_g\|_2
\le \frac{\sqrt{\lceil2r/k\rceil\,2r}}{GL}
=O\left(\frac{\max(\sqrt r,r/\sqrt k)}{GL}\right).
```

Indeed at most $`\lceil2r/k\rceil`$ groups have changed, with $`2r`$ changed entries in total. The other upper bound comes from $`Y_*`$ against $`U_*`$ alone. Both get $`|P|/L`$ in (10), so only the main comparison contributes, at most $`1/M_0=O(h)`$. These upper tests have support one on the yes side.

Finally use a fresh branch of probability $`\eta=N^{-5}`$ outputting just $`T_{\rm any}`$ and otherwise keep the law constructed above. Implement all ideal tests with the positive decoder. The total change of each difference from the previous ideal one is at most $`2\eta+2e_V`$. Both terms in the minimum in (8) are at least of order $`N^{-2}`$, so the bounds persist. For $`Y_*`$ against the uniform marked population the new ideal difference is $`-\eta`$ on **every** weight, and the implementation costs at most $`2e_V\lt\eta`$. Therefore $`H_L=H=0`$ exactly. In contrast the lower bound covered every source pair of populations with the specified support, including those putting most mass on unmarked graphs.

## Scale and table control

For a requested cap $`m\le cN`$ choose

```math
k=2\min\left(m,\left\lfloor s/4096\right\rfloor\right),\qquad
G=\lceil 2m/k\rceil,\qquad L=kG .
```

Then $`k=\Theta(\min(m,R))`$, $`2m\le L\le4m`$, and $`3G`$ cells fit by choosing the constant $`c\gt0`$ sufficiently small. Use $`H_m\ge H_{L/2}`$ and (8) at $`r=L/2`$ for the lower bound. For the upper bound use the single unmarked comparison and [compression (4)](compression.md#consequence-for-the-same-law). The actual law under the band premise satisfies

```math
H=0,\qquad H_m=\Theta\left(\min\left\{\frac{DR}{N},\ \frac1{\sqrt m},\ \frac{\sqrt R}{m}\right\}\right). \qquad (13)
```

For an **abstract table** keep only a single yes row and $`L`$ no rows. Use just the paired cell sets with entries $`|P|/L`$ on the yes row and membership bits on the no rows. Set entries zero elsewhere. Every row has variation $`O(R)`$ by monotonicity inside each phase. The uniform no population gives $`H=0`$. The same paired calculation with $`z=1`$ and address probability one gives the lower bound without the $`DR/N`$ term, matching (2) up to constants for the score. This table needs no circuit or band premise. It omits the unmarked no graphs which had to be accounted for in (12).

[Groups.lean](Groups.lean) checks the three-cell identity, its absolute-value cost, the missing mass in a group, aggregation of the two root bounds and the final mixture inequality. [groups.py](groups.py) uses all signs for tiny groups and checks 1,364 support masks, 12,261 integer populations including unequal address probabilities, 15 packed deficits and 3,840 counts for $`U_*`$. The matrix existence, general probability and graph claims, cost estimates and asymptotic conclusions are hand arguments.
