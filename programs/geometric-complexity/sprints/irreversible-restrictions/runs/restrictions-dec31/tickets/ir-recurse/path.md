# When a small first deletion forces a larger second one

**RECURSE · author theorem with a structural hypothesis.** A previous deletion can spread one surviving gate across many price coordinates. Even if we leave the wiring untouched, all such changes together can be charged to the **dimension** of the first deletion. Choose the next test's groups *after* observing this dimension. For a mixed block of side $u$, if each remaining position contributes to at most $b$ columns before this spreading, one path saves at least $`u^{3/2}/(32\sqrt b)`$ positions, and at least $`u^2/(16b)`$ if the first cost saving is at most $`u/4`$. The hypothesis is on a linear map specified below. A complete reset needs its own map.

Use the unrestricted model, columns $`d_{i,s}`$, price embedding $L$ and all-price derivative of [the register rule](register.md) at `1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265`. The control in [the redesign test](redesign.md) at `bae864654b2b101f5b2cc7b54a35b0f6bc4a05aa` shows why recovering the dimension alone can be too weak. We now require the *specific* family of price changes. Apply the following argument either to the circuit or, separately, to the two lifts with disjointly indexed rows.

## Keeping the graph or changing it

Start at length $m$ with $M$ positions. Make one legal first exposure and projection $P$ onto $`C_n`$, for instance by fixing one label to zero. Let $I$ be the strict comparisons, or the rows tight throughout the two pulled-back faces. Put $`s=|I|`$. For circuits use each strict comparison's chosen column, for lifts the one row normal. Let $Z$ be their span in the original column space. Its dimension is at most $s$.

**No redesign.** The second derivative has the following representation. If the next price $w$ has newly deleted positions $D$ with chosen columns $`d_i`$, then

```math
             LP^\top w\ \in\ Z+\mathrm{span}\{d_i:i\in D\}.                     \qquad (11)
```

For a circuit let $`g'`$ be all gap derivatives at the first price in direction $`P^\top w`$. At an old strict position the derivative of the hinge is the old winning bit times $`g'_i`$. At every other position it is $`[g'_i]_+`$. Moving these terms to the left proves (11) with coefficient $`g'_i`$ on each included column. This works simultaneously at all consumers. For lifts, the direction space of each new feasible face is the intersection of the old affine direction space with the kernels of the rows tight throughout. The slack-witness point used in the register rule permits small steps of both signs in every such direction. Thus restricting covectors to this direction space quotients by the old tight normals. Pull back $w$ through $P$ and apply the tight-row argument there to obtain (11).

The same reasoning covers a longer initial chain without redesign, by successively quotienting out the columns already used. Equivalently pull every new price back to the original coordinates and combine with successively smaller positive weights. For a finite chain the exact sign of each gap is the first nonzero sign in the successive directional evaluations, by piecewise linearity and induction through the graph. The finite vertex lists of the projected polytopes obey the same rule. One final direction can be chosen after all intermediate sign tests, independently of the ultimate child prices. This introduces no extra copy of any gate. Plain nested strict deletion without repairs therefore cannot improve on the best single combined exposure when that combined exposure is permitted.

**Complete redesign.** A new exact circuit or pair of cost $`N=M-s+e`$ is also allowed. Use its own $L$, columns and positions in (11), take $P$ to be the identity there and set $`Z=0`$. Discard old names. Add only $`s-e=M-N`$ to the new deletion, even if this number is negative. The same convention works for arbitrary valid pruning, priced by the actual residual size. One may also choose to keep the first derivative. The two alternatives are never added.

## A simultaneous test of columns

Use an integer alphabet $`K\ge2`$ and $`\ell=\lceil\log_2(nK+1)\rceil`$ auxiliary labels for the **second** exposure. In the $`n-\ell`$ retained labels choose disjoint sets $X,Y$ of size $`u\ge1`$ each. The score family is

```math
   -(a\cdot x-U)^2+(a\cdot x-U)(z\cdot y),
   \quad a\in\{0,\dots,K-1\}^u,\quad \|z\|_1\lt1 ,                            \qquad (12)
```

where $x,y$ are the bits on $X,Y$. All retained words have a unique winning completion, including bits outside these sets. Use the same open patch argument as for (6) of the register rule. The price variation $`T_a z`$ from the second term has mixed $`X\times Y`$ block $`a z^\top`$. A fixed set $D$ with one choice of column per position works in (11) for **all** these variations by subtraction on the patch. The newly deleted gates need only be strict on that patch. One point of the patch is used for the actual derivative.

Here is a local form permitting multiple tests on this one price. For a group $J$ of available positions take nonempty $`X'\subseteq X,\ Y'\subseteq Y`$ of sizes $l,v$. Fix a linear map $F$ from the column space to $`l\times v`$ matrices and a subspace $H$ of dimension $`h\le lv/4`$. Require

```math
   FLP^\top T_a z \equiv a_{X'} z_{Y'}^\top \pmod H,\qquad
   FZ\subseteq H,\qquad Fd_{i,s'}\in H\quad(i\notin I\cup J) .                 \qquad (13)
```

Here $I$ is empty for a redesign. Test both possible columns at an outside gate, or the single row column for lifts. It also suffices to prove directly that the *aggregate* outside contribution from (11) lies in $H$ throughout each patch. Make these choices before drawing $a$. The map may depend on the entire first step. Assume $`2|J|+1\le K`$.

**Claim.** With probability at least $`1-1/K`$ over uniform $a$, *every* selected patch has $`|D\cap J|\gt l/4`$.

Fix a list of at most $`q=\lfloor l/4\rfloor`$ chosen columns in $J$. Let $W$ be the sum of $H$ and their images' span, of dimension at most $`h+q`$. The vectors $c$ for which $`c t^\top\in W`$ for every $`t\in\mathbb R^v`$ form a subspace of dimension $r$. Since $W$ contains these vectors independently in each of the $v$ column positions, $`vr\le h+q`$. It follows that $`r\le l/2`$ and $`q+r\le l-1`$. At most $`K^r`$ of the $`K^l`$ possible $`a_{X'}`$ belong to this subspace, by choosing $r$ coordinates separating its points. There are at most $`(2|J|+1)^q\le K^q`$ lists, allowing padding, repetitions and both slot choices. Hence at most a $`1/K`$ fraction admit any sufficient list. This uses the **same** list for all $v$ responses. Allowing the list to depend on the final child direction would invalidate the estimate.

For any fractional packing of such tests, with total weight at most one on each available position, the expected number of new deletions is at least

```math
                 (1-1/K)\sum_J\lambda_J l_J/4\ \ge\ \sum_J\lambda_J l_J/8.     \qquad (14)
```

Taking a maximizing trial gives this many on one legal child. We use a single alphabet and the same two banks throughout (14).

## Choosing group size in response to the first loss

Choose $F$ reading the whole $`u\times u`$ mixed block from $`LP^\top`$. Such linear extensions always exist since this price embedding is injective by full dimension of the child, including on the positive side of a pair. The structural question is how many columns of the matrix $`Fd_{i,s'}`$ can be nonzero. Suppose for each surviving position the **union** over its slots touches at most $b$ columns, with $`1\le b\le u`$. Here we work in the *original* space of (11), so no sparsity assumption has been made on the changes caused by substitution. Let $`h_0=\dim FZ\le s`$. If desired, any further set of exceptional positions may be omitted by including all their image columns in this subspace and using its new dimension for $`h_0`$.

When $`h_0\le u^2/4`$, choose

```math
              v=\max(1,\lceil 4h_0/u\rceil).
```

Use $`\lfloor u/v\rfloor`$ disjoint groups of $v$ output columns, ignoring any leftovers. For each take all of $X$, project $F$ and the free subspace to that group and let $J$ consist of positions touching it outside the exceptions. The dimension allowance in (13) holds. Each position participates at most $b$ times. With weight $`1/b`$ and $`K\ge2M+1`$, or just $`K\ge 2\max_J|J|+1`$, (14) gives at least

```math
        \frac{u\lfloor u/v\rfloor}{8b}
         \ \ge\ \frac{u^3}{16b(u+4h_0)}                                       \qquad (15)
```

new deletions. This trades fewer groups for a larger dimension available to absorb all earlier effects. After a full reset use the actual number of positions to set the alphabet, or the maximum group size, and take $`h_0=0`$ in the absence of further exceptions.

For an inherited graph with no additional exceptions the net saving $`\Delta`$ satisfies

```math
 \Delta\ \ge\space
 \begin{cases}
     s+u^3/(16b(u+4s)), & s\le u^2/4,\\[0pt]
     s, & s\gt u^2/4 .
 \end{cases}                                                                  \qquad (16)
```

When $`s\le u/4`$, use $`v=1`$ to get $`s+u^2/(8b)`$. For a uniform estimate set $`T=u^{3/2}/\sqrt b\ge u`$. If $`s\ge T/32`$ we are done. Otherwise $`s\lt u^2/4`$ and $`u+4s\le9T/8`$, giving at least $`T/18`$ new deletions. Thus $`\Delta\ge T/32`$. With a full reset use $`s-e`$ plus (15) on the new graph. In all cases the final label loss is $`k=m-n+\ell`$. The step does not rely on local gate minimality or on the child being a record.

## Consequences at records

Use a first exposure with $`m-n=O(\log m)`$ and take $`u=\lfloor(n-\ell)/2\rfloor`$. At a putative strict record for $`f(m)=m^A`$ along ratios tending to zero, $`M\le m^A`$ eventually, so $`K=2M+1`$ costs only $`O_A(\log m)`$ bits and $`u=\Theta(m)`$. At the near-cubic and cubic tests one can use $`A=4`$ for this alphabet estimate.

* For each fixed $`A\ge4`$, it suffices to make the net credit in (14), including $`s-e`$ after redesign, at least $`AkM/m`$. For example, weight $`\sum_J\lambda_J l_J=\omega(M\log m/m)`$ with nonincreasing first cost would suffice at each such sequence of records. For fixed fractional loss without a polynomial promise one needs a constant fraction of $M$ and a polynomial alphabet. This still permits many groups with each $`|J|`$ polynomial. The single mixed block alone does not give either general claim.
* If (16) were available with $`b=o(m/\log^4 m)`$, the saving would exceed $`m\log^2 m`$ by a diverging factor. In detail, a subsequence with $`M=O(m^2\log m)`$ produces strict records tending to zero for $`f(m)=m^3`$ with $`M=O(m^2\log m)`$ also at the records. Indeed take the latest strict minimum of the ratio up to each such length $j$. Its length $m$ tends to infinity, and $`\log j/j\le\log m/m`$ eventually. The required $`3kM/m`$ is then only $`O(m\log^2 m)`$. This gives the sprint's minimum advance **under that hypothesis at the indicated records**.
* More quantitatively, $`b=O(1)`$ in (16) would give $`\Omega(m^{5/2}/\log(2m))`$ by (2). With $`s\le u/4`$, or with a fresh same-cost or cheaper presentation having $`h_0=0`$, (15) for $`b=O(\log m)`$ would give $`\Omega(m^3/\log^2(2m))`$ and for $`b=O(1)`$ would give $`\Omega(m^3/\log(2m))`$. For these tests the required fraction is at most $`3k/m`$, so ratios tending to zero contradict the stated savings. Cubic would follow from $`\Omega(m^2\log m)`$ net credit in (14) on the cubic records. The simplified single-block guarantee is too small.

**Neither model has the requisite structural theorem.** At high sharing a single gate can contribute to all columns in every eligible linear readout. The next example also prevents inferring this sparsity merely from a small first cost.

## A cheap first step can leave dense readings

Here is a scalable adverse case for (15). It addresses the bounded-incidence criterion, including a shared space of exceptions, and keeps the exact target.

In a given circuit on $m$ labels, fix one label to zero as above and retain $`n=m-1`$. Write $`d=D_n`$. For any basis $`v_1,\ldots,v_d`$ of the retained **price space**, replace retained raw inputs everywhere, including bypasses, by the reconstruction

```math
           w=\sum_{j=1}^{d} v_j\big([\alpha_j]_+-[-\alpha_j]_+\big),
           \qquad w=\sum_{j=1}^{d} \alpha_j v_j .                           \qquad (17)
```

Spend precisely $`2d`$ extra gates. The other raw prices remain available as before. All added gates tie at the first exposure, whose retained price part is zero. The old signals agree globally, so the first strict count is unchanged. After that step the two added gates per coordinate persist. In the original normalized representation $`LP^\top v_j`$ is exactly the difference of their coordinate units. The same identity holds with fresh $L$ after literal strict substitution, since retained inputs enter only through these new gates.

Now take a basis with all $`d^2`$ entries algebraically independent over the rationals, possible over the reals by successively avoiding the countable algebraic closures. For *any* choice of the mixed block, the $`d`$ mixed arrays $`V_j`$ of these basis prices have $`du^2`$ algebraically independent entries. Every $F$ reading the mixed prices must write each $`V_j`$ as the difference of the two images of those surviving zero-slot columns. Suppose even modulo a common space of dimension $`h\le u^2/4`$ each of the two images can be confined to at most $`b\le u/4`$ columns. A basis of this common space and the resulting representations of the $`V_j`$ use at most

```math
            hu^2+d(h+2bu)\ \le\ u^4/4+3du^2/4\ \lt\ du^2
```

real numbers since $`d\gt u^2`$. Once the discrete support choices are fixed, entries of the $`V_j`$ would be polynomials in those numbers. This contradicts their algebraic independence. In particular the obstruction includes setting aside arbitrarily many positions whose images are in the common space. It concerns fixed linear readings of the whole mixed block. Aggregate identities and different local maps for different groups in (13) have more freedom.

The actual next choice can delete **every** added gate. Use a nonzero rational square price in (12), for instance every $`a_i=1`$ and $`z=0`$. Every basis coordinate of this price is nonzero by Cramer's rule. Each numerator is a nonzero polynomial in the variable basis entries since a basis can contain this price at the specified position. Thus all $`2d`$ gates are strict. Their deletion pays exactly for adding them and makes no extra contribution against the unmodified circuit.

For two lifts there is a related *reset* control. On the new pair add the two pulled-back support inequalities for every $`v_j`$, at cost $`2d`$. The sum of those two row normals is $`Lv_j`$. The same dimension argument now applies with sums. The inequalities can be removed together. No assertion of tightness on the next common face is needed.

Both overheads are $`O(D_n)`$, hence negligible relative to the counting baseline, but a reset charging that much is not automatically available at a record. These constructions refute a universal incidence premise over supplied near-minimum descriptions. They leave its existence on **one** affordable path open.

## Verification

[Columns.lean](Columns.lean) proves the dimension multiplication for placing all columns in one subspace, the integer estimate $`q+r+1\le l`$, and the worst split in (16) from the second-step estimate. The generic dictionary obstruction, patch selection, packing assumptions, derivative substitutions and rate deductions are hand arguments. The three axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Columns.lean")
node graph/github_math.cjs "$d/path.md"
```
