# Two tests for rare events

Adopt [the prices and uniform source laws (1)](patterns.md#price-and-hardness-throughout-this-ticket). For any positive $f$ of size at most $`2^{\eta h}`$, write $a$ for plant acceptance, $b$ for rejection on complements of permutations. Put $`m=\min(a,b)`$ and $`u=1-\max(a,b)`$. I claim with an absolute constant $D$ for all sufficiently large $h$,

```math
m\le D\left(u^{4/3}+r^{-6/5}u\right)+\epsilon_h . \qquad (11)
```

The exponent on $r$ matters because an output event can have self-information of order $h$. The proof uses two different **wire substitutions** into the actual circuit. Each may be used separately for any output in a shared DAG.

## Free padding

In a core of size $`(2l-1)\times(2l-1)`$ use the source cells. Set every other cell to one except for a fixed matching of all outside rows with all outside columns, where we put zeros. A negative input becomes exactly the complement of the extended permutation. A core plant lies in a board containing **every** extension formed by choosing $h-l$ outside rows and the columns matched to their complement.

This also simplifies [the final step proving (9)](projection.md#a-shared-negative-extension). Keep the same context and random outside matching. For a core plant with extension density at least $`\xi`$, except on an $o(1)$ fraction of outside matchings at least one orientation succeeds. It is already present in the padded board. Thus one evaluation of $f$ gives mean plant acceptance at least $`1-3\zeta-o(1)`$ and mean negative acceptance at most $`1-b+\zeta`$. An averaging argument fixes the matching. The earlier menu proof has the additional feature that it evaluates $f$ only on actual plants on the positive side. The wire proof uses monotonicity to pass to supersets.

## Two plants on one padded board

Put $`l=\lfloor h/3\rfloor`$ and sample an overlap $t$ from the law of the intersection size of independent uniform $h$-sets in $r$ places, conditioned on $`t\ge l`$. The conditioning event has probability at least $1/2$ eventually. The hypergeometric mean is $`h^2/r`$ and the variance at most $h$ by negative pairwise covariances.

For each such $t$ fix two choices of $h-l$ outside rows with intersection $t-l$ in the $2(h-l)$ available places. Their complementary choices of matched columns have the same intersection size. Thus **each** core plant extends to two plants with both overlap sizes equal to $t$. Relabel all rows and columns independently and uniformly before applying $f$. For a fixed input plant the two extensions now have the matched-overlap law of [equation (6)](slices.md#matching-two-overlaps) conditional on $`t\ge l`$, by transitivity at fixed overlap. Every fixed negative gives a uniform permutation complement.

If $f$ rejects the padded plant, it rejects both extensions. Write $`x=1-a`$ for rejection density on the plant family. For each fixed relabelling the test on the core has directed drop below $`\epsilon_h`$ by [(1)–(2)](patterns.md#price-and-hardness-throughout-this-ticket). Equivalently the negative rejection rate is at most the plant rejection rate plus $`\epsilon_h`$. Average and use (6) on the indicator of rejected plants, absorbing the conditioning cost by nonnegativity. This gives

```math
b\le 2\left(x^2+\min\{x/(r-1),(r-1)x^2\}+O(x/r^2)\right)+\epsilon_h. \qquad (12)
```

The two tested plants are not independent. Treating the two overlaps as independent would have removed the middle term without justification.

## Two permutation complements on one tripled board

Now put

```math
l=\lfloor(h+1)/3\rfloor,\qquad s=h+1-3l\in\{0,1,2\},\qquad
r=3(2l-1)+2s.
```

Triple each row and column of the smaller board, repeating each bit on its three-by-three block. Pad the remaining $2s$ rows and columns as above. A plant gives an all-one rectangle with $`3l+s=h+1`$ rows and columns by using half the outside rows and the complementary matched columns. Choose any $h$ of each before relabelling. The padded negative is contained in **both** of the following permutation complements. Take the core permutation on the triples matching equal clone labels, or shift each matched clone label cyclically by one. Use the same outside matching in both.

Relabel the full shores by independent uniform permutations. The two missing permutations have law $`(\pi,\pi\tau)`$ with $`\pi`$ uniform and $`\tau`$ independent uniform on the class consisting of $2l-1$ disjoint three-cycles and $2s$ fixed points. Indeed row relabelling conjugates the relative permutation, and conditional on it the independent column relabelling makes the first permutation uniform. A fixed plant gives a supergraph of a uniform plant. Acceptance on a negative forces acceptance on **both** complements. Applying the same directed bound on the core and averaging gives, for $`F(\pi)=f({\bf1}-P_\pi)`$ with $`P_\pi`$ the permutation matrix and $`y=\mathbb E F=1-b`$,

```math
a\le\mathbb E[F(\pi)F(\pi\tau)]+\epsilon_h
\le 2y^2+O\left(\min\{y/r,ry^2\}+r^{-6/5}y\right)+\epsilon_h . \qquad (13)
```

Here the two permutations always have equal parity. The factor two in front of $`y^2`$ accommodates this dependence.

### Character estimate for (13)

Use the published [Larsen–Shalev, Inventiones 174 (2008), Theorem 1.1(a)](https://doi.org/10.1007/s00222-008-0145-7), also [stated in the authors' abstract](https://cris.huji.ac.il/en/publications/characters-of-symmetric-groups-sharp-bounds-and-applications/) and [restated in equation (1.5) of this v4 reference](https://arxiv.org/pdf/2411.04347v4#page=5). In the notation of that reference, the orbit growth exponent for this class is $`1/3+O(1/\log r)`$. There are at most four fixed points, no two-cycles and all points lie in cycles of length at most three. Thus for every complex irreducible character of degree $d$ on the symmetric group,

```math
|\chi(\tau)|\le d^{1/3+o(1)}
```

uniformly as $r$ grows. Only this established short-cycle consequence is needed.

By Schur orthogonality and the regular representation, averaging right translations over the class acts on the isotypic space of dimension $`d^2`$ by the scalar $`\chi(\tau)/d`$ (the average is central and its trace on one copy is $`\chi(\tau)`$). The squared norm of the projection of $F$ there is at most $y$ and at most $`d^2 y^2`$ by the same transitive basis argument as in (6).

* Trivial and sign contribute at most $`2y^2`$ in total.
* The standard representation and its sign twist have dimension $r-1$ and character of magnitude $`|2s-1|\le3`$, by removing the constants from the action on points. Together they cost $`O(\min\{y/r,ry^2\})`$.
* Every remaining degree is $`\Omega(r^2)`$. Thus all the remaining scalars have absolute value at most $`r^{-6/5}`$ eventually by the uniform character bound. Sum the squared projection norms before applying this maximum, for cost at most $`r^{-6/5}y`$.

For clarity the degree estimate needs only the standard classification by partitions, with degree the number of standard Young tableaux and transpose corresponding to sign twist. Transpose if necessary to give first row length $`w\ge\sqrt r`$. With four or more boxes below that row, keep a subdiagram with the full row and four boxes below it. Fill the first four top entries with $1,2,3,4$. Choose any four of the remaining $w$ entries for the lower boxes in row order and place the rest in increasing order above. These $`\binom w4`$ fillings extend by filling remaining boxes of the original diagram in row order. With two or three boxes below the row, use the same argument with two, giving $`\binom w2`$ and $`w\ge r-3`$. Zero or one gives exactly the excluded representations for large $r$. This proves the estimate.

### Combining the two tails

If $`a\ge b`$ use (12) with $`x=u`$, and otherwise use (13) with $`y=u`$. For $`0\le u\le1`$ we have $`u^2\le u^{4/3}`$ and

```math
\min\{u/r,ru^2\}\le (u/r)^{2/3}(ru^2)^{1/3}=r^{-1/3}u^{4/3}.
```

This proves (11), absorbing absolute factors. Both smaller parameters are at least $`h/4`$ for large $h$. Neither substitution pays for an oracle or expands an output into a formula.

## Checks

Run `python3 -B tails.py` here. [The replay](tails.py) checks 49,440 pairs of orientations through $`h=6`$ and counts 155,430 incompatible second plants over these sizes with the first fixed. It checks 15,501 tripled permutations, including the relative cycle type and parity, and 4,005 tripled plants through $`h=13`$. [Tails.lean](Tails.lean) proves containment for a padded rectangle, exact complement padding, containment for clone permutations, the three-cycle identity and the arithmetic of the triple sizes. Use the [same Lean command](patterns.md#checks) with `Tails.lean`. All five declarations passed at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The estimates, representation theory, relabellings and gate price are hand arguments.
