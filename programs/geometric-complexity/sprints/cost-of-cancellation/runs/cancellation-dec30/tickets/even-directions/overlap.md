# Overlapping families force a linear deficit on a single shared cut

**Author theorem.** This strengthens the [fourteen-label example](alignment.md) using a different set of shifts. It works with **every** repetition count and even with a different low-rank error on each ordered pair. We give constants to make the dependence on the number of copies explicit.

## The labels and the permitted terms

Let $h=17$, $`k\ge1`$, $`E=\mathbb R^h\otimes\mathbb R^k`$ and $`n_* = h k`$. Write $`s=n_*/2`$. Let $P$ cyclically shift the first index by one. Suppress the identity on the copy factor throughout. The eleven indices are $`0,\ldots,7,a,b,c`$. Set

```math
 \begin{aligned}
 M_0&=I,\quad M_1=-P,\\[0pt]
 M_i&=P^i J_i \quad(2\le i\le4),\qquad
 M_i=-P^i J_i \quad(5\le i\le7),\\[0pt]
 M_a&=P^{13},\quad M_b=P^{14},\quad M_c=P^{15},
 \end{aligned}                                                       \qquad (15)
```

where $`J_i`$ negates just residue coordinates $0,i$. For even-weight binary words $x$ of length eleven let $`M(x)=\sum_i x_i M_i`$. In one fixed orientation of bit $i$ allow at most $s+e$ real slots, where $`e\ge0`$. Allow as many again in the opposite orientation. Equivalently, for all even words $x,y$ require

```math
 M(x)-M(y)=\sum_{i:x_i\ne y_i} V_i(y)^\top U_i(x)+E_{xy},
             \qquad \mathrm{rank}(E_{xy})\le e.                     \qquad (16)
```

Here $`U_i(x)`$ and $`V_i(y)`$ have at most $s+e$ rows for the indicated orientation. Each is an arbitrary function of its own word. Rows of a shorter list can be padded with zeros. Then

```math
                           \boxed{e\ge 10^{-12} n_* .}              \qquad (17)
```

Only pairs differing in **two** positions are used. The error in (16) may be adversarial and need not have any consistency across pairs. This is a rank tolerance, with no metric approximation claim. We may assume $k$ even by taking two diagonal copies of every map and error, doubling all budgets and dimensions, and permuting tensor coordinates. Inequality (17) scales back exactly.

## A fixed finite matrix calculation

For $i=2,3,4$ and $j=5,6,7$ define on the residue factor

```math
 C_i=(P+M_i)^{-1}(I-M_i),\qquad D_j=(I-M_j)^{-1}(P+M_j).
```

The words through length three in the nine $`D_j C_i`$, including the identity, span the full $17$ by $17$ real matrix algebra. The same holds with $`C_i D_j`$. This is the only finite computation used as a premise. [Exact certificate](residues.py) checks both assertions over the field of order $101$.

For reproducibility, construct the columns in (15) as shifted coordinate vectors with the displayed signs. Solve the two systems for each of the three respective indices by row reduction, checking each product with its denominator. All pivots are units modulo $101$, so the rational solutions exist and reduce to these solutions. Start with the vectorized identity as a basis. At the next step left-multiply every newly retained matrix by each generator and retain the independent products by row elimination. After each step this spans the words through the given length, since images of discarded vectors lie in the span of the corresponding images of retained vectors. For both orders the successive dimensions are

```math
                       1,\quad 10,\quad 91,\quad 289.
```

A full minor nonzero modulo $101$ remains nonzero over the rationals after clearing denominators prime to $101$. No genericity or numerical conditioning is involved.

## What a common center determines

Use the loss $`\lambda(T;A,B)=\dim(TA+B)-\dim B`$ and subspace distance $`\Delta(A,B)=\dim A+\dim B-2\dim(A\cap B)`$ from [the alignment argument](alignment.md). Sums and compositions of maps cost at most the sums of the relevant losses. Replacing either subspace costs at most its distance to the replacement, by passing through the intersection. For example, restricting a domain costs at most the discarded codimension on extending back, and enlarging the space being quotiented out can only help. The triangle inequality for $`\Delta`$ follows by summing the two directed codimensions.

Take an odd word $z$ supported on $a,b,c$. Write $`x_i=z\oplus {\bf e}_i`$ and $`L_i=(-1)^{z_i} M_i`$. On this family of even neighbors the desired differences are $`L_i-L_j`$. Let

```math
 X_i=\ker U_i(x_i),\qquad Y_i=\mathrm{im}\,V_i(x_i)^\top .
```

At $`(x_i,x_j)`$ only the two indicated bits can contribute, so

```math
 \dim X_i\ge s-e,\qquad \dim Y_i\le s+e,\qquad
              \lambda(L_i-L_j;X_i,Y_j)\le e.                        \qquad (18)
```

We show that for this center there is a single $`W_z\subseteq\mathbb R^k`$ such that $`Z_z=\mathbb R^{17}\otimes W_z`$ satisfies

```math
       \Delta(X_i,Z_z),\ \Delta(Y_i,Z_z)\le A,\qquad
       |\dim Z_z-s|\le A,\qquad A=50000000e.                       \qquad (19)
```

Put $`U=X_0`$ and $`V=X_1`$. Then $`s-e\le\dim U,\dim V\le s+2e`$ by (18) and invertibility of $I+P$. At every $`L=L_j`$ the two anchor images lie in the same $`Y_j`$ up to rank $e$ each. Thus

```math
                 \dim((I-L)U+(P+L)V)\le s+3e.
```

This gives $`\lambda(C_i;U,V),\lambda(D_j;V,U)\le4e`$, since the first eight bits of $z$ are zero. Every word of length at most three in $`D_j C_i`$ has loss at most $24e$ on $U$. By the finite calculation, every residue matrix has loss at most $`289\cdot24e=6936e`$ on $U$, and likewise on $V$ using the other order.

Apply the finite orbit argument in [the proof of (11)](alignment.md#a-multiple-of-the-odd-dimension) to all signed residue permutations. The two subspaces are within distance $13872e$ of invariant spaces $U',V'$, respectively. Each invariant space is a tensor product of the full residue space with some copy subspace, by projection with individual sign flips followed by permutation. Replacing $U,V$ in the $`C_2`$ test costs at most $28000e$, hence $`\lambda(C_2;U',V')\le28004e`$. Since $`C_2\ne0`$, on these tensor products

```math
 \lambda(I;U',V')=\frac{17}{\mathrm{rank}_{17}(C_2)}
                       \lambda(C_2;U',V')\le17\cdot28004e.
```

Here $`\mathrm{rank}_{17}`$ denotes rank on the residue factor over the reals. The two dimensions differ by at most $28003e$. Therefore $`\Delta(U',V')\le 2\cdot17\cdot28004e+28003e\lt10^6e`$ when $`e\gt0`$, with zero distance when $e=0$. Take $`Z_z=U'`$. Both $U,V$ are within $`2\cdot10^6e`$ of $`Z_z`$, and $`|\dim Z_z-s|\le14002e`$.

For each $j$ use the sum of $`(I-L_j)`$ and $`(P+L_j)`$ on $`Z_z`$ in (18). Since $`(I+P)Z_z=Z_z`$, the loss from $`Z_z`$ to $`Y_j`$ is at most $`5\cdot10^6 e`$. The dimension bounds give $`\Delta(Z_z,Y_j)\le11\cdot10^6e`$. Now subtract the two anchor tests $`(L_i-I)`$ and $`(L_i+P)`$ on $`X_i`$. Their losses to $`Z_z`$ total at most $`23\cdot10^6e`$. Because $I+P$ is invertible and preserves $`Z_z`$, this also bounds $`\lambda(I;X_i,Z_z)`$. Combining with $`\dim X_i\ge s-e`$ proves (19).

## One physical orientation on four transitions

Write just the three final bits, taking all other bits zero. Use the row words $`x_0=000`$, $`x_1=011`$ and column words $`y_0=110`$, $`y_1=101`$. Each transition $`x_i\to y_j`$ uses bit $a$ in the **same** orientation and exactly one other bit. Denote its matrix difference on the first factor by $`B_{ji}`$. Form the two by two block matrix

```math
 T_{ji}=V_a(y_j)^\top U_a(x_i),\qquad
                \mathrm{rank}(T)\le s+e.                            \qquad (20)
```

The inequality is for the entire matrix because the four products factor through the same slots. Define the four centers $`p_i=x_i\oplus {\bf e}_a`$, $`t_j=y_j\oplus {\bf e}_a`$. Applying (19) at $`p_i`$ and at $`t_j`$ gives

```math
 \mathrm{rank}(T_{ji}|_{Z_{p_i}})\le A,\qquad
 \mathrm{rank}\left((T_{ji}-B_{ji}\otimes I_k)|_{Z_{t_j}}\right)
                                                    \le A+e.         \qquad (21)
```

The first inequality uses the kernel at bit $a$ of $`x_i`$. For the second, $`x_i`$ is the neighbor of $`t_j`$ at the **other** changed bit. Its kernel for that bit annihilates the other product. The error in (16) contributes at most $e$ more. This is where the same row directions across several centers enter the proof.

All $`B_{ji}`$ are nonzero. On $`Z_{p_i}\cap Z_{t_j}`$ their repeated action has rank $`\mathrm{rank}(B_{ji})\dim(W_{p_i}\cap W_{t_j})`$. Hence

```math
                 \dim(W_{p_i}\cap W_{t_j})\le 2A+e.
```

Replace each copy subspace by one of dimension $k/2$ by extension or restriction, costing distance at most $A/17$ each. The pairwise intersection bounds across the two sides become at most $4A$. Keep the two resulting source spaces $`F_i`$. For each column space keep a subspace of codimension at most $4A$ in it disjoint from both $`F_i`$, and extend this to a common complement $`G_j`$ of both. To see existence, while building the kept subspace avoid the union of its sums with $`F_0,F_1`$. In the column space both forbidden spaces are proper until reaching dimension $k/2$ minus the larger intersection dimension. In the ambient copy space they remain proper until reaching $k/2$. Two proper real subspaces cannot cover a space. Changing the column space this way costs at most $8A$ more in distance. The replacements enlarged to $E$ thus cost at most $137A$ each relative to the original spaces in (19).

Let $`\Pi_{ji}`$ project onto $`G_j`$ along $`F_i`$. By (21), on the two complementary enlarged spaces the difference between $`T_{ji}`$ and $`B_{ji}\otimes\Pi_{ji}`$ has ranks at most $138A$ and $138A+e$. Thus the entire block matrix satisfies

```math
           \mathrm{rank}\big((B_{ji}\otimes\Pi_{ji})_{j,i}\big)
                        \le s+e+1108A.                              \qquad (22)
```

## The same four transitions force nearly full rank

Restrict both inputs of (22) to the residue space tensored with $`G_0`$. The first output row uses the identity on $`G_0`$. The second uses two isomorphisms $`Q_i:G_0\to G_1`$ because both column spaces complement each $`F_i`$. Remove the common left factor $`P^{13}`$. By (15) and the four words, the resulting operator is

```math
 \begin{pmatrix}
  -(I+P)\otimes I_{G_0} & (P^2-I)\otimes I_{G_0}\\[0pt]
  -(I+P^2)\otimes Q_0 & (P-I)\otimes Q_1
 \end{pmatrix}.                                                     \qquad (23)
```

For example the lower left difference is $`-M_a-M_c`$ and the upper right is $`M_c-M_a`$. The upper left block is invertible. Eliminating the first variable, or substituting $(P-I)$ times the second variable for the first in the kernel, gives

```math
 ((P-I)\otimes I_{G_1})
              \big(I\otimes Q_1-(I+P^2)\otimes Q_0\big).
```

The left factor loses dimension $k/2$ because a cyclic shift fixes constant strings. The right factor loses at most $k/2$. In its kernel the coordinate two places back is $`Q_0^{-1}(Q_1-Q_0)`$ times the current coordinate. Iterating reaches all seventeen residues from any one of them. Thus (23) has rank at least $`n_*-k=16n_*/17`$. By (22),

```math
                 \frac{15}{34} n_*\le e+1108A .
```

With the stated $A$ this implies (17). This conclusion is unchanged if more unrelated words are present. The inputs used in the proof are just the neighbors of the four centers $100,111,010,001$. All estimates use the same directions on overlaps.
