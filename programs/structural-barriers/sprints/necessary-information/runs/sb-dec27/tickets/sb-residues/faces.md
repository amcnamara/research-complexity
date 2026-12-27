# Which labels can force a persistent penalty?

**Candidate theorem for arbitrary layouts.** Fix the label budget $M=2^p$. There is a threshold $T=M^{O(M)}$ for $M\ge2$, independent of the number of supplier coordinates and the entry length. Above it both optimized costs are given by the finite comparison (4) below. The comparison prices arrays **only inside groups of labels that are tight and identical on every scalable symbol type**. It permits nonlinear arrays. The remaining symbols in each coordinate number at most $R=M^{O(M)}$ even if the optimal widths diverge.

The [parent result](../sb-array/result.md#exact-comparison-at-fixed-supplier-budget) at `853ec9cb59cd920eed4b55772bd551c810bd13a5` gave qualitative periodicity of the gap and a progression of zeros. Its [array theorem](../sb-array/local.md#statement) uses all subfamilies with bounded variation in an arbitrary prescribed array. Here the active subfamilies come directly from optimal continuous covers. Their residuals can be priced **separately**, even when they share columns or require incompatible optimal rows on those columns. The proof adapts the simultaneous shifts in the parent and gives a direct onset and period. It does not presume the parent theorem.

## From a supplier partition to permitted types

A supplier partitions $[h]^t$ into at most $M$ cells using only its word. The observer receives its label, the requested coordinate and a table of arbitrary $b$-bit words. One reader sees only a fixed-length report and the coordinate, actual index there and bit number. All maps are deterministic and public. Local work is free and every legal answer must be exact. Here $t,h,b$ are positive integers and $p\ge0$ is integral.

Use the [box reduction](../sb-array/square.md#costs-and-the-box-formulation). Enlarge each cell to its product of projections. Conversely assign each word the first box covering it. Both operations preserve or decrease the costs. Duplicate boxes if needed. For each index in a coordinate, its **type** is the set of labels whose sides contain it. A list of $h$ types specifies the sides of that coordinate. A profile specifies a nonempty family $F_u$ of allowed nonempty types at each $u$. Call it admissible when every choice of one type from each family has nonempty intersection. All lists chosen from an admissible profile make a cover. Every cover yields such a profile by using its occurring types. Types in a profile need not all occur. This last convention is important when adding and removing columns.

For each label the load in a coordinate is its side size. Let $K$ be the smallest attainable maximum load. Write $q=2^b$ and $N_q(E)$ for the minimum number of words on the columns of a set family $E$ realizing every pattern on each of its sets. An empty set requires a single row. Each coordinate needs a common array on its sides. Indeed each report fixes all bit answers, and every assignment to one side can occur. Conversely any covering row can be sent by its index. The same numbers can index different arrays for different coordinates. Take the maximum of the row counts over coordinates, then the ceiling of the binary logarithm, then minimize over layouts to obtain $Q$. In particular $bK\le Q\le bK+p$, the upper bound using a label header.

If $t\ge M$, $K=h$ and $Q=bh$. Indeed if all sides were proper, one could exclude each label in its own coordinate. Henceforth take $t\lt M$.

## Continuous optimum and the active groups

For a family $F$ form the polytope

```math
x_S\ge0,\qquad \sum_{S\in F}x_S=1,\qquad
\sum_{S\ni i}x_S\le u\quad (1\le i\le M),\qquad 0\le u\le1. \qquad (1)
```

Let $\alpha(F)$ be the minimum $u$. Set

```math
\lambda=\min_{\text{admissible profiles}}\max_j\alpha(F_j).
```

This is the normalized optimum with real column masses, since coordinates can be filled independently. It lies between $1/M$ and $t/(t+1)$. For the upper bound use $t+1$ labels, omitting just one of them on each of $t+1$ equally weighted types. Any $t$ choices leave a label. Every discrete cover gives $K\ge\lambda h$ by normalization.

Use all profiles attaining $\lambda$. In each, call a coordinate **binding** when $\alpha(F)=\lambda$. For each binding $F$ use the entire optimal face of (1).

* A type is scalable if it has positive mass somewhere on that face.
* A label is tight if its mass is $\lambda$ everywhere on the face.
* Put two tight labels in the same group if they agree on membership in every scalable type. Write $\mathcal C_F$ for these groups.
* Each optimal vertex $v$ has a least positive denominator $d_v$ clearing all coordinates including $u$. Its block of $d_v$ columns realizes those masses exactly. Put $g_F=\gcd_v d_v$ on the optimal vertices.

There is at least one tight label. Otherwise averaging witnesses to slack would make all labels slack at once. The same averaging gives one point positive on every scalable type and slack on all nontight labels. Every block puts exactly $\lambda d_v$ columns on each tight label and identical columns on labels in the same group. In particular $\lambda g_F$ is integral.

## The finite comparison

The following loose explicit integers suffice.

```math
\begin{aligned}
D&=(M+2)^{M+2},\qquad E=2M+2,\qquad s=M+3,\\[0pt]
R&=(2^M+1)D+ED^2,\\[0pt]
X&=(M+2)(R+s+3),\\[0pt]
T&=R+(1+M+\tbinom M2)XD+D^2 .
\end{aligned}
\qquad (2)
```

For each binding $F$ take any base list $B$ of $r$ types of $F$ with $0\le r\le R$ and $r\equiv h\bmod g_F$. The empty list is allowed. For a group $C$, let $E_C(B)$ be the sides of its labels on the base columns. Set $w(B)$ to the maximum load among tight labels on this list, and $c(B)$ to the maximum over groups of $\lceil\log_2 N_q(E_C(B))\rceil$. Define separate minima over the indicated lists,

```math
W_F(h)=\min_B\{w(B)-\lambda r\},\qquad
Z_F(h)=\min_B\{c(B)-b\lambda r\}. \qquad (3)
```

Both minima exist, since $g_F\le D$ as shown below. For every list, $w(B)\ge\lambda r$. Otherwise mixing in a small positive amount of its normalized counts at a point slack on every nontight label would beat $\lambda$. Thus $0\le bW_F\le Z_F$.

**Theorem.** For $h\ge T$,

```math
\begin{aligned}
K(h)&=\lambda h+\min_{\mathcal F}\ \max_{j\text{ binding}} W_{F_j}(h),\\[0pt]
Q(h)&=b\lambda h+\min_{\mathcal F}\ \max_{j\text{ binding}} Z_{F_j}(h).
\end{aligned}
\qquad (4)
```

Each minimum ranges over all optimal profiles $\mathcal F$. The same profile must serve every coordinate in one layout, but the two minima can use different profiles. The apparent fractional terms cancel because $h-r$ is divisible by $g_F$. A common period of both offsets divides $\mathop{\mathrm{lcm}}\nolimits(1,\ldots,D)$. In particular $Q=bK$ on every sufficiently large multiple of this number, by the empty list. No claim that this period is minimal.

## Removing scalable blocks

A vertex of (1) has at most $M+1$ positive types. After setting the zero variables aside, only normalization, the load bounds and at most one bound on $u$ can give independent equations. The resulting square system has size at most $M+2$ with entries of absolute value at most one and integral right hand side. By determinant expansion and Cramer's rule $d_v\le D$. In particular different vertex heights, including heights across profiles, differ by at least $1/D^2$.

Rounding down the counts $hx_S$ at optimal vertices and filling the missing positions with allowed types gives $K\le\lambda h+M+1$. The header bound then gives $Q/b\le\lambda h+E$. Consequently in either minimizing layout the maximum width is at most $\lambda h+E$. Since $T\gt ED^2$, no profile with a strictly worse continuous optimum can support such a layout at $h\ge T$.

Consider a binding coordinate of a minimizing layout. Its normalized list, together with the actual local maximum load divided by $h$, is a point of (1). Decompose into at most $2^M+1$ vertices by convexity and Carathéodory's theorem. Multiply the coefficients by $h$ to obtain masses $a_v$ summing to $h$. We have

```math
\sum_v a_v(u_v-\lambda)\le E .
```

Thus the total mass on nonoptimal vertices is at most $ED^2$. At each optimal vertex delete $\lfloor a_v/d_v\rfloor$ copies of its whole block. These are actual columns. The subtracted counts are integral and componentwise at most the starting counts. What remains is a nonnegative integer list $B$ of length $r\le R$ in the correct residue. In particular **every nonscalable type is confined to the base**.

Each tight label has lost $d=\lambda(h-r)$ columns. These deleted columns agree within a group. Thus the original width was at least $d+w(B)$. In a common array fix the values of the $d$ common deleted columns for one group. Each of the $q^d$ fibers must itself cover every base pattern on every side in that group. Hence the original row count is at least $q^d N_q(E_C(B))$ for every $C$, giving at least $bd+c(B)$ bits. This proves both lower bounds in (4). The fibers need not be balanced.

## Adding enough optimal blocks

Take any base in (3). Choose one optimal vertex, an optimal vertex witnessing slack for each nontight label, and one witnessing a difference on a positive type for each pair of tight labels in different groups. Such choices exist because the face is the convex hull of its vertices. Include $X$ copies of each chosen block, at total length at most $(1+M+\binom M2)XD$. Fill the remaining length to $h-r$ with optimal blocks.

To justify this last step, the remaining length is a multiple of $g_F$ of size at least $D^2$. Modulo any one block length $d_v$, the other block lengths generate the subgroup of multiples of $g_F$, also by nonnegative sums because the group is finite. A shortest path from zero to the desired residue by adding lengths has fewer than $d_v$ steps, since a repeated residue can be removed. Its length sum is less than $D^2$. Complete with copies of the chosen block of length $d_v$.

In the added part, tight labels in group $C$ have identical side $A_C$ of size $d=\lambda(h-r)\ge X$. Two different groups have union of added sides of size at least $d+X$, since one gained at least $X$ columns absent from the other. Nontight labels have load at most $d-X$ on the added part, by integral slack in the chosen blocks. Their full load is thus at most $d-X+R$. The width is exactly $d+w(B)$.

In a nonbinding coordinate the rounding argument with $\alpha(F)\le\lambda-1/D^2$ gives a width at most $\lambda h-M-1$ for $h\ge T$. Even a label header fits in $b\lambda h$ bits here. It remains to realize the base cost of each binding coordinate. The following construction accounts for all its groups simultaneously.

## Lifting the separate arrays

Write $U_C$ for $A_C$ together with **all** base columns. Work in $\mathbb F_q$ and put $d'=d-s$. Sample $d'$ independent uniform rows of length $h$ and write $L$ for the linear map taking a vector of coefficients to their row combination. We need three properties.

1. On every $A_C$, the restriction of $L$ is injective. The failure probability per group is at most $q^{-s}$ by testing nonzero coefficient vectors.
2. On each nontight side $L$ is surjective. The failure probability per label is at most $q^{-s}$ by testing nonzero linear functionals, since $d-X+R\le d'-s$.
3. For any words $w_C$ on the $U_C$, one global word $w$ agrees with each $w_C$ on $U_C$ up to adding a word of the form $L(z_C)$, with possibly different coefficients for each group.

For the last property consider the map to the product of local quotient spaces

```math
\mathbb F_q^h\longrightarrow
\prod_C \mathbb F_q^{U_C}/\mathop{\mathrm{im}}\nolimits(L|_{U_C}).
```

If this fails to be onto, some nonzero linear functional on the target vanishes on the image. Its components, extended by zero, sum to zero and each is orthogonal to all sampled rows. Choose a relation with a minimum number $j\ge2$ of nonzero components. Its component vectors have rank $j-1$, since a dependence on a proper subset would give a smaller such relation by rescaling.

For a fixed set of $j$ groups the number of tuples of supported vectors summing to zero, before imposing rank or orthogonality, is $q$ to the power $`\sum_C|U_C|-|\bigcup_C U_C|`$, where the sums and unions here run over the selected groups. This follows because summation surjects onto the union. A fixed tuple of rank $j-1$ survives with probability $q^{-d'(j-1)}$. Using two different added sides to lower bound the size of the union, the resulting exponent is at most

```math
j(d+R)-(d+X)-(d-s)(j-1)
= jR+(j-1)s-X \le -M-3.
```

Summing over at most $2^M$ subsets gives failure probability at most $1/8$ for the last property. The first two together cost at most $2M2^{-s}$. A good linear map therefore exists. This sampling proves existence of a fixed public array. The protocol uses no coins.

In each group take representatives for the $q^s$ cosets of the projected shifts on $A_C$. Pair each representative with every row of a minimum base array for that group. This supplies local words on $U_C$. Pad the lists by repetition to the same number of slots, namely $q^s\max_C N_q(E_C(B))$. For each slot lift the tuple by property 3, and use all shifts $L(z)$ of its one global word as rows. The resulting count is

```math
q^{d'} q^s\max_C N_q(E_C(B))=q^d\max_C N_q(E_C(B)).
```

For a tight side, select a representative and shift fitting the added part. Subtract that shift on the base and choose a base row covering the desired difference there. Their pair occurs in some slot. The local discrepancy in property 3 is itself a shift and can be absorbed in the freely chosen global coefficient. Nontight sides are covered in each slot by property 2. Thus exactly $bd+c(B)$ bits suffice, without transmitting the group. This proves (4) by combining the lists of each coordinate of one admissible profile and padding the report as necessary.

## Proof status

[Base.lean](Base.lean) verifies `ResidueBase.strip`, the common-column fiber count with arbitrary residual rows, and `ResidueBase.short`, the mass bound given the per-vertex inequalities. Both use `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned command](eight.md#replay-and-scope) with `Base.lean`. The [parent assembly lemma](../sb-array/Glue.lean) checks the slot argument abstractly assuming lifts, representatives, local arrays and inactive coverage. Neither file verifies the geometric reduction, random map, optimality across profiles or the full theorem. These are hand deductions awaiting independent review.

## Why a single optimal vertex can mislead

Take $p=t=4$, $b=1$ and $h=2d+4$ for any $d\ge1$. Volume forces $K\ge k=d+2$, and balanced product halves attain it. Here are two partitions with exactly that width and different common prices. A change involving **two indices** removes the bit gap without changing the apparent four-column obstruction.

Split each of the last three coordinates into halves. In each of the eight resulting blocks, split the first coordinate into a left and right half as follows. Use disjoint common sets of $d$ indices on the left and on the right. From four additional indices, take a pair on the left and its complement on the right. Use all six pairs on the left across the eight blocks, with two repetitions. This partitions the cube into sixteen boxes. It takes $k+1$ bits for this partition. Fixing all left common values would leave only four rows on the four extra indices at cost $k$, impossible by the pair bound in the [restricted example](restriction.md#existence-and-the-lower-bound-on-bits). Conversely use the same $d$ bit positions for the two common sets and three more for the four exceptional indices by even parity. For other coordinates, report the corresponding half and decode by index offset, with no header.

Now designate one index in each common set. In some blocks exchange these two indices, leaving all other assignments fixed. Give the remaining $d-1$ positions in each common set shared report positions. Use three further report bits, denoting the coordinate linear forms on those bits by $a,b',c$. Give the designated indices the forms $a,b'$ respectively. Give the four extra indices the forms

```math
a+b',\quad c,\quad c+a,\quad c+b'.
```

In each block, one of the two pairs of extra indices avoids the first form. Give that pair a designated form different from the sum of its two forms. It then has three independent forms. Give the other pair the other designated form. Its three are independent as well, since one is $a+b'$, another is outside the span of $a,b'$, and the designated form is one of $a,b'$. This implements the stated swap rule. Every side is covered by the $k$-bit report.

Along the original sequence of layouts the six pair constraints share a large common set. Even a single new complementary split suffices to defeat that obstruction. It can also be repeated on arbitrarily many pairs of indices at the same width. The relevant coincidence is therefore agreement on the **whole optimal face** in a permitted profile. One limiting optimal vertex alone can hide that freedom.

Run `python3 -B switch.py`. The [replay](switch.py) checks both layouts on all 490112 supplier words counted across $1\le d\le7$, all first-side patterns and the remaining offsets. It tests the two designs and the rank argument. It does not enumerate all layouts.
