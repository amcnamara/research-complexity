# Two guarded sums retain the full repair question

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. In [the guarded-sum test](guards.md#what-a-prior-body-changes) at `529207bdf758af98c31ecf78b1581a59fb29e9a7` a repair of the prior body transfers to the sum. Here is a converse using two choices of the addition. The prior is arbitrary. The one flexibility in the [earlier construction](../tp-cut-ever/hull.md#an-arbitrary-preexisting-body) at `c886368ac340aaaa403fbbc04b8fa62933dd536a` is to choose the full-support reference law while **keeping its pair 12 probability fixed at the uniform value**. In price coordinates this is a rank-one shear fixing the entire boundary $p=0$ pointwise. No invariance of the legal set under this shear is used.

## Comparison

Work in pair coefficients, with $`r\ge6`$, $k=3r$, $`d=\binom k2`$, mass $m$, $`p=y_{12}`$, $e$ the coefficient of $p$. Fix any $P,C$ satisfying [condition (3)](../tp-cut-ever/ever.md#same-size-geometric-criterion) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2`. Charge $a,b$ for the respective lifts. Write $u$ for the least cost of **any** repair. Fix any graph on at most $d-2$ nodes with $O(d)$ edges for the interval construction. We produce two guarded zonotopes $`Z_1,Z_2`$ of cost $O(d)$, including their chosen dilations. Give each sum the ordinary added-deficit cone

```math
   P_i=P+Z_i,\qquad
   C_i=\{(y,t+t_i):(y,t)\in C,\quad t_i\ge h_{Z_i}(y)\}.
```

These are mixed inputs of total cost at most $a+b+O(d)$ each. Write $`u_i`$ for their minimum repair costs. Then

```math
       u_i\le u+O(d),\qquad u\le a+2(b+1)+u_1+u_2.                    \qquad (13)
```

Thus a universal polynomial bound on this restricted class suffices for all fixed inputs. The same holds for $O(a+b+D)$. In the reverse direction any large excess over the linear budget on a given prior must persist in at least one of the two sums. The repair in the right inequality of (13) lies **inside the original $P$ and works for the original $C$**. The two sums are tests of a proposed universal guarantee.

## Prices to preserve and prices to exclude

For each mandatory vertex $v$ of $P$ choose one genuine strict exposing price $`w_v`$ in the relative interior of $X$. A small admixture of the uniform law preserves strictness. By [the fixed support argument](guards.md#fixed-cone-requirement), retaining these vertices suffices on all genuine prices, including the boundary. Fix a finite generating list of $C$ and let $J$ consist of its bad graph contacts. It suffices to miss their full faces, by [the common gap argument](separator.md#general-charge) at `90edaef9c8d7aaa0a7ea29ef51bb10fa92e41ab5`.

Handle the members of $J$ with negative $m$ or negative $p$ separately. The cone $C$ is pointed by the same argument in the linked note. Choose a linear functional $`\xi`$ strictly positive on its nonzero elements. For each $`f\in\{m,p\}`$ take

```math
      T_f=C\cap\{(y,t): f(y)\le-\epsilon_f\xi(y,t)\}
```

for sufficiently small $`\epsilon_f\gt0`$ to include the finite sublist with $`f(y)\lt0`$. Nonzero members are strict against every genuine winner of $P$, since a negative pair or a negative sum of pairs violates a word and (3) excludes the entire face in case of equality. Use the two strict-cone cuts from the linked note. They cost at most $2(b+1)$ in total, keep all mandatory vertices and exclude the two exceptional sublists. Call the remaining list $`J_0`$.

## Two choices of coordinates

Set $`p_0=r(r-1)/(k(k-1))`$ and $`h=m-p/p_0`$. Choose a linear reading $f$ sufficiently close to $`y_{34}`$ and nonzero at each price of $`J_0`$ of mass zero. This excludes just finitely many hyperplanes since a bad price is nonzero. Choose thresholds $`\alpha,\beta`$ with

```math
         0\lt\alpha\lt f(w_v)\lt\beta\lt1
                    \qquad\text{for all mandatory }v .
```

In addition require both thresholds to lie strictly within the ranges of $f$ on the genuine slices $p=0$ and $`p=p_0`$, at mass one. Indeed, first choose thresholds for $`y_{34}`$, for which both ranges are $[0,1]$. The projection of $X$ on pairs $12,34$ is the full unit square by the four pure choices. All strict conditions persist under small perturbations, and the thresholds can then be perturbed in open intervals.

Put $`q_1=f-\alpha m`$ and $`q_2=\beta m-f`$. Both readings are positive at all $`w_v`$. On every member of $`J_0`$ **at least one** is positive. This follows from their sum at positive mass, and from genericity when the mass vanishes.

For either choice $`q=q_i`$ we have the following coordinates.

* Take $c$ in the relative interior of the boundary $p=0$ with $q(c)=0$ and with the old winning face locally fixed on that boundary. For the latter requirement avoid the finitely many old comparison hyperplanes which do not contain the boundary. This is possible by choosing the threshold generically in its interval. Each unwanted hyperplane can contain a whole relative level slice for at most one threshold since $f$ varies on the boundary. Strictly intermediate levels meet the relative interior by convexity.
* Take $`w_*`$ a full-support mixture with $`p=p_0`$ and $q=0$. The uniform price is relatively interior at $`p=p_0`$. Mix it with points on either side of the chosen level as needed, retaining positive weight on the uniform law.
* The linear forms annihilating $`c,w_*`$ have dimension $d-2$ and restrict isomorphically to the dual of $m=p=0$. The form $q$ belongs to this space. Choose a basis $`t_j`$ there **all sufficiently close to $q$**. For instance complete $q$ to a basis, then replace each other vector by $q$ plus a small nonzero multiple of that vector. All $`t_j`$ are positive at every $`w_v`$ and every price of $`J_0`$ with $`q\gt0`$.
* Multiply the basis by one sufficiently large positive number. At all these finitely many prices ensure
  $`t_j\gt |h|+|4h-5p|`$.
  Also fit the old box $`[-4,4]^{d-2}`$ into a genuine neighborhood of $c$ with the prior face fixed. This holds since the inverse coordinate box shrinks to $c$ at $m=1,p=0$.

To see the precise shear, write $`w_0`$ for the uniform price. Set $`\bar t_j=t_j-t_j(w_0)p/p_0`$. These are the uniform-reference coordinates with the same boundary restrictions. For the linear map

```math
        S(y)=y+(p(y)/p_0)(w_0-w_*)
```

both $m,p$ are fixed and $`\bar t_j(S(y))=t_j(y)`$. Thus every new interval reading is the corresponding uniform-reference reading at $S(y)$. Only the coefficient vectors of the addition are changed. The prior, all laws and the test of signs stay fixed.

## A common endpoint in each sum

For either basis use intervals from zero to the coefficient vectors

```math
          e,\qquad t_j\ \text{on nodes},\qquad
          -h-t_j-t_l\ \text{on edges},\qquad
          4h\pm t_j-5e\ \text{on all coordinates}.
```

Apply any sufficiently large positive dilation as in the earlier construction. At all selected prices with $`q_i\gt0`$ and $`p\ge0`$, the same point $`z_i\in Z_i`$ maximizes. Select the upper pair endpoint, all node endpoints, no edge endpoints, all plus guards and no minus guards. The scaled inequalities above give strict decisions except possibly for $e$. At each $`w_v`$ even $p$ is positive, so $`v+z_i`$ is mandatory for $`P_i`$. At a tested price in $`J_0`$ with $p=0$ the tie **allows** $`z_i`$. In particular

```math
             F_P(y)+z_i\subseteq F_{P_i}(y)
                     \qquad ((y,t)\in J_0,\ q_i(y)\gt0).
```

The latter face is forbidden in the corresponding sum. Its graph point is present by the definition of $`C_i`$, and the word violation depends only on $y$. To check the mixed condition at any sum contact, a point winning at both this price and a genuine price would have its prior component winning at both, which (3) forbids at a bad contact. Here one fixed decomposition of that point suffices.

Let $`R_i`$ be arbitrary repairs for these two inputs. Intersect the original $P$ with the two exceptional cuts and the two conditions

```math
                           v+z_i\in R_i\qquad(i=1,2).
```

The new conditions cost just the two lift sizes by free affine equations. Every mandatory $v$ survives and the face inclusion excludes the whole face at every remaining bad generator. This proves the right inequality in (13). For the left, a prior repair $R$ gives $`R+Z_i`$ by the [sum argument](guards.md#what-a-prior-body-changes). Both directions preserve the support values on all laws and the fixed cone of the output problem. The [single finite dilation](guards.md#fixed-cone-requirement) therefore gives exact payment for **all** words and all vertices of each resulting inner design at the respective cone cost, even with ties, repeated readings or losing vertices.

## Why the earlier adverse case survives

The [old guarded face calculation](../tp-cut-ever/hull.md#an-arbitrary-preexisting-body) depends only on the basis, the fixed face over the box and the size of the dilation. The functional equal to $-1$ on $e,h$ and zero on all $`t_j`$ still reads every edge and guard as one. With the dilation exceeding its prior oscillation, losing any one of those endpoints or selecting the upper $e$ endpoint is strictly suboptimal in the ever-winning hull calculation. Every remaining maximizing tuple lies over $p=0$ inside the box, where the same independent-set projection applies. Hence both choices can retain the earlier exponential ever-winning hull obstruction on its sequence of sizes. This uses the same [Göös, Jain and Watson, v1, Theorem 1 and following sentence, p. 3](https://arxiv.org/pdf/1604.07062v1#page=3) ([journal](https://doi.org/10.1137/16M109884X)). For a universal implication at **all** sizes in (13), no hardness property of the graph is required.

The finite separation of the column and row witnesses is essential to this proof. It does not assert that two *fixed* additions chosen before $P,C$ work, or that the original uniform-reference choice without the shear suffices. Even for the stated sums, the main charge on an arbitrary prior is open. The formula shows why a bound using the existence of a cheap prior repair does not give the sought universal result.

## Checks

[Sections.lean](Sections.lean) verifies the two threshold choices cover the nonexceptional prices, the interval signs and the simultaneous pullback of two arbitrary repairs given the translated-face hypotheses. The last report uses no axioms. The others use only `propext`, `Classical.choice` and `Quot.sound`. The coordinate choice, support and contact implications and lift costs are hand proofs. I searched the shared program index for guarded sums, sections and common summands, rechecked the primary lower bound and used the [earlier references, citation searches and limitations](../tp-cut-ever/hull.md#sources-and-verification). No priority or independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sections.lean")
```
