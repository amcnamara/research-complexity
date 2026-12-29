# One instance fixed before the characters

**Main obstruction.** The [one-row bound](cut.md) for the systematic trial has a stronger variant. Fix one physical matrix, the order, all base and mixing maps, all auxiliary lists and label maps, the receiving name and its label **before** choosing the linear code. For any lossless linear assignment of symbols to centers in the following model, one center has a joint reply costing $`n^{1-o(1)}`$ gates. Across centers there are at least $`n^{4/3-o(1)}`$ gate and center incidences for this one receiving row. We will specify exactly how a physical gate can count for multiple centers.

## Scope

Use [the same dimensions and trial convention](matrix.md#dimensions-and-code), now with $p$ centers, $p$ fine versions each, $`s=n^{1/3+o(1)}`$, $`S=s^2`$, $`s\le p=s n^{o(1)}`$. Codes need not be systematic, sparse, or the same across groups. Fix a receiving center. In the incoming group just after $r$ allow up to $p$ linear observations per sender center, including all its versions together. The group of length $S$ just after $r+8S$ is the target group. On it let $R$ be the receiving center's bank of linear observations, of rank at most $p$. Denote the requested $`m_j\le p`$ linear answers of sending center $j$ by the rows of $`B_j`$. Require
```math
              \mathrm{rank}\begin{bmatrix} R\\[0pt] B_1\\[0pt]\vdots\\[0pt] B_{p-1}\end{bmatrix}=S .
```
Recovering all $S$ coordinates on arbitrary messages requires this, even with a nonlinear decoder. Each bank can refer to base groups or to the analogous center groups. The center transformation of every sender will be the identity and the receiving transformation fixes the target group. The receiver may use all its fine versions' entrance records. The sender may use all its own records. This includes every name, the full short labels, the auxiliary and literal fields and the coded coordinates in **every** group. As in the [physical count](cut.md#physical-count), input gates can mix any of these, and preprocessing of the two centers separately can be free in a single-center circuit.

For the joint-circuit incidence statement use one fixed circuit on the raw permissions, or an equivalent circuit from earlier records with the appropriate mixed gates counted. Count all binary producers of the requested responses, even upstream computations on several centers. The rank requirement is imposed only on the **requested** responses. If answers are needed only modulo a decoder or the code is allowed to depend on the mask, that is a change of interface. See [the escapes](escapes.md).

## Rank and gates

Define
```math
 \begin{aligned}
 t&=\min\{\lfloor S/4\rfloor,\lfloor P/(1000p)\rfloor\},\\[0pt]
 d_j&=\mathrm{rank}\begin{bmatrix}R\\[0pt]B_j\end{bmatrix}-\mathrm{rank}(R),
 &h_j&=\min(s,d_j).
 \end{aligned}
```
Then $`t=n^{2/3+o(1)}`$ and $`t/p\to\infty`$. For every sender $j$ the family below contains a subfamily where $`h_j`$ actual response positions are $Ax$ for an arbitrary $`h_j`$ by $t-p$ array and independent request $x$ of length $t-p$. The name, receiving label, indices and coding stay fixed. This forces $`h_j(t-p)`$ mixed binary gates by [the cut argument](cut.md#physical-count). As $`\sum_j d_j\ge S-\mathrm{rank}(R)`$ and $`h_j\ge s d_j/p`$, we obtain

```math
 \begin{aligned}
 \max_j h_j(t-p)&\ge (t-p)s(S-p)/p^2=n^{1-o(1)},\\[0pt]
 \sum_j h_j(t-p)&\ge (t-p)s(S-p)/p=n^{4/3-o(1)}.                      \qquad (3)
 \end{aligned}
```

For the second line, in the $j$-th restriction charge to $j$ a gate in the cone of its answers that mixes the two inputs and has a pure array input in that restriction. The restriction can differ for each sender. The gates are in a **single fixed wiring**. Each charged gate supplies at most one array wire for $j$. If a physical gate is so charged for at most $`\Delta`$ centers, (3) gives a gate lower bound of $`(t-p)s(S-p)/(p\Delta)`$. In particular separate modules, or even $`\Delta\le n^{1/3-\epsilon}`$ for fixed $`\epsilon\gt 0`$, cannot have total cost $`Ss\,n^{o(1)}2^{O(g)}`$ uniformly in $g$. Use $`g\to\infty`$ with $`g=o(\log n)`$, or a sufficiently small fixed positive multiple of $`\log_2 n`$ depending on the proposed constants. At the proposed total cost in the former range, charged gates must average at least $`n^{1/3-o(1)}`$ centers per physical gate. A gate in all the output cones merely through a shared guard may fail the mixed-input test and give no such saving.

## Variable directions with fixed physical columns

This is a modification of [the two-center realization](matrix.md#fixed-permissions). Every variable binary coefficient below is represented by **two alternative fixed columns**, with exactly one enabled. Let $U,V$ have $t$ coordinates and $O$ all $S$ target positions. Put the $U$ pivots in the last $t$ even positions before $X$ at $r$, the $V$ coordinates on fixed even offsets in $(16s,S]$, and $`G_0`$ at $r+1$. This time the $V$ offsets need no code restriction. All sending centers use the identity. Only the receiving center swaps $U$ and $V$. Keep the fine lower triangular maps and the labels from [the prefix check](matrix.md#goodness-at-every-prefix).

Use independently selectable matrices of the displayed shapes and a vector $y$ of length $t$.
```math
 \Pi:t\times p,\quad H:p\times t,\quad D:s\times t,\quad
 \Omega:S\times s .
```
Here $H$ denotes a coefficient matrix, separate from the label maps. On zero internal right sides the equations of this fixed bottom system are
```math
                 V=U+(I+\Pi H)y X,\qquad O=\Omega D U.            \qquad (4)
```

For specificity, a chain taking a scalar input to a sequence of targets $`L_1,\ldots,L_l`$ uses slots $`B_i,J_i`$ in decreasing $i$ order as in the earlier proof. The options at $`B_i`$ are $`B_i+B_{i+1}+\lambda_i(J_i+L_i)`$, omitting the successor at the end. Give $`J_i`$ its own forced unit. The source supplies $`B_1`$ with the intended scalar coefficient. A target may be a sum of coordinates. With all chain rows prescribed zero, their coefficients are all the scalar input, and each chosen target gets that scalar. With a fixed prescribed right side, every coefficient equals the incoming scalar plus a fixed sum of chain-row values. The $J$ coefficients cancel the temporary entries. Use one chain per input column of a matrix, with a target per output row. To pass an output to the next matrix, take its target to be the initial slot of the appropriate chain of the latter. Physically put the **receiving** chains earlier.

1. Make the chains for $`\Pi`$ writing to the $V$ coordinates, and for $`\Omega`$ writing to the $O$ coordinates.
2. Make the chains for $H$ writing to the inputs of $`\Pi`$, and for $D$ writing to the inputs of $`\Omega`$.
3. The chain from $X$ has bits $`y_i`$ and targets $`V_i`$ plus the $i$-th input slot of $H$. At each $`U_i`$ use $`U_i+V_i`$ plus the $i$-th input slot of $D$. At $X$ use $X$ plus the first slot of its chain.

This gives (4). In particular the coefficients on the $D$ side do not enter the $V$ equations. Variable contributions to $O$ from $D$ pass through **whole** columns of $`\Omega`$. Variable contributions to $V$ from the $`y_i`$ pass through **whole** columns of $`I+\Pi H`$. These two facts also hold when any earlier internal name is requested. For fixed prescribed earlier entries, the $y$ chain has coefficients $`X+\gamma_i`$ for fixed bits $`\gamma_i`$. Its variable part contributes $`(I+\Pi H)\mathrm{diag}(y)(X\mathbf 1+\gamma)`$ to $V$. Offsets introduced inside the $`\Pi,H`$ chains depend on their fixed entries but no $y$ or $D$. Similarly $O$ is a fixed offset from the $`\Omega`$ chains plus $`\Omega`$ times a vector depending on $D,U$ and the prescribed earlier entries. There is no leakage of a partially written variable direction through an earlier unit name.

## Choosing masks after the code

Fix sender $j$ with $`h_j\gt 0`$. Hold the code and maps fixed. On physical $V$ coordinates let $B$ be the restriction of its bank in the group after $r$. Include every fine symbol of that center. Its rank is at most $p$. Choose at most $p$ pivot columns spanning its column space. Let $`\Pi`$ consist of their unit positions, padded with zero columns, and choose $H$ so that $`B\Pi H=B`$. These are settings of earlier permissions. Then
```math
               B(I+\Pi H)=0.
```
Off the pivot positions $`I+\Pi H`$ retains the input coordinates unchanged. Choose a set $`I_0`$ of $t-p$ nonpivot positions and let $y$ have arbitrary bits $x$ there and zeros elsewhere.

The rank of $`B_j`$ on $`\ker R`$ is $`d_j`$, since the kernel of restriction on the span of its rows and the rows of $R$ is precisely the row space of $R$. Choose $`h_j`$ output rows independent on that kernel. Take the first $`h_j`$ columns of $`\Omega`$ in $`\ker R`$ with identity responses at those positions, and the rest zero. Let $D$ vary on its first $`h_j`$ rows and columns $`I_0`$ by an arbitrary array $A$, zero elsewhere. No changes to the fixed physical matrix, trial maps, code, list or name have been made.

At the receiving name $`e_X`$ and auxiliary zero, the current span requires $X=1,V=0$. Hence $`U=(I+\Pi H)y`$ and the selected $`h_j`$ replies on $O$ are $Ax$. The receiving label is fixed since $X=1$ and the immediate positions after $r$ vanish. The full joint correction through $r+8S$ depends on $x$ alone. The scalar answers can require distinct sending labels at this one row.

At **every** name, list, auxiliary value and label of sender $j$, $U$ is prescribed by the leading equations. All differences caused by $x$ lie in the $V$ region, invisible by the kernel choice and outside the literal window. Thus even precomputation across all the coded records of sender $j$ is independent of $x$. At the receiver it is $V$ that is prescribed, and $U$ then depends on $x$ alone. All differences caused by $A$ lie in the image of $`\Omega`$, invisible to the receiving center. The entire receiver record is independent of $A$. The presence tests are constant at fixed auxiliary and name, since the label windows miss both changing far regions at the sender and miss $O$ at the receiver. In the raw-input version every permission is a function of $A$ only, of $x$ only, or a fixed bit on this restriction. Consequently the mixed-gate count does not require a syntactic division of the wiring into senders.

## Checking the physical extension

There are $`H_0=t+st+2tp+sS`$ controllable entries, at most $5P/1000$ eventually. Use $`K=r-4H_0-2t-2`$ with the previous $`r,L_*`$, taking even chain and temporary slots, interleaving ordinary odd units and keeping the extra alignment positions. Use $`G_0+O_1`$ at the optional and compulsory positions. The suffix still provides all ordinary units after $`G_0`$ through $`L_*-1`$. Use the same terminal mark, final sign choice and bottom zeros. These give the same weights, nullities, activation bounds and strict hole as [before](matrix.md#false-count-and-strict-omission). When using a general $`\Omega`$ the optional direction need not change a selected output. The sign-flip control is the earlier systematic example. The bound on non-unit positions is now $`g+(L_*-1-K)+H_0+S+3`$. In particular $`K\ge2M/3`$, $`m-K\le P+3g`$ and the same filler bound hold. The simultaneous top fixing is independent of the later code and all switch settings.

Take $C$ to read the physical coordinates up to the old terminal change. Again specify the image of the **full** mark including its top, adjusting $C(T)$ accordingly. Now this image has its own final coordinate plus ones at **all** odd positions below $`L_*`$ except $`G_0`$, even in the output group. The reverse chain check still gives successive pivots. A variable target in an older chain clears by earlier pivots. The only other tails are in later $V$ or $O$ coordinates. At the $X$ and $V$ pivots use the earlier argument. An unselected mate can be the next independent input, with a visible temporary $J$ two positions ahead after subtraction and clearing. These statements hold also after the swap. Lower triangular fine changes preserve initial ranks.

For the mark check, a previous column may now have an output on an odd position, so it is important to use the **full leading equations**. Before the final sign choice, the first $`\rho`$ entries of the mark are matched by exactly one member of the existing span. This member is the sum of the already covered odd unit pivots other than $`G_0`$, since these literal units are available and the rank there is full. The next column can add at most a pivot at $`\rho+1`$ or a temporary even pivot at $`\rho+2`$. In the former case the new matching member, if extended to the pivot, is again just a sum of odd units. In the latter case its new coefficient must be zero because the new pivot is even and the earlier matching sum has no tail. A fresh odd position between $`\rho+3`$ and $`\rho+s`$ other than $`G_0`$ therefore distinguishes the mark whenever $`L_*`$ is still out of view. Once $`L_*`$ is visible the mark's own coordinate suffices until it is actually enabled, and all rows are in view at the final disabled fillers. The fine label injectivity and coverage proof uses only the consecutive ranks, so it holds for all settings. This verifies one common trial and matrix for the whole family.
