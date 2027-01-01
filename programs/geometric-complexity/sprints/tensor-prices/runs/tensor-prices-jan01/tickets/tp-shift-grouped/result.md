# What a cheap grouped square would have to share

**Author candidate under transfer. The unrestricted price is open.** Put $`M=2^n`$, $`K=2^{n/3}`$, $`L=2^{\lceil n/3\rceil}`$. For almost every cut, a square of width $`O(K)`$ must use many row factors of large internal rank or exhibit cancellation that can only be repaired in large groups after signed tests. The same statement holds on columns. The price question is equivalent to one on **ordinary rank-three** matrices of squared distances on a line. There are positive rank-three integer matrices of growing nonnegative rank $r$ whose squares cost $`O(r\log r)`$.

## Price and remaining gap

The designer sees the entire nonconstant labeling of the cube with accepting side $A$ and rejecting side $B$. Let $`X=H-eJ`$ be the Hamming table between those sides shifted by one common $`0\lt e\le1`$. Charge the least total number of products in

```math
 X(x,y)X(u,v)=\sum_{i=1}^R f_i(x,u)g_i(y,v),\qquad f_i,g_i\ge0 .
```

Each side sees just its own pair and the label. The factors are arbitrary real nonnegative functions. Every term counts, including arbitrarily small terms. There is no randomness, approximation, precision cost or computation charge. Let $`W(n)`$ maximize the minimum $R$ over shifts for each cut. The [earlier count, six lists and half-shift calculation](comparison.md) give

```math
 \Omega(K)\le W(n)\le24nL+1 .
```

The [six-block boundary](../tp-shift-threshold/boundary.md) asks whether the factor $n$ can be removed. The [positive-intermediate obstruction](../tp-shift-threshold/intermediate.md) prices ordered pairs from separate lists. It leaves open how a single grouped product may serve several mismatches.

## Necessary operations without a splitting assumption

Fix any constant $`C\ge1`$ and allow $`R\le\lceil CK\rceil`$. The following conditions hold simultaneously over every shift and list outside a fraction $`2^{-\Omega(M)}`$ of labelings.

**Rank or joint repair.** Choose $n$ linear probes of the second row word, forming a map $P$ with $`\mathrm{rank}(PX)=n`$. Such maps exist on the typical cuts. Let $`D=\sum_i\dim\mathrm{span}_x\{P f_i(x,\cdot)\}`$. The [projection argument](directions.md) and [repair theorem (28)–(30)](repair.md) give a common subspace of directions of codimension $`O_C((D+n)/K)`$. For every direction $h$ in this subspace and any column weights $k$ such that $`h^{\mathsf T}PXk\gt0`$, the signed products

```math
 \big(h^{\mathsf T}P f_i(x,\cdot)\big)\big(g_i(y,\cdot)^{\mathsf T}k\big)
```

sum to a positive multiple of $X$. Partition them into groups, replacing each subtotal by any exact nonnegative list with total replacement width at most $`\lceil CK\rceil`$. Some group must contain $`\Omega_C(K)`$ old or new labels, even after dropping up to $`M/64`$ vertices. The pairs where at least one signed product is negative also admit a matching of size greater than $`M/128`$.

In particular either $`\Omega_C(K)`$ row factors have ordinary matrix rank $`\Omega_C(n)`$ across their two inputs or the condition holds on a subspace of dimension at least $`n/2`$. Indeed larger codimension requires $`D=\Omega_C(nK)`$, and each projected dimension is at most $n$ and at most the internal rank. With total internal rank $`o(nK)`$ the codimension is $`o(n)`$. The signed operation is diagnostic. Its cost is never added to the original price. Repairing the entire list in one group remains possible.

**Every positive slice.** After fixing a positive pair in either copy, [the feature test (2)](slices.md) requires more than $`K/64`$ labels with both remaining factors outside a fixed feature space of dimension at most $`K/64`$ containing one and the bits. This includes the space of all polynomials through degree $`\lfloor n/20\rfloor`$. Independently, [the value count (31)](levels.md) forces $`\Omega_C(K^2)`$ distinct entries in the factor coordinates of any basis of augmented rows, even after positive rescalings. The column version holds separately. If the row functions on even one such slice take at most $l$ values each, then $`R^2 l\gt M/256`$ at any width. A crossing edge at unit shift has zero value and cannot serve as a positive slice.

## Where extra cost can be proved

| Restriction | Consequence on typical cuts |
|---|---|
| [Routing (7)–(9)](routing.md) by at most $`n+O(1)`$ Boolean tests from the stated dictionary, with at most $`K/128`$ exceptions | $`\Omega(nK)`$ labels. The six-list square uses the $n$ bit tests. More tests can defeat coverage counting alone. |
| [Oriented parity masks (12)–(13)](probes.md) with one pure literal and the stated one-sided modulation and extension conditions | $`\Omega(nK)`$ even when choosing among all parity masks. Modulating both sides can reverse the required sign. |
| [Nonlinear Boolean controls (14)–(18)](projection.md) admitting common probes on both colors and the specified zero-diagonal remainder | $`\Omega(Kn^{1/3})`$. The proof compresses all projected equations using the same test columns. |
| [Completely split labels (33)–(35)](redundancy.md) | At $`O(K)`$ width, adding a nonnegative combination of the actual second-copy products to $X$ must give a matrix of bounded ordinary rank. That same matrix must stay in their **signed** span after any deletion covered by the two small first-copy spans. [Splitting just the row](completion.md) gives a projected version. |

## An equivalent low-rank target

For every two-coloring of $`0,\ldots,M-1`$ let $`Q(i,j)=(i-j)^2`$ across colors. By [the grouped comparison (40)–(44)](line.md), a uniform $`O(K)`$ price is equivalent to such a price for $`(Q-eJ)^{\otimes2}`$, or for $`Q^{\otimes2}-\delta J^{\otimes2}`$ with one positive subtraction outside the product. The last optimized price changes by at most $`16n^2`$ per cut when transporting between Hamming and line distances in the specified indexing. The target's ordinary rank is at most nine.

At the prescribed scale $`2M^2 Q-J`$, [equation (45)](integer.md) gives $`r=\Theta(\sqrt{M/n})`$ and square width between $r$ and $`O(r\log r)`$ for almost every balanced coloring. A common shift small enough for the proposed $`O(K)`$ ceiling is still needed. The first missing step is to price the exact shifted product on **every** line cut with $`O(K)`$ arbitrary grouped products, or to exclude that budget even with high internal ranks and unrestricted joint cancellation.

[Source comparison](comparison.md) and [verification](verification.md) separate the earlier results, the new derivations, finite controls and Lean coverage. Priority and independent review are open. No explicit hard family, circuit separation, infinite-copy gain or improvement of the geometric minimum follows.
