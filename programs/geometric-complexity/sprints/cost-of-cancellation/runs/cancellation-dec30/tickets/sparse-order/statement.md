# A question about fixed affine readings

For $n\ge4$ put $N=4\lceil n(n-3)/4\rceil$, $s=9N/2$ and $T=N+s$. In any order place $N$ bit rows and $s$ choice rows. In each row $i$ take one binary variable $a_{ij}$ for each other row $j$, ordered by $j$, and binary variables $S_{i,0},\ldots,S_{i,T-1}$. All binary assignments are permitted. A reading is an affine function over the reals of the single variables and just these pair products.

* Reciprocal positions $a_{ij}a_{ji}$.
* Consecutive positions in one row.
* The three pairs from $S_{i,k-1},a_{ij},S_{i,k}$ when $j$ is at position $k$ in row $i$.

Call an assignment mixed when all positions in each bit row $b$ have a common value $x_b$ and those prefix variables are zero, each choice row has exactly one position set and its prefix variables are the successive partial sums starting at zero, and choices between choice rows are reciprocal. Choices pointing to bit rows can repeat.

Index the bit rows by a cyclic list of $n$ consecutive groups of $n-3$ labels with any excess labels appended to group one. For each label $b$ reserve three choice rows called its ports one, two and three, with no reuse. The other choice rows are spares. On a mixed assignment a port's flag $y$ indicates choosing its own bit row, and a spare's flag indicates choosing the first bit label.

Make disjoint links between port rows by these rules.

* Link each third port to the second port of the next label in cyclic order. Across a group boundary the second port reads that cycle edge of groups.
* Assign the first $n-3$ first ports of each group to its noncycle neighbors in increasing group order. Link the two first ports for each noncycle edge. The larger group reads that edge. Pair the remaining two first ports together if present, with no reader.

Write $f(i)$ for the first label of group $i$. On mixed records let $e$ on a link indicate that its endpoints choose one another. Use one common collection of readings $H,u_i,v_{ij}$ for unordered pairs of distinct groups and group singles. Require on **every mixed assignment**

```math
 H=2\sum_{\rm links}e+\sum_{\rm rows\ of\ choice}y
   -\sum_{\rm nonreader\ ports}(x_b+y-2x_b y),
 \qquad u_i=x_{f(i)},
 \qquad v_{ij}=x_b y\ \text{at the reader of }ij ,
```

where a port uses its owner $b$. Values elsewhere are unrestricted except that for each group pair the maximum over **all** binary assignments of each of the three forms

```math
 H-v_{ij},\qquad H+v_{ij}-u_i,\qquad H+v_{ij}-u_j
```

is at most $s+\epsilon$ with $0\le\epsilon\lt1/2$. After collecting coefficients separately in each of these forms, let $W$ count distinct pairs of binary variables with nonzero product coefficient in at least one resulting form, counting a pair only once regardless of reuse. Must every such collection satisfy

```math
 W\ge \frac n2\left\lfloor \frac{n^2(1-2\epsilon)^2}{256}\right\rfloor\ ?
```
