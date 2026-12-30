# What the multiplier requirement costs

Use [the price space and contact notation](../continuous-walls/contact.md) of the parent at `d12d8fa890cf6158ce1ed3726554104d74a76432`. There are $t$ selectors, a complete bipartite payload with $p,q$ labels on its parts, $m=p+q$, $n=t+m$, and $D=n(n+1)/2$. On the unit slice $W$ the scale is $\lambda=1$, the matrix $X$ ranges over a bounded positive box, and each $b_i$ is the vector of totals at the labels when every edge independently pays its weight in arbitrary proportions to its ends. Take the full family, or restrict it as specified. Write
```math
       L_{i,S}=b_i(S)-X(E(S))\ge0                                    \qquad (1)
```
for each selector and subset of labels. The right side of the subtraction uses the internal edges. This loss counts exactly the payments into $S$ on crossing edges. The common winning word has one selector and empty payload. The fixed penalty $P$ exceeds the maximum total weight. The linear price space reads the scale by the price of a selector divided by $P$.

## Two different optimization problems

In the physical problem take one nonempty polytope $Q$ and one common nonnegative factorization with $b$ coordinates of
```math
      h_C(w)+h_Q(w)-w\cdot(c+z)
       \quad(w\in W,\ c\text{ a word point of }C,\ z\in Q),            \qquad (2)
```
where $C$ is the binary singles and pairs hull on these labels. Use **one** column vector per sum across all rows. Every translation is included, even at prices where it loses. Let $`b_*`$ be the minimum over redesigns. Statements on a given width use no bound on the negative lift. Alternatively start with a real positive lift of an actual sum $C+Q$ or an outer set containing it with exact tested supports. A lift here can have free equations and unbounded fibers. Its optimal nonnegative multipliers $\alpha(w)$ and any fixed feasible preimages give the factors of (2). In the opposite direction the standard outer lift uses nonnegative coordinates $u$ and the equations
```math
        w\cdot y+\alpha(w)^\top u=h_C(w)+h_Q(w),\qquad w\in W .
```
Take a finite spanning subsystem of these affine equations. Columns give containment, and each equation certifies its upper bound, attained on the contained sum. The supplied row is itself a choice of optimal multipliers. See [the parent wall equivalence](../dense-mixtures/walls.md).

A comparison dictionary uses a finite label $\Gamma(w)$ and nonnegative coefficients such that **simultaneously** for all requested cuts
```math
       L(w)=\sum_{\ell=1}^b\alpha_\ell(w) G_{\Gamma(w),\ell}(L).
                                                                         \qquad (3)
```
Zero entries are allowed. A label can cover arbitrary sets, without convexity or continuity assumptions. The vector at the price is common to all cuts, including when the dictionary has choices at a tie. This is [the certificate convention (27)](../continuous-walls/patches.md). One choice in (2) uses a winning translation and the actual corresponding columns. Other dictionaries need only satisfy (3). They never replace a fixed column of (2).

In the second problem keep (3) but allow **arbitrary nonnegative real functions** in place of the multipliers. Call these features. Keep any specified information constraints $\Pi$ on labels and dictionary entries that tolerate padding by zero dictionary rows. Examples include bounds on label entropy, the sum of conditional support informations and the sum of conditional weak order entropies defined below. Let $k_\Pi$ be the minimum number of features. Let $b_\Pi$ minimize the physical width **requiring** (3) with the actual common multipliers under the same constraints. Use infinity for infeasibility.

**Author reduction.** With paid redesign,
```math
      \boxed{\max(b_*,k_\Pi)\le b_\Pi\le b_*+5 k_\Pi .}                \qquad (4)
```
The same statement holds starting with the least actual sum lift, using that model on both sides. For the wall-only convention with $2pq+1$ extra domain slacks in (27), use $k_\Pi\le b_\Pi+2pq+1$ in the lower estimate. The upper construction works for a wall lift too, with no need to read the extra domain entries. On the full family, converting a wall lift to a table costs $O(D)$ further inequalities as in the parent. The upper bound also holds with infima for information costs by applying it to each feasible witness.

## Five genuine inequalities for a bounded feature

The lower estimate is immediate. For the upper estimate a feature used with positive coefficient on some group is bounded there, since the corresponding loss in (1) is bounded and there is no cancellation. Set it to zero where unused. With finitely many labels all features can thus be rescaled to $0\le f(w)\le 1$ by a fixed positive constant per feature, with inverse change in its dictionary row. If actual dictionary entries must be preserved, instead keep a bound $M\gt0$ and use $M$ in place of one below.

Use a square pyramid in coordinates $(s,x,y)$ with
```math
             s\ge0,\qquad s\pm x\le1,\qquad s\pm y\le1.
```
All five are facets. Take two linear price forms $a,c$ strictly positive on the unit tests, independent together with the scale in the ambient price space. For example use two different payload weights. Project the pyramid to that price dual by the evaluation
```math
                 (2M\lambda+a+c)s+a x+c y .
```
The projection of the single pyramid is injective. On every unit test its tip $(1,0,0)$ uniquely wins. In the order of the four upper inequalities with plus before minus, **any** feature $0\le f(w)\le M$ gives optimal multipliers
```math
             (a+f,\ f,\ c+M-f,\ M-f).                                 \qquad (5)
```
Use zero on the lower inequality. The coefficients reproduce the three objective coordinates and the objective at the tip, so they certify the same support at every price. All four upper inequalities have different normals. The second coordinate alone carries the feature. Scale homogeneously on rays and use zero at the origin.

Take the product lift with one pyramid for each feature and project by summing. For an actual pair add the projected pyramids to **both** sides. Containment and exact tested supports persist in the outer model, and all old bends persist in the wall model because a maximizing summand point can be added to every old maximizing point. For (2) fix once for each enlarged sum a decomposition into an old sum and points of the pyramids. Use the old column and the five slacks of each such point. The dot product with (5) gives precisely its added deficit everywhere, regardless of the feature values. This includes all losing points and ties, and requires no boundedness of the old fibers. Append the features as in (5) to the old optimal multiplier vector. Place the desired dictionary on their second coordinates and set all other dictionary entries to zero. The added negative lift costs at most $5k_\Pi$ as well. This proves (4).

The construction uses no duplicate inequalities or identically tight coordinates. It does not claim that all paid extensions are minimal. Literal duplicate inequality rows can always be deleted by summing their multipliers in the physical model. The **lower bounds** below allow every possible multiplier choice even after deletion and redesign. For the abstract upper tests identical or positively proportional feature functions can be combined by adding the corresponding rescaled dictionary rows. For binary support information the new pattern is a union, whose conditional entropy costs at most the sum of the old entropies. For a constraint on *weak orders*, combining arbitrary rows can change the ordering, so we use (5) directly, with distinct facets. No assertion of monotonicity for weak orders under arbitrary row addition is needed.

## The limit of the reduction

The freedom in (5) belongs to a dependent set of optimal normals at a nonsimple tip. It leaves every fixed-column deficit unchanged. Equations (3) can therefore express an auxiliary factorization entirely separate from how (2) pays for columns. This is a cost comparison up to a constant and an additive term. It gives no claim about the particular multipliers at a width-minimizing lift with no allowance for extra inequalities. A lower bound on $k_\Pi$ constrains bare physical width only with an argument producing such a $\Pi$ at controlled cost in every relevant design. Conversely an upper bound on $k_\Pi$ alone does not provide any starting lift for (2).
