# Many long conjunctions inside one seed

Let $h$ test containment of a qualifying support $`S=P(I)`$ of size at least $s$ in the [polynomial image family](overlap.md). Fix any positive integer $L$ independent of length. Take $L$ independent uniform polynomials of degree below $c$, their images $`Y_i`$, and $`U=\bigcup_{i=1}^L Y_i`$. With probability $`1-o(1)`$ there are $`X\subseteq U`$ and disjoint sets $`K_i\subseteq X\cap Y_i`$, each of size at least $`k/3`$, such that

```math
X\setminus\bigcup_i K_i\ \subseteq\ W\ \subseteq\ X
\quad\Longrightarrow\quad
h(W)=\bigvee_{i=1}^L [K_i\subseteq W]. \qquad (3)
```

The sets $`K_i`$ can depend on *all* the polynomials. The fact that each lies in its specified image will be needed when locating omitted coordinates.

## Every support has a unique row

With probability $`1-o(1)`$ the $`Y_i`$ qualify. The expected number of equal pairs of evaluations within one row is $`\binom{k}{2}/m=O(1)`$ by interpolation. Its deficit in distinct values is at most this many pairs. Also $`|Y_i\cap Y_j|\lt c`$ for every $`i\ne j`$ with probability $`1-o(1)`$, since the expected number of equalities between two rows is $`k^2/m=O(1)`$ and $L$ is fixed.

For a fixed index $i$, a qualifying support $`S\subseteq U`$ that meets $`Y_i`$ in at least $`k/(2L)`$ points must satisfy

```math
|S\setminus Y_i|\lt c \qquad (4)
```

except on an event of probability $`o(1)`$ **for the existence of any such violation**. To prove this, fix a polynomial $P$ with support $S$ and expose $`Y_i`$. If $`|S\setminus Y_i|\ge c`$, take any deterministic $c$ of those outside points. They must all occur among the other rows. Assign each a row and evaluation argument. Consistent assignments give distinct positions within each row and hence probability $`m^{-c}`$ by independence and interpolation. The conditional probability is at most $`((L-1)k/m)^c`$.

Sum over all $`m^c`$ polynomials, including multiplicities of supports in the upper bound. The average probability of the large intersection with $`Y_i`$ is bounded by [(1)](overlap.md) because the average is exactly over an independent uniform polynomial. Thus the probability of any violation for any row is at most

```math
L m^c\, m^{-3c/5+o(c)}
 \left(\frac{(L-1)k}{m}\right)^c
 \le m^{-c/10+o(c)}=o(1).
```

This use of the average over the first polynomial is essential. For a specified polynomial we did not assume the two-random-image estimate.

Every qualifying support inside $U$ has such a large intersection with at least one row by its size. For large lengths (4) cannot hold for two rows, since then $`|S|\lt 3c`$ by their intersection bound, contrary to $`s\gt3c`$. Assign each support its unique row. This assignment is given by the full sampled sets and does not change when $U$ is thinned. Every row has at least its original image as a support.

## One common minimization

Choose $`X\subseteq U`$ inclusion-minimal subject to containing a qualifying support assigned to *each* row. Fix such witnesses $`S_i\subseteq X`$. Define

```math
K_i=(S_i\cap Y_i)\setminus\bigcup_{j\ne i} S_j .
```

These sets are disjoint. Each $`S_j`$ for $`j\ne i`$ contains fewer than $`2c`$ elements of $`Y_i`$, by (4) for row $j$ and the pairwise intersection bound. Therefore

```math
|K_i|\ge s-c-2(L-1)c\ge k/3
```

eventually. Every element of $`K_i`$ belongs to **all** supports of row $i$ inside $X$. If some such support avoided this element, deleting it would retain that support and each of the other fixed $`S_j`$, contrary to minimality of $X$.

It follows that any witness in $`W\subseteq X`$ requires the whole corresponding $`K_i`$. Conversely the pins in (3) and all of $`K_i`$ suffice for $`S_i`$, since $`S_i`$ is disjoint from every other $`K_j`$. This proves (3). Minimizing the rows separately would give no such assurance about other witnesses.

An invertible affine map applied to the entire configuration preserves qualification and containment by postcomposition. In particular (3) still holds with all its sets relabelled. It is enough to keep any specified subcollection of the conjunctions, disabling the others by deleting their private sets.
