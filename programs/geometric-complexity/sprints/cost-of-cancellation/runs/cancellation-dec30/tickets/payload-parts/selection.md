# Choosing only some legal splits still costs ordinary width

**Author theorem.** Consider a possible weakening of [the legal minimum](splits.md). Offer just some legal completions at every visible price, using one system of linear inequalities. The optimum of the sum of local supports could then use only those completions. This would change the heights in [the retention obstruction](retention.md). Here there is a separate obstruction independent of **every** choice of local or global additions.

## The relation and its cost

Use the notation of [equations (1)–(6)](splits.md) at unit scale. A relation $V$ consists of pairs of local price data, with arbitrary auxiliary variables projected out. Its visible price is $\pi u$. Require on the indicated test family $W$ only that

* every $w\in W$ has at least one preimage in $V$,
* **every** preimage in $V$ of each $w\in W$ is a legal split.

There is no obligation to allow all legal splits. There are no validity requirements at untested prices. One can impose the affine balance, observation and scale equations for free. We first require only convexity. For a lift by a polyhedron let $b$ count all its inequalities once, allowing arbitrary shared variables, equations and unbounded fibers. In particular a box of $d$ hidden variables with any free affine equations costs at most $2d$.

Write $m=m(t,p,q)$ for the ordinary one-selector width of [equation (7)](retention.md). For the full box and halves of size at least two, $q\ge2$, every such polyhedral relation satisfies

```math
 m-2tp\ \le\ b .                                                     \qquad (15)
```

The unrestricted legal relation costs at most $2m+2pq+1$ by the price equations after [equation (14)](retention.md). Thus (15) is sharp in order whenever $m$ dominates the quadratic terms. The lower bound prices **feasibility**. A polyhedron whose optimal solutions alone are required to give legal splits can escape this argument.

## A simplex that tests one inequality everywhere

Use one selector $i$, a right set $\varnothing\ne J\subsetneq B$ and a subset $`S_1`$ of the first half. Choose $`S_2`$ nonempty and proper in the second half. Put

```math
 x=L^1_{i,S_1,J},\qquad y=L^2_{i,S_2,J},\qquad
 L=L_{i,S_1\cup S_2,J},\qquad L(\pi u)=x(u)+y(u).
```

The global cut has connected shores, each meeting both parts. In the affine space of balanced visible prices at unit scale, write $d$ for the dimension.

1. There are $d$ affinely independent global tests on $L=0$. Use interior weights. Pay every crossing edge outside the selected shore at $i$ and split every internal edge strictly. Split strictly at all other selectors. As in [the construction of (12)](retention.md), the only tight nontrivial cut is the chosen one. The hyperplane has codimension one because one can change a right total in $J$ against a right total outside it. All other cuts and the weight bounds remain strict in a relative neighborhood there. The allocation criterion makes that neighborhood legal. At every lift in $V$ of these tests, $x=y=0$ by nonnegativity.
2. One further legal visible price forces $x=0$ but has $L\gt0$. In the first half pay every edge from $`S_1`$ entirely right and every other edge entirely left at $i$. The visible left totals force these choices even with hidden right totals. They give $x=0$. On the second half take strict payments, so $y\gt0$. The other selectors can be arbitrary. This gives the remaining vertex of a full-dimensional simplex of prices.
3. Test also their barycenter $`w_*`$. It is a legal price by convexity. Any convex relation passing just these $d+2$ tests satisfies $x\ge0$ **throughout the relation**.

For step 3 choose one preimage of each simplex vertex in $V$. The convex hull of those choices covers the simplex and has $x=0$. Suppose some $u\in V$ has $x(u)\lt0$. For sufficiently small $\theta\gt0$ the price

```math
 v=\frac{w_*-\theta\pi u}{1-\theta}
```

is in the simplex, since $`w_*`$ is interior. Choose its preimage in that hull. Mixing this preimage with $u$ in proportions $1-\theta,\theta$ gives a preimage of $`w_*`$ in $V$ with $x\lt0$, a contradiction. Neither $\pi u$ nor $v$ has to be on the test list. The same argument with the halves exchanged enforces every second cut with mixed right membership.

For the full box it follows that every global cut with nonempty proper $J$ is valid throughout $V$. It attains zero on $V$ by testing a price paying outside that cut. On a lift with $b$ inequalities, LP duality therefore writes it as a nonnegative combination of the $b$ slacks modulo equations. Use one chosen lifted point per tested row against all these columns. For $J=\varnothing$ or $J=B$, pay the loss directly by the $tp$ left totals and the $tp$ differences of incident weights and left totals. Indeed the latter sum over left labels outside the cut by balance. This proves (15) even when the relation allows illegal outputs off the tests.

**Small affine check.** An affine single-valued selection already fails on four rows of unit weights. Fix left labels $a$ of the first half and $b$ of the second, distinct right labels $j,k$, and one selector. From all payments left, switch one whole edge to the right, taking the four choices $aj,ak,bj,bk$. The differences of the first two visible prices and of the last two are the same. The first-half right contributions are forced and have respective differences $`e_j-e_k`$ and zero. Adding free affine equalities cannot resolve this contradiction for a single-valued affine map.

## A finite family meeting the local neighborhood requirement

There is a finite version with an actual width separation under the two cited numerical inputs below. Assume fixed positive contrast at most $1/128$ and balanced sizes. Let $a=p/2$ for even $p$. There exists a finite family of **visible** global prices with all the following properties.

* Every convex split relation lifted with $b$ inequalities and passing the family has
```math
 b\ge m(t,a,q)-2t(a+q).                                               \qquad (16)
```
* The global list, and each local family consisting of **all legal splits** above that list projected to its side, admit positive widths
```math
 O\left(n^{(3+\log_2 7)/2}\log^2(2n)\right).                         \qquad (17)
```
* The list can at the same time witness the lower bound $`m_0`$ for keeping the legal minimum in [the retention theorem](retention.md), after attaching one segment per side to any fixed local witnesses for these projected families. All positive rescalings and translations are still allowed.

Here are the details of the order of choices. For (16) enforce the first cuts only for nonempty proper $`S_1,J`$. Use $`S_2=\varnothing`$ this time. The global cut still has connected shores. The simplex argument works with the following adjustments.

* For each cut start from the side-one price with just that proper cut tight, and side two paying all left. Put all weights interior. This gives a visible limit price. Arbitrarily close to it there are full-dimensional simplices of the required kind. At their wall points keep the crossing payments out of the selected shore, now including all second edges to $J$. On internal edges and at the other selectors use strict payments, chosen arbitrarily close to all-left payments on the second half. The same open-wall argument supplies the $d$ points. The extra vertex with $x=0$ forced can be taken near a **different** limit price with side one paying according to $`S_1`$ as in step 2 and side two paying all left. Move a small positive amount on side two into $J$ at $i$ to give $y\gt0$. Include the barycenter of the actual simplex. Its limit is fixed by the two specified limit prices and their multiplicities.
* Include every vertex of the first local price polytope combined with all-left payments on side two at a fixed weight matrix. At those rows the right split is forced by the second left totals. The first cuts certified by the simplices now factor on every first vertex row at width $b$, since each has equality at a simplex vertex. The remaining cuts have $`S_1`$ or $J$ empty or full. Use the endpoint totals and their differences from incident weights on both shores, at cost $2t(a+q)$. Interpolating ordinary row factors gives (16).

All these limit prices have side two paying all left, so every legal split at them has the prescribed local prices. The same is true of the limits of the probes for (13) as $\rho\to0$, $\nu=\rho/2$, with the basis steps shrinking to zero. Take the finite union over all choices in that proof. This finite set of limits is specified **before** any choice of local witnesses, including the eventual segment scale $M$.

Apply the neighborhood guarantee in [dense-mixtures (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55` to each local set of limit prices. Take the actual probes sufficiently close to those limits. Every legal split then lies in the corresponding neighborhoods. Indeed the sum of the side-two right totals at each selector equals its incident weight sum less its visible left receipts, tending to zero. Nonnegativity makes every right coordinate tend to zero uniformly over the choices of split. The first right totals are the visible totals minus these quantities. This proves (17) locally even though the fibers above the finite list can be continuous. The same cited result applies to the global finite list directly.

Now choose the local witnesses, even optimal ones on the projected families, and then the perturbations (8). The proof of (13) only uses equality on legal splits over the listed tests, plus boundedness of the old added polytopes, so it applies unchanged. The ordinary width in (16) and $`m_0`$ are both $`\Omega(n^3/\log^3 n)`$ by [dense-mixtures (20)](../dense-mixtures/contrast.md) at `8428d611b26fd618c71e40b4fb462b3a318ca71e`. Its zero-addition case uses just the one-selector cuts in the definition of $m$. Alternatively append the $O(D)$ other-count products from (6) to apply the all-word statement. These two rates use the earlier author arguments. The geometric inequalities (13), (15) and (16) are independent of those inputs.

## What this excludes

The [hidden-payments report, (2)–(3)](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7` pays two factors per boxed completion coordinate. Every allowed completion at a tested price is legitimate there. In this reverse direction, requiring a single affine system to offer only legitimate splits already incurs (15) or (16), regardless of how the local additions are designed. Thus that particular way to certify validity cannot transfer the bound at a cost of smaller order than ordinary width. In the finite example the simultaneous width after redesign really is smaller. This leaves open using optimality to select legal splits inside a larger relation and dispensing with splits altogether.
