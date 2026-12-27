# Three axes force parallel planes of binary points

**Candidate theorem.** Let $\lambda$ be the unrestricted normalized width of a four-coordinate cover with 32 labels. If $\lambda\lt99/211$, no binding axis of any optimal profile has six tight labels agreeing on the entire optimal face. Consequently $Q=K$ for binary entries for every sufficiently large alphabet, simultaneously on all residues. The proof covers equality at $38/81$ in [the earlier support bound](weights.md). Its conclusion is about tied labels, a weaker requirement than a lower bound on support.

## Weights and independent rows

Use [the model and face definitions](../sb-residues/faces.md) and the [normalization](weights.md#normalization). Suppose a binding axis $X$ has $c\ge6$ tied tight labels $C$. Close all families upward and give every label load $\lambda$ on each axis. Choose a vertex minimizing the common load in $X$. The tie persists. Its positive types include either all of $C$ or none of it. The other three equalized axes need only be feasible.

Collapse $C$ to one bit in each positive type of $X$, leaving $n=33-c$ coordinates. The resulting rows are linearly independent. Otherwise vary the positive masses slightly in a nonzero linear dependence. If the total mass changes, choose its increasing direction and renormalize, reducing every load and contradicting binding. If the sum is unchanged we have a segment through the vertex. This proves independence.

Scale all four axes by $1/(15\lambda-7)$. By the [strict projection bound](../sb-exchange/prices.md) and our upper hypothesis,

```math
0\lt z=\frac{32\lambda-15}{15\lambda-7}\lt3/8,\quad
N=32-15z,\quad u=15-7z .
```

Here $N$ is each axis's total weight and $u$ each label's weight. For types in different axes write $`a(T)=|T|-15`$ and $`E(S,T)=|S\cap T|-7`$. Both are nonnegative integers by slicing. The identities for weights $y_T$ in any axis are

```math
\sum_T y_T a(T)=z,\qquad
\sum_T y_T E(S,T)=1+u a(S). \qquad (1)
```

Types with $a=0$ are minimum. Types with $a\gt0$ are tall. In $X$ there are $r$ light minima of weights $x_i\le1$ and $j$ heavy minima of weights above one. Let $H$ denote total heavy weight and $B$ total tall weight. The heavy rows meet every other axis's minima in exactly seven by (1). All their excess must come from tall types there. Thus as in [the weight bound](weights.md#normalization),

```math
B\le z,\qquad H\le (1+u)z,\qquad
0\le\Delta=\sum_i(1-x_i)=r+H+B-N\le D=r-32+32z-7z^2 .
\qquad (2)
```

In particular $r\ge21$ because $32-32z+7z^2\gt20+63/64$. At least one positive row is tall, so $r+j\le26$. Also $j\ge1$, since $26+z\lt N$.

## At least 24 independent minima

If $j=1$ and $r\le22$, each of the 17 labels outside the heavy row occurs in at least $u-B\gt12$ light rows. At most $22\cdot15-17\cdot13=109$ light incidences are left inside. Some inside label occurs at most seven times. Hence $H\ge u-7-B\ge8-8z$. Against any tall type $T$ in another axis with $a=a(T)$ let $s$ be the heavy row's excess. We have

```math
(8-8z)s\le1+(15-7z)a,\qquad 3s\lt8a .
```

For the second inequality, if $a=1$ then $s\ge3$ violates the first. For $a\ge2$ even $s\ge8a/3$ violates it since $19-43z\gt 3/2$ (equivalently compare $64-64z$ to $45-21z+3/a$). Summing $3s\lt8a$ against all tall weights gives $3\lt8z$, impossible.

If $r=21$ and $j=2$, some label lies outside both heavy rows. It occurs in at least 13 light rows as above, and in at most

```math
u+\Delta\le4+25z-7z^2\lt13 .
```

Thus $m=r+j\ge24$ in every case.

## The plane of minimum projections

Project a minimum type $T$ in any remaining axis to its outside incidence vector $v$ together with the **count** of labels in $T\cap C$. Its sum is 15, so the outside binary vector determines the last coordinate. Dotting this projection with each of the $m$ minimum rows of $X$ gives the intersection counts. Prescribing these counts cuts out an affine space of dimension $n-m-1$ in the sum-15 hyperplane. Indeed the all-ones row is a linear combination of **all** support rows with positive coefficients by equal loads. It is independent of the minimum rows since there is a tall row, and the support rows are independent. We may work in the outside coordinates alone. Different prescriptions give parallel affine spaces.

Call a minimum clean if all $m$ intersection counts are seven. In each other axis the clean weight is at least $N-z-r=32-16z-r$. Every light row excludes weight at most one by (1), and heavy rows exclude none. If two minima have the same projection, they overlap in at least $15-\lfloor c/2\rfloor$ labels since their counts on $C$ are equal. Here $n\ge m+1$ implies $c\le8$, so such overlap exceeds seven.

* If $r=25$ then $m\ge26$ and the clean space has dimension at most zero. Yet the clean weight exceeds one on each axis. Fix one clean type and choose a second from a different axis meeting it in exactly seven by (1). Their projections differ.
* If $r\le24$ then clean weight exceeds two. We can choose three clean types from the three axes meeting pairwise in seven by successively excluding weight at most one per earlier type. These give three distinct binary points. They are affinely independent since a line contains at most two binary points.

The first case is impossible. In the second we must have $n=27$, $c=6$, $m=24$ and $r\le23$. The common direction space is a plane.

## How many parallel translates must also contain a triangle?

For each light row $i$ consider the minimum types with $E=1$ at $i$ and zero at every other minimum row of $X$. Pool their outside projections across the other three axes to form $P_i$. On each axis $Y$ let $w_i(Y)$ denote the weight of these types. By (1), $0\le w_i(Y)\le1$.

For any $Y$ we have the loss bound

```math
\sum_i x_i(1-w_i(Y))\le (1+u)z-H+\Delta\le D . \qquad (3)
```

Indeed, the left counts the light rows' weighted excess against the omitted types. Tall types of $Y$ can absorb at most $(1+u)z$ of weighted excess against all rows of $X$, including exactly $H$ from its heavy rows. For each minimum of $Y$ omitted with positive excess, the excesses $e_i$ on the light rows sum to at least two. By (1) the weighted sum $\sum_i x_i e_i$ is at most one. It is therefore at most $\sum_i(1-x_i)e_i$. Summing this last expression with the type weights costs at most $\Delta$ by (1) for each light row. Substitution of (2) gives (3).

If $P_i$ has at most two points, then $\sum_Y w_i(Y)\le2$. In fact, a projection used in two axes corresponds to overlap at least 12. By (1) the mass at that point in each axis is at most $1/5$, hence at most $3/5$ across all three. A point used by just one axis contributes at most one. Thus these indices lose at least one unit apiece across the three axes. By (3) their number is at most $3D+\Delta\le4D$. In particular the number of indices with three or more points is at least

```math
r-4D\gt4(20+63/64)-3\cdot23\gt14 .
```

Each such set spans a translate of the full plane by noncollinearity.

## Binary coordinates force low dimension

Let $V$ be the set of varying outside coordinates of the original clean triangle. The three full types have pairwise Hamming distance 16. Each varying bit contributes two to the sum of the three distances. Thus 24 bits vary, of which at most six are in $C$. Hence $`|V|\ge18`$.

On the clean triangle each varying coordinate has one of three nonconstant binary patterns up to complementation. Coordinates in the same class have identical or opposite linear parts on the plane, since its directions are spanned by the triangle differences. On **every** translate spanned by three binary points they still agree or complement as before. Both coordinates must vary because their linear parts are nonzero. A constant difference between varying bits must be zero and a constant sum must be one.

Consequently the clean triangle and **all** the sets $P_i$ spanning translates lie together in an affine space of dimension at most

```math
26-|V|+3\le11 .
```

But the affine map recording the $r$ light excesses takes the clean points to zero and each such $P_i$ to its own unit vector. Those images have affine dimension at least 15. This is impossible.

The [residue comparison](../sb-residues/faces.md#the-finite-comparison) and [small-group theorem](../sb-residues/four.md#two-ways-to-make-the-residual-price-exact) now give the stated conclusion. Every binding group has at most five labels in the same profile that attains the width price. The separate arrays can all be lifted on that residue.

## Scope of the checks

[Planes.lean](Planes.lean) checks the weighted loss step against multiple hits, the charge for missing triangles, the numerical heavy-row inequality and the binary translation rule. [planes.py](planes.py) checks the count ranges, the three-axis mass test and all possible nonconstant coordinate patterns on two triangles. The independence, geometric dimension, and assembly arguments are hand proofs. The tests do not enumerate covers.
