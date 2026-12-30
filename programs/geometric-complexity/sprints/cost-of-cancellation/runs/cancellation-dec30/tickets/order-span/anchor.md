# How many selectors can reuse a fixed response?

**TENSOR · signed · author deduction.** Use [the graph, prices and conventions in (3)–(4)](span.md). Here $`p\ge2`$, $`s=\lfloor p/2\rfloor`$, $`m=p-s`$. The main result concerns genuine backward coefficients of the same scalar graph at a **single price in the closure** of every tested order. There is also a tradeoff for continuation changes on passing to strictly positive weights.

## What varies at a physical gate?

Set all payload weights to zero, keeping the price $u$ of $`P(1-(\sum_i y_i-1)^2)`$ with $`P\gt0`$. Every payload wins for each single selector. For each $`i,j`$, take the two original prefix vertices just before and through $`z_j`$ at selector $i$. Vary the order. Allow every pair of actual open continuations incident at $u$ for the two vertices. At a physical gate $g$ take the two numbers

```math
 v_g=\big(\Delta(r_g-\delta_g),\,\Delta\delta_g\big),\qquad
             \Delta=\text{through minus before}.                              \qquad (7)
```

They are the two slot responses in [BRIDGE (3)](https://github.com/amcnamara/research-complexity/blob/73ab94fe21d7abd7bf255eb951a7734bb458527d/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling). Reversing the two original branches exchanges them when resolutions are transported. One can equivalently take differences of the two incoming adjoints of each maximum in the original graph, with slot order matched to (7). Both include all signed downstream uses.

* Let $`c_g`$ count selectors $i$ for which at **some fixed** $j$ this pair takes more than one value.
* Let $`k_g`$ count pairs $`(i,j)`$ exhibiting that variation even with $j$ first among the right labels, all unused left labels immediately after it and the remaining right labels last in fixed order.

A constant pair need not vanish and may depend on $`i,j`$. Variation includes changes in a continuation of the very same vertex. The second test is narrower per pair. In particular $`k_g\le q c_g`$.

**Theorem.** For every such graph,

```math
 \boxed{\displaystyle
 \sum_g c_g\ \ge\ t s q\log_3(m+1),\qquad
 \sum_g k_g\ \ge\ t q s m\log_3 2 .}                                           \qquad (8)
```

These are incidence bounds. Write $`\bar c,\bar k`$ for averages over the $G$ physical maxima, counting each label exactly once. In balanced sizes they give

```math
        G\ \ge\ C\max\left\{\frac{n^3\log n}{\bar c},
                                \frac{n^4}{\bar k}\right\} \qquad (C\gt0).
```

Thus either $`\bar c=o(t)`$ or $`\bar k=o(tq/\log n)`$ forces $`G=\omega(D\log D)`$. With unrestricted reuse the first estimate gives the counting scale and the second gives only order $D$. These are prices on **where a gate changes its response**, irrespective of its number of uses, possible scalar coefficients or graph depth.

## Secondary prices at the same face

Fix $i$. For the first bound take $J$ to be all right labels. For the second take $`J=\{j\}`$ in turn. Split the $p$ left labels into $s$ bits $`\eta_h`$ and $m$ bits $`x_a`$. Choose a new payload order on the latter and $J$, independently for each $h$. Let $`A^j_{ha}`$ indicate $`x_a`$ preceding $`z_j`$ in this order and use $`M_A`$ with these smaller dimensions.

On a bounded open positive box of $X$ with total below $`P'`$, use the following **price direction** $`w_A(X)`$, expanded into singles and pairs.

```math
 \begin{aligned}
 y_i+P'\left(1-(\textstyle\sum_h\eta_h-1)^2\right)
 &+\sum_a\sum_{j\in J}X_{aj}x_a z_j-\sum_{j\notin J}z_j\\[0pt]
 &-\sum_h\eta_h\left(\sum_a x_a\sum_{j\in J}(1-A^j_{ha})X_{aj}
                             +\sum_{j\in J}z_j(M_A X)_{hj}\right).
 \end{aligned}
```

Test the graph at $`u+\epsilon w_A(X)`$ for one sufficiently small $`\epsilon\gt0`$. Finiteness and boundedness keep all nonwinning selector counts at $u$ strictly below the optimum. Among the original winners only $i$ is now selected. Outside $J$ no right label is selected. The penalty forces exactly one $`\eta_h`$ and each edge penalizes selecting only its later end. Thus all the secondary prefixes win, with all other ties retained.

Each secondary pair at $`h,j`$ is also an **original** pair at $`i,j`$. Put $`\eta_h`$ first, take the secondary prefix through $`z_j`$, then put the remaining original labels in any order. For singleton $J$ put all remaining left labels before the remaining right labels as required for $`k_g`$. The original order need not be the same for different $h$. This step uses the common price $u$.

Take $`\epsilon`$ small enough to preserve every strict gate sign at $u$ throughout. For each $A$ restrict to a nonempty open subbox with constant ternary comparison record. This is possible by excluding proper affine gap hyperplanes after formal substitutions. Choose any interior point and, for every designated vertex, any true open continuation there as in [the endpoint calculation](span.md#what-is-available-in-an-actual-signed-graph). Its closure also contains $u$. Indeed the binary word agrees with every strict sign at $u$, so it evaluates correctly there by induction. Its formal weak inequalities and the winner inequalities hold at $u$. Segments from $u$ into the chosen open cell keep all its strict inequalities away from $u$, including uniqueness of its winner. Identical formal ties on an open cell are identities. This proves incidence, without assuming arbitrary resolutions at $u$ are valid.

## A constant response is free to delete from every crossed test

Use $`H_A,D_A`$ for the hinge and gap slopes in $X$ divided by $`\epsilon`$, and $`W_A`$ for the slope of $`w_A`$. Write $`Q_B`$ for the matrix of through-minus-before differences of $`\delta`$ for the continuations chosen at secondary array $B$, columns indexed by $`h,j`$. Put

```math
 U_A=\begin{pmatrix}H_A\\[0pt]H_A-D_A\end{pmatrix},
 \qquad V_B=\begin{pmatrix}N^\top Q_B-Q_B\\[0pt]Q_B\end{pmatrix}.
```

The two rows at a gate in $`V_B`$ are exactly (7) on the listed pairs. Since $`D_A=LW_A+NH_A`$, the [crossed identity](https://github.com/amcnamara/research-complexity/blob/73ab94fe21d7abd7bf255eb951a7734bb458527d/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) here is

```math
             V_B^\top U_A=-Q_B^\top LW_A=M_A-M_B.                            \qquad (9)
```

Indeed $`L^\top Q_B`$ is the matrix of true vertex differences. Only the $`z_j`$ charge and the products of $`z_j`$ with already present data bits contribute to their slopes, giving $`M_B-M_A`$ before negation.

A positive gap at $A$ kills the second forward row and the first backward row at $A$. A negative gap kills the first forward and second backward. A persistent tie kills both forward rows. Thus the two-slot summand of $`V_B^\top U_A`$ vanishes whenever this gate has the same ternary sign at $`A,B`$. It **also** vanishes if its two backward rows agree at $`A,B`$, by using diagonal vanishing at $A$. In particular one may erase every gate with backward rows constant across the whole test, even if its forward slopes and signs vary.

Let $l$ be the number left. Equal ternary records on these $l$ gates force $`M_A=M_B`$ by (9), hence $`A=B`$. The number of arrays is at most $`3^l`$. This deletion argument holds for **every** allowed choice at the secondary prices, even if the choices depend on the array.

1. Fix the data order at each $h$. Each $`j\in J`$ independently chooses one of the $`m+1`$ insertion positions, with ties broken by label. This gives $`(m+1)^{s q}`$ distinct arrays for the first test. Every remaining gate is charged to selector $i$ in $`c_g`$.
2. For singleton $J$, each subset of the $m$ data labels can come before $j$ at each $h$. This gives $`2^{s m}`$ arrays. Every remaining gate is charged to $`(i,j)`$ in $`k_g`$.

Sum over the chosen outer labels to get (8). No graph copy is charged for a secondary selector. These arguments use the actual scalar support along further directions of the face. A device required to implement only the order maps need not pass them.

## A single simultaneous choice and the price of changing continuations

At $u$ select one tuple of representative orders for each **distinct** original array and actual continuations for its prefix vertices. Use one continuation per vertex within that tuple. Call the resulting table a panel. Let $`v_g(A)`$ be the joint vector of (7) across all $tq$ pairs in the panel and let $`a_g`$ be its affine dimension across arrays.

If $`2^{(t-1)p}\gt4Gt(q+1)`$, one panel can have $`a_g\ge\max(c_g,k_g)`$ **simultaneously for all gates**. This size condition holds eventually at balanced sizes for any polynomial budget. To see it, take one witnessing comparison of a pair of responses per charged selector and per charged single right at each gate. The two prefixes can be assumed to have distinct left subsets. If the subsets coincide, compare both responses with one at a different allowed left subset. At least one difference survives, yielding distinct comparison arrays in the witnessed selector.

In each witness keep all other selectors and their continuations fixed between the two tests. There are at least $`2^{(t-1)p}`$ ways to tag the two arrays by those other selectors, by placing all right labels together after arbitrary left subsets. Fewer than $`2Gt(q+1)`$ arrays have been used at any step. Each used array forbids at most two tags, so choose a tag avoiding all conflicts. Complete unused entries arbitrarily. The difference for each selector witness now lives in its own selector block. For a single-right witness the other right endpoints in the same selector can also be kept fixed, since all left bits precede each of them. If a through vertex coincides with the next before vertex, use the prescribed continuation there on both tests. Only one of the two different left subsets can be full. The resulting nonzero differences are supported on separate pair blocks. These two independence arguments give the maximum, without adding their dimensions.

The dimension of a joint vector is at most the sum of the dimensions of its two projections to individual slots. Therefore charging just the larger of the two affine dimensions at each gate loses at most a factor two. A bound of $K$ distinct joint vectors gives dimension at most $`K-1`$. The existence of this panel need not control the minimum dimension over panels at $u$.

For the very same orders choose **any** panel of true continuations at positive original prices as in (4) of [the span argument](span.md), using the same prefixes. Denote its vectors by $`v_g^+(A)`$. If $`a_g^+`$ and $`e_g`$ are the affine dimensions of $`v_g^+`$ and $`v_g-v_g^+`$ respectively, then

```math
 \sum_g(a_g^++e_g)\ \ge\ \sum_g a_g\ \ge\space
       \max\{t s q\log_3(m+1),\ t q s m\log_3 2\}.                           \qquad (10)
```

This follows by adding differences at a reference order. The change of continuations is invisible in raw gradient space. In fact the difference $`Z_A`$ of the two matrices of $`\Delta\delta`$ satisfies $`L^\top Z_A=0`$, while its two-slot change is $`((N^\top-I)Z_A,Z_A)`$ stacked vertically. Thus a small positive-price dimension can coexist with (10) only by changing responses in this kernel. If endpoint coefficients depend only on the winning vertex, the change vanishes. The [controls](controls.md) test why this condition needs proof.
