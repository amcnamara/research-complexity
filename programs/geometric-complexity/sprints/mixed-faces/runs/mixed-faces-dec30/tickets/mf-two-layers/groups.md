# Why the grouped first layer stops at the five-halves target

**Restriction theorem.** The [routing construction](routing.md) cannot reach $`o(n^{5/2})`$ merely by changing group sizes, decompositions, projections, or the entire second layer while retaining the following assumptions on its first mixed layer. Throughout, $`p=m=n`$ and $`s=\lfloor\sqrt n\rfloor`$. All separate preprocessing and both mixed layers count. The lower bound uses only the two mixed counts $`N_1,N_2`$. Table preprocessing and direct access to pure flag computations in the second layer are unrestricted.

Partition the rows into arbitrary disjoint groups, not necessarily of equal size. Each first mixed gap, after subtracting its table term, depends on the flags of one group only. For groups smaller than $`2s`$, allow any such dependence. For larger groups require that **all** their first mixed gaps get their flag dependence through a shared list of observations. For each inner column $a$, allow at most $c$ observations of the following form for that group $G$, where $`c\ge1`$ is fixed.

```math
 M_{G,a,l}=\max_{j\in G}\phi_{G,a,l,j}(B_j).
```

The continuous row functions may be different. Require only that each function indexed by $a$ be constant on the union of segments $`[0,e_{a'}]`$ for $`a'\ne a`$. Minima are included by negation. These conditions are imposed on the flag dependence of **gaps**. Affine bypasses are absorbed into the pure input terms and the later gaps. No condition is imposed on how the observations are combined.

Then $`N_1+N_2=\Omega_c(n^{5/2})`$. All outputs need only meet the intact-row requirement on the table sphere. The conclusion permits one first hinge feeding every second comparison. It does not rely on a bound on fanout.

## 1. A restriction principle

Fix some rows and let $k$ others vary independently on the union of segments from zero to $`e_a`$ for $a$ in a common nonempty set $A$. Suppose at most $h$ first mixed gaps have nonconstant flag dependence on this product. Then

```math
 N_2\ \ge\ k\big(n|A|-1-h\big). \qquad (10)
```

For clarity, first move every now table-only gap into the separate table computation **for the proof only**, retaining its original charge. Work in a common affine cell of the pure table computations on an open orthant of the sphere. All remaining first-layer table covectors can be killed by a restriction of codimension at most $h$ in the tangent space. The resulting ball has dimension at least $`n^2-1-h`$. Among its coordinate covectors those with first index in $A$ span at least $`n|A|-1-h`$ dimensions, since the remaining coordinates number $`n(n-|A|)`$. Use the proof of [(9)](fanout.md) with just those segments and coordinate changes. For each selected row the indicated dimension is required in distinct second-layer slope lines. Each line separating a set of rows costs at least the size of that set in physical second-layer comparisons, by the opposite-face argument there. This proves (10).

## 2. Small groups with arbitrary first gaps

Suppose at least $`P\ge n/2`$ rows belong to groups smaller than $`2s`$, with $n$ large enough that $`s\le P`$. Order these $P$ rows consecutively by group around a circle. Vary the $s$ rows in a cyclic interval using all columns, fixing all other rows to zero. A group of size $u$ meets at most $`s+u-1\le3s`$ of the $P$ possible intervals. Thus some interval touches groups with at most $`3sN_1/P`$ first gates in total. For this single restriction, (10) gives

```math
 s(n^2-1)\le N_2+\frac{3s^2}{P}N_1\le N_2+6N_1 . \qquad (11)
```

The cyclic count selects one inexpensive restriction. The number of occurrences of a gate along paths to the outputs plays no role.

## 3. Large groups with shared observations

Otherwise at least $`n/2`$ rows are in groups of size at least $`2s`$. Choose any $A$ of size $`\lfloor s/c\rfloor`$, taking $n$ large enough for this to be positive. In each such group restrict initially to the product of the stars of segments for $A$. Fix the rows of small groups to zero. Observations outside $A$ are already constant.

Process the at most $`c|A|\le s`$ remaining observations of a large group in any fixed order. At each step choose among the **still free rows** a row and a point of its star attaining the largest possible value of the current row functions. This maximum exists by compactness. Fix that row at that point. No still free row can now exceed this value, and previously fixed rows have constant contributions. Hence this observation is constant forever, including ties. Later choices only restrict the remaining domain. After all observations at least half the rows in each such group are still free. All first gaps are now independent of those flags and (10) gives

```math
 N_2\ \ge\ (n/4)\big(n\lfloor s/c\rfloor-1\big). \qquad (12)
```

Here the complementary binary rows need not be valid. Using such fractional backgrounds is essential. The output requirement continues to hold for each selected row at either endpoint. Together (11) and (12) prove the asserted obstruction.

## 4. Application and limits

In [the two upper constructions](tiles.md) the first gaps depend only on group maxima of $`\min(U_{ja},1-U_{ja})`$ for each $a$. All interval scores, capacities and cumulative heights in [the improvement](routing.md) are functions of these maxima. On any other coordinate segment the entry $`B_{ja}`$ stays zero, so $`U_{ja}=0`$. This satisfies the hypothesis with $`c=1`$. To see the obstruction concretely, the row $`B_j=\alpha e_a`$ with $`\alpha=(1+(a-1/2)/n)/2`$ gives $`U_{ja}=1/2`$. One such fixed row keeps the column maximum at its largest possible value for every choice of the remaining rows. Padding by zero rows or columns leaves these assertions valid.

The actual group size in the improved construction is of order $`\sqrt n`$, where (11) already suffices. Equation (12) explains the cost of enlarging groups while retaining these pooled scores. The proof does not cover arbitrary interactions between flag rows in the first mixed gaps. A candidate reaching the little-oh target would have to avoid this restriction, for example by using overlapping sets of rows or richer controls in large groups. No sufficiency is asserted for either change.

## 5. Checks

[Groups.lean](Groups.lean) proves the simultaneous fixing lemma by induction on a list of observations. Given attainment of a maximum over the still free rows and their possible states, the number of free rows falls by at most the length of that list. For every listed observation a fixed row dominates every still free row at every possible state. The compactness premise and the subsequent slope argument are by hand. The printed axioms under Lean 4.19 with trust zero and warnings fatal are `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B groups.py` here. [The finite checks](groups.py) verify 1,129 cyclic interval counts and 13,338 blocker and coordinate tests on exact rational inputs, including the endpoint and middle ties.
