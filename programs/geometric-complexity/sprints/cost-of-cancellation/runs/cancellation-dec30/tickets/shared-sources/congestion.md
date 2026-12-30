# Joint choices and indispensable labels

Use one fixed signed acyclic scalar graph for all real prices of $`C_n`$, the convex hull of the single bits and their unordered pair products. Write $`D=n(n+1)/2`$. Charge $`G`$ physical binary maxima once, with arbitrary depth, real affine operations, skips, reuse and redesign. Finite uniform absolute error suffices by dividing on rays and taking the homogeneous graph, a label-preserving operation. All activation claims concern this exact graph. Fix balanced role sizes $`t,p,q=\Theta(n)`$, $`t+p+q\le n`$, and put $`a=tp`$, $`d=t(q-1)`$, $`L=\lceil\log_2 n\rceil`$. Use base two information. No random bits or auxiliary readings are supplied to the graph.

## What is being charged?

Use [the simultaneous test (1)–(4)](../surviving-interactions/transfer.md) and [the source cost (29)–(30)](../surviving-interactions/windows.md), both at `4091a321146c974759784d3e4f61485855327764`. For each split take the $`a`$ positions $`u_{il}\in\{0,\ldots,q\}`$ of the left labels among a fixed order of right labels, separately at each selector. Use the full mixed weight matrix on an open patch and a center generic for the finite family of formal comparisons on that patch. Such a center may be chosen simultaneously for all orders. The graph is fixed before picking the centers.

For reference let $`A_{il}^j=\mathbf 1\{u_{il}\lt j\}`$. The raw variables are the matrix $`X`$ and the two arrays $`B_{il}=\sum_j(1-A_{il}^j)X_{lj}`$ and $`C_{ij}=\sum_l A_{il}^jX_{lj}`$. Denote this linear map of weight increments by $`W_u`$. Write $`J`$ for adjacent differences of coefficients in the $`C`$ columns. For a before-minus-through right step at order $`v`$, the genuine difference of winning gradients pulled back to these raw variables gives on $`W_u X`$

```math
                 \sum_l (A^j_{il}(u)-A^j_{il}(v))X_{lj}.                 \qquad (1)
```

There is no restriction to one column contrast. All incident open gradients are genuine winners and every winning vertex is incident, by perturbing the single prices towards its bits. Thus all their pair coordinates are products of their singles. Follow any supplied strict signs by exact substitution, including paths through every eliminated label. Keep a supplied tie as an equality row. These operations preserve the actual incident identities, since the finitely many strict comparisons stay strict in an ambient neighborhood.

After choosing a topological order and orientations, take all ties with zero outgoing hinge slope for the auxiliary calculation. This word need not be incident. The tied gap rows annihilate $`W_u`$ and their $`J`$ images have rank $`d`$. Indeed every continuation agrees on the common kernel of the tied rows by forward induction. This puts the true differences in their span. The literal differences have unit coefficients on $`C`$ and therefore span after $`J`$. For any group containing $`\beta d`$ independent projected equations, $`\beta\in(0,1]`$ fixed, give each end a lookback interval of length at most $`k`$ in the surviving order. On these equations write the auxiliary slopes as

```math
                   S=F+ZY .                                             \qquad (2)
```

Here $`F`$ contains the local raw contributions, $`Y`$ the slopes at remaining strictly positive gaps, and $`Z`$ the actual coefficients obtained by expanding inside each interval, zero on labels not earlier than its start. The sets of eligible columns are physical labels. A source set $`A`$ satisfies $`\mathrm{col}(S-F)\subseteq\mathrm{col}(Z_{:,A})`$, so it can carry the correction even allowing arbitrary replacement slopes shared across all equations. A minimum set has independent columns, hence size at most $`d`$ if one uses at most $`d`$ independent equations. Columns with zero actual slope may be discarded beforehand, since the original representation still works. The actual substitutions below always use the original slopes and signs.

## At counting cost the quantifiers differ

Assume $`G\le C a L`$, $`k\le n^{1-\gamma}`$ and $`0\lt\gamma\lt1`$. The following conclusions are conditional on [the adversarial elimination estimate (32)](../surviving-interactions/pools.md) at the same pin. Take any $`m`$ splits with named labels and fixed within-role orders. For each choose any allowed menu from that estimate, for instance a single fixed order in both opposite orientations. Draw the orders **jointly in any manner** with uniform marginals on the grids. The same order transported to every split is allowed, as is independent sampling. This is a counting measure only.

Except on probability at most $`m2^{-c a}`$ every split is good at once by a union bound. Even the list of all ordered roles and label orders has size at most $`2^{O(n\log n)}`$. On this event all the choices in (32) may depend on the entire joint sample. At each split one may begin by setting aside the strict labels of **any** set of at most $`\delta aL/2`$ original names with their actual signs. Retain tied equations. Then use

```math
                   b=\left\lfloor\frac{\delta aL}{2d}\right\rfloor
```

rounds. In each round choose any permitted independent group of between $`\beta d`$ and $`d`$ rows, any allowed intervals, and any minimum source set. Eliminate that set before continuing. One can also fix the group at the start, since true strict substitution preserves the surviving auxiliary rows. Each round supplies at most $`d`$ further signs. By (32) it uses at least $`\alpha a`$ distinct sources. Within a split these sets are disjoint, and all avoid the initially named set. Let $`A_s`$ denote their union for split $`s`$. For a constant $`\eta\gt0`$ depending only on the fixed parameters, every such simultaneous choice has

```math
 |A_s|\ge\eta G,\quad
 N_j=\#\{s:j\in A_s\},\quad
 \#\{j:N_j\ge\eta m/2\}\ \ge\ \frac{\eta}{2-\eta}G.                        \qquad (3)
```

Indeed $`b\alpha a=\Omega(aL)`$ and $`G\le CaL`$. Double count $`\sum_j N_j=\sum_s|A_s|`$. If $`h`$ labels meet the threshold this sum is at most $`hm+(G-h)\eta m/2`$. In particular a **single joint choice minimizing maximum multiplicity** still charges $`\Omega(G)`$ labels on $`\Omega(m)`$ splits each. This includes the case of an optimal graph if the counting budget is attainable. [Congestion.lean](Congestion.lean) checks the double count in `highLoad`. Formula (3) by itself is a consequence of the assumed budget. It cannot prove that such a graph exists.

There are two distinct ways to lose the conclusion by interchanging quantifiers.

* For each prescribed label $`j`$ one can first supply its ternary sign separately at every split. A tie is not a positive source and a strict label is now gone. This excludes $`j`$ from every round while preserving all ambient winners. It works simultaneously for any fixed pool of the allowed size. Consequently the intersection of all legal $`A_s`$ at a split is empty. Even a set meeting every possible $`A_s`$ must have more than $`\lfloor\delta aL/2\rfloor`$ labels.
* Without this initial elimination, swapping both slots at every maximum preserves the entire function, the comparison identities up to orientation, and the whole incident fan. All strict positives become strict negatives. The two executions of the test with globally opposite orientations have disjoint positive labels, including after fixing any already supplied strict choices in the original graph. Both are covered by the two-entry menu. The auxiliary tied bases can change, which is allowed.

Thus the *same* labels need not be unavoidable as source pivots. In particular no inference from their individual avoidability to sparse simultaneous use is valid. Conversely (3) does not bound the maximum multiplicity from above by less than $`m`$ or exhibit a common optimal set on every split. The relabelling test addresses that separate question for corresponding orders.

## A size tradeoff beyond the counting assumption

Here is an extension which does not assume $`G=O(aL)`$. It prices the number of signs needed before even one large group has **zero** correction. A description may be chosen from a fixed menu of $`2^B`$ entries including orders, orientations, and signs of named labels, used only where correct. Supply a further arbitrary list of $`z_u`$ distinct labels and their true signs, retaining all equality rows and including all induced terms. Let the survivors' topological order be determined by this information. Allow any $`\beta d`$ independent tied equations and arbitrary individual windows of length at most $`k`$ after seeing the point. Suppose on a nonempty part $`H`$ the choices give $`S=F`$ in (2). Write $`\bar z=\mathbb E_H z_u`$ for the uniform law on this part and $`\Delta=a\log_2(q+1)-\log_2 |H|`$. Then for $`1\le w\le q`$,

```math
 \frac{\beta d p}{q+1}\log_2(q/w)
  \le B+\log_2(G+1)+\bar z\log_2(3\mathrm e G/\bar z)
       +O\left(a+\sqrt{a kG/w}+L\sqrt{a\Delta}\right).                   \qquad (4)
```

The list term is zero at zero. Given the menu entry, send the size, the subset and the signs. Use $`\binom Gz3^z\le (3\mathrm e G/z)^z`$ and concavity. This determines the substituted raw rows. The spans on pairs of neighboring tiles of length $`k`$ in the surviving order have dimensions at most $`2k`$ and sum at most $`2G`$ by counting labels. Every chosen $`F`$ row lies in one such space. Since $`S=F`$ these are individually in the required kernels and give projected rank at least $`\beta d`$. Now apply [the fractional sampling price (34)](../surviving-interactions/bits.md) at the same pin. As with (32), this is a dependency on an author argument, without a separate verdict here.

For example take $`G`$ polynomial, $`kG\le a n^{1-\xi}`$ for fixed $`0\lt\xi\lt1`$, and $`B=o(aL)`$. On all but a $`2^{-\Omega_\xi(a)}`$ fraction of orders, for **every** successful list,

```math
                  z_u=\Omega_\xi\left(
                        \frac{aL}{\log_2(2+G/(aL))}\right).              \qquad (5)
```

Indeed take $`w=\lceil n^{1-\xi/2}\rceil`$, so the left side of (4) is $`\Omega_\xi(aL)`$. If a fraction $`2^{-c a}`$ admits shorter lists than (5) with a sufficiently small constant, choose one per such point. Then $`\Delta\le ca`$. For $`x=G/(aL)`$ bounded below by a positive constant by the record bound, and $`y=\log_2(2+x)`$, a fraction $`\epsilon/y`$ of $`aL`$ labels costs at most

```math
 \frac{\epsilon aL}{y}\log_2(3\mathrm e x y/\epsilon)
       = O\big(\epsilon\log_2(2/\epsilon)\,aL\big).
```

Use monotonicity up to $`G`$. First choose $`c`$ and then $`\epsilon`$ sufficiently small to contradict (4). This also applies to any repeated source removal continued to the first zero correction. Such a sequence exists since all strict labels can be eliminated and no older positive contribution then remains. The order of removal need not be transmitted. Formula (5) counts distinct original labels even if a later induced path passes through all of them. It still cannot be summed across splits without a multiplicity argument.
