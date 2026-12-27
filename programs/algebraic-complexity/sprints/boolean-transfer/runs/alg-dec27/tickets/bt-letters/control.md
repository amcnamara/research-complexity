# One letter and the first conflicts between letters

Let $x,y$ range over **all ordered pairs** of $N$-bit words. Write $H$ for ordinary Hamming distance, $d_z$ for the indicator that the value $z$ differs between the two words, and $P$ for a binary linear map to $V=\mathbb F_2^d$, $q=2^d$. Width counts nonnegative real outer products.

## The supervisor's disjoint pairs

The supervisor supplied this construction. For $q\ge4$ let $C$ be the set of distinct nonzero columns and $`s=|C|`$. It gives

```math
 \mathrm{rank}_+(H-d_P)
 \le 4N+8q\lceil\log_2\max(1,s)\rceil .
```

For each $c\in C$ compute the parity $z_c$ of all bits with column $c$. The sum of their disagreements minus $d_{z_c}$ costs four terms per binary merge. Indeed for two incoming disagreements $u,v$ the slack is $2uv$. Split by the four row states and demand the opposite state on the column. Zero columns cost two terms per bit. The remaining problem is to pay

```math
 \sum_{c\in C}d_{z_c}-d_{\sum_{c\in C} c z_c}
```

on the same pair of traces, with the subscript sum taken over the binary field. If $q\le2$ or $s\le1$ this remainder is zero.

Partition $C$ into four classes of size at most $q/4$, with names $t(c)\in\mathbb F_2^2$. Inside each class choose mutually disjoint pairs $`\{a_c,a_c+c\}`$. At each step fewer than $q/2$ points are in use and the desired nonzero difference partitions $V$ into $q/2$ pairs, so a free pair exists. Put $\chi_u(a)=(-1)^{u\cdot a}$ and for $u\in V$, $h\in\mathbb F_2^2$ take integer coefficients

```math
 b_{hu,c}=\chi_h(t(c))\chi_u(a_c)[u\cdot c=1]
          =\tfrac12\chi_h(t(c))(\chi_u(a_c)-\chi_u(a_c+c)).
```

Different classes are orthogonal on summing over $h$. Within one class the two endpoint supports are disjoint, so the columns are orthogonal on summing over $u$. This uses that the sum over all characters of a nontrivial sign is zero, by pairing. Each column has squared norm $2q$. Writing $`L_{hu}=\sum_c b_{hu,c} z_c`$ over the integers we get

```math
 \frac1{2q}\sum_{h,u}(\Delta L_{hu})^2=\sum_c d_{z_c},
 \qquad
 \frac1{2q}\sum_{h,u}d_{L_{hu}\bmod2}=d_P .
```

The second equality follows because $L_{hu}$ reduces to $u\cdot Px$ at $x$, and exactly half the characters distinguish any two unequal labels. Here $\Delta$ subtracts the two trace values. Each score has range length at most $s$. Folding it about integer midpoints down to its last bit costs at most $2\lceil\log_2 s\rceil$ terms for its squared difference minus its parity disagreement. See [the two-product identity](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) adapting [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6). Subtract the two displayed identities and sum the nonnegative terms to finish.

## Why a simultaneous test is needed

For several letters one can still group **identical tuples** of columns. But take $L$ letters with four symbols each, with one column for every tuple of nonzero symbols. Every letter separately has just three column types and the $N=3^L$ tuples are distinct. One cannot even begin the common merge of identical columns. Paying for each of the $L$ individual parity reductions separately has the listed cost $4L(N-3)$ before the remaining terms. The same issue occurs with $L=N$ for $N\ge3$. Give each letter the symbol two at its own column, three at its cyclic successor, and one elsewhere. The listed cost becomes $4N(N-3)$ although the map itself can use a common parity and local changes. This illustrates a failure of that method of sharing, without a lower bound on width.

There is also a failure with just two columns. For three four-symbol letters take tuples $(1,1,1)$ and $(2,1,1)$, naming nonzero two-bit symbols by integers. Try taking **one signed lift of each character** per letter. Use zero on inactive coordinates, signs on active coordinates, and the usual weight $2/(4L)$. Both Gram diagonal entries are one because each symbol is nonzero. A common quadratic remainder $I-G$ must have zero off-diagonal entry as well, since both signs of the two-coordinate difference occur. But five characters counted with letter multiplicity touch both coordinates. There is one in the first letter and two in each of the others. Five signs cannot sum to zero. This rules out that specific loss decomposition on the full cube. Repetition, parity restrictions and other lifts are left open.

## Exact replay

[The Python control](control.py) checks the Gram identity in two column orders for every power of two from four through 512. It uses [integer outer products](products.py) to check every entry for five maps, including zero and repeated columns, at alphabet sizes 1, 2, 4, 8 and 32. It also checks the 27 distinct triples and all 32 sign choices for the obstruction. Run `python3 -B control.py` in this directory. The proof in arbitrary dimension is by hand. No priority claim is made.
