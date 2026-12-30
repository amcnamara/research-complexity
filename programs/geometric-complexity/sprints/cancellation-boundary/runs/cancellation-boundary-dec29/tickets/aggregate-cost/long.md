# Long marks and numerical pairings on the unchanged installation

Use the product source, separate boxes and final replacement of [the order calculation](orders.md). The same host works with the choice in [the short-path test](locality.md). Here **length is unrestricted**. Allow the old two-port price affinely. Count an entry of the torsion linking form on two specified integral torsion classes by its representative in $`[0,1)`$. They can be the same class. Use the same sheet frame for readings that share paths. We can use a common reference and a single moved sheet, or take the mean over the four moved sheets for an invariant reading. The latter merely changes a constant in the denominator bound below.

| Required domain of exact affine recovery of the third sum $T$ | Number of further numerical linking readings |
|---|---|
| Every cover on the mixed configurations | Exactly two for sufficiently large $m$ |
| Every cover on the original independent singles | $`\Theta(\log\log m)`$ |

The second lower bound still holds for the **total** number of linking entries and order observations if we also allow an arbitrary function of the order transcript as an additive price. Uniform error at most $`1/16`$ suffices for this lower bound. All readings, coefficients and curves are fixed before the assignment. An individual entry cannot be rescaled by a variable order or decoded nonlinearly for this count. We give the different answer with that convention below.

The raw target is always $`T=\sum_i a_{i,j_i}a_{j_i,i}`$, where $`j_i=m+3i`$. Only the domain of assignments changes. We use the same old coordinate projection, including **all** internal readings. Free affine coordinate changes preserve the results. All upper bounds are geometric transfers on a supplied class. No assignment has to be chosen by the measurement apparatus.

## The original filling supplies a varying denominator

Use the notation of [orders.md](orders.md). Let $r$ count active caps including padding and let

```math
k=(1-225\epsilon r)/2,\qquad p=|k|,\qquad u=45\epsilon r,\qquad \epsilon\in\{-1,1\}.
```

Here $p$ need not be prime. In every connected class the meridian $M$ is a double transposition. The eight active pairs of cap actions for a given $M$ form one orbit under its centralizer in $`S_5`$. Indeed the active example there generates a transitive subgroup containing elements of orders three and five. Its centralizer acts freely and has order dividing five, and cannot contain a five-cycle commuting with $M$. Its orbit under the order-eight centralizer of $M$ has size eight, exhausting [the finite list](fractions_check.py). Thus the cap calculation holds on every class, allowing an independent exchange of moved meridian pairs at each cap. It uses only the three meridian cycles $`D_1,D_2,D_0`$ and their symmetric sum $D$ in the longitude correction.

Let $`f_1,f_2,f_0`$ be vertical curves on the three lifts of the outer filling torus. They represent the two double traversals and one single traversal of $M$, respectively. Work before the outer filling for a moment. The two lifted filling slopes on the moved orbits represent $`kD_i+uD`$ for $`i=1,2`$. This follows from the chain computation **before imposing** the final relations. Both $M$ and the outer boundary generator $c$ have transport $M$ in permutation notation. On either moved torus a basis is $`M^2,cM^{-1}`$ with the same orientation on both. The slope $`M c^{15}`$ has coordinates $`(8,15)`$.

Subtract those two slopes. Their difference minus $`k(f_1-f_2)`$ bounds an integral chain in the exterior. Give the chain product collars and complete it by the filling disks with signs chosen to bound $`k(f_1-f_2)`$. Against exterior pushes of $`f_1,f_2`$ only the slope collars contribute. The vertical parallels have zero intersection with the vertical tests. Hence for one fixed orientation sign $`\eta=\pm1`$,

```math
\ell(D_1-D_2,D_1)=\ell(D_2-D_1,D_2)=\frac{\eta\,15}{k}\pmod1 .
```

The sign is fixed by oriented torus coordinates, independently of $r$. It can be absorbed by reversing a test. The cycles are torsion by the final relations. These pairings persist for cycles carried on the old graph. The routing replacement has a degree-one comparison, the separate boxes give an orthogonal section on that graph, and the final replacement preserves the form, as detailed in [the local comparison](locality.md). This step uses more than the downstairs permutations.

## Conditional exchange of the two moved orbits

Use travel order. At a cap with generators $a,b$, conjugating the permutation $M$ by the word $ab$ exchanges its two moved orbits and fixes its singleton whenever the cap is active. Conjugation here uses $`v M v^{-1}`$ in travel order. For the displayed active example in [the cap calculation](orders.md) the result is $`(14)(23)`$. The centralizer calculation proves the assertion in all frames.

For any proposed values $`r_0,T_0`$, produce at each cap a word for the indicator of $`(r,T)=(r_0,T_0)`$ with values identity and $M$. Use the two sums of cap activity flags and third products, the addition construction in [the digit argument](orders.md) and conjunctions of binary digit comparisons. The padding longitude is available in the same way as all the other cap longitudes. Complement by concatenating $M$. End with a conjunction with true at the current cap. Thus on an inactive cap the result is identity regardless of the complemented gates. On an active cap it is the specified indicator. Conjugate this output by $ab$ at that cap. Concatenate over **all** caps to obtain $W$. A false test gives identity transport. A true test gives a permutation fixing the last sheet and swapping the two moved pairs because $r$ is odd. No choice of a distinguished active cap is made.

Take the commutator word and a common reference in the same frame,

```math
B=M^2 W M^{-2} W^{-1},\qquad R=M^2 .
```

All lifts close, and the two traversals of the $W$ path cancel on each lift. For a false test the lifted class of $B$ is zero. For a true test it is zero on the fixed sheet and $`D_i-D_{3-i}`$ on moved pair $i$. The corresponding class of $R$ is $`D_i`$ on a moved sheet. This proof uses the **same** start sheet. Averaging over all independently paired sheets could lose the reading.

Consequently any fixed table of integers $`0\le h(r,T)\lt p`$ gives one mark with numerical pairing $`h(r,T)/p`$ against $R$ on every moved sheet. For each proposed pair use a power of its commutator with signed exponent

```math
q=\eta\,\mathrm{sgn}(k)\,15\epsilon r h=-15\eta r h
```

computed from those proposed values. Concatenate these powers into the mark. Only the true pair contributes. Since $`225\epsilon r=1-2k`$, the resulting linking is $`h/p`$ modulo one, already in the chosen interval. One can fill unused table entries with zero. All data are fixed by the public size and the stated target.

Each sum uses logarithmic depth and bounded fan-in before unfolding into words. The table has $`O(m^3)`$ possible count pairs since $`r=O(m^2)`$ and $`T\le m`$. Each exponent has magnitude $`O(m^4)`$ and $`O(\log m)`$ bits. In particular if $F$ bounds the expanded word length of one count test at one cap **including** generator accesses, then $`F=m^{O(1)}`$ and $`O(m^9(F+1))`$ traversals suffice per entry. The indexed walks use at most another factor $`O(\log m)`$ in bits. The same parallel-passage convention as in [orders.md](orders.md) gives simple disjoint curves if desired, charging subdivisions. No new filling or new family of actions is used.


## Two readings on the mixed configurations

Every matching row has an increment and at least one active prefix. Thus $`r\ge9m`$, in particular $`p\gt m`$. Take the quotient and remainder

```math
pT=(m+1)A+B,\qquad 0\le B\le m.
```

Both $A$ and $B$ are nonnegative and less than $p$. Use the two tables above. The exact price is $`(m+1)(A/p)+B/p`$. Two long marks and one common reference suffice.

For the lower bound put $`H=4\cdot3\cdot121\cdot961`$, allowing both optional box parameters and the mean convention. On the chosen classes of [orders.md](orders.md), **every** numerical entry lies in $`(Hp)^{-1}\mathbb Z`$ by bilinearity and the exponent bound. For one entry with coefficient $w$, use the constant-activity mixed subfamily of that proof with $`m/2`$ independent pairs. Vary just one pair through its four values, keeping all other pairs fixed. The old price has alternating difference zero. The target has alternating difference one. Thus $`w\ne0`$ and $`Hp/w`$ is integral. Repeat with the available padding centers choosing the next odd count. The two values of $p$ are coprime since they differ by $225$ and are prime to $225$. Hence $`H/w`$ is a nonzero integer, so $`|w|\le H`$. But on [all the independent switches](locality.md), the residual after any old affine price has range at least $`m/2`$ by the two-bit argument of [orders.md](orders.md). A single bounded entry cannot meet both requirements for $`m\gt2H`$. The one-entry lower bound is for exact equality. One order observation alone also fails by [the alphabet bound](orders.md).

## All raw assignments need a different choice of weights

Now $r$ can be small. Still $`r\ge2T`$ because each product equal to one uses two distinct active singles. In particular $`p\gt T`$. Use the fixed place values

```math
W_0=1,\quad W_1=2,\quad W_{i+1}=W_i^2\quad(i\ge1)
```

up to and including the first one greater than $m$. For each possible pair of counts use just the places through the first $`W_j\gt T`$. Divide $pT$ successively from that place down to one taking remainders. The top quotient is less than $p$. Every lower digit is smaller than the ratio of the next place to its place, at most $`\max(2,T)\lt p`$. Fill unused places by zero. This gives $`pT=\sum_i W_i h_i`$. Use one pairing per place and sum with the fixed weights. The place count is $`O(\log\log m)`$ and the weights are at most $`m^2`$.

For either domain the fractions have $`O(\log m)`$ bits and can be processed exactly. For a rounded transfer, errors strictly below $`1/(2\sum_i W_i)`$ per entry suffice before final nearest-integer recovery, using the two corresponding weights in the mixed case. This is an error budget on the numerical representatives. It does not permit wrapping a value close to one to zero. The output score and ties may then use exact arithmetic.

## Lower bound across the different sizes of the denominator

Allow $b$ additional observations in total, comprising numerical linking entries with fixed real coefficients $w$ and order observations entering any additive function of their joint transcript. Zero-pad $w$ to length $b$. The old affine price is arbitrary. We prove the bound even for uniform absolute error at most $`1/16`$. Each order observation may report the whole five-sheet transcript used in [orders.md](orders.md). All observations can use arbitrarily long curves. The argument for entries uses only their interval and grid, so even choosing a torsion class by an assignment-dependent rule would not invalidate it if the numerical output still obeys those bounds.

**Many rectangles at one denominator.** Use an integer scale $`1\le s\le m`$. On the first $s$ sites set the two directed targets to $`x_i,y_i`$. Set the directed entries at $`(i,j_i-1)`$ and $`(j_i,h_i)`$ to $`1-x_i,1-y_i`$ respectively, where $`h_i`$ is the cyclic successor of $i$ in the bit set. All other singles including prefixes are zero. These are raw assignments, without imposing the row constraints. For each $`0\le t\le s`$ take the four corners with the first $t$ pairs all $`(a,b')\in\{0,1\}^2`$ and the rest zero. There are exactly $`2s`$ active singles. Padding gives $`r=2s+1`$ in every case. The target is $`t\cdot a\cdot b'`$. Every internal price uses one row, hence at most one variable. Each retained reciprocal product is zero. Thus the alternating difference of the old price vanishes and that of the target is $t$.

Restrict to scales with $`p=225s+112`$ or $`225s+113`$ prime, according to the fixed sign. There is such a scale between $z$ and $`2z`$ for every sufficiently large $z$, by the fixed-progression prime estimate in [orders.md](orders.md). For a given scale choose the classes used there. The number of four-corner order transcripts is at most $`N=A^b`$ for an absolute constant $A$, since the exponent divides $`Hp`$ and $p$ is prime. This bound is **at one scale**. The actual order values may be entirely different at the next scale.

When $`s\ge 2N`$, two values of $t$ with the same four-corner transcript differ by at least $`s/(2N)`$. Indeed a largest fiber has at least $`(s+1)/N`$ members. Subtract their alternating differences, larger $t$ first. The extra order function cancels along with the old affine price. Multiply the resulting vector of entry differences by $Hp$ to obtain an integer vector $`v_s`$, zero-padded. At most eight errors enter, with total at most one half. Since $`225s\le p\le338s`$, with $`C=2000H`$ we get

```math
\|v_s\|_\infty\le Cs,\qquad
\frac{s^2}{4N}\le w\cdot v_s\le Cs^2 .
```

**Every sufficiently large jump forces another independent vector.** Suppose $i$ independent rows have been obtained at scales $`s_1,\ldots,s_i`$, and put $`P_i=\prod_{j\le i}s_j`$ with $`P_0=1`$. Choose any nonsingular $i$-column minor of these rows. Its determinant has magnitude at least one. If $`v_s`$ is in their real span, its coefficient at row $j$ has magnitude at most

```math
i!\,C^i s P_i/s_j .
```

Indeed replace row $j$ of that minor by the corresponding entries of $`v_s`$ and expand the determinant. The upper estimate on the old rows gives

```math
|w\cdot v_s|\le i!\,C^{i+1}s P_i\sum_{j\le i}s_j
 \le i\,i!\,C^{i+1}s P_i^2 .
```

Take an integer $Q$ larger than the prime-scale threshold, $`2N`$ and $`4N(b+1)(b+1)!C^{b+1}`$. It can be chosen with $`\log Q=O((b+1)\log(b+2))`$. Choose the next scale between $`Q P_i^2`$ and $`2Q P_i^2`$. The bounds contradict span membership, including at $i=0$ where the new vector is nonzero. Moreover

```math
P_{i+1}\le 2Q P_i^3,\qquad P_i\le(2Q)^{4^i}.
```

If $`m\ge(2Q)^{4^{b+1}}`$, we can take $`b+1`$ such rows in dimension $b$, impossible. Thus $`\log\log m=O(b+1)`$. This proves the claimed order of growth with no size restriction on the price coefficients.

## What is counted

If every pair among $q$ new five-sheet marks is supplied, with no further named references, the quadratic entry count gives $`q=\Omega(\sqrt{\log\log m})`$ in the raw affine model. A growing number of free references with freely priced entries is outside that count. The exact number of marks needed to pack a full table is left open. With nonlinear use of the **new** data, the two entries $`T/p,1/p`$ already suffice on every assignment by division. A single entry $`T/p`$ and the order $p$ of the moved reference do too. With nonlinear access to the old bits, even these readings are unnecessary.

[Long.lean](Long.lean) checks the congruence calculation over the rationals with signed $k$, the two-weight identity, the strict inequality after the cofactor estimate and the product recurrence. [fractions_check.py](fractions_check.py) checks both signs of both conventions, the orbit exchanges, the slope matrix inversion, the tables at small and separated large counts, and all $148$ raw rectangles at $`m=4,8,12`$. It tests one inverse matrix convention using $`15\eta`$ times the inverse of the three relation rows. Only the **difference** of its first two rows is needed and proved geometrically above. The PL realization, counting, determinant estimate and rank argument are hand proofs.
