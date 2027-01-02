# Separating normals must use almost the entire bit dimension up to logarithms

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. This strengthens the [common encoding argument](reservoir.md). We charge only independent changes in the **values of separating inequalities on different encodings of the same input**. Even allowing a fresh affine reading of the decoded entries on every row, a polynomial separator must use at least

```math
               \Omega\!\left(\frac{N}{\log^3 k\,(\log\log k)^2}\right)
                                                                    \qquad (1)
```

dimensions for these changes. The hidden constant can depend on the polynomial. This is a restriction on the input normals obtained **after projection**. The bound is below $N$. It does not settle polynomial cost for unrestricted lifts.

## Statement

Keep the [registered parameters and all corner promises](../../../../MODEL.md#the-registered-test). Let $w=dJ$ be the width per unsigned field and $N=2dw$. Take an arbitrary real lift with $s$ inequalities, any equations, affine projection and possibly unbounded fibers. For each forbidden corner $y$ choose a valid affine reading $`H_y`$ on projected bits, nonnegative on the accepted set and strictly negative at $y$. No scale or precision restriction is imposed. Define $a$ as the ordinary rank of

```math
         \bigl(H_y(x)-H_y(x')\bigr)_{y,(x,x')},
         \qquad x,x'\text{ required encodings of the same array}.
```

**Claim.** There exist absolute $`c,\eta\gt0`$ such that for all sufficiently large $m$ and $`4m\le r`$,

```math
            a\,m^3\log^2 m \le cN
            \quad\Longrightarrow\quad s+1\ge2^{\eta m}.             \qquad (2)
```

This holds for every simultaneous choice of the readings. In particular a separator using any affine observation of rank at most $a$ satisfies the cost bound under the same budget, even if all decoded values are also supplied. A lift of a polyhedron in the observation space alone works the same way, using its valid inequalities pulled back to the bits. Set $`m=\lceil B\log k\rceil`$ for a sufficiently large constant $B$ to get (1), since $`N=\Theta(k^9)`$. Taking $m$ proportional to $r$ gives exponential cost up through rank of order $`k^6/\log^2 k`$.

The proof chooses one group of labels after seeing all the normals. It uses separate positions for each edge to enforce the carry bound, and fills the other labels with masks that leave every changing coordinate binary in the reference columns.

## Positions and exact switches

Put

```math
 \begin{aligned}
 g&=\binom{4m-1}2,\quad L=100m,\quad b=\lceil\log_2(1000(m+1)^2+1)\rceil,\\[0pt]
 t&=b+\lceil\log_2(4(g+4)L)\rceil,\quad T=2^{t-b},\\[0pt]
 W&=t+1+\lceil\log_2(2m+3)\rceil,\qquad B_0=\lfloor w/W\rfloor .
 \end{aligned}
```

Use $`B_0`$ disjoint blocks of $W$ bits at matching offsets in every field. A position is one edge in one block, including both fields there. On a position let $`P_h,Q_h`$ be the columns of **all** linear parts of $`H_y`$ at its positive and negative bit $h$. For $`b\le h\lt t`$ the two switch vectors are

```math
        E_h=P_h+Q_h,\qquad D_h=P_{h+1}+Q_h-P_h .
```

For any $`0\lt u\lt2^b`$ the following are endpoint pairs, each encoding $u$ on that position.

```math
 \begin{aligned}
 E_h &\quad(u,0),\quad (u+2^h,2^h),\\[0pt]
 D_h &\quad(2^h,2^h-u),\quad (2^{h+1},2^{h+1}-u).
 \end{aligned}
```

The second minus first observation is the designated vector **independent of** $u$. Each is a column of the rank table. For instance use the indicated edge of one pure mask with unit weight in that block, choosing $u=1$, filling every other edge of the mask with one and leaving the rest zero. These switches therefore have combined rank at most $a$.

A fixed addition of $`j2^t`$ for $`0\le j\le2m+1`$ on a reserved position is harmless. Write $`z=j\bmod2`$. Add $`(j+z)2^t`$ to the positive field and $`z2^t`$ to the negative field at **both** endpoints. There is no bit overlap. The positive addition uses only bits above $t$ and the negative field previously stopped below $t$. The reserved width suffices. This also works from the canonical encoding $(u,0)$.

## Reserve changes for all possible functionals

Run $R=8g(t-b)$ rounds. Each round uses remaining positions only. Choose a linearly independent family of switch vectors from **distinct positions**, first maximizing cardinality and then Euclidean volume. Remove just the chosen positions, at most $a$ per round. An empty family is allowed.

For every switch $v$ at any never-removed position, and **in each round**, there is an expansion $`v=\sum_j c_j v_j`$ in that round's family with $`|c_j|\le1`$. Otherwise either append $v$ to increase cardinality or replace a family member to increase volume. The distinct-position rule is preserved since the new position is unused. The volume ratio for replacement is $`|c_j|`$ by multilinearity in the span. An empty family forces $v=0$.

Some block has at most $`Ra/B_0`$ removed positions. On the $k$ labels draw just those removed edges. There is an independent set of size at least

```math
              \frac{k^2}{k+2Ra/B_0}\ \ge\ 4m-1 .
```

For the first bound, keep vertices preceding all their neighbors in a uniform random order and sum $`1/(1+\deg v)`$ by Cauchy. For the second, $`R=O(m^2\log m)`$ and $`B_0=\Omega(w/\log m)`$. Thus $`Ra/B_0=O(c k^2/m)`$ under (2), while $`k\ge12m`$. Choose the absolute constant $c$ small enough. Call this block active. Choose $4m-1$ independent labels there. Every position between them in this block is untouched.

Let $G$ be any subset of the edges between these labels. On these positions of the active block there are at most $2g(t-b)$ switch vectors. Assign four separate rounds to each such $v$, two for each sign $`\sigma=\pm1`$. In a round for $`\sigma v`$, use its expansion in the chosen family. At position $j$ start at the endpoint whose reading minus the other endpoint is $`\mathrm{sign}(c_j)v_j`$ for the coefficients of **this signed expansion**, choosing either orientation at zero. These choices depend on the vectors, and hold for all rows at once.

For any row $y$, independently moving to the cheaper endpoint when beneficial decreases the reading in that round by at least

```math
       \sum_j c_j (v_j)_y=\sigma v_y .
```

Indeed $`\max(0,\mathrm{sign}(c_j)(v_j)_y)\ge c_j(v_j)_y`$. All round discounts are nonnegative. The two rounds with the favorable sign suffice to give $`2|v_y|`$. Distinct positions allow all moves together. Put $`w_y=\sum_v|v_y|`$ over the active switches on $G$. From the fixed starting endpoints a decrease of at least $`2w_y`$ is available for every row, using only equivalent encodings. No efficient way to find the families is required for this lower bound.

## Activate a small table and fix everything else

Use $3m$ of the independent labels as variables, partitioned into $m$ pairs and $m$ neutrals. The rest of the independent labels are a marker $p$ and a helper set $I$ of size $m-2$. Take $G$ to consist of the variable-variable edges and the edges from a variable to $`I\cup\{p\}`$. The pairs **within** $`I\cup\{p\}`$ will have fixed multiplicity and are excluded from $G$. Choose $r-m$ further labels $P$ outside the independent set.

For each cut take $S$ consisting of $p$ and one member of each variable pair. First construct a common positive background $C$ tight on every such cut. Call the $k-2m-1$ labels outside the pairs and marker fillers. Split them into at most 12 groups of size at most $`\lfloor(r-3)/2\rfloor`$, possible for all sufficiently large $r$.

* For each one or two filler groups include the marker and the groups, completing to size $r$ with fillers.
* For each paired label and each group include that label, the marker and the group, and complete by fillers.
* For each two paired labels include them and complete the pair of one if needed, without the marker. Complete by fillers.

The sum of these clique vectors covers every edge. Each clique has one or two hits. Thus $`1\le C_e\le1000(m+1)^2\lt 2^b`$. In every block use $`u=C_e`$, with the previously chosen starting endpoints and canonical encodings elsewhere. All unused higher bits outside the blocks are zero.

For each $m$-subset $A$ of the $3m$ variables define $`U_A`$ as a sum of $2m+1$ actual $r$-cliques,

```math
       P\cup A,\qquad P\cup I\cup\{p,i\}
                         \quad(i\text{ a variable outside }A).
```

The latter masks always hit once or twice. The unnormalized loss of $`U_A`$ therefore equals $(j-1)(j-2)/2$ for $`j=|A\cap S|`$. Each variable occurs exactly once. All pair entries off $G$ are independent of $A$, including those from the variables to $P$. On $G$ the entries are binary. They are the pair products of membership bits on variable edges and the complementary individual bits on the others.

Fix the required reference columns $`z_A`$ by adding $`2^t U_A`$ in the active block. On $G$ this uses the top digit directly. Elsewhere use the fixed-addition encoding above, keeping every reserved change available. These are true required corners from one common family before selecting a cut. Choose $`A_0`$ to contain one full variable pair and $m-2$ neutral variables. It is tight on all rows.

## Use one forbidden corner per row

For each $S$ choose a maximum-volume basis among the augmented vectors $`(1,U_A|_G)`$ for $A$ with one or two hits. Let $D$ be a disjoint $m$-subset of the variables. Swap two of its labels $f,h$ for distinct variable labels $u,v$ in $S$, using subscripts for the applied swaps. Write

```math
        \Delta=U_D-U_{D_1}-U_{D_2}+U_{D_{12}}
               =e_{uv}+e_{fh}-e_{uh}-e_{vf}.
```

All the compensation terms are affine in the individual bits and cancel. Add $`D_1,D_2,D_{12}`$ and a one-hit mask containing $f,h$ to the basis list, obtaining a list of length $`q\le g+5`$ of tight masks, with repetitions allowed.

In the active block add to the background, in units of bit $b$,

```math
         Y=(T-qL)U_{A_0}+L\sum_{A\ \mathrm{in\ list}}U_A-\Delta .
```

Off $G$ this is the same fixed contribution as in every reference column. On $G$ the entries are between zero and $T+1$, since the extra masks cover the positive edges of the trade. Encode them in the positive field in bits $b$ through $t$. This gives a forbidden corner $y$ of loss exactly minus one in the active units, since $`\Delta`$ has loss one and every background term is tight. Replacing the minus trade by zero gives a genuine tie. Adding the trade instead gives a genuine mixture since the list pays for subtracting both single swaps. The lower bound uses only the tie and the negative side.

Read $`H_y`$ on $`z_A`$ as $`s_A\ge0`$. These readings are an affine function of $`U_A|_G`$ with linear part $F$ from the active positive top bits. The starting corner $`z_{A_0}`$ is still required after every reserved change, so $`s_{A_0}\ge2w_y`$. The [digit error estimate](reservoir.md#exact-changes-in-a-block) applies even with a top digit present, since that digit has zero error. Strict violation at $y$ gives

```math
 \begin{aligned}
 0&\gt\frac{(T-qL)s_{A_0}+L\sum_{A\ \mathrm{in\ list}}s_A-F(\Delta)}{T}
       +\xi,\qquad |\xi|\le w_y,\\[0pt]
 (T/2-qL)s_{A_0}+L\sum_{A\ \mathrm{in\ list}}s_A&\lt F(\Delta).
 \end{aligned}
```

Normalize by the largest reading on disjoint and tight columns. It is positive because $`F(\Delta)`$ is positive and is the corresponding four-term difference. Now $`F(\Delta)\le2`$ and $`T/2-qL\ge L`$. The sum of listed readings is below $2/L$. Every tight augmented column has expansion coefficients of magnitude at most one in the chosen basis. Thus every tight reading is below $2/L$. Neighboring disjoint masks differ by at most $12/L$ in reading, by the [three-swap argument](reservoir.md#force-a-table-from-one-background). It applies because the extra coordinates are affine in membership bits. The largest disjoint reading is one, so the smallest is at least $1-12m/L$.

Use the [common lifted columns and fixed-cardinality restriction](reservoir.md#price-of-the-common-columns) with $m$ in place of $r$. The marker never contributes to the hit of the variable mask. Half the disjoint mean minus the one-hit mean is bounded below by a positive constant. Farkas gives at most $s+1$ nonnegative products on those same columns, each contributing at most $`2^{-\Omega(m)}`$ by [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10). This proves (2).

## Verification and remaining operation

[Slots.lean](Slots.lean) verifies the fixed addition identity, the oriented coefficient inequality, marker tightness and the anchor inequality. Axioms are `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned command](caps.md#verification-and-comparison) with `Slots.lean`. Run `python3 -B slots.py` for [7,920 compensated readings, 9,072 endpoint checks with fixed additions, 1,452 distinct-position discount checks and 15 budgets](slots.py). The first finite test detected the multiplicity among helpers, accounted for here as fixed entries. Selection, the global realization, asymptotics and the external table inequality remain hand or external steps. Priority and independent verification are open.

The obstruction is to collecting all necessary separating readings from a space with too few independent responses to equivalent encodings. A lift with many coupled auxiliary variables can generate a space of rank up to $N$ even at polynomial cost. No argument here turns high response rank into superpolynomial cost. The construction retains every cancellation, zero, the exact negative threshold, all genuine mixtures and full freedom in the gap.
