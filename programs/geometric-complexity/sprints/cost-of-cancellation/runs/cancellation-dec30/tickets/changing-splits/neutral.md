# A large payment change when every changed coordinate has price zero

**COVER · one table, fixed overlapping splits, arbitrary real lifts.** On any supplied identity we spend $`O(D)`$ more on each supplied side, once. On the resulting body we specify actual separated pairs for a family of splits trading one label. For **any one** split, all its specified changes admit the full signed payment rule at linear extra cost. Across the family, even requiring zero payment change just on the specified zero-price tests needs width exponential in the number of splits. Every selected component box fits inside the body. In a polynomial-width table almost the entire payment has to move on typical tests.

This separates three questions. It lower bounds width **with** a restricted payment rule, quantifies what any small unrestricted table on this same body has to do, and leaves open what an additional common summand might do to the full problem. No inexpensive starting identity is assumed.

## 1. One addition before choosing the splits

Use the notation of [Components](components.md) at `9ad12e88382b12e530f2f103ed7931586eb3ae2a`. Start with $`C_n+Q_0=R_0`$ of positive cost $b$ and arbitrary $`Q_0`$. For a vector $u$ of singles and pair coordinates orient each pair by its increasing order and put

```math
      A_i(u)=-n u_i+\sum_{j\gt i}u_{ij}-\sum_{j\lt i}u_{ji},
       \qquad w_Y\cdot u=\sum_{i\in Y}A_i(u).
```

Use the bounded polytope $H$ of outputs $u$ given by

```math
 0\le u_i\le M,\qquad |u_{ij}|\le M,\qquad
 g_i\ge0,\qquad g_i\ge A_i(u),\qquad \sum_i g_i\le M .                  \qquad (1)
```

Let $`\theta=2^{-3n}`$ and $`\eta=2^{-10n}`$. Choose $`M\gt0`$ so large that $`n\,\mathrm{diam}_1 R_0\le M\eta`$. Add $H$ on both sides, yielding $`Q=Q_0+H`$ and $`R=R_0+H`$, at cost at most $2D+2n+1$ per supplied side. This uses the real model with no height charge. On any nonempty proper $Y$, $`h_H(w_Y)=M`$. The upper bound follows by summing (1), and the oriented unit transfer of size $M$ from a label outside $Y$ to one inside attains it with zero singles.

## 2. The same base point tested against many splits

Fix any pool $P$ of $m$ labels with $`24\le m\le s`$ and $`s\lt n`$. Take a disjoint core $C$ of $s-m+1$ labels including $h$. Use the following **fixed family**, even before assigning the columns,

```math
                       B_i=C\cup(P\setminus\{i\}),\qquad i\in P .
```

All have size $s$, for instance $`s=\lfloor n/2\rfloor`$. The family can also be a subfamily of the test on all sets of that size. The primary is $`-e_h`$. Take the all-ones target word $p$ and fix any $`v\in F_{Q_0}(-e_h)`$ once. Write $a=p+v$. For a $k$-set $`X\subseteq P`$ with $`k=\lfloor m/8\rfloor`$, use the same singles in all its columns,

```math
 u_j=\frac{M(k-2)}{n}[j\in X].
```

The center $`u^0_X`$ has all pair entries zero. For each $`i\in X`$ take a point $`u^i_X`$ with pair entries, for $`l\lt r`$,

```math
             u^i_{X,lr}=M\,[l,r\in X]\,([l=i]-[r=i]).                  \qquad (2)
```

The columns are the actual distinct sums $`S^i_X=a+u^i_X`$, including $i=0$ as the center index, with labels numbered from one. The singles identify $X$, and the oriented incident pairs identify the chosen endpoint. For each $X$ its entire coordinate box consists of the fixed singles and independently variable pairs in $`[-M,M]`$ inside $X$, zero otherwise. For any $Y$ with $`I=|Y\cap X|`$, the maximum $`w_Y`$ score in this box before translating by $a$ is

```math
                  M\big(-(k-2)I+I(k-I)\big)=M(2I-I^2)\le M.           \qquad (3)
```

These inequalities for every $`Y\subseteq[n]`$ imply (1) by choosing $`g_j=[A_j(u)]_+`$. Thus all the points and their boxes are feasible. In particular the translated boxes lie in $R$. Every point used from $H$ has $h$ single zero, hence maximizes the primary. The all-ones outside code exceeds every winning code by at least one **for every ordering**. All columns are separated simultaneously for every $`B_i`$.

On $`B_i`$ the pair $`S_X^0,S_X^i`$ for $`i\in X`$ has identical outside totals since only pairs incident to $i$ change. This is the specified change. On $`B_j`$ with $`j\ne i`$ at least one of those pairs lies entirely outside, since $`k\ge3`$. In particular when $`i,j\in X`$ the two changes from the same center each enter the other's outside total.

In fact on the displayed columns these are all the nontrivial equal-total pairs for this family. Outside singles determine $X$ even with label $i$ missing by fixed cardinality. Two different noncentral endpoints other than $i$ differ on the pair between them, and each differs from the center and from endpoint $i$ on some outside pair. Across the family the components are exactly the groups indexed by $X$. We make no assertion of isolation from **unlisted** sums in the full graph.

## 3. One split at a time on this same body

For any one $`B_i`$ the following formulation gives a table on **all** rows and sums that pays every specified $`B_i`$ change by (3) of Components, including signed mixtures. This applies to the listed changes only. Keep the old positive lift and replace (1) by variables $`L,U,u,g`$ with

* $`L\le u\le U`$ and both endpoints in the original coordinate bounds, imposed by a lower bound on $L$ and an upper bound on $U$,
* $`g_j\ge0`$, $`\sum_j g_j\le M`$ and $`g_j\ge \max_{L\le z\le U} A_j(z)`$.

The maximum in each inequality is one fixed linear function of $`L,U`$ by the signs in $`A_j`$. Thus this uses at most $4D+2n+1$ extra inequalities. The projection is exactly $H$ by taking degenerate intervals for arbitrary feasible points.

For $`i\in X`$ use the same old preimage of $a$ at both columns. Use the box spanned by $`u^0_X,u^i_X`$ and put $`g_i=M`$, $`g_j=0`$ otherwise. Indeed only the $i$ balance can increase from its central value, and its maximum is $M$. The only changing slacks are those of $`L\le u\le U`$. For any price $w$ use the positive and negative parts of each price on those two interval inequalities. The remaining optimization over $`L,U,g`$ has value $`h_H(w)`$, since for fixed data the entire interval is allowed. Its optimal multipliers and the old row factors supply all remaining payments. Hence the two interval slots per coordinate pay exactly the required absolute changes. No point has conflicting preimages within the specified pairs for this split, and all other sums can take arbitrary fixed preimages.

Even the same interval formulation works separately for each split. Its prescription for the center can depend on $i$. We next allow **every** redesign of the table on this pair and require one center column across all splits.

## 4. Counting how many changes can retain a payment

Consider **any** exact nonnegative table of width $B$ on the new body. Use rows $`w_Y`$ for $`Y\subseteq P`$, and divide all payments by $M$. For each nonempty $Y$ write $`\epsilon_Y=(h_{R_0}(w_Y)-w_Y\cdot a)/M\in[0,\eta]`$ since $`\|w_Y\|_\infty\le n`$. For $`i\in X`$ the endpoint and center payments have respective total masses

```math
\begin{aligned}
   \|P^i_{X,Y}\|_1 &= 1+(k-1)I-k[i\in Y]+\epsilon_Y,\\[0pt]
   \|P^0_{X,Y}\|_1 &= 1+(k-2)I+\epsilon_Y .
\end{aligned}                                                        \qquad (4)
```

This follows by summing (2). For the empty price every payment is zero. At $I=1$ the endpoint marked by the intersection has mass at most $`\eta`$, and every endpoint on every test has mass at most $`n^2+1`$. When $I=0$ with $`Y\ne\varnothing`$ all payment masses agree and are at least one. In fact **each changed coordinate has price zero** since the pair prices inside $X$ are all zero.

Call an endpoint large in a slot if its payment there exceeds $`\theta`$. Sample $X$ uniformly, then $Y$ uniformly from **all** subsets of $`P\setminus X`$. For every integer $`1\le t\le k`$,

```math
 \Pr\big[\text{some slot is large at }t\text{ or more endpoints}\big]
 \ \le\ B\,\frac{2^t\binom kt}{\binom{m-k+t}t}
 \ \le\ B(2/7)^t.                                                       \qquad (5)
```

**Proof.** Fix a slot and a filler $`F\subseteq P`$ of size $k-t$. On $`P\setminus F`$, collect disjoint pairs $`J,Y`$ with $`|J|=t`$ for which every endpoint in $J$ is large on column group $`X=F\cup J`$ at this row. Two such pairs $`J,Y`$ and $`J',Y'`$ cannot have $`|J\cap Y'|=1`$. Indeed take its unique element $i$ and any $`i'\in J'`$. In this one slot the product of the two large payments equals the product with the rows exchanged by rank one. After exchange (4) bounds it by $`\eta(n^2+1)\lt\theta^2`$, impossible. This reasoning uses the **same column** at both prices. No restriction on intersections with the opposite column is imposed.

The collected pairs form a valid set in the sense of [Kaibel and Weltge, v6, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)). Their bound gives size at most $`2^{m-k+t}`$. For completeness, on a universe of size $d$ drop one element and separate the pairs according as it lies on the left, on the right, or on neither side. Left and right projections cannot coincide, since that would give a crossed singleton. Each neither-side pair can therefore be placed with one of the two groups avoiding a duplicate projection. Within each group projection is injective and preserves validity since the deleted element cannot occur on both sides in that group. Induction from size zero gives at most $`2^d`$ pairs.

Sum over $`\binom m{k-t}`$ fillers and $B$ slots. If any slot is large at $t$ endpoints, one such filler is obtained by removing $t$ of them from $X$. Divide by $`\binom mk 2^{m-k}`$ choices of the sampled pair to get the first bound of (5). The ratio of binomial coefficients is at most $`(k/(m-k+t))^t\le7^{-t}`$.

## 5. Consequences for actual payments and width

For a nonempty sampled row write $`s_Y=1+\epsilon_Y`$ and let $`d_{X,Y}`$ be the mean over $`i\in X`$ of $`\|P^i_{X,Y}-P^0_{X,Y}\|_1/(2s_Y)`$. Off the event in (5),

```math
             d_{X,Y}\ \ge\ 1-\frac{t-1}{k}-\frac{B\theta}{s_Y}.          \qquad (6)
```

Indeed the common mass of two nonnegative payments of mass $`s_Y`$ is the sum of their slotwise minima, equal to $`s_Y`$ minus half their distance. In each slot at most $t-1$ endpoints can use more than $`\theta`$ of the center's payment. Summing gives (6). The same bound holds for the mean distance from any one endpoint to all endpoints, including itself. Also at least $`k/(t-1)`$ different slots must be large somewhere on these endpoints if $`B\theta\lt1`$ and $`t\ge2`$.

For polynomial width and $`m=\Theta(n)`$ take $`t=\lceil\log_2(Bm^2)\rceil`$. Except on a fraction at most $`m^{-2}+2^{-(m-k)}`$ of samples, (6) gives $`1-O(\log n/n)`$ of the **maximum** possible payment movement averaged over the active splits at that one row and center. The empty row accounts for the second exceptional term. Each of the changes has zero price on every moved coordinate. The required value in (3) of Components is exactly zero.

More generally, suppose for every specified change the payment difference vanishes at all these disjoint rows. This condition alone implies

```math
            B\ \ge\ (1-2^{-(m-k)})\,\binom mk/2^k=2^{\Omega(m)}.        \qquad (7)
```

If $`B\theta\ge1`$ the conclusion already holds. Otherwise some slot of the common payment exceeds $`\theta`$ on every nonempty disjoint row. Apply (5) with $t=k$. This proof uses no assumptions on how the changes are paid on the remaining rows. Even $`m=\omega(\log D)`$ splits would exceed every polynomial in $D$ **under the stated equality**. Taking $m=s$ includes the test within the family of all splits of size $s.

The same exponential obstruction appears directly on the table of the listed component boxes. By (3) their normalized residuals at nonempty prices are $`(1-I)^2+\epsilon_Y`$. They are nonnegative. Repeating the crossed-product test on each large slot of any residual factorization gives (7) with one column per $X$ and no fillers. This is a case where all the selected boxes fit and their slack costs exponentially much. It also gives a separation for the body $H$ alone by taking the boxes before translation with $`\epsilon_Y=0`$. The ordinary lift of $H$ in (1) has only $`O(D)`$ inequalities.

For the restricted edge list a table always exists on the padded pair with width at most $`b+2D+2n+1+\binom mk+2D`$. Use the given factors on all other sums, zeroing their columns on the listed groups. Use one residual slot per group with row value equal to its box slack and the same $2D$ interval slots for all groups. This applies only to the specified changes. Extending this assignment to every separated pair is a different requirement.

### Independent payment directions

On the same good samples, form the $B$ by $k$ matrix of endpoint payments at this **one row**. If $`Bk\theta\lt1`$ and $`t\ge2`$, its ordinary rank $r$ is at least $`k/(t-1)`$. Choose $r$ independent rows with maximal absolute determinant in fixed coordinates on their row span. All other rows expand in that basis with coefficients of absolute value at most one by replacement. A column having value at most $`\theta`$ on all chosen rows would have total at most $`Br\theta\lt1`$, impossible. Each chosen row is large on at most $t-1$ columns. This proves the bound. Thus the changes from the common center span dimension at least $`k/(t-1)-1`$, although every such change sums to zero at this price. For polynomial $B$ at balance this is $`\Omega(\sqrt D/\log D)`$ independent changes. This is a local rank bound. Dimensions from different samples cannot simply be added.

### How unrestricted redesign can undo these tests

Even this large movement can be reversed by **one further addition** on both sides, simultaneously for all choices of $h$, pools and cores. Let $`T\gt\mathrm{diam}_\infty R`$. Take the convex hull of all negative single unit points and a box of radius $T$ on the pairs with singles zero. It has variables $`\lambda_j\ge0`$, $`\sum_j\lambda_j\le1`$, singles $`-\lambda_j`$ and independent pairs bounded in absolute value by $`T(1-\sum_j\lambda_j)`$. Pay $`n+1+2\binom n2`$ more inequalities on each supplied side.

At primary $`-e_h`$ the only new winner is $`-e_h`$. The specified sums now become $`S-e_h`$ with $`S\in R`$ as above. Their single totals are in the single projection of $R$ because the old target bit $h$ can be changed from one to zero. Their pair totals are unchanged from $S$. For **each complete single total** in the experiment choose once an $R$ point with those singles and an old preimage. Set $`\lambda=0`$ and take the pair differences from that point in the new box. All fit by the diameter choice. The rule depends only on the displayed sum, including at coincidences of different experiments. It works even if the old negative optimizer is changed. Every listed change now fixes the entire old preimage and moves just two interval slots per changed coordinate. At any row use the positive and negative parts on the box inequalities and optimize the remaining linear form on the simplex of $`\lambda`$ values. These are exact row payments by (1) of Components. Use arbitrary preimages elsewhere.

In particular the full cost for these repaired tests is $`b+O(D)`$ positively and at most the old negative cost plus $`O(D)`$ when supplied. This is **only** for those tests, even if all anchors are used. General separated changes can move singles and the new polytope introduces its own optimizing faces. The exponential cost (7) is on the pair **before** this last addition.

## 6. What this result prices

The estimate (5) is independent of how the old lift, added lift, row factors or preimages are shared or replaced on the specified identity. A common summand introduced **before** (1) can be included in the starting pair and its budget. The order matters. After (1), the explicitly supplied lift of cost $b+2D+2n+1$ still exists. Thus (5) prices the use of slots at one row and (7) prices an additional requirement. Neither increases the unrestricted positive inequality lower bound, even conditionally on a low initial budget.

There is a small model showing why the large movements can repeat. On the displayed nonempty rows alone the added slack of endpoint $i$ in units of $M$ is exactly

```math
                   (1-[i\in Y])+(k-1)\sum_{j\in X\setminus\{i\}}[j\in Y].
```

It has a factorization with $2m$ slots, indexed by the labels and their two signs. An extra constant slot and the positive indicators suffice for centers. Put the row factors at the empty price equal to zero. On disjoint nonempty rows the endpoint payments are distinct coordinate units, even though this same small collection works for all groups. The common old slack is one more slot for the displayed columns. On the full body (1) supplies the stated ordinary lift. A count of moved slots needs an argument against this reuse.

## 7. Verification

[Exact replay](neutral.py) uses eight pool labels and three active ones for the small geometry check, independently of the asymptotic ratio. It checks 448 box corners, 57,120 payments from (4) with the old slack removed, 672 interval corners, 6,944 neutral readings and all 168 matching pairs. It counts 1,400 singleton-free rectangles on three labels with at most eight disjoint pairs per rectangle, checks 2,401 filler identities at the prescribed ratio and 9,375 slot inequalities. At $m=8192$, $n=2m$, $`B=n^3`$ it checks that $t=68$ suffices in the counting bound with mean movement above $`93\%`$ on good nonempty rows. This last check uses the bound, without enumerating the large table.

[Lean](Neutral.lean) checks the box score, oriented score, recovery of positive parts, crossed-product contradiction, retained mass bound per slot and distance identity. Reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The general geometric construction, valid-set application, averaging, rank argument and later repair are by hand.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/neutral.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Neutral.lean")
```
