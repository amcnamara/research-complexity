# A sharp collapse on two payments inside the box

Keep the [fractional box](mesh.md#apply-this-at-the-finite-fractional-budget) at any allowed fixed positive contrast and sizes $p,q\ge2$, $t\ge1$. This is an adverse instance for the [local test (7)](balance.md). It shows why numerical control of the projected directions matters even with stable supports and a fixed section of the orthant. On the example one can also calculate the minimum after redesign.

## A rectangular face of actual prices

Let $L=1-\delta$, $A=L/2$. Fix every edge weight at $L$. Pay all edges to the right at selectors other than the first. At the first selector order the vertices in groups

```math
 \{a_1,j_1\},\quad \{a_2,j_2\},\quad
 \text{remaining labels in singleton groups}.
```

Pay edges between groups to the later group. On the first paired edge pay $y$ to its left end, on the second $A+x$ to its left end, the remainder to the right. Denote the resulting price by

```math
 w(x,y)=w_0+x d+y e,\qquad -A\le x\le A,\quad 0\le y\le L.
```

Each of $d,e$ has two opposite unit entries in selector-payload coordinates. They are orthogonal, with $`\|d\|_2=\|e\|_2=\sqrt2`$, and $`w_0`$ is orthogonal to $d$. Indeed the two second-group labels receive equal totals at $x=0$. These directions belong to the tested span.

This is an exposed face. On the all-low weight face maximize a sum of totals weighted by strictly increasing group positions at the first selector and by a larger value on right than left labels at all others. Only the two within-group payments remain free. The all-low face itself is exposed by minus the total weight. A sufficiently large multiple of this last objective enforces it before maximizing the positions, by comparison at the finitely many price vertices.

Let $`s_w(b)`$ be the ordinary loss of word $b$ at price $w$, extended linearly on the price span using the fixed reference winner. Put $`w_o=w(0,-L)`$ outside the face. Then

```math
 \min_b s_{w_o}(b)=-L .                                              \qquad (11)
```

Indeed the coefficient of $y$ for any word is the first selector bit times the difference of the bits on the first paired edge. At $y=0$ all losses are nonnegative. The word with just that selector and $`a_1`$ on has loss $y$.

## A forced radius with four prescribed coordinates

For $0\lt\varepsilon\lt A$ set $`w_\pm=w(\pm\varepsilon,0)`$ and $`w_i=w(0,L)`$, with $i$ indicating the inward price. Prescribe their row vectors, respectively,

```math
 f_+=(1,1,0,0),\qquad f_-=(0,0,1,1),\qquad f_i=(1,0,1,0).
```

The additional vector $`f_o=f_++f_- -f_i=(0,1,0,1)`$ is nonnegative, with $`w_o=w_++w_- -w_i`$. For any common factorization using these rows, write $`H_\pm,H_i`$ for the added supports. At any translation $z$, dot the column of the losing word from (11) with $`f_o`$. Also use the common winning word with $`f_i`$. Nonnegativity gives

```math
 H_++H_- -H_i-L\ge w_o\cdot z,\qquad H_i\ge w_i\cdot z .
```

Add them and use each maximizing translation $`z_+,z_-`$ in turn. Since $`w_o+w_i=2w_0`$ and $`H_\pm=w_\pm\cdot z_\pm`$, averaging yields

```math
 L\le\varepsilon d\cdot(z_+-z_-),\qquad
 \mathrm{diam}_2(Q)\ge L/(\sqrt{2}\varepsilon).                      \qquad (12)
```

This is projected diameter. In (6) send half of each of $`f_i,f_o`$ to each of the two groups $+,-$, with $`\beta_+=\beta_-=1`$. Total reward is $L$ and group imbalances project to $\mp\varepsilon d$.

**Exact attainment.** Take $M=A/\varepsilon$ and the segment $z(\tau)=\tau M d/2$ for $-1\le\tau\le1$. Evaluations are $M\tau x$. Its diameter is the lower bound (12), and it costs two inequalities. For a fixed word and translation set

```math
 p=s_{w_+}(b)+A(1-\tau),\quad m=s_{w_-}(b)+A(1+\tau),\quad
 i=s_{w_i}(b),\quad o=s_{w_o}(b)+L .
```

Here $p,m,i,o$ denote the four local values. They are nonnegative and $p+m=i+o$. With $a=\min(p,i)$ the single vector

```math
 (a,p-a,i-a,m-i+a)                                                   \qquad (13)
```

is nonnegative and realizes all four dot products. In particular (12) charges every possible redesign of the addition and the columns **while these row relations are held**. Neither the size of a supplied segment nor an optimizer count alone would establish it.

## Nested grids with no changing zero patterns

For $N=2,4,8,\ldots$ take $x=A k/N$ for $-N\le k\le N$ and $y=L l/N$ for $0\le l\le N$. Put $\varepsilon=A/(2N)$. The two bottom prices $`w_\pm`$ are now **absent**. Use the four vectors above in the first four coordinates of a nine-coordinate list and assign the five other unit coordinates to

```math
 (0,0),\quad (A,0),\quad (-A,0),\quad (A,L),\quad (-A,L).
```

On the bottom edge at nonzero $x$, interpolate the vector $`f_+`$ or $`f_-`$ at the virtual point $\pm\varepsilon$ with the same-sign end vector, using weight $`(|x|-\varepsilon)/(A-\varepsilon)`$ on the end. At zero use the center vector. On the top edge interpolate $`f_i`$ with the same-sign end using weight $`|x|/A`$ on the end. Interpolate bottom and top at weight $y/L$.

For the columns extend (13) by the five actual paired values at the five indicated prices. The ordinary loss is affine and the added support is $`M|x|`$, affine on each half. This proves the common factorization for all words and all segment points.

**The lower bound is still sharp.** The row span is fixed. It contains the five unit vectors and $`f_i`$, and contains $`f_\pm`$ by extrapolation from the actual bottom points at $\pm A/2$ and the ends. This fixed choice of eight anchor prices gives bases with bounded inverses on their span since the coefficient of $`f_\pm`$ is at least $1/2$. The orthant section is fixed as well. In the first four coordinates it is the cone on the four displayed rays, equivalently $`v_1+v_4=v_2+v_3`$ in the orthant. Their price projection sends $`f_\pm`$ to $`w_\pm`$ by the same extrapolation.

Apply (8) of the [row criterion](balance.md) to any feasible redesign retaining these rows. The common height at each virtual ray dominates evaluations of every retained optimizer on that ray. An optimizer for the actual anchor at $\pm A/2$ gives equality on the two interpolated rays separately, since the two nonnegative deficits sum with strictly positive weights to zero. Thus the height on $`f_\pm`$ equals $`w_\pm\cdot z_\pm`$ for these chosen optimizers. The inequality on $`f_o`$ uses (11) and the one on $`f_i`$ uses the reference word. This gives (12) verbatim. No extra price has been inserted into the table.

The rows differ by $O(\varepsilon/A)$ in maximum norm from the rule obtained by setting $\varepsilon=0$, uniformly over each grid. They have the very same supports there, including across nested grids for every old price. Indeed every nonzero bottom coordinate $`|x|`$ is at least $2\varepsilon$, and end weights equal one exactly at the ends. Nevertheless the least compatible projected diameter is $2\sqrt2 N$. The projection of the virtual rays coalesces even though the basis remains well conditioned.

## Minimum with unrestricted redesign on this face

On the entire rectangle four corner vectors suffice with zero addition. For each price use its four bilinear interpolation weights, and for each word use its four ordinary corner losses. This realizes every affine loss.

Four factors are necessary already on any of these grids. The ordinary price rank is three since $`w_0,d,e`$ are independent. At width at most three, differences of word columns at a fixed translate force the space of all linear price evaluations to equal the column space of the row matrix. The added support values must then also be a linear evaluation on the list, by using the reference column at a fixed translate. Since the grid contains the average of the corners, any optimizer there optimizes all four corners. At this common translate ordinary slacks remain. Four words give the four functions

```math
 y,\qquad L-y,\qquad A+x,\qquad A-x.
```

Use the first selector alone with either endpoint of the first edge, or with both first-group labels and one endpoint of the second edge. The positive entries at the four corners form an eight-cycle in the row-column incidence graph. Any nonnegative product has support a rectangle covering at most two of these entries, as there is no four-cycle and each degree is two. This requires four products. Thus even at **minimum width** uniform diameter zero is feasible on the face.

### Inserting the example in full finite menus

One can see this defect even in budget (4) up to a constant number of extra factors. Take arbitrary finite prices off the rectangle together with the grid. For the former let a witness of width $r$ use addition $Q'$. Translate $Q'$ so every point of it loses to the segment on the whole rectangle and also has evaluation at most zero at $`w_o`$. First subtract a large multiple of the functional reading the unit penalty scale, which reads one also at $`w_o`$. Then add a large multiple of the affine functional zero on the rectangle and positive on all the other menu prices, homogenized by this scale. Such a functional exists by exposure, and vanishes at $`w_o`$ by affine continuation. By finiteness, this second step can ensure every translated point of $Q'$ beats both segment endpoints at every off-face menu price.

Use the convex hull of the translated $Q'$ and the segment. For each column at a point of $Q'$ the three true special slacks are nonnegative and the extrapolated slack at $`w_o`$ is nonnegative by (11) and the bound on its evaluation there. Their sum identity still holds, so (13) and the extra five entries serve the grid. The off-face rows keep their old factors on $Q'$. For an endpoint column on those rows use the old column at a fixed point $`z_*`$ of the translated $Q'$ with the same word. Add $`w\cdot(z_*-z_{\rm end})`$ using one nonnegative coordinate per endpoint. Interpolate once per hull point. This costs $r+11$ factors, and the grid still forces (12) for these rows. With an empty off-face list the segment alone suffices.

This insertion permits any resolution off the face, so the menus can approach the entire box. It produces deliberately bad rows. It says nothing about necessity of (12) for a new choice of rows on the full box.

### The first switch in the supplied rounding construction

A separate source of growing diameter occurs in the literal [grid construction (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55`. Include the feasible branch $x=0$ with $y=j\gamma/m$ for $0\le j\lt m$, where $\gamma=1/(1024n)$. The first left total is $y$. Every shift of the rounding grid has a raw total at distance at most $\gamma/(2m)$ from a boundary. Thus its common positive safety margin $\xi$ is at most $\gamma/(2m)$.

Use a normalized first binary search clip with first gate $\max(0,(y-\theta+\xi)/(2\xi))$ at unit scale, with the threshold homogenized by the penalty. In the [backward weighting of the gate lift](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`, keep the other masses fixed and put the first gate's entire mass on one branch or the other. That mass is at least one. This gate has no gate predecessors. Thus these two points of the unscaled gate polytope differ in evaluation on direction $e$ by at least $1/(2\xi)$. Its projected diameter is at least $m/(\sqrt2\gamma)$, also after a final scale of at least one. This is about this normalization of the supplied polytope. The signed relation leading to (12) is stronger for its prescribed rows because it already minimizes over all additions.
