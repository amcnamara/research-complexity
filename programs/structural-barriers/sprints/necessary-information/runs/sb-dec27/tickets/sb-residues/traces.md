# A necessary antichain of rare types

This strengthens the [small-group test](four.md#two-ways-to-make-the-residual-price-exact). Fix a group of labels $C$ and consider its sides on a base list of columns. For each column take the **trace**, the subset of $C$ using it. Ignore multiplicities when ordering the traces by inclusion. For $q=2^b$ call a trace intermediate if it contains more than $q$ labels and misses more than $q$ labels of $C$.

**Claim.** If no $q+2$ intermediate traces are pairwise incomparable, the individual price $bk$ suffices for the common array, where $k$ is the largest side in this group. Consequently an eventual gap requires at least $2q+2$ labels in a tight group together with at least $q+2$ distinct, incomparable, nonscalable traces there. For each such trace, more than $q$ of those labels include it and more than $q$ exclude it.

## Proof

First put aside columns occurring at most $q$ times across the sides, meaning those with at most $q$ labels in the trace. On the remaining $n$ columns, if $n\le k$, take independent columns of height $k$. Otherwise write $d=n-k$. We construct a matrix of height $d$ for which **the missing positions of every side span the entire space**. Its kernel then projects onto each side. A basis of the kernel as rows gives the desired independent columns within every side.

By Dilworth's theorem the intermediate traces can be partitioned into at most $q+1$ inclusion chains. Place all their column occurrences in their respective chains, in increasing order of trace, with duplicates consecutive. For each label the intermediate columns missing it form a prefix in each chain.

Use one point per chain from $\mathbb F_q$ together with infinity. At a finite point $a$, use as successive columns the coefficient functionals on polynomials of degree below $d$ in the basis $1,(X-a),(X-a)^2,\ldots$. At infinity take the ordinary coefficients from highest degree down. After $d$ positions in a chain use zero columns. This is the prefix construction of [Vontobel and Ganesan, v1, Proposition 9](https://arxiv.org/pdf/cs/0508098v1#page=6). For completeness, any prefixes totaling exactly $d$ are independent. A polynomial annihilated by them has the prescribed root multiplicities at the finite points, while the prefix of length $s$ at infinity forces its degree below $d-s$. The total finite multiplicity $d-s$ then forces the polynomial to vanish. Shorter prefix selections are independent by extension in the full lists, and longer ones already span.

For each label retain up to $d$ of its missing intermediate columns as prefixes, taking $d$ if possible. Complete the selection to $d$ missing positions using columns that miss at most $q$ labels. Enough exist since the side has size at most $k$. Assign the latter columns one by one, avoiding the at most $q$ proper spans of previous selections for labels needing this column. This completes the required matrix. Finally, after taking the kernel basis, add back the columns set aside at the start using the same greedy independence choice on the sides themselves. This uses the [finite-field union count](four.md#two-ways-to-make-the-residual-price-exact) twice. The case $k=0$ is immediate.

In [the finite comparison](faces.md#the-finite-comparison), scalable types restrict to all or none of a tight group. Thus all intermediate traces are from the bounded exceptional part. The claim applies to groups separately and tests actual base costs prior to sharing report numbers.

## How tight is the condition?

In [the restricted example](restriction.md) the labels in $C$ have all pairs as tags. The exceptional columns correspond to $q+2$ pairwise incomparable stars. Each contains at least $q+1$ tags and omits at least $\binom{q+1}{2}\gt q$. The other traces there are all or none. This example violates the bound by the smallest possible antichain size and incurs a bit. Therefore the trace threshold cannot be increased for all prescribed families. The orthogonality bound on pairs alone does not imply a penalty on every antichain of this size.

[traces.py](traces.py) checks 6544 full prefix selections in binary dimensions one through 32, and the antichains from pair tags for $1\le b\le6$. Run `python3 -B traces.py`. The algebraic proof is a hand deduction. The ordered matrices themselves are established prior work.
