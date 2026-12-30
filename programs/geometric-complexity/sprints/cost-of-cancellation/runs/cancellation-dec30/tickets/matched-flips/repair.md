# When changes of continuation cannot hide the readings

**Signed · author theorem.** These bounds apply under arbitrary signed redesign, with quantities measured afresh on the graph being tested. One test gives a sufficient condition for a fixed advantage in the **actual** matched-flip decoder. A second permits sparse linear combinations that restore local readings. Both tests are independent of the total dimension of the table of mixed differences.

## Observable and order of choices

Fix one deterministic acyclic signed affine and binary maximum graph for correlation support on all real prices. Even pointwise sublinear error on dilations suffices. Dividing by the dilation and taking limits drops biases at the same $G$ physical maxima. Allow arbitrary reuse, direct raw wires, coefficients and depth. Choose the [parent bank prices and genuine incident continuations](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md) on this homogeneous graph. The statements also apply to any graph furnishing the same [signed identity (8)](advantage.md) with actual endpoint gradients. In particular [the product](product.md) qualifies.

Fix any reference $o$ and a matching $P$ of size $`l=\min(t,q)`$. At the reference let $U$ have the $`e=m^2`$ input coefficients $`u_g^\top`$ in row $g$ of each strict physical maximum with nonzero selected forward slope. Use just these labels $J$ and the corresponding backward slots $`v_g`$, one per label. For $`p=ij\in P`$, let $`R_p(w)`$ be the column vector $`(\Delta v_g(w)_p)_{g\in J}`$ at a setting $`w=(A,C)`$, with the reference fixed. Use the same actual table **before** choosing the tests. Equation (8) gives

```math
 -U^\top R_p(w)=(A_{i,:}-A^0_{i,:})^\top\otimes(C_{j,:}-C^0_{j,:})^\top.
                                                                             \qquad (12)
```

The right side is a vector in data coordinates. It uses the two specified rows only. Single flips of one bit of each of these rows give all signed data units at every destination. For a given gate let $`K_g`$ affine spaces of dimension at most $`d_g`$ cover its actual $`v_g`$ over the table modulo arbitrary functions of the two separate banks. Set $`c_g=\log_2 K_g+d_g`$. There is no restriction on magnitudes. In particular a polynomial number of lines has $`c_g=O(\log n)`$.

Use the following finite set of settings $`\mathcal T`$. Independently at each matched destination either keep the reference rows or flip one chosen bit in each of them. Leave other rows fixed. For $`p\in P`$ let $`w|p`$ reset every other matched pair to the reference. The coefficients in $R$ use the four corners in the original full table, including the single-bank changes. Define

```math
 \begin{aligned}
 B_p&=\mathop{\mathrm{span}}\nolimits
    \{R_p(w)-R_p(w|p): w\in\mathcal T\}\subseteq\ker U^\top,\\[0pt]
 B&=\sum_{p\in P} B_p,\qquad
 I_p=\{g\in J:\exists b\in B_p,\ b_g\ne0\},\qquad
 \rho_p=\mathop{\mathrm{rank}} U_{I_p,:}.
 \end{aligned}
```

These spaces use only observable changes. In taking the differences, the endpoint vertices agree corner by corner at $p$. The corresponding differences of raw adjoints are killed by the transpose of the raw gap matrix. Applying the selected-slot map to them gives the changes used above. One may enlarge $`I_p`$ using a sufficient cause of variation, for instance [the wall criterion](walls.md). A large set of marked gates might supply very few independent input directions.

## The actual assignments

For any assignments of the [parent (12)–(14)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md), write $`\Gamma`$ for the average success probability minus one half after separate optional prediction reversals. Then

```math
 \boxed{\displaystyle
    2el\,\Gamma\ \ge\ \sum_{p\in P}(e-\rho_p),\qquad
        \sum_{p\in P}(e-\rho_p)\ \le\ 4\sum_{g\in J}c_g .}                    \qquad (13)
```

Indeed each assigned list at $p$ is a basis of $e$ actual forward rows, hence at most $`\rho_p`$ are marked. On unmarked assignments the tested coordinate equals its single-pair value even while the other assigned pairs are flipped. The coordinate is zero when its pair is absent and equals its nonzero calibration when present. Each such coordinate reads perfectly. Other predictions can be reversed to succeed at least half the time. This proves the first assertion.

At gate $g$ vary only the unmarked assigned bits. Their coordinates in $`\Delta v_g`$ contain a diagonally scaled binary cube. The four corners of the mixed difference cancel the separate functions, leaving a cover by at most $`K_g^4`$ affine spaces of dimension at most $`4d_g`$. An affine space of dimension $k$ meets a scaled binary cube in at most $`2^k`$ points by projection onto $k$ independent coordinates. Thus the number of unmarked assignments at this gate is at most $`4c_g`$. Sum once per physical gate to prove the second inequality. Both conclusions also hold when the marked set is computed only over the simultaneous settings actually used **at that gate** for a fixed assignment, using the resulting marked row rank at each destination.

A deficit $`\sum_p(e-\rho_p)\ge\eta el`$ for even one choice gives a fixed advantage $`\eta/2`$ and $`G=\Omega_\eta(n^3/\log n)`$ at balanced sizes and polynomially many lines. More generally average deficit $`\omega(n\log^2 n)`$ per destination already forces $`G=\omega(D\log D)`$ for $`D=n(n+1)/2`$. Conversely $`G=O(D\log D)`$ forces average deficit $`O(n\log^2 n)`$ for **every** choice admitting those covers. As the matching can be selected after the graph, no averaging hypothesis on the assignment or the reference is necessary.

## Sparse combinations that restore locality

Even if $`\rho_p=e`$ for every destination, let $`z_1,\ldots,z_b\in B^\perp`$ be any list of gate vectors. At $p$ form the matrix with rows indexed by data bit pairs $h$ and columns indexed by $`a=1,\ldots,b`$,

```math
             C_p(h,a)=z_a^\top R_p(w_{p,h})
```

where $`w_{p,h}`$ is the single-pair flip. Then

```math
 \boxed{\displaystyle
       \sum_{p\in P}\mathop{\mathrm{rank}} C_p
       \ \le\ 4\sum_{a=1}^b\sum_{g\in\mathop{\mathrm{supp}}\nolimits z_a} c_g .
 }                                                                          \qquad (14)
```

For a fixed $a$, take every destination where its column is nonzero. Choose a witnessing bit pair at each. Because $`z_a`$ kills $B$, all these readings survive simultaneously, giving a full scaled cube. The undifferenced aggregate $`\sum_g z_{ag} v_g`$ has an affine cover by multiplying the counts and adding the dimensions on its support, modulo separate terms. The same cube argument bounds the number of those destinations by four times the sum of the costs on that support. Count nonzero columns to bound the ranks. This proof allows arbitrary real weights and pays for overlap explicitly.

For example, define $`W_s`$ to be the span of **all** vectors in $`B^\perp`$ supported on at most $s$ labels. Let

```math
             h_s=\dim(W_s\cap\mathop{\mathrm{im}} U).
```

Choose a basis of $`W_s`$ from the sparse generators. Every $`C_p`$ for that basis has rank at least $`h_s`$, since on $`\mathop{\mathrm{im}} U`$ the calibration map is a signed coordinate isomorphism by (12). There are at most $G$ generators in the basis. Consequently, with $`c_*=\max_{g\in J}c_g`$,

```math
                   l h_s\le4sG c_* .                                      \qquad (15)
```

A bounded support size spanning a fixed fraction of the forward space therefore suffices for the near-cubic bound, even when all individual labels are contaminated. The corresponding gain over counting holds for $`h_s=\Omega(e)`$ and $`s=o(n/\log^2 n)`$ under polynomial line counts. No physical copy is inferred from repeated use of one label.

Here are two concrete sufficient conditions for $`h_s=e`$.

* If $`\dim B=k`$, then $`s=k+1`$ works. Choose $k$ gate coordinates determining every element of $B$. Each other coordinate minus its linear interpolation from these $k$ gives a vector in $`B^\perp`$. The resulting $`|J|-k`$ vectors are independent. This allows a small space with arbitrarily dense variations.
* Suppose the gate labels split into groups of size at most $s$ such that projecting $B$ onto each group still lands in $`\ker U^\top`$ after extending by zeros. Each column of $U$ restricted to one group belongs to $`B^\perp`$. Summing the restrictions recovers the column. In particular this holds if $B$ is generated by changes confined to individual groups, with **no** bound on the number of groups. Merely having sparse changes with overlapping supports does not imply this splitting.

One can minimize the right side of (14) over lists with the required calibration ranks. The argument also applies to any common subspace of gate checks that annihilates a larger family of actual changes. This prices all chosen sections, including choices that differ for the same vertex. The implication to **actual** decoding is (13). The extra tests in (14) can work even where individual readings fail.

## A different necessary condition on the forward rows

For a single real $m$ by $m$ data direction $X$ of rank $r$ let $`J_X=\{g:u_g^\top X\ne0\}`$, using the vectorized direction. Using the whole bank table gives

```math
 4\sum_{g\in J_X}c_g\ge
                 \max\{t\min(q,r),\, q\min(t,r)\}.                          \qquad (16)
```

Indeed set $`k=\min(q,r)`$ and choose $k$ independent columns of $X$. In the first $k$ rows of the right bank flip the corresponding individual bits from the reference. Choose $k$ left bit positions giving an invertible minor. Flipping arbitrary subsets of them in every left row gives a linearly transformed binary cube of dimension $tk$ among the outputs in (8) on $X$. The reference signs are fixed per bit and per row. An invertible linear change on the selected coordinates restores the cube. Repeat with the sides exchanged. The same cover argument proves (16).

In particular a direction of rank of order $n$ must involve $`\Omega(n^2/\log n)`$ distinct forward slots under polynomial line counts. This alone gives no way to add these counts over directions. An input basis of $e$ rank-one units, on the other hand, gives $`G=\Omega(n^3/(s\log n))`$ if each physical forward row meets at most $s$ of the units. More generally use any basis of nonzero directions and its true incidences in (16). These conditions concern the indicated reference and actual measured costs. No sparsity of an unrestricted graph is assumed.
