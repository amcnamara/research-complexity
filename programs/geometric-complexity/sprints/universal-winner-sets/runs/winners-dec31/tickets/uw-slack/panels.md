# An exact numerical test on every translation, and where it fails

**SLACK · restricted adverse witness · author proof.** There is one added polytope $Z$ of polynomial extension complexity in the singles and tags alone. On the prices below, the joint support slack matrix on **all points of both** $Z$ and $`U_n+Z`$ has polynomial nonnegative rank. This includes the full Cartesian product of words and negative points, even translations that win at **no** eligible source. The rows include every canonical list with real perturbations, certain zero-tag prices, and mixtures with an arbitrarily weak list signal. The positive body is the actual sum, so its maximizing faces in both directions are correct everywhere. It is expensive. Section 5 gives exponentially high rank on further eligible rows against this very $Z$, even using only forced source columns. Section 6 gives a necessary condition on arbitrary pairs. Section 7 shows how one further addition defeats the pinned test and where that addition fails. The [unrestricted padding result](domination.md) addresses different quantifiers.

## 1. The restricted rows

Use the [published display and mask](../../../../TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists) $f$, $`m_S=w_S`$, $`D=D_n`$, $`k=2^{\lfloor\log_2 n\rfloor}`$. For a nonempty $`A\subseteq[n]`$ write $`a_A`$ for the price with ones on singles in $A$ and $-2$ on internal pairs. On a word with $t$ hits in $A$, the score is $`2t-t^2`$. Use

```math
 w=\mu a_A+c+\lambda m_S+e,\qquad
 \mu,\lambda\ge0,\quad \|e\|_\infty\le\delta=\lambda/(8D).              \qquad (9)
```

Here $S$ is any $k$-word list. If $`\mu\gt0`$, each member hits $A$ exactly once. The price $c$ is arbitrary on pairs, zero elsewhere, subject only to every member attaining the coordinate-box maximum $`\sum_{j} [c_j]_+`$ there. These choices may vary freely between rows. When $`\lambda=0`$ the term $e$ vanishes. In that case retain at least the stated winners and use eligible rows when testing the brief. For example with $A$ a singleton and $`\mu\gt0`$, pair prices incident to it can specify the values of all but $`r=\lfloor\log_2 n\rfloor`$ of the remaining bits. This gives exactly $k$ completions and no tag signal. With $`\lambda\gt0`$ the mask separates outsiders by at least $`\lambda`$ before the error $e$ and the other terms do not help them. Ties can break within $S$. The rank upper bound even includes those rows with fewer winners. The application to the eligible model uses only the eligible ones.

For a single vertex write $x$ for the word, $b=f(x)$ for the binary vector and $`o=-m_S`$ for the unused tag indicators (zero on all original positions). Put $`d=\max_{y\in S}e\cdot f(y)`$. The target loss splits as

```math
 \mu(1-t)^2
 +\sum_j\big([c_j]_+(1-b_j)+[-c_j]_+b_j\big)
 +\lambda\, o\cdot b+d-e\cdot b .                                     \qquad (10)
```

The middle term has at most $2D$ products. We exhibit one nonnegative factorization after the **actual** support losses of $Z$ are added. Its columns are fixed independently of the row. No extra data are supplied by the row to the column.

## 2. What the tag part of the added loss can certify

First allow any error $e'$ with $`\|e'\|_1\le\lambda/2`$ and the original tag coordinates of $e$. Write $`d'=\max_{y\in S}e'\cdot f(y)`$. This section and the next handle

```math
 \lambda\,o\cdot b+d'-e'\cdot b+L_{Z_{\rm tag}}(w,z).                 \qquad (11)
```

For $`\lambda=0`$ the target part vanishes, so just use the lift factors of the added body. Assume $`\lambda\gt0`$.

**Boolean data for the adverse test.** Take the bits of the $k$ distinct listed words in increasing order, the values of their full features and the input, intermediate and output bits of a bounded fan-in Boolean circuit for those features. Use one separate bit per wire, with repeated references to the same wire allowed. These labels are polynomially many Boolean functions of polynomial circuit size of the pattern of used tag coordinates. Indeed [the published union and private bucket argument, Section 3](../../../../TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test) gives polynomially many candidate words including every member, with all nonmembers rejected. The private bucket contains its owner's exact single bits. A candidate passing all indicator tests belongs to the list by disjunctness. Duplicate removal and ordering use only comparisons of polynomially many $n$-bit strings and counts up to the number of candidates. Equivalently the rank of a distinct candidate is one plus the number of distinct smaller strings among the accepted entries. The coordinates of $f$ use Boolean products and residue tests with polynomially many gates. No test for an arbitrary maximizing word is required here.

**Support margins.** Each such bit $l$ has two nonempty polytopes $`B_{l0},B_{l1}`$ supported on tag coordinates alone, with polynomial total lift cost, for which the true bit's support exceeds the other's by $2T$ at (9), where $`T=\|w_{\rm tag}\|_\infty`$. To check this use the signed-support identity of [Section 3](../../../../TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test) only for the Boolean labels. There is an unused indicator since some word lies outside $S$. Thus $`|T-\lambda|\le\delta`$. For tag price $s$, $`\min(T,\max(0,2T+4s))`$ is $T$ on used tags and zero otherwise by $`\lambda\ge 8D\delta`$. Max, min and complement relative to $T$ preserve these two levels. If the bit value at this scale is $u$, use support difference $4u-2T$ (side one minus side zero).

For completeness, a signed expression in linear inputs, sums, differences and maxima represents a difference of two max-and-sum expressions by pairing wires and using $`\max(a-b,c-d)=\max(a+d,c+b)-(b+d)`$. Gates are shared. For either output unit flow split arbitrarily at maxima, duplicated at sums and added on merged uses gives a linear description with two nonnegativities per maximum plus equations. Project to the flow-weighted sum of the leaf vectors. The objective is bounded by the expression by telescoping, with equality by choosing a winning branch at each maximum. Flow is bounded by acyclicity. This is the published conversion on the indicated labels, and justifies the physical charge including all Boolean wires.

Set $`Z_{\rm tag}=\sum_l \mathrm{conv}(B_{l0}\cup B_{l1})`$. Scaled copies of the bounded flow descriptions with two nonnegative weights summing to one realize each hull. At weight zero the flows vanish. We need only generating columns choosing one point $`z_l`$ of side $`s_l\in\{0,1\}`$ in each block. For true bit $`u_l\in\{0,1\}`$ in unscaled units the loss is

```math
 L_{Z_{\rm tag}}(w,z)
 =\sum_l L_{B_{l,s_l}}(w,z_l)+2T\sum_l [s_l\ne u_l].                 \qquad (12)
```

The first sum has polynomial width by attained-support duality with a column indicator for the chosen side. Each comparison in the second sum is two products. The bits $`s_l`$ may be arbitrary, even if the guessed computation is invalid or the optimizer is nonunique.

## 3. Exact common columns, including all wrong guesses

Partition the columns using only the word $x$ and guessed bits $`s_l`$ of (12). The following details matter because a mere pointwise inequality would not bound nonnegative rank. Within any of polynomially many column classes one can partition the rows afresh into polynomially many parts. Each resulting rectangle uses products restricted by its row and column indicators. The widths add, even when different classes compute different decompositions.

1. **Malformed feature record.** Some slot violates a feature gate or a constant. Partition by a selected violated relation and its guessed local tuple. The actual tuple satisfies the relation. Split the rows according to an index of disagreement in that tuple. Thus one specific comparison in (12) pays $`\lambda`$ on this rectangle because $`2T\ge\lambda`$. No assumption about consistency between *different* slots is needed.

2. **Valid slots containing $x$.** Partition by one matching slot $i$. Its predicted feature vector is exactly $b$. Write $y$ for the true feature vector at that slot. Keep the nonnegative mask products. Write the remaining signed term as
```math
 d'-e'\cdot b=(d'-e'\cdot y)+\sum_j e'_j(y_j-b_j).
```
The first summand is a nonnegative row term. For the distinct output bit of coordinate $j$ at this slot, the two discrepancy products of (12) now have coefficients $`2T+e'_j`$ on true one and guessed zero, and $`2T-e'_j`$ in the reverse direction. Both are nonnegative. Use distinct output wires even for copies of the same function. All other charges remain unchanged.

3. **Valid slots omitting $x$.** There are at most $k$ predicted words, possibly repeated. By the residue property, some indicator bucket of $x$ is absent from all those words. Partition the columns by one such bucket $j$. If unused in the true list, the product $`\lambda o_j b_j`$ pays exactly $`\lambda`$ there. Otherwise split the rows by the first true slot using the bucket. The corresponding output bit in (12) pays $`\lambda`$ since its guess is zero for every column of this class.

In cases 1 and 3 leave the unused part of the paying product nonnegative and keep all other products. The remaining expression after crediting $`\lambda`$ is

```math
 \lambda+d'-e'\cdot b
 =\left(\lambda+d'-\sum_j[e'_j]_+\right)
   +\sum_j\big([e'_j]_+(1-b_j)+[-e'_j]_+ b_j\big).                     \qquad (13)
```

The constant is nonnegative since $`d'\ge-\sum_j[-e'_j]_+`$ and $`\|e'\|_1\le\lambda/2`$. This proves polynomial width for (11) **on every generating column at once**. Choices of guessed slots merely index the right factors. They need not be displayed by a common face of the added body.

## 4. The one-hit term and all optimizer changes

Use a second independent summand $`Z_{\rm sing}`$ on singles, with one segment from zero to $`2((n+1)e_i-\mathbf1)`$ per position, using coordinate vectors $`e_i`$ in this formula. For $`\mu\lt4n\delta`$ use $`e'=e+\mu a_A`$ in (11). Here $`\|a_A\|_1=|A|^2`$ and $`D\ge4n^3`$ by the sum of the first $`n^2+1`$ primes being at least the sum of that many consecutive integers starting at two. Hence $`\|e'\|_1\le D\delta+4n^3\delta\le\lambda/4`$. Since the members hit once for $`\mu\gt0`$, this absorbs the entire square in (10). Charge the actual interval losses separately by ordinary segment factors. When $`\mu=\delta=0`$ the square is zero as well.

Otherwise $`\mu\ge4n\delta`$, $`\mu\gt0`$. Take $e'=e$ and let $`s=|A|`$. For indicator $`a_i=[i\in A]`$ the endpoint price of segment $i$ is

```math
 2\big(\mu((n+1)a_i-s)+\eta_i\big),
 \qquad |\eta_i|\le 2n\delta\le\mu/2.
```

Thus with endpoint bits $`z_i`$ the missed ones of $A$ pay at least $`\mu`$ each, and false positives at least $`\mu s`$ each. The residual losses use two products per segment since all debits depend only on the row and the orientation of the error.

Apply [ud-entropy, equation (13)](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) to the square and these reserves. Explicitly, let $p$ mark one common one of $x,z$ if present and zero otherwise, $`p_0=1-\sum_i p_i`$. In units of $`\mu`$ the sum is

```math
 \begin{aligned}
 &(1-t)^2+\sum_i a_i(1-z_i)+s\sum_j(1-a_j)z_j\\[0pt]
 &=p_0+\sum_j(1-a_j)p_j+\sum_i a_i(1-z_i-p_0 x_i)\\[0pt]
 &\quad+\sum_{i\lt j}a_i a_j x_i x_j(2-p_i-p_j)
   +\sum_{i\ne j}a_i(1-a_j)(z_j-p_j x_i).
 \end{aligned}
```

The coefficients are nonnegative because the no-pivot case has $`x_i z_i=0`$ everywhere and $`p_j\le z_j`$. With $`h=a\cdot p`$, the pair sum is $(t-1)(t-h)$, and the last sum is the false positive reserve less $`t(1-p_0-h)`$. These expressions give the identity by expansion. All terms use the same columns throughout their row class.

Set $`Z=Z_{\rm tag}+Z_{\rm sing}`$. A point of $U+Z$ is a convex mixture of word and component columns by distributing convex coefficients. Choose a mixture once per point and average its right factors for every row. This includes every optimizer, every off-source translation and all ties. Append the negative block by direct lift factors. There is a **single polynomial width**, independent of the number of rows, their scales or how many points are tested. Equivalently one can add $Z$ to both sides of any full sum with old negative cost $a$ and use at most $`a+n^{O(1)}`$ joint products here, sharing the old negative block by choosing an old component per point. For an eligible-only starting pair that last argument applies to its forced columns at eligible rows, since the old component in (2) is feasible. The physical additions cost at most twice the given width of the lift of $Z$. We have not bounded the cost of a positive lift from the rank on restricted rows.

## 5. Switching the singleton reward to a pair

For $`n\ge3`$ keep an anchor $p$ and $m=n-r-1$ data labels. Spare the other $r$ bits. For every nonempty data subset $A$ take the pair-only price $`v_A`$ scoring

```math
 x_p t-t(t-1),\qquad t=\sum_{i\in A}x_i .
```

It has support one, attained at anchor one and exactly one hit. Choose any $k$ of the winning words, for example one hit with all $k$ spare completions. Name this list $`S_A`$. Then $`v_A+\epsilon m_{S_A}`$ is eligible for every $`\epsilon\gt0`$. Use one column for each data subset $B$, with word $x(B)$ having anchor one, data $B$ and spares zero. Expose some list containing that word, independently of $A$, and take **any** optimizer $`q_B`$ of $Z$ there. These are genuine source columns $`f(x(B))+q_B`$.

Since $Z$ has zero pair projection, the positive slacks on these fixed columns converge as $`\epsilon`$ decreases to zero to

```math
                       (1-|A\cap B|)^2 .                             \qquad (14)
```

No demand at the limiting prices is used. A fixed bound on nonnegative rank passes to a finite entrywise limit. Normalize each nonzero left factor to sum one. The matching right entries are then bounded by the respective column sums, so take a convergent subsequence after padding with zero factors. The empty row of (14) costs at most one additional product. At a single hit every product must vanish. The disjoint entries require a cover of $`3^m`$ cells by rectangles avoiding single hits, with at most $`2^m`$ disjoint cells per rectangle by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Thus for all sufficiently small positive $`\epsilon`$ the required width $b$ satisfies

```math
                       b+1\ge (3/2)^m .                              \qquad (15)
```

In particular **this** positive body has expensive lifts, despite Sections 1–4. The same lower bound holds for every eligible pair whose negative projection on these price directions is constant. This uses only the support consequences at eligible rows. The choice of sufficiently small mask scale need not be uniform over pairs.

**Quantitative check before the limit.** In a width $`b`$ table with nonempty rows assume only that disjoint entries are at least one, one-hit entries at most $`\eta`$ and all entries at most $`H`$. Label each disjoint cell by one product contributing at least $`1/b`$. If $`\eta H\lt1/b^2`$, two cells with that label cannot have a one-hit cross, since the product of the two contributions equals the product on the crosses. Each label is therefore valid in the Kaibel–Weltge count and (15) follows by including a separate label for the empty row. Compare [the earlier threshold argument, (5)](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits/neutral.md). This test permits arbitrary offset variation by cell subject to the two stated caps.

In Section 5 take $`F=D+\max_A(h_Q(m_{S_A})+h_Q(-m_{S_A}))`$ for the fixed negative body with constant readings at every $`v_A`$. One may take $`\eta=\epsilon F`$ and $`H=m^2+\epsilon F`$, by the mask loss on binary vertices and the width of $`Q`$ in that mask direction. Thus $`\epsilon F\le1`$ and $`\epsilon F(m^2+1)\lt(2/3)^{2m}`$ suffice simultaneously for **all** source choices. Otherwise a width $`b`$ violating (15) would meet the threshold test. The same argument applies to the balanced prices below with their own $`m'`$ and masks.

## 6. How many different shifts can an arbitrary pair need?

Return to arbitrary fixed $Q,R$ satisfying the eligible identity. For $`\rho\ge1`$ let $L$ be the minimum number of points in $Q$ so that for every $`v_A`$ some point $q$ in this menu has $`L_Q(v_A,q)\le\rho-1`$. Then the width $b$ of the positive lift obeys

```math
         Lb+1\ge 2^{m/(8\rho)},\qquad
         Lb+1\ge (3/2)^m \quad\text{if }\rho=1.                      \qquad (16)
```

In fact $b$ can be the common nonnegative width on just the eligible support rows versus the positive source columns. Here is why unforced translated columns in the smaller display are legitimate even for this statement.

Project to singles and pairs on the retained $m+1$ labels, using bars for the images. A generic price there has a unique prefix winner, giving exactly $k$ completions upstairs. Thus by continuity on the projected price space $`\bar R=C_{m+1}+\bar Q`$, as in [the transfer argument](../../../../TRANSFER.md#4-one-growing-list-size-retains-the-original-problem). Moreover **every vertex of $`\bar R`$ is the projection of an eligible source column**. In the open set of prices selecting just that vertex avoid all prefix ties. Any forced positive column at the lifted price projects to it. These choices form one finite dictionary for all rows, made before use of the menu. Approximate the $`v_A`$ by such generic prefix rows (only uniqueness on the target is needed) and take the common finite matrix limit as above. We now have width at most $b$ on all $`v_A`$ versus all projected positive vertices. Even though extra rows were reached by continuity, each vertex column was fixed across them. Alternatively one may evaluate the true support duals on these columns directly when using the physical $b$.

Assign each nonempty $A$ to one good menu point. For each group and each $B$ fix one convex combination of the dictionary projecting to $`\bar q+c(B)`$, where $c(B)$ records anchor one and data $B$ with their pairs. Apply that **same** combination to the right factors on every row of the group. The resulting entries are (14) plus $`L_Q(v_A,q)`$, unscaled. Concatenate groups with left factors zero outside their own rows. One product with column value one pads the rows by $`\rho-1-L_Q(v_A,q)`$, and supplies the empty row at $`\rho`$. These are the levels $`\rho,\rho-1`$ for [Braun and Pokutta, ECCC TR13-056 revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). This is exactly the [reviewed grouped argument](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md). At $`\rho=1`$ use the rectangle count. Charging $Lb$ in this derived matrix allows the same $b$ physical positions in every group.

**Where the target loss changes.** This operation chooses a new decomposition in the projection. The combination of the projected negative components of the dictionary need not equal $`\bar q`$. The projected target components need not average to $c(B)$. For example after [uniform domination](domination.md#numerical-consequences), on a disjoint entry of the resulting table with shift at most $`\rho-1`$ the **old** target contribution in the mixture is at most $`\rho/(K+1)`$, although the newly assigned target loss is one. This follows immediately from (7), which also holds in the finite limit. Thus the small-shift test in (16) is not obtained by applying the same nonnegative maps to the two old summands and keeping their interpretation.

A sufficient route beyond all polynomials would be $`m/(8\rho)-\log_2 L=\omega(\log n)`$ on unbounded lengths for every putative polynomial sequence, at some choice of the labels on each such length. For fixed $`\rho`$ a polynomial sequence instead requires exponentially many points in every menu. The following test shows why counting them does not price the physical rows.

## 7. The further rows can also be hidden, all pins at once

Fix any $`B_0\ge0`$. In pair coordinates put

```math
 g_i=\sum_{j\lt h} e_{jh}-n\sum_{j\ne i} e_{ij},\qquad
 Y=\sum_{i=1}^n [0,Mg_i],\qquad M\ge1,\quad M\gt2B_0 ,
```

with $`e_{ij}=e_{ji}`$ for distinct labels. This is the pair component of the [unsigned interval test in ud-entropy](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md#unsigned-version-using-just-one-segment-per-coordinate). For $`s=|A|\ge3`$ the total coefficient at $`v_A`$ is $-s(s-2)$ and the incident sum is $3-2s$ on $A$, $s$ at the pin and zero elsewhere. Consequently

```math
 v_A\cdot g_i\ge1\quad(i\in A),\qquad
 v_A\cdot g_i\le-s\quad(i\notin A).                                   \qquad (17)
```

For a fixed anchor choose any two distinct data sets of size at least three. At an index of disagreement, a common segment parameter $`\theta`$ pays at least $`M(1-\theta)`$ in one row and $`M\theta`$ in the other. Their sum exceeds $`2B_0`$. With any old negative body fix one decomposition per point in $Q+Y$. All other losses are nonnegative. Thus for $`\rho=1+B_0`$ one needs at least $`2^m-1-m-\binom m2`$ points, for **every** pin and choice of retained data. This holds at their masked rows too since $Y$ ignores tags. Adding $Y$ to both sides costs at most $4n$ inequalities in total, independent of $M$ and the old pair. The exponential menu is consistent with a linear additional cost.

Even the exact table on the **union** of (9) and all rows $`v_A+\epsilon m_S`$ with $`\epsilon\ge0`$ and any $k$-subset $S$ of their base winners has polynomial nonnegative rank for the **single** full-sum example $Q=Z+Y$, $R=U+Z+Y$.

* On (9) retain Sections 1–4 and add the true $Y$ losses.
* On the new rows retain the true $Z$ losses. The mask slack is a sum of coordinate products. The target base slack is $`(1-t)^2+t(1-x_p)`$. The correction is a sum of products, one per ordered data label and pin. For $`s\ge3`$ the endpoints of $Y$ supply exactly the two required lower reserves for the pivot identity by (17), with any remaining loss charged by the endpoint products. For $`s\le2`$ one product per choice of the pin and small subset suffices for the base slack, retaining the full $Y$ losses.
* Choose one mixture per column into word, $Z$ components and $Y$ endpoints, independent of both row families. On each class use that same data, then concatenate with left factors zero on the other class and append the negative block. The argument uses all losing entries on the same numerical columns. It remains valid under arbitrary subsequent choices of optimizers.

There is no inference of cheap positive **lifts** from this union. It is a direct countertest to combining these particular challenges by retaining cross entries alone. The enlarged example still has exponentially expensive positive lifts. The next test uses pair-only directions annihilating both added bodies before the list perturbation.

### One more price change on the same example

Assume $`n-r\ge6`$. Reserve four additional labels $a,b,c,d$ disjoint from the pin and data, and retain $r$ spare bits. Use $m'=n-r-5$ data bits. To correct a coefficient on any original pair $ij$ replace its coordinate reading $`X_{ij}`$ by

```math
               X_{ij}-X_{ia}-X_{jb}+X_{ab}.
```

This has zero incident sum at every label. On words with $`x_a=x_b=0`$ it agrees with $`X_{ij}`$. A **separate support check is needed** since arbitrary words need not satisfy this fixing.

On bits the replacement equals $`(x_i-x_b)(x_j-x_a)`$. To the resulting score add

```math
                C(x_a-x_c)(x_b-x_d),\qquad C=1+(m')^2 .
```

This too has zero incident sums. Its maximum $C$ requires $`x_a=x_b=1-x_c=1-x_d`$. Every other word gets at most zero from this term, and at most $`|A|^2`$ in absolute value from the corrected base by the triangle inequality. On the maximizing pattern the corrected score is the original pin score on the actual bits when $`x_a=0`$, and on complemented bits otherwise. The full support is therefore $C+1$. Choose anchor one, $`x_a=x_b=0`$, $`x_c=x_d=1`$, one selected hit and the $k$ spare completions. Add a positive multiple $`\epsilon`$ of this list's tag mask. These are eligible prices.

All zero-incident pair prices annihilate $Y$ since the total coefficient is half the sum of incident sums. They annihilate $Z$ since it has no pair components. Use columns with the same fixing, data $B$ and zero spares, at any eligible source lists containing them with arbitrary source optimizers. Exactly as in Section 5 the positive slacks converge to (14), now on $m'$ labels. Hence (15) holds with $m'$ for this augmented example and for **any** eligible pair on which all the base prices just used are constant on $Q$. This last hypothesis concerns the actual image, regardless of lift redesign. In particular it holds if pair-coordinate differences of negative points always have the form $`d_i+d_j`$ with arbitrary real potentials, even as all singles and tags vary.

**Open boundary.** The balanced family tests a particular added body. No reason forces the zero-incident condition on an arbitrary negative image. More generally the missing step is to force a small $L$ after affordable changes, or to charge the simultaneous failure across price families to many distinct physical positions. Section 7 shows that even exponential failure for every pin together can be cheap. This is a test of an inference about numerical factorizations. None of the upper estimates gives a pair of polynomial *total* cost. All exponential estimates have exponent linear in the word length, with $`D=O(n^5\log(n+1))`$ coordinates. They are restricted results, independent of input encodings or uniformity.

## Verification and provenance

[Charges.lean](Charges.lean) checks the internal loss split, signed adjustments in a matched slot, literal expansion for the remaining cases, pivot algebra and reserve inequalities, pinned loss identity, pair interval bounds and conflict, relabeling inequality, three local checks for the corrected prices and the heavy-cell cross inequality. All 13 printed declarations passed Lean 4.19.0 with trust zero and warnings fatal using at most `propext`, `Classical.choice` and `Quot.sound`. The Boolean and polyhedral hypotheses, column partitions, elementary counting in the pivot, limiting argument, rank estimates and costs are hand arguments. No independent verdict is claimed.

[charges.py](charges.py) uses [replay.py](replay.py) for the tagged features. Exact checks comprised 672 matched, 608 occupied, 256 unused and 1,536 broken-gate cases on two bits, 108,240 perturbed pivot tests through five bits, 5,576 pin cells and 136 lists through ten bits, 26,850 pair interval readings through nine labels and 41,664 corrected scores through five data labels. Only the output discrepancies and a specific gate failure are tested for the slots. Extra internal losses and the lift for the Boolean predicates are not simulated.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-slack
python3 -B "$d/charges.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Charges.lean")
node graph/github_math.cjs "$d/panels.md"
```

**Attribution and priority.** See [the source comparison](domination.md#sources-and-checks) for the actual residue and Boolean neighborliness scales. The signed Boolean identities and prefix projection are from the [prelaunch argument](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md). There the positive body need only reproduce winning faces in the stated neighborhoods. Here a table upper bound retains **all** points of the actual sum, using a tag block for each checked bit, the malformed-guess test and the missing-residue charge. The pivot and unsigned intervals are prior [ud-entropy](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) calculations. The first pin repair is already in [the program controls](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/CONTROL.md). Zero-incident variations are classical linear identities, compare [the earlier project contrasts](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/broken-symmetry/circle.md). Here they retain the entire pin loss after a separate two-pattern exposure.

The specialized external inputs to the lower estimates are the valid-set argument of Kaibel and Weltge in the linked v6 (using the corrected definition) and the shifted bound from Braun and Pokutta, revision 5 of 23 June 2016. I checked those versions and the factorization comparison for nested polyhedra in [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). Only support duality and explicit nonnegative products are needed for the upper test here. I checked local reference and citation records for arXiv 1307.3543 and 1204.0957 and DOIs 10.1007/s00454-014-9655-9 and 10.1287/moor.2014.0694 on the snapshots listed in the companion, with selected OpenAlex citing data of 30 December. Outgoing records were sparse or empty. Edition reconciliation and priority remain open.
