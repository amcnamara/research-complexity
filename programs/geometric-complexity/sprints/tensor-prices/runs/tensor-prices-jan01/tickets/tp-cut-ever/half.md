# Paying exact columns without taking the winner hull

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. See [the full table on winners](ever.md) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2`, [the expensive deletion](hull.md) at `c886368ac340aaaa403fbbc04b8fa62933dd536a` and [the same-size comparison after redesign](same.md) at `21ce4cddcb40f7688b855c9bd046dfeeaced3fc6`. Here the question is what can preserve a **given** payment, with no increase in width.

## A condition on the replacement body

Let $P$ be the original body, $E$ the vertices winning at any actual law and $`H=\mathrm{conv}(E)`$. Suppose $R$ is a polytope with

```math
 H\subseteq R\subseteq (1-\delta)P+\delta H,\qquad 0\lt\delta\le1.       \qquad (9)
```

Pay the actual lift cost of $R$. Then **every** mixed table factorization at scale $L$ on $P$ pays the full exact table at scale $`L/\delta`$ on $R$, with its original row factors. Indeed each vertex $v$ of $R$ has a fixed expression $`v=(1-\delta)p+\delta z`$ with $`p\in P`$, $`z\in H`$. The supports agree on all laws. With deficits in original units, use

```math
 S_{(L/\delta)R,x,(L/\delta)v}
 = \big(M_x+L T_{P,z}\big)
    +\frac{L(1-\delta)}{\delta} T_{P,p}.                              \qquad (10)
```

The first term interpolates among paired winner columns. The second uses only zero-word columns, interpolated among **all** vertices of $P$. This also works directly in physical space, with coincidences and all words.

For $`H\subseteq R\subseteq P`$, existence of some positive $`\delta`$ is equivalent to $R$ missing every face of $P$ disjoint from $E$. Indeed a face containing a convex combination with positive weight from $H$ contains a winner. Conversely, the minimal face containing each vertex $v$ of $R$ must contain a winner. Since $v$ lies in its relative interior, one can move a small positive distance from $v$ away from that winner within the face, or simply use $v$ when it equals the winner. This gives a positive weight in (9) at each vertex. Take the minimum over the finite list and use convexity.

## A linear lift suffices on the expensive example

Use the **first**, unguarded $Z$ from [the boundary construction](hull.md#why-just-the-boundary-can-be-expensive). For any simple graph $G$ on $`\ell`$ nodes with edges $A$ we construct (9) with $P=Z$, $`\delta=1/2`$ and $`O(1+\ell+|A|)`$ inequalities. Thus even on the family with $`\mathrm{xc}(H)\ge 2^{\Omega(D/\log D)}`$ we can take $R$ of cost $O(D)$ and pay the exact table by (10). No assumption about the width of the supplied factors is made.

Recall $`Z=Z_0+[0,e]`$. The whole upper part $`e+Z_0`$ belongs to $H$. All remaining winning vertices are on the bottom at prices with $p=0$ and $h=1$. On this price face use centered coordinates $`s_i=t_i(w)+1/2`$. The node and edge readings there are

```math
             x_i=s_i-1/2,\qquad x_{ij}=-s_i-s_j .
```

Consider the bottom points $`\sum_i a_i t_i+\sum_{ij\in A}a_{ij}b_{ij}`$ given by

```math
 -1/2\le s_i\le1/2,\qquad
 0\le a_j\le1,\qquad a_j-1\le x_j\le a_j
       \quad (j\text{ any node or edge}).                            \qquad (11)
```

Call the image $`R_0`$ and put $`R=\mathrm{conv}(R_0\cup(e+Z_0))`$. The upper part has an interval lift. For the hull give each lift a nonnegative weight, sum the weights to one, homogenize all inequalities and equations by its weight and add the outputs. Both lifts are bounded so zero weight contributes only zero. This costs at most $`2+2\ell+6(\ell+|A|)`$ inequalities.

Every bottom winner is retained. Clip the original centered coordinates to $[-1/2,1/2]$. This is an odd nondecreasing map, so it preserves both weak signs of every sum $`s_i+s_j`$ by comparing $`s_i`$ with $`-s_j`$. For a selected node it sends $`s_i\ge1/2`$ to $1/2$, permitting the selection at a tie. Every unselected node stays allowed. All readings now have magnitude at most one and hence the winning endpoint bits satisfy (11). No law beyond the box of the construction is needed for the clipped values.

## One threshold for all segments

Fix any lift point of (11). Choose $U$ uniformly from $(0,1/2)$ and put

```math
 S_i=\begin{cases}
     1/2 &s_i\ge U,\\[0pt]
     -1/2 &s_i\le -U,\\[0pt]
     0 &\text{otherwise}.
     \end{cases}
```

Use this **same** threshold at every node. The resulting price in the pair-zero face has $`t_i(w)=S_i-1/2`$, unused coordinates zero. It exists by the legal box property. This is a finite convex combination, since only finitely many thresholds change the values. It describes points of the hull and contributes no extra randomness to the factorization.

Write $`X_j`$ for the rounded node and edge readings. Since $`\mathbb E S_i=s_i`$, we have $`\mathbb E X_j=x_j`$. The rounding map is again odd and nondecreasing, so no edge score reverses sign, including at zero. Node scores remain nonpositive, and a zero node score stays zero. All nonzero scores have magnitude at least $1/2$. Thus

```math
 p_j=\Pr(X_j\gt0)\le2\max(x_j,0)\le2a_j,\qquad
 n_j=\Pr(X_j\lt0)\le2\max(-x_j,0)\le2(1-a_j).
```

At a positive score the segment endpoint is forced to one, at a negative score to zero. On ties use any fraction of the segment. The set of possible expected fractions is therefore $`[p_j,1-n_j]`$. It meets $`[2a_j-1,2a_j]`$ by the two bounds. Choose $`u_j`$ in the intersection by fixing one fraction on all ties of that segment. These choices are simultaneous because every segment of a Minkowski sum can use its own maximizing point at the common price.

The expected point with coefficients $`u_j`$ belongs to $H$. The remaining coefficients $`2a_j-u_j`$ lie in $[0,1]$, giving a point of $`Z_0`$. This proves $`R_0\subseteq(H+Z)/2`$. The upper part already lies in $H$, so (9) holds for all of $R$.

### Why the fraction is sharp for this lift

Take a clique of size $`q\ge2`$. In (11) put all $`s_i=0`$, all node coefficients $1/2$ and all edge coefficients one. Its score under the functional $L$ from the boundary construction is $`|A|`$, the common maximum on $Z$ and $H$. Hence any (9) decomposition of the point must use the maximizing face on each side with positive weight. After removing the fixed edge sum, the sum of the clique node coefficients there is at most $q$ on $Z$ and at most one on $H$. Consequently

```math
             q/2\le(1-\delta)q+\delta,\qquad
             \delta\le\frac{q}{2(q-1)}.
```

One can append a disjoint clique of order $`\lfloor\sqrt{\ell}\rfloor`$ to each of the bounded-degree graphs used in [the lower bound](hull.md#why-just-the-boundary-can-be-expensive), choosing the ambient size for the enlarged node list. The edge count stays linear in the original order and projection of the new independent set polytope retains the old one. Thus no larger fixed fraction works uniformly **for this particular relaxation**, even on an exponentially costly family. This is no obstruction to other relaxations.

## The remaining charge on an arbitrary witness

There is a smaller set of forbidden faces if we keep the row cone instead of insisting on the particular column map (10). The following is a direct adaptation of [the marked facet argument](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) at `24cfbd204aaf82581923ec9ffea2e5de8a640bff`. Work in pair space, using the [mixed table cone (3)](ever.md#same-size-geometric-criterion) for $P$. For a cone $C$ satisfying (3), list the distinct faces

```math
 \mathcal F_C=\{ F_P(y):(y,h_P(y))\in C,\quad y\notin W\}.
```

They are all disjoint from $E$. For $`H\subseteq R\subseteq P`$, the cone is an exact contact certificate for $R$ after some dilation if and only if $R$ misses every face in this list. Indeed the graph on all legal prices is unchanged. At any point of the cone $`t\ge h_P(y)\ge h_R(y)`$, and equality throughout is possible precisely at an original contact with $`R\cap F_P(y)\ne\varnothing`$. Use the full version of (3). This describes exact certification on the **whole supplied cone**, which can be stronger than requiring exact factors only at the actual rows.

For each listed face choose one witnessing direction $`y_F`$. Take the finite strictly positive matrix

```math
 A_{F,v}=h_P(y_F)-y_F^\top v\qquad(F\in\mathcal F_C,\ v\in E),
 \qquad s(A)=\min_{\eta\gt0}\mathrm{rank}_+(A-\eta\mathbf1\mathbf1^\top)
```

over nonnegative remainders, with zero cost for the empty list. If $u$ is the least lift size of such a replacement keeping $C$, then

```math
 s(A)-1\le u\le\mathrm{xc}(P)+s(A),\qquad
 B(n)\le\mathrm{xc}(P)+\mathrm{xc}(C)+s(A).                          \qquad (12)
```

For the upper bound use a lift of $P$ and a nonnegative vector of length $s(A)$. Equate the vector of slacks at the variable point, reduced by the common $`\eta`$, to the left factor times this vector. The columns of the right factor lift all of $E$, and every listed face is missed. For the lower bound take the least gap of an eligible $R$ to these supporting hyperplanes. It is positive by compactness for a nonempty list. The inequalities shifted by that much are valid on $R$. Fixed preimages of $E$ and affine duality yield the bound, with one extra unit for constants. The same two lift estimates with **all** faces disjoint from $E$ give the price test for (9).

Minimizing the final right side in (12) over $P,C$ gives **exactly** $B(n)$. Indeed start from an exact solution and form the cone using all columns as in [the full contact proof](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. Then the list is empty. This identifies the residual positive subtraction for the chosen inner body and comparison cone. It does not establish polynomial cost for this subtraction on **every** such pair.

## Verification and limits

The upper construction for (9) concerns the bare zonotope only. The proof does not extend it to the guarded sum with an arbitrary preexisting body. The expensive exact hull thus cannot itself decide whether the weaker lift exists cheaply in general. The first remaining test for this route is to bound (12) on a supplied simultaneous comparison, or separate that particular charge from the original cost. Polynomial overhead after unrestricted redesign was addressed separately in [the continuous transfer](same.md#the-bounds).

[Half.lean](Half.lean) checks the factor of two bound on forced endpoint probability on a finite partition, the simultaneous scalar feasibility for ties applied to each segment, and the payment identity (10). All three trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. The embedding, threshold and common sign argument, convex geometry and charge (12) are by hand. This is an author deduction, with the same search limitations as in [the deletion analysis](hull.md#sources-and-verification). No independent review or priority claim.


[Exact grid checks](half.py) cover 10,750 node or edge and coefficient cases with all thresholds integrated exactly. For $`s_i=1/4`$, $`s_j=-1/4`$ and $`a_{ij}=0`$, independent thresholds would force the edge endpoint with probability $1/4$ despite its zero budget. The common threshold keeps the tie.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-ever
python3 -B "$d/half.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Half.lean")
```
