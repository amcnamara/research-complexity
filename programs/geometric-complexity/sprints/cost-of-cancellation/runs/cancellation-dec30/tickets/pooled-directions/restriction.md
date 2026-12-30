# Releasing a few cells at each row forces a larger conditional width

**Author result.** Let $`N=m^2`$, $D=3m(3m+1)/2$ and $`L=\Theta(\log m)`$. Keep any signature of at most $`O((N/L)\ln L)`$ binary parity equations, the two raw orientations and $o(N)$ arbitrary other positions. In particular the two sampled lists are allowed, pooled however desired. Suppose that at one fixed column each used raw input reading is determined by its own bit after fixing a bounded number of **other** cells at their values at that column, with the signature fixed. The other signed side is arbitrary. Then

```math
                 r=\Omega\left(N\,\frac{L^2}{\ln^2 L}\right)
                      =\omega(D\log D).                             \qquad (25)
```

The bound permits the cells to be chosen separately for each reading after all the coefficients are known. One case is when, to transmit at all to that column, each position must see some other bit change from a specified bounded list. This includes cancellations paid in pairs of raw groups. Arbitrary nonlocal readings need not have these certificates. The full formula also accepts a fractional charge, without choosing any list of bits.

## Quantity tested on a restriction

Take [(1)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b`. Let $C$ be a signature fiber of codimension $a$, containing $B$. Within $C$ only raw transmissions and at most $e$ arbitrary additional products are allowed. The latter may be used on every pair. Total parity can be part of the signature. No restriction is placed on positions that give zero inside $C$. The width $r$ counts every position once. For each raw cell $i$ write $`b_i`$ for its number of positions in the orientation available at the column, so $`\sum b_i\le r`$. Let $`R_i(A,B)`$ be their combined matrix.

For a set $S$ of released cells put

```math
           C_S=\{A\in C:A_j=B_j\text{ for all }j\notin S\}.
```

Measure $`\rho_i(S)`$ as the dimension of the span of the rows of $`A\mapsto R_i(A,B)`$ on $`C_S`$ **modulo** affine row functions there. It vanishes for $`i\notin S`$ and never exceeds $`b_i`$. Equivalently it is the minimum dimension of an output space one must quotient out to make the entire matrix affine. Indeed take the annihilator of the subspace of output functionals giving affine rows. This description makes the cost independent of the decomposition inside each group.

Choose arbitrary nonnegative $`q_i,c_{ij}`$ such that for the sets tested below

```math
         \rho_i(S)\le q_i+\sum_{j\in S\setminus\{i\}}c_{ij}
                                \quad(i\in S).                       \qquad (26)
```

For instance for each active raw slot prescribe a set of other bits whose agreement with $B$ makes its input reading affine on that slice. Charge one to $`c_{ij}`$ for each member $j$ of this set. The slot contributes nothing modulo affine functions unless at least one member is released. It suffices that the reading be constant when the raw bit differs from $`B_i`$ and all the prescribed bits agree. It already vanishes on agreement of the raw bit. The slot may also be charged to $`q_i`$ once instead, with no hypothesis. All such choices may depend on $B$. We never identify these auxiliary weights with physical width without a separate bound.

## Rank after one release

Take a positive integer $`k\le m`$ and put $p=k/m$. Release **exactly** $k$ cells uniformly in each row, independently across rows. Each cell is released with probability $p$, and any two distinct cells jointly with probability at most $`p^2`$. Then

```math
    \boxed{\quad
      \frac rm+e+p\sum_i q_i+p^2\sum_{i\ne j}c_{ij}
       \ \ge\ \frac rm+e+\mathbb E\sum_i \rho_i(S)
       \ \ge\ N-3a/p .\quad}                                       \qquad (27)
```

To prove this, fix $S$ first. At $B$ quotient the output by the sum $H$ of the exceptional column spans and the spaces in the definition of $`\rho_i(S)`$. Let $`\rho(S)`$ be the dimension of the sum of just these latter spaces before adding the exceptional columns. This may be smaller than the sum of the dimensions. Thus $`\dim H\le e+\rho(S)\le e+\sum_i\rho_i(S)`$. All the projected group contributions on $`C_S`$ are affine. They still vanish when their own bit agrees. Their images lie in the respective projected spans of the $`b_i`$ column vectors, a property preserved by linear evaluation of the affine restrictions.

There are at most $a$ independent signature equations among the $km$ released cells. By the character argument for [(4)](fibers.md), except for at most $3a$ cells the identity extends to the corresponding single change at $B$ and only that cell's group can contribute. Before projection the image there is the $m$-dimensional output row space of its matrix row. These spaces are in direct sum and each occurs at most $k$ times, so the sum of the rank losses is at most $`k\dim H`$. Hence

```math
        m(km-3a)\ \le\ k\left(e+\rho(S)\right)
                           +\sum_{i\in S}b_i .
```

Take expectations, divide by $k$ and apply (26) and the inclusion probabilities. The middle term in (27) can thus be strengthened by using the joint dimension $`\rho(S)`$ in place of the sum. This proves (27). Transposition gives the same conclusion with a fixed input and $k$ releases per column. There is no joint count of the two sides.

## Costs and qualification

Use $`k=\max(1,\lceil12a/m\rceil)`$ for $`a\le N/12`$. The right side of (27) is at least $3N/4$. If $e=o(N)$, $`\sum q_i=o(N/p)`$ and $`\sum c_{ij}\le t r`$, $`t\ge1`$, this gives

```math
               r=\Omega\big(N\min\{m,1/(tp^2)\}\big).               \qquad (28)
```

For $`a=O((N/L)\ln L)`$, one has $`p=O(\ln L/L)`$ and (25) follows for fixed $t$. A diverging factor above counting still follows for $`t=o(L/\ln^2 L)`$. With $`a=O(N/\sqrt m)`$ and $t$ bounded, (28) reaches $`\Omega(m^3)`$. These are conditional bounds on the finite test. A transfer to all prices would need to produce these permissions **and** certificates with controlled width from arbitrary competitors.

In particular, back at $r=O(NL)$, if we allow a bounded number of auxiliary bits at each raw position, **every** column needs at least $`\Omega(NL/\ln L)`$ active positions without such a certificate. The same holds separately at every row. This is true even when the certificates can change at each new endpoint. Alternatively, if none is excepted, the sum of lengths of the lists at the one endpoint must be $`\Omega(NL^2/\ln^2 L)`$. No bound on that sum follows just from the count of physical positions.

## Why large variation and many active raw positions alone can deceive

Compare [the necessary conditions (22)–(24)](supports.md). The following padding works on all four partial controls in [the comparison](joint.md) at `307afd5961d4ff1be34e3b8517345954865b6fa0`. It keeps each signed answer on **every** pair, including any incorrect answers. It changes no payment. It illustrates why (27) measures what remains after further cells are fixed.

Among raw cells unused in the controls, remove the signature pivots. Make disjoint pairs $i,j$ for which some common difference $E$ in the signature kernel of weight at most $2s$ touches both cells, with $s$ as in [the short-difference proof](supports.md). Use a maximal collection. Only $o(N)$ cells are left over, since a leftover set of positive density contains the support of such a difference of rank growing linearly with $m$. Choose a third nonpivot bit $`k_0`$ distinct from each particular $i,j$. Its flip can be extended using the pivots while keeping both of these bits fixed.

Use a fixed matrix $W$ of rank $`\lfloor L/2\rfloor`$. At group $i$ give the contribution

```math
      [A_i\ne B_i][A_j\ne B_j](1+A_{k_0})W
                     \quad\text{on equal parities},
```

and give its negative at group $j$. Restrict the two lists to their own parity on both sides for these positions, giving zero on all opposite pairs. For each orientation of $i$, use two blocks of $`\lfloor L/2\rfloor`$ slots in the applicable list, one for each orientation of $j$. Split $W$ into outer products, gate each signed side on the extra bit and multiply the input by $`1+A_{k_0}`$. This fits the original $L$ repetitions per orientation per list. Reverse the roles and negate for the second group. No two pairs compete for a position.

At every endpoint the image and row spans on the indicated short differences have dimension at least $`\lfloor L/2\rfloor`$ on every paired cell. In (23) the common translation preserving the first cell flips the third with probability $1/2$ because both are nonpivots. Thus $`\eta_i,\eta_j\ge\lfloor L/2\rfloor/2`$. These satisfy the stated necessary lower bounds for large $m$. Yet the sum of the two contributions is identically zero. At any fixed column each added position has a **one-bit** certificate in (26), given by its partner. The $O(N)$ previously occupied raw positions may all be charged as exceptions $`q_i`$. Their total and the new partner weights fail (27) at counting width. The remaining even equations therefore cannot be recovered just by adding this kind of use to the old assignments.
