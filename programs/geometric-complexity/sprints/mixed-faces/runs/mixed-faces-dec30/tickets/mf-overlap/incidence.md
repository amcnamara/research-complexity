# A physical gate bound for overlapping groups

**BRIDGE · [signed](../../../../../../OBLIGATIONS.md) · author candidate.** Here $`n=p=m\ge4`$ is the common matrix order, so the word length in [Mixed faces](../../../../SPRINT.md) is $`3n`$. Put $`s=\lfloor\sqrt n\rfloor`$. Use one acyclic graph of signed real affine operations and physical binary maxima. All separate preprocessing counts. There are then two parallel layers in succession with affine access to earlier values, followed by affine outputs. The input $B$ is in $`[0,1]^{n\times n}`$. For every real $Z$ of entrywise sum norm one the output row $j$ must be $`q^\top Z`$ whenever $`B_j=q`$ is binary, with all other rows arbitrary. The same lower bounds hold for the full entrywise unit box by restriction.

## 1. Overlap and the quantitative conclusion

Write $`N_1,N_2`$ for the numbers of physical maxima in the two mixed layers. Count a binary maximum as an affine bypass and a hinge on the difference of its inputs. Assign each first hinge to **one** group on whose rows its gap's flag term depends. The sets of rows can overlap arbitrarily. A group owns any number of hinges, even just one. Delete groups with no gates. The row incidence is the number of assigned groups containing the row. When discussing a choice of representation, all premises refer to the same choice.

Use exactly the observation condition in [the previous grouping result](../mf-two-layers/groups.md) at `4ce3bcd38c5a04ba2d29f1592587d1b9367820ad`. Groups of size below $`2s`$ have unrestricted flag functions of their rows. In a group $G$ of size at least $`2s`$, all its first gaps get their flag dependence from a common list of at most $c$ observations per column $a$, of the form

```math
 \max_{j\in G}\phi_{G,a,l,j}(B_j).
```

Each continuous row function is constant on the union of the segments $`[0,e_b]`$ with $`b\ne a`$. Different groups can have completely different row functions, including at a shared row. Minima are included by negating. Take $`1\le c\le s`$. No restrictions on the separate table computations, the second layer, or fanout are added.

**Theorem.** Let at least $P$ rows have incidence at most $`\Delta\ge1`$. There is no bound on the incidence of the other rows. Put

```math
 K=\Delta+1,\qquad F=\left\lfloor(\Delta+2)^2/4\right\rfloor .
```

For any real $`t\ge2`$ satisfying

```math
 t^\Delta\le P/(24s),\qquad t^F\le P/(6K),
```

the number of physical maxima satisfies

```math
 N_{\rm total}\ \ge\ N_1+N_2\ \ge\ \frac{Pnt}{576c}. \qquad (1)
```

For $`P\ge\delta n`$ with fixed $`\delta\gt0`$ and $c$ fixed, this gives $`\Omega_\delta(n^{2+1/F}/c)`$ for fixed incidence or even $`\Delta=o(\sqrt{\log n})`$, uniformly along such sequences. Indeed take $t$ to be the smaller of the two upper bounds after extracting roots. Since $`F\ge2\Delta`$ and $`K^{1/F}`$ is bounded, $`t\ge C_\delta n^{1/F}`$ for a fixed positive constant. It tends to infinity in this range. The exponent gains at $`\Delta=1,2,3,4`$ are respectively $`1/2,1/4,1/6,1/9`$. A bounded average incidence also gives a fixed power gain by taking the less incident half of the rows. This does not prove a five-halves bound for all overlap patterns.

## 2. What one restriction certifies

Vary $k$ rows independently over the union of segments $`[0,e_a]`$ for $a$ in the same set $A$ of columns. Fix the other rows, possibly fractionally. If at most $h$ first gaps have nonconstant flag terms on this product, then

```math
 N_2\ \ge\ k(n|A|-1-h). \qquad (2)
```

This is [the prior restriction principle (10)](../mf-two-layers/groups.md), whose proof works for any first gaps becoming constant in the flags there. The disjointness assumption enters only in the old selection of restrictions. Here are the premises of that argument. Move first hinges with constant flag terms into pure table preprocessing for analysis, retaining their charges. Inside a common affine cell on an open orthant of the sphere freeze the direct table forms of the at most $h$ remaining first gaps. On the resulting relative ball at least $`n|A|-1-h`$ dimensions of the requested coordinate functionals survive. The second hinges now have a scalar flag term plus a fixed affine table input.

As in [the single-direction argument](../mf-two-layers/fanout.md), group second gates by proportional nonzero table covectors on this ball. For an intact row the signed sum within each group is affine in the table since a noncancelled interior break cannot be covered by finitely many nonparallel sections. Its slope is a continuous function of the connected background and takes finitely many values, so is constant. If the slope changes from zero word to some unit word at each of $r$ rows, the flag inputs of that group separate all pairs of opposite faces of the cube along the corresponding $r$ segments. [Borsuk–Ulam, Theorem 2.1.1 (BU1a)](https://www.maths.ed.ac.uk/~v1ranick/papers/matousek1x.pdf#page=34) requires at least $r$ scalars and hence at least $r$ gates in this group. Each row needs enough lines to span the surviving table directions. Summation proves (2). This is a hand use of the prior lemma, with no change of gate identities between rows.

## 3. Choose a weight scale

Give group $G$ weight $`w_G`$ equal to its number of first gates divided by $`N_1`$. The weights sum to one. For $`N_1=0`$ take the empty list of total weight zero. For $`i=0,\ldots,\Delta`$ set

```math
 x_i=t^{-i},\qquad \mathcal H_i=\{G:w_G\gt x_i\},\qquad H_i=|\mathcal H_i|.
```

For each of the $P$ rows select the **last** index $i$ at which at least $i$ incident groups are in $`\mathcal H_i`$. Zero is always eligible. Two elementary facts allow a scale choice without a loss proportional to $`\Delta`$.

* A row assigned to $i$ has at most $`\Delta-i`$ incident groups outside $`\mathcal H_i`$. Their total weight is at most $`x_i/(t-1)`$. Indeed the $k$-th largest such weight, if present, is at most $`x_{i+k}`$. A strictly larger weight would give $`i+k`$ incident groups above that threshold, contradicting maximality. Sum the geometric series. Equality at the cutoff belongs to the lighter side.
* We have $`\sum_i H_i x_i\le2`$. Each group's contribution starts at a scale strictly below its weight and decreases by a factor $`t\ge2`$ per step. Sum first over scales for each group.

If $`P_i`$ rows selected scale $i$, there is consequently a scale with

```math
 P_i\ \ge\ \frac P3\left(H_i x_i+\frac1K\right). \qquad (3)
```

Otherwise summation would give fewer than $P$ rows. Fix this scale and abbreviate $`x=x_i`$, $`H=H_i`$ and $`q=x/t`$.

## 4. Freeze the expensive groups together

Take any set $A$ of $`a=\lfloor Px/(24c)\rfloor`$ columns. Since $`Px\ge24s\ge24c`$, we have $`a\ge Px/(48c)`$. Allow only the $`P_i`$ candidate rows to vary on these stars of segments. Fix all remaining rows to zero.

First fix at zero all still variable rows incident to any small group in $`\mathcal H_i`$. This uses at most $`2s H`$ rows. Now consider **one list** of all observations for columns in $A$ of all large groups in $`\mathcal H_i`$. Outside columns are already constant. For each listed maximum with free participants, choose a still free participant and point attaining the largest possible value among all its still free participants on their stars. Compactness gives a maximizer. Fix this one row at that point. Previously fixed rows contribute constants, perhaps larger. The maximum is now independent of the remaining rows. All earlier fixings persist since every step restricts the product. This works even if the preferred row for many observations is the same and its preferred values are incompatible. An observation with no free participants needs no fixing.

At most $`caH`$ additional rows were used. Together the fixings cost at most

```math
 (2s+ca)H\le (Px/12+Px/24)H=PxH/8 .
```

By (3) at least $`P/(3K)`$ candidates remain free. Every expensive first gap now has a constant flag term. The rows left have precisely the independent freedom required by (2).

## 5. A cheap common set of the lighter groups

Independently retain each group outside $`\mathcal H_i`$ with probability $q$. Say a free row survives if every lighter group containing it is retained. Its probability of survival is at least $`q^{\Delta-i}`$. Let $W$ be the total weight of the retained groups. Conditional on any **one** free row surviving, the incident lighter groups are forced in, with total weight at most $`x/(t-1)\le2q`$. All other lighter groups are sampled as before. Thus $`\mathbb E[W\mid\text{row survives}]\le3q`$. With conditional probability at least one half, $`W\le6q`$.

By linearity of expectation there is a single choice with $`W\le6q`$ and at least

```math
 \frac{P}{6K} q^{\Delta-i}\ \ge\ 1/q
```

surviving rows. Indeed the left side bounds below the expectation of the number of survivors times the indicator of the cost event. The inequality uses $`q^{-(\Delta-i+1)}=t^{(i+1)(\Delta-i+1)}\le t^F`$. Overlaps can correlate row survivals arbitrarily. There is no independence assumption on them.

Fix all nonsurvivors that were still free at zero, preserving every earlier fixing. Only first gaps belonging to the retained groups can have nonconstant flag terms. These are at most $`6qN_1`$ distinct gates. Applying (2) with the actual number $`k\ge1/q`$ of survivors gives

```math
 q N_2\ \ge\ N_2/k\ \ge\ na-1-6qN_1,\qquad
 6q(N_1+N_2)\ \ge\ na-1\ \ge\ nPx/(96c).
```

This proves (1). The sample certifies one restriction of the given deterministic graph. Neither the execution nor the cost has a random component.

## 6. Verification

[Sample.lean](Sample.lean) proves the common-sample implication from a finite positive probability law, an expected survivor count and one weighted moment bound per row. Its proof sums the moments before choosing the sample. Only `propext`, `Classical.choice` and `Quot.sound` were reported by Lean 4.19 with trust zero and warnings fatal. The weight scale choice, fixing, geometric restriction and application of the probability assumptions are by hand.

[weights.py](weights.py) checks 1,563 weight and conditional cases by exact enumeration, including exact threshold ties and perfectly correlated duplicate row events. In a second test twenty overlapping groups share forty participants, with eighty different requested maximizing points at the same preferred row. The procedure fixes eighty rows and leaves 176 free. It verifies domination at the exact best point of each remaining row and samples simultaneous perturbations. Run `python3 -B weights.py` here.
