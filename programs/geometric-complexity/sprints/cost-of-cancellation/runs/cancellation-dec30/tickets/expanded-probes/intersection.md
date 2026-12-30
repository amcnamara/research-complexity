# All prefix splits can miss a single conflict price

**Author result for [faces](../../../../../../OBLIGATIONS.md).** With $`n=2k`$ the original outer intersection over **all** eligible splits gives at least $`k/4`$ on a binary menu of true value one. The exposed projected target here is just a simplex. The gap survives every common addition. A redesign can remove it. Separately, one extra inequality per tested split repairs the old closed unit ball. A refinement of the branches reaches the open ball of radius four at the same asymptotic lift cost.

Use the [old outer control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) and [conflict rows](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The [launch brief](../../../../SPRINT.md) already gives the intersection argument for open unit balls. Here and below all prices act on singles and unordered pairs. Each lift is real with affine equations free. Support means the maximum scalar score, and a face contains every maximizing point.

## The relaxation being tested

Write $`C_n`$ for the convex hull of words with their actual pair products. In a split with $`t\ge1`$ selectors and $`m=n-t\ge2`$ payload labels denote singles by $`y,x`$ and pairs by $`Y,X,Z`$ in selector, payload and cross order. Let $`T_S`$ be the convex hull of the following branches for selector set $`S`$, on the unit cube.

* At count $`l\ne1`$ require only $`\sum y=l`$ and $`\sum Y=\binom l2`$ with $`0\le l\le t`$ integral.
* At count one take one branch per selector $`i`$, with $`y=e_i`$, $`Y=0`$, $`Z_{ij}=x_j`$ and the other cross rows zero. Require $`X_{jk}\le\min(x_j,x_k)`$.

These are the original branches. Each contains the appropriate true words. Each is the convex hull of its binary points, by common thresholding in the order constraints and by the integral cardinality slices of independent cubes elsewhere. Two fractional coordinates in one such slice allow opposite perturbations. A lone fractional coordinate contradicts the integer sum. For a list $`\mathcal S`$ intersect in the displayed coordinates, keeping private auxiliary variables for each split. Any shared column in the intersection can have one fixed preimage for all rows. There is no need to choose a new lift at each price.

## A point in every split

Partition the labels into two $`k`$-sets $`A,B`$. For the conflict price $`u`$ take $`-1`$ on all pairs internal to either set and zero elsewhere. At zero conflict a word has at most one label on each side. Its cross projection is zero or a matrix unit. This is equation (5) of the old rows with $`g=t=k`$, one label per block and no within-block edges. With $`w`$ one on every cross pair and zero elsewhere, the face value is one. The same holds at $`v=(n^2+1)u+w`$ on the whole target, since one conflict outweighs every possible reward.

Set $`p=1/n`$. Give every single value $`p`$, each internal pair zero and each cross pair $`p/2`$, calling the resulting point $`z`$. Fix **any** split and put $`a=|S\cap A|`$, $`b=|S\cap B|`$, swapping sides so $`a\le b`$, and $`s=a+b`$. For $`a\gt0`$ use count $`l=a+1`$ with weight

```math
\lambda=\frac{abp}{l(l-1)}=\frac{bp}{l}.
```

In that branch set each selector single to $`l/s`$ and each of the $`ab`$ internal-to-$`S`$ cross-clique pairs to $`\binom l2/(ab)`$, all else zero. This is feasible since $`l\le s`$ and $`\binom l2\le ab`$. Weighted pair values are $`p/2`$. For $`a=0`$ omit the branch and use $`\lambda=0`$, $`l=1`$ for bookkeeping.

Use total weight $`\mu=sp-l\lambda\ge0`$ distributed uniformly over the $`s`$ count-one branches with payload zero. This finishes all selector singles at $`p`$. The remaining weight $`1-\lambda-\mu\ge1-sp\ge2p`$ goes to count zero. In that branch divide the desired values of all as yet unset coordinates by this remaining weight. They are at most $`p`$ before division and the count-zero branch permits them independently. This is an exact decomposition of the **same** $`z`$ in every $`T_S`$.

Consequently, even for the intersection over every split, $`z`$ belongs to the face at $`u`$ and scores $`k^2p/2=k/4`$ on $`w`$ and on $`v`$. For an arbitrary nonempty binary menu with $`d`$ ones it scores $`d/(4k)`$ against true value one. For $`k\ge5`$ the full menu separates. The order of the full-menu gap is sharp on the zero-conflict face of the all-splits intersection. The split $`S=A`$ forces the sum of singles there to be at most one, by $`\sum Y=0`$. Every two-label split forces its internal pair to be at most each endpoint. Thus the sum of all cross pairs is at most $`k`$.

**A change of description.** On this example the full zero-conflict face $`F`$ is the hull of the $`(k+1)^2`$ choices of at most one endpoint per side, including omissions. A simplex lift with that many inequalities retains the full face, including singles. Take the convex hull of $`F`$ and the cube cut by $`u\cdot x\le-1`$ in the ambient dimension $`D=n(n+1)/2`$. All true generators remain. The latter branch loses strictly on every ambient menu above, including the empty one. This costs at most $`(k+1)^2+2D+3`$ inequalities by two scaled branches. Intersect this additional control with the prefix controls. It repairs all of these conflict prices at once. This example uses independent choices on two sides. It gives no such cost for a general block graph in (5).

## The exact unit boundary

With positions $`a_i(j)`$ starting at one and $`P=m^2+1`$ the central price is

```math
P\left(\sum_i y_i-2\sum_{i\lt k}Y_{ik}\right)
 +\sum_j x_j+2\sum_{j\lt k}X_{jk}
 -\sum_{i,j}(2a_i(j)-1)Z_{ij}.
```

On branch $`i`$ the gap from $`P`$ is $`2\sum_{a_i(j)\lt a_i(k)}(x_k-X_{jk})`$, with pair indices unordered. Equality on a binary point gives precisely a prefix with its products, including empty and full prefixes. At count $`l\ne1`$ the selector contribution is $`P(1-(l-1)^2)`$ and the remaining score is at most $`m^2`$. Every original losing vertex has integer gap at least one. Thus for perturbations of $`\ell_1`$ norm at most one, the true support and outer support still agree. Beating an old winner requires a larger change. Tying one from a gap of one requires equality in the cube bound on the score change.

For a new false winner, a losing binary point must tie **every** old winner. Every coordinate with nonzero perturbation must be constant on the old winners and take its opposite binary value on that point. When $`t\ge2`$, only $`Y`$ is constant, equal to zero. A gap-one point can then only have count two, a full payload with all $`X`$ equal to one, and $`Z=0`$. For $`t=1`$ the only possible gap-one point is the true count-zero full payload with $`Z=0`$. No false tie occurs there.

For $`t\ge2`$ the old example takes two selectors, their pair flag, and a unit bonus on that flag. This false tie survives adding **every** split whose selector set consists of at least two of the old payload labels. Indeed the extra point is in the full-count branch of each. Conversely, for just one fixed payload $`j`$ impose the valid clique inequality

```math
\sum_i y_i+x_j-\sum_{i\lt k}Y_{ik}-\sum_i Z_{ij}\le1 .
```

At a true word it reads $`h-\binom h2\le1`$ for the count $`h`$ on $`S\cup\{j\}`$. Every old winner has equality and every bad tied point has left side two, even with a wrong pair flag. Thus no positive weight of bad tied points survives in the maximizing hull. If $`m\ge3`$, the single additional split $`S\cup\{j\}`$ already supplies this inequality by its count equations. This explains why a boundary failure for one split need not survive another. The inequality itself works also at $`m=2`$.

## Open radius four at the original order of cost

Keep the count-one branches unchanged. Require $`X_{jk}\le\min(x_j,x_k)`$ in all branches. At count zero fix $`Z=0`$, and at counts at least two require $`\sum_{ij} Z_{ij}\ge 2\sum_j x_j`$. These conditions retain all true generators. No integrality assertion for the last branches is required. Their score is at most $`(m-2)\sum_j x_j\le m(m-2)`$ since $`2\sum X\le(m-1)\sum x`$ and all cross penalties are at least one. The gap is at least $`2m+1\ge5`$.

In counts zero and one the remaining order branches have binary generators. A false point there is missing a nonempty set $`L`$ of true payload pairs. Comparison with its true completion at the same singles requires $`\sum_{e\in L}(-\delta_e)\ge2|L|`$ for the perturbation $`\delta`$. Comparison with an empty prefix requires $`\sum_{e\notin L}|\delta_e|\ge2|L|`$, because both compared points vanish on $`L`$ and the central deficit is at least $`2|L|`$. Thus no false point can win below radius four. Every maximizing face equals the true one, and so does the support.

At radius four take identical orders starting with $`j,k`$ and add $`2x_k-2X_{jk}`$. In every count-one branch that bonus cancels just one nonnegative term of the gap. A full payload missing exactly this pair now wins outside the true hull. At count zero a bonus on a binary point requires $`X_{jk}=0`$, already losing at least two from $`m^2`$. The higher counts remain below $`P`$. This proves sharpness for the stated single-split refinement.

All constructions precede the orders. Scaled convex-hull branches use nonnegative weights summing to one, with each right side scaled by its weight. Zero weight forces the bounded branch coordinates to vanish. The cost for the list remains $`O(n^2\sum_{S\in\mathcal S}|S|)`$ inequalities, auxiliary variables and nonzeros, with $`O(\log(2n))`$ bits per coefficient and $`O(\log(2n|\mathcal S|))`$ per index. The list cost can be exponential. These are structural bounds for relaxations with order, cardinality and cube constraints. There is no inference of exactness on unrestricted prices or of a gate bound.

For any nonempty polytope $`K`$, replace $`(T,\{0\})`$ by $`(T+K,K)`$. Deficits add at every decomposition. Faces of sums are sums of faces and supports add. A false face cannot become equal after common addition, since equality would give equality of support functions of the two faces after subtracting the support of $`F_K`$. The numerical loss is unchanged as well. A printed lift of $`K`$ costs its inequalities on each side. Deleting those product factors is free in this presentation. Redesign, as above, is a separate operation.

## Checks and attribution

Run `python3 -B probes.py` here. It checks the point's weights and marginals for 6,448 split types up to exchange of the two sides for $`2\le k\le32`$, the missing-pair comparisons on 262 order tuples including the identical-order boundary cases, and the extra cut on 1,596 count-two candidates. The proofs cover continuous prices and arbitrary size. These are author checks.

The original [prefix argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` and the single-split construction supply the starting point. [Stanley, Corollary 1.3](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=3) covers order vertices. The clique inequality is classical Boolean quadric material, compare [the account of Padberg's inequalities, §2.3](https://www.lancaster.ac.uk/staff/letchfoa/articles/2014-bqp-sep.pdf#page=3). Scaled copies are the [Balas formulation](https://arxiv.org/abs/1711.00891). The claims here concern the displayed radii and the simultaneous fractional witness for this particular control. Priority and independent review are open.
