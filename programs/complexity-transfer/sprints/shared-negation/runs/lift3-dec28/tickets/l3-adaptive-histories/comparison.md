# When labels and rank differ

These controls use the [directed test](rank.md#a-directed-test) on one producer. They use physical gates on the same ordered split menus. They do not assert that these donors are terminal for any correct separator. This distinction matters because a correct implementation with a small change budget has to carry some hard matrix, while an arbitrary cheap subcomputation can supply one voluntarily.

## A large rank from the same shared gate

Take the [addressed gate](requests.md#same-gate-opposite-requests) $D$ with the left ordinary position of each edge red and the right blue. On the raw directed test the row $x$ supplies all old ports and left requests. The column $y$ supplies the right requests. There is no right one-valued tuple at the $d$ addresses selected by $y$. The only high suppliers are at the addresses selected by $x$. Consequently the matrix for $D$ is the identity on $`m^d`$ donors. Even with arbitrary signed weights its minimum fitting rank is $`m^d`$. Here $m$ denotes the address alphabet. In the notation of the rank test one may use the common center having ones at all reserved edges, with $k=d$ flips. Use the same colors on the rest of the matching. This is a raw matrix test, separate from the pair-specific odd splices in the address proof.

For $d$ of order $`\ell`$, $t=d$ and $`m=\lfloor P^{1/10}\rfloor`$ the price is $o(P)$ gates even though the rank is $`P^{\Omega(\ell)}`$. The same matrix occurs at the input of the first added NOT at an active rank of the [reset test](requests.md#activating-the-same-input-repeatedly). A polynomial gate budget does not impose a polynomial upper bound on all such cofactor matrices. This observation concerns a prescribed split, histories and root. A different choice or a redesign can evade that example.

## Small rank with many necessary labels

Let $p$ be prime. Use all subsets $S$ of $[4p]$ of size $2p$ containing the first coordinate. At an old copy with all-zero information reserve $4p$ information leaves. Double exactly the $2p$ leaves indexed by $S$. The one-valued tuple ports now give the indicator of $S$.

In the fresh copy encode the $4p$-bit indicator in consecutive blocks of $h$ bits, padding the last block with zeros. For each block reserve $`2^h`$ edges of a single matching. Give value one to the edge indexed by the block value and zero to the others. All other information bits are zero. Both ordinary endpoints of each edge carry its bit, and all donors are at the same number $`k=\lceil4p/h\rceil`$ of flips from the all-zero center. Color the left endpoints red and right endpoints blue.

In a directed entry with row $S$ and column $T$, the right one-valued ports give the one-hot representation of $T$. This even holds on the [pinned enlargement](rank.md#proof) of the entry. On an edge selected only by the row the right endpoint is pinned to zero. On an edge selected only by the column the right endpoint is doubled. Unchanged endpoints still offer their common value.

For every coordinate $i$ decode **both** membership and nonmembership in $T$ by OR over the corresponding right one-valued ports. AND each of these signals with the old one-valued port for $i$. Use two positive thresholds at $p+1$ on the two resulting lists, and OR them. This one gate output is high exactly when

```math
 |S\cap T|\ge p+1\quad\text{or}\quad |S\setminus T|\ge p+1,
 \qquad\text{equivalently}\quad |S\cap T|\ne p .
```

The cost is $`O(p2^h+p^2)`$ physical binary gates, with zero NOTs. The thresholds can use the table for at least $j$ of the first $i$ inputs, taking the OR of the preceding entry at $j$ and the new input AND the preceding entry at $j-1$, with constant boundary values. Take $`h=\lfloor\ell/10\rfloor`$ and $p$ of order $`\ell^{3/2}`$, for example along orders chosen for successive primes. Both reservations fit the basic copies and the price is $o(P)$. Thus $k$ is of order $`\sqrt\ell`$ and the old history has size $2p$. The terminal condition is not assumed in this diagnostic.

The signed witness

```math
 U_{ST}=\sum_{i=1}^{4p}(2[ i\in S]-1)(2[ i\in T]-1)
       =4(|S\cap T|-p)
```

has rank at most $4p$, nonzero diagonal and precisely the required zeros. Yet a label under which **all** ordered pairs must pass can cover only a small fraction of the diagonal. Indeed for the sets with that label, work modulo $p$ and take the polynomials

```math
 f_S(z)=\prod_{a=1}^{p-1}\left(\sum_{i\in S}z_i-a\right).
```

On its own indicator this gives a nonzero value. For another set of the same label, the intersection is between $1$ and $2p-1$ and differs from $p$, so the value is zero. Replacing powers by first powers on indicator vectors leaves degree at most $p-1$. Linear independence bounds the label size by $`\sum_{i=0}^{p-1}\binom{4p}i`$. The same proof applies to the diagonal covered by any passing rectangle.

This sum is at most $`3^p(1+1/3)^{4p}=(256/27)^p`$, by weighting terms by $`(1/3)^i`$. The full family has size $`\binom{4p-1}{2p-1}\ge16^p/(2(4p+1))`$. Exponentially many labels in $p$, hence superpolynomially many in $P$ at the indicated scale, are necessary. This separation concerns blocks passing the directed test on all pairs. A label rule that only tests odd pairs is weaker. The [address calculation](requests.md#how-many-labels-allow-a-small-merge) tests such a rule separately.

## Relation to prior methods

The fitting condition is the directed zero-pattern convention in [Dau, Skachek and Chee, v2, Definition III.2](https://arxiv.org/pdf/1202.1150v2#page=3), used here over the rationals. See also [Alon et al., v2, Definition 1.1](https://arxiv.org/pdf/1809.01873v2#page=1) for arbitrary fields on undirected graphs. The distinction from [de Wolf, v3, page 10](https://arxiv.org/pdf/cs/0001014v3#page=10) is that only diagonal successes must be nonzero. No coding scheme or quantum protocol is presumed for the circuit.

The second control uses a layer of the [orthogonality graph of Godsil and Newman, v1, page 3](https://arxiv.org/pdf/math/0509151v1#page=3) and a [Frankl–Wilson intersection argument](https://doi.org/10.1007/BF02579457). The modular proof above gives the needed bound directly. The signed matrix and the coloring gap are familiar methods. The point of these tests is the implementation with one physical positive producer, one past per row and the same pinned menus, and the separate use of the rank in the terminal history argument.
