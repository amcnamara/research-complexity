# One positive lift when the aggregate price moves too

**Candidate.** Keep the actual wiring, the actual integer aggregate and every observed column of [dense-orders](../dense-orders/result.md). In its compressed display $(M,A,u)$, even testing on **open neighborhoods** of both whole price boxes, the minimum positive inequality count with arbitrary negative summand is $\Theta(D\log D)$ for the local containment test below. This includes exact numerical slacks with one lift for all columns and equality of whole exposed sum faces at ties. The negative summand is fixed across the tests. Its complexity is uncharged.

Use [the shear, hypotheses and table](array.md) with $D$ the displayed dimension, $`d=p^2`$, $d\le D\le d+2$, $m=\Theta(p)$ and $P$ the actual hull in $(M,g,u)$. For all prices write

```math
w=(-z,\gamma,\mu),\qquad
w\cdot X=-z\cdot M+\gamma g+\mu u.
```

The original price on $u$ is $`\gamma\lambda_*+\mu`$. No price is tied to another by an equation in the open sets below. At $\gamma=1$, the old and new boxes have $`\mu=-\lambda_*`$ and $\mu=0$, respectively.

## The exact test

Choose polytopes $Q,R$ once, with $P+Q\subseteq R$. Require $`F_R(w)=F_P(w)+F_Q(w)`$ for all $w$ in the tests. Charge the number of inequalities in an ordinary real lift of $R$, allowing free equations, projection and arbitrary fibers. This is a necessary consequence of any all-price identity, and an outer comparison in its own right.

For each anti-diagonal $c$ sort its prices in increasing order and let

```math
s_{c,k}=\gamma H(k)-\sum_{i=1}^k z_{c,(i)},
\qquad H(k)=k(k+1)/2,\quad 1\le k\le j_c ,
```

where $`j_c`$ is its length. Use the $d$ such scores and a single score zero. The order refers only to array prices. In the following open set $\mathcal W$ require

```math
\gamma\gt0,\qquad
\|z\|_\infty\lt (p+1+1/(2d))\gamma
```

and at least one of the following.

* **Near the switch**, $`2m|\mu|\lt\gamma`$.
* **On the empty side**, $\mu\lt0$ and $`s_{c,k}+4k\mu\lt0`$ for all nonempty prefixes.

These strict conditions include the entire closed array box $`\|z\|_\infty\le(p+1)\gamma`$ at each of the two prices, hence every rank box of radius $\gamma/4$, its boundaries and the price ties between boxes. At the old price use $H(k)/k\le(p+1)/2$ and $`\lambda_*=2L^3`$. The one-unit drop $\mu=-\gamma$ on the parent's rank hull enlarged by the unit cube after normalization is also on the empty side. On narrower boxes $`\|z/\gamma-\rho\|_\infty\le1/m`$ about any rank array $\rho$, the two open sets cover **all** $\mu\le0$, since $`s_{c,k}\le k\gamma/m`$.

## True prefixes throughout the test

The wrong records are strictly excluded on $\mathcal W$. Indeed in [the parent choice of the scale](../dense-orders/result.md) the integral gap $`B=L-\|H\|_1`$ is at least $2+(p+2)d$. The score of any wrong generator is at most

```math
-\gamma B+d\|z\|_\infty+m\max(\mu,0)\lt0 .
```

The prepared empty generator scores zero. On the empty side, each nonempty prepared $k$-set has $u\ge4k$ and hence negative score. Near the switch, take any nonempty winning set $S$ of size $k$ on one diagonal. For each $e\in S$ compare to deleting it. For each $f$ of the same diagonal outside $S$ compare to adding it. The competitors exist and their tags differ from the winner's by at most $m$. Thus

```math
z_e\le k\gamma+m|\mu|,\qquad
z_f\ge(k+1)\gamma-m|\mu| .
```

The first bound is strictly below the second. Even at equal array prices every winning set is therefore a prefix of **any** compatible sort. This argument allows ties between sizes, between diagonals and with the empty choice. It also identifies a gap in extending it. At $`2m|\mu|\ge\gamma`$ these inequalities need not order selected and unselected positions strictly.

## A single refinement and a single summand

Use a fixed sorting network per diagonal, form all the $`s_{c,k}`$ by shared running sums and compare against zero each defining expression in the description of $\mathcal W$, including the two linear bounds for each array entry and each sign in the bound for $\mu$. Append [the integer-shift comparison](refinement.md) to the list of $N=d+1$ scores, with the actual price $\mu$ and shift bound $m$. Retain all maxima as in that lemma. Call the positive polytope $K$. Sorting the diagonals takes $O(d\log(2p))$ comparisons, the guards take $O(d)$, and the two further sorts, caps and folds cost $O(d\log(2dm))$. Each comparator uses a single physical maximum, with its other output obtained linearly. No part of the graph is replicated for a tied order, hidden completion, negative column or choice of integer shift.

Fix any vertex normal cone of $K$ meeting $\mathcal W$. One order on each diagonal is valid on the whole cone. Choose one of the two strict sets that the cone meets. On the entire cone the corresponding guards are weakly on the required side. More precisely the intersection with that strict set is dense in the cone, since along the segment from any point of the cone toward a point in the strict set each required expression becomes strict immediately. The expressions are linear on this cone.

On the empty side take the prepared empty point. For the other set, fix the actual prepared record of every prefix in the chosen orders, including empty. These points are fixed because the displayed tags are fixed before pricing. Their scores are $`s_i+\mu u_i`$ with **integers** $`0\le u_i\le m`$. Every pair has a fixed weak order on the entire cone by (1) of [the comparison](refinement.md). Thus there is one point weakly best among the list throughout. For instance take any maximizer at a relative interior point, where any tied difference of fixed weak sign must vanish identically. By the preceding prefix argument it maximizes over $P$ on the dense strict set, hence on the entire closed cone by continuity.

Apply (2) of [the local summand comparison](refinement.md). It supplies $R=aK$ and one $Q$ giving the required containment and full sum faces. In particular

```math
h_P(w)=a h_K(w)-h_Q(w)\quad(w\in\mathcal W),\qquad
\mathrm{xc}(R)\le 2G=O(D\log D).
```

The physical maximum count $G=O(D\log D)$ applies to the positive support, or to the scalar model allowing an uncharged final convex subtraction. The comparison does not charge zero for computing $`h_Q`$ inside a fully paid circuit. The sign split, the gap comparisons and the scaling proof give rational positive lift data of polynomial bit length. The existence argument can use a hull of exponentially many negative points. No generation bound for that term follows.

## The common numerical table

Take any $X\in P$ and **any** $q\in Q$. Fix one feasible lifted point over $X+q$ in the positive lift. For each price take optimal support dual multipliers. Evaluating on that lifted point's inequality slacks gives their nonnegative inner product

```math
h_R(w)-w\cdot(X+q)
=(h_P(w)-w\cdot X)+(h_Q(w)-w\cdot q).
```

The identity holds simultaneously for all test rows and columns. A single extra constant column factor permits any loose nonnegative excess $`t-h_P(w)`$. A further prescribed polytope $J$ can be added to **both** sides with at most $`\mathrm{xc}(J)`$ extra inequalities. The construction needs freedom to choose the original $Q$.

Conversely the [all-column zero-set argument](array.md) gives at least $`\log_2 B_p=d\log_2 p-O(d)`$ factors or positive inequalities for **every** choice of $Q$. The stronger coefficient for a lift follows conditionally from [the parent's continuous box test](../dense-orders/boxes.md). The order is sharp even though one selected point per original column alone can give rank one. Thus numerical values on these neighborhoods cannot force $\omega(D\log D)$ on the positive side, even imposing all the tied faces in the fixed compressed display.

**Scope.** This is an upper bound for local tests. The price family does not include every objective, every intermediate switch price on the largest boxes or independent prices on deleted readings. We have not derived $P+Q=R$ globally. We have not bounded the minimum total cost of two lifts for the actual aggregate on $\mathcal W$. Those are different requirements. The interval enlargement in [the first test](array.md) fails the ambient face requirement even at a singleton prefix. In this proof no genuine tag was changed.
