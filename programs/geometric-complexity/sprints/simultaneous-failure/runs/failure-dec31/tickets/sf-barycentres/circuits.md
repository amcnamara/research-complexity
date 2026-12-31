# Fresh positive supports versus changes on previously used rows

**[Recourse](../../../../../../OBLIGATIONS.md) · Author hand proof · Open.** There is a test using nonnegativity of the actual mixtures. If no large set of fresh rows is needed in a positive dependence, then at one winning translation *many different previously selected rows must change independently*. This conclusion holds for every choice of representatives, even chosen anew at each price. Successive fresh supports are disjoint. Successive forced changes on the old rows need not be.

## Statement

Fix the two entire real lifts in the [sprint](../../../../SPRINT.md) before all prices. They cost $a$ for $Q$ and $b$ for $`R=C_n+Q`$, with arbitrary sharing, affine output, free equations and potentially unbounded fibers. Here $`C_n`$ is the hull of binary singles and distinct pair products in dimension $`D=n(n+1)/2`$. Write $P$ for the positive lift, $s$ for its $b$ slacks and $`L=\mathrm{span}(P-P)`$. Write $S$ and $`\pi`$ for the linear parts on $L$ of the slacks and output.

Take **any** set $X$ of previously used physical positive rows. Put
```math
 L_X=L\cap\ker S_X,\quad K_X=L_X\cap\ker\pi,\quad V_X=\pi(L_X).
```
A positive circuit here is a nonzero vector $`u\ge0`$ of inclusion-minimal support satisfying $`u^\top S|_{K_X}=0`$. A circuit meeting $X$ is a singleton. For a circuit off $X$ the number of fresh rows is its entire support size. Such a circuit need only kill hidden directions that preserve the old rows.

Use the [section theorem](../sf-mix/sections.md#statement) at `32031b539b642659cafae8f62733140832c07f40` with the [independent review](../sf-check-02/review.md) at `cbace610a96ab0541b913f7124be3f049eaa2d85`. Assume
```math
               \dim V_X\ge 2^{29}(n+1)(k+1)^7,\quad k\ge1.              \qquad (1)
```
Choose its one table of genuine target mixtures $`c_\star,c_B`$ for $`B\subseteq[k]`$ in $`c_\star+V_X`$. For each nonempty $`A\subseteq[k]`$ there is an affine score $`w_A`$ with maximum zero on $`C_n`$. With one positive scale $`\lambda`$, the losses satisfy
```math
 -w_A(c_B)/\lambda=(1-|A\cap B|)^2+\delta_A,\quad\space
 -w_A(c_\star)/\lambda=\delta_A,\quad 0\le\delta_A\le1/4.               \qquad (2)
```

At each price choose any one $`q_A\in Q`$ maximizing the linear part of $`w_A`$, and **any** preimages $`y_{AB},y_{A\star}`$ in $P$ over $`q_A+c_B,q_A+c_\star`$. Keep the targets fixed. Allow a different choice even at equal outputs. Let $`T_A`$ have columns $`y_{AB}-y_{A\star}`$ and set
```math
                 r=\max_A\mathrm{rank}(S_X T_A).
```
The rank is taken within a single price and translation. Fix any optimal nonnegative slack multipliers for each score on $P$. They yield its support loss on *all* points of $P$ by linear programming duality at an attained finite maximum. Exact additivity at $`q_A`$ gives the losses in (2). Split each multiplier into a nonnegative sum of positive circuits for $`K_X`$. Such splits exist, as shown below. Let $`\ell`$ be the largest number of fresh rows in any circuit used. The splits may depend on the preimages.

Define $`d=(r+1)\ell`$ and $`M=(k+1)^2`$. Then
```math
 2^{k/16}\ \le\ 1+(b+1)^d\big(1+4b(d+1)M\big)^{d+1}.                 \qquad (3)
```
In particular $`(1+(r+1)\ell)\log_2(2bk)=\Omega(k)`$, since $`r,\ell\le b`$. A large $r$ forces at least $r$ **distinct** old physical rows with independent changes over the same set of columns. No independence between translations is used.

A circuit of $`\ell\gt0`$ fresh slots costs those $`\ell`$ distinct rows while freezing its entire support reduces $`\dim V_X`$ by at most one. Thus on repeated application the fresh costs really do add. Changes on old rows carry no additional physical cost.

## Why a short dependence can be combined with other payments

All arguments are on finite-dimensional spaces. The multiplier for a price annihilates $`S(\ker \pi\cap L)`$, hence is in the stated nonnegative cone. Any element of such a cone splits into at most its support size in minimal positive dependences. Indeed take a minimal nonzero supported dependence inside its support and subtract a positive multiple up to the first vanishing coordinate. The remainder stays in the cone with smaller support.

On a minimal support $I$ the space of real dependences has dimension one. If it contained a second independent vector, vary the strictly positive entries along that vector in a sign reaching a first zero. This gives a smaller nonzero nonnegative dependence. Therefore $`S_I K_X`$ has dimension $`|I|-1`$. By taking the image of $`S_I`$ on $`L_X`$ modulo that on $`K_X`$,
```math
 \dim V_X-\dim V_{X\cup I}
 =\dim(S_I L_X)-\dim(S_I K_X)\le1.                                   \qquad (4)
```
For the equality, the map from $`V_X`$ sending an output to any lifted reading in this quotient is well defined and onto and has kernel $`V_{X\cup I}`$.

Fix any linear table $T$ of directions in $`L_X`$ projecting to $`c_B-c_\star`$, chosen once across prices. Existence is exactly the definition of $`V_X`$. This table is signed. It makes no assertion about the feasibility of changes at a particular preimage. For a given $A$ set $`H=T_A-T`$ and write $`u_1,\ldots,u_g`$ for its circuit terms, absorbing positive coefficients into the terms. We may take $`g\le b`$. If an arbitrary split has more terms, restrict to at most $b$ from the same list by removing linear dependences among its vectors with positive coefficients until the remaining vectors are independent. This cannot increase $`\ell`$.

The row vectors $`u_i^\top S H`$ sum to zero since $`\pi H=0`$. They all belong to the row span of $`S_X T_A`$. Indeed, for any column combination killed by $`S_X T_A`$, its image under $H$ lies in $`K_X`$. Each circuit kills that image. The dimension is thus at most $r$, even when the *rest* of the change has very large rank.

Split the all-ones vector in $`\mathbb R^g`$ into minimal nonnegative dependences of these $g$ row vectors. The same support argument gives at most $g$ groups, each involving at most $`r+1`$ terms. In a group with weights $`\theta_i`$ let $`u=\sum_i\theta_i u_i`$. We have $`u^\top SH=0`$. This is a separate cancellation per group on **every** mixture column. Different groups may use fractions of the same circuit. They are only used in this proof of (3), never counted as different physical rows.

The normalized payment of this group at $B$ is
```math
 f(B)=u^\top s(y_{AB})/\lambda
     =u^\top s(y_{A\star})/\lambda+u^\top S T[B]/\lambda,               \qquad (5)
```
where $`T[B]`$ is column $B$ of the common table. Actual nonnegativity of every summand on the left gives $`0\le f(B)\le M`$ by (2). The right side puts $f$ in the span of the constant and at most $d$ **fixed** row functions of $`ST`$, since rows of $X$ are zero there. The choice of space may vary by group, price, translation and preimages. There are at most $`(b+1)^d`$ possible spaces using lists with a dummy index. This argument keeps all columns of each chosen mixture table, including the columns used to test a competing group's choice.

## Turning these spaces into an exact shifted rank test

In one space of dimension $`j\le d+1`$, take $j$ evaluation coordinates of maximum absolute determinant in any basis. Their determinant is nonzero because the functions are on a finite set. Every other evaluation is a linear combination of these with coefficients of magnitude at most one by row replacement in the determinant.

On the $j$ chosen coordinates use the grid on $`[0,M]`$ of spacing $`1/(4b(d+1))`$. Any payment vector there is a convex combination of corners of its containing grid cell, by multiplying the one-coordinate interpolation weights. Extend each corner by the linear evaluation rule. The change at any coordinate is at most $`j/(4b(d+1))\le 1/(4b)`$. Retain only extensions with minimum at least $`-1/(4b)`$ and add the constant $`1/(4b)`$ to each. These are nonnegative functions. Every $`f+1/(4b)`$ is an **exact** convex combination of functions on this list. The list length is at most $`(1+4b(d+1)M)^{d+1}`$.

Sum the groups in each price. The shifts added to any row total at most $`1/4`$. Together with $`\delta_A`$ this still leaves room to fill the shift to one by a single constant-column factor. Use the same factor for the missing empty row, which is constant two. We have bounded the nonnegative rank of the table with entries $`(1-|A\cap B|)^2+1`$ by the right side of (3). Its lower bound $`2^{k/16}`$ is the [reviewed shifted unique-disjointness input](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e`, from [Braun and Pokutta, Theorem 4.4, revision 5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). This proves (3).

## Physical cost on one sequence

For example fix $`k=\lfloor c n^{1/7}\rfloor`$ with a sufficiently small absolute $`c\gt0`$, so dimension $`D/2`$ suffices in (1). Fix any integer threshold $`h\ge1`$. Start with $X$ empty. Whenever a selected circuit has at least $h$ fresh rows, include that support in $X$. Up to $`\lfloor D/2\rfloor`$ such steps, (4) ensures eligibility. The sets added are disjoint by definition of a circuit. Consequently either
```math
 b\ge h\lfloor D/2\rfloor\space
 \quad\text{or at some earlier stage}\quad\space
 (1+(r+1)(h-1))\log_2(2bk)=\Omega(k).                                  \qquad (6)
```
In the second case all selected circuits at that stage were shorter than $h$ in fresh rows. The rank refers to the actual mixtures at that stage, using only previously charged rows. Even if all lifts of those outputs are reselected, (3) holds. For $`b\le n^3`$ and $`h=\lfloor n^{1/14}\rfloor`$, the second case forces $`\Omega(n^{1/14}/\log n)`$ independent old-row changes at one price. The first case alone would exceed the [reviewed physical benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). At $h$ of order $n$ it would give the cubic target, but at that threshold (3) does not even rule out rank zero. There is no unconditional improvement of the physical benchmark here.

This is a test on the same pair of entire lifts. The section theorem also applies on the free payload cube of a fixed matching terminal face, after retaining one selector and projecting to the remaining bits. There one uses the inherited lifted face, the smaller cube dimension and the same physical row indices. Such a section can depend on the face. It cannot serve as a common preimage table before branching. The proof above uses only one section at a time and assumes no such transfer. For the [branching obstruction](directions.md) at `439aeace4d577706d65e561d24eeba784484f50d` see also [PARTITION's subsequent reference bound](../sf-residual/reference.md) at `647679395e3a06f53597b9b57ec2cfb7db8360ec`, which uses the same matching rank increment with a further information argument.

Under ordinary padding the new total is at most $`a+2b\le2(a+b)`$. Disjoint fresh charges on the new positive lift are bounded by this new total. For arbitrary replacement take its entire new lists, choose $X$ there and apply (1)–(6) afresh. No changes of an old coordinate are charged to a new one. The physical gap is to prevent early termination with variation concentrated on old rows, or to force enough long fresh supports by an independent argument. This proof has no independent verdict or priority claim.
