# Deleting rows along one sequence of exposed faces

**LIFT · [faces](../../../../../../OBLIGATIONS.md) · author result.** For an arbitrary pair I get a path with an explicit loss in terms of how its surviving slacks change. The estimate can reach the [sprint](../../../../SPRINT.md) targets under additional hypotheses. A simultaneous perturbation defeats the needed hypothesis on supplied lifts. The [polygon example](polygon.md) defeats fractional deletion even for minimum descriptions of both fixed bodies. **Open** for the minima over bodies.

## What can actually be deleted

Let $`C_m`$ be the hull in $`D_m=m(m+1)/2`$ coordinates of all binary words displayed by their singles and distinct pair products, with support $`h_m`$. Take nonempty polytopes $Q$ and $`R=C_m+Q`$ before the objective is known. They are affine images of polyhedra with respectively $a,b$ real inequalities and any equations. Count each inequality once, $`M=a+b`$. For a common price $q$, restrict each system by the equality attaining its projected support. These are nonempty faces and project **onto** the two entire exposed faces. For each row tight throughout its restricted feasible set, replace its inequality by its equality. Other inequalities remain charged. Write $`t_Q(q),t_R(q)`$ for these two deletion counts.

If $`P F_{C_m}(q)=C_{m-k}`$, the two new projections are $`P F_Q(q), P F_R(q)`$. Support deficits add and are nonnegative, so their support difference is exactly $`h_{m-k}`$ at every price. This is one pair with no replacement inequalities. Nested exposures delete only newly tight rows at each step. Earlier equations persist, and on the finitely many projected vertices one can use a single price with sufficiently separated weights. This also works with unbounded fibers.

For example the lift $`0\le x\le1,\ y\ge0`$ projecting to $x$ has an optimum at $`(1,0)`$ when maximizing $x$. Only $`x\le1`$ is tight throughout. The same issue survives irredundant presentations. Project the triangle $`y\ge0,\ z\ge0,\ y+z\le1`$ to $`y+z`$ and adjoin a free line. At the maximizing edge each endpoint makes an extra row tight, and neither extra row is tight throughout. All three inequalities define facets. At any nonempty lifted face a finite average of witnesses for the other rows is simultaneously strict on all those rows.

Define $`V(m)=\min_Q(\mathrm{xc}(Q)+\mathrm{xc}(C_m+Q))`$. This positive integer minimum exists by the simplex presentation and nontriviality of the target. At a strict record low of $`V(m)/f(m)`$ with a minimizing pair, every such child obeys the lift analogue of (4),

```math
 t_Q(q)+t_R(q)\ \le\ M-V(m-k)\ \lt\ M\big(1-f(m-k)/f(m)\big).      \qquad (1)
```

A different child costing $`M'`$ can use $`M-M'`$ on the left, charging all replacements. A proof must exhibit a child or establish its existence independently of the next optimum.

A useful unconditional floor at a generic price fixing $k$ labels to zero is $`t_R\ge d=D_m-D_{m-k}`$. The price may vary in the space of all coefficients involving at least one of the $k$ fixed labels, near the negative sum of fixed bits. The base still wins exactly. Avoid all vertex ties of $Q$ whose differences are nonorthogonal to that space. Then the entire positive face has dimension $`D_{m-k}`$. Codimension cannot decrease upon pulling back this face under an affine surjection. Its lifted codimension is at most the number of tight rows by the simultaneous strict point above. Even $d$ at every step only telescopes to the original dimension.

## A face offering many tests in series

Choose integers $`s\ge1,\ p=2^\ell`$, $`k=s+\ell+1`$, $`n=m-k\ge p(s+1)`$. Use the $k$ extra labels as a flag $r$, data $`z\in\{0,1\}^s`$ and a code $`u\in\{0,1\}^\ell`$. Among the retained labels place $p$ disjoint blocks $`x_{j,0},\ldots,x_{j,s}`$, one per binary code $j$. Call the remaining retained labels $y$. Put

```math
 H_j(r,u)=\sum_{h:j_h=0}u_h+\sum_{h:j_h=1}(r-u_h).
```

Here $`H_j(r,u)`$ denotes a homogenized mismatch count. Expose at the following quadratic score, using $`N=10(m+1)^3`$.

```math
\begin{aligned}
 &\sum_j\left[(r-2H_j(r,u))x_{j,0}
 +\sum_{i=1}^s(2z_i-r-2H_j(r,u))x_{j,i}\right]\\[0pt]
 &\qquad - r-\sum_i z_i-r\sum_h y_h
       -N(1-r)\left(\sum_i z_i+\sum_h u_h\right).                 \qquad (2)
\end{aligned}
```

At $r=0$ any nonzero auxiliary bit incurs a penalty larger than the rest, whose absolute value is at most $`m(3+2m)+2m+1`$. Otherwise all retained words tie at zero. Call this base $E$. At $r=1$ the mismatch is Hamming distance. Every unselected block has strictly negative coefficients. The unique best retained word has all spare bits zero, selected block $`(1,z)`$, and other blocks zero. The score is zero. Denote its displayed point by $`c_{j,B}`$, with $B$ the support of $z$.

The face is a join of $E$ and $p$ independent copies of $`C_s`$. Indeed $`r x_{j,0},r x_{j,i},z_i x_{j,h}`$ for $`1\le i\lt h\le s`$ read the constant, singles and pair coordinates on block $j$ and vanish on the base and other blocks. All displayed coordinates on block $j$ are affine combinations of these readings there. The base is an affine copy of $`C_n`$ on its retained display. The separate constant readings prove affine independence of the parts.

From now on stay in the original ambient coordinates until the last projection. Restrict both lifts first by (2). At any stage choose a remaining block $j$ and a price $q$ with score zero on the base and all other remaining blocks and strictly negative on block $j$. For instance take $`-r x_{j,0}`$. This deletes exactly that block from the target. The next choice may depend on both restricted lifts. After all $p$ steps, projection to the retained labels **and every retained pair** gives $`C_n`$. The total cost in labels is $k$, regardless of the number of exposures.

## A sufficient condition on changes of surviving slacks

Fix a node before deleting $j$. Write $`Q_0,R_0`$ for the current projected bodies. Use the remaining inequalities and all equations of the current positive lift, with projection $`\pi`$ and slacks $`s_i(w)\ge0`$. For $`A\subseteq[s]`$ use the test price $`w_A`$ with score

```math
 -\left(r-\sum_{i\in A}z_i\right)
  \left(x_{j,0}-\sum_{i\in A}x_{j,i}\right).                      \qquad (3)
```

It is zero off block $j$ on the current target, and equals $`-(1-|A\cap B|)^2`$ on $`c_{j,B}`$. Include the empty $A$. Affine LP duality gives nonnegative multipliers $`\lambda_{Ai}`$ with

```math
 h_{R_0}(w_A)-w_A\cdot\pi(w)=\sum_i\lambda_{Ai}s_i(w)
```

for every feasible $w$. Equality terms vanish there. No constant is needed since the support is attained.

For one legal block deletion price $q$ let $I$ be its **newly** forced positive rows. Choose a base point $`c_*`$ in $E$. For every $B$ choose $`v_B\in F_{Q_0}(q)`$ and feasible preimages $`y_B,\bar y_B`$ of $`c_{j,B}+v_B,c_*+v_B`$ respectively. Only the second is required to be optimal at $q$. These choices are shared by the tested rows. Subtraction cancels every negative support contribution, even if no $`v_B`$ maximizes a test. Exactly

```math
\begin{aligned}
 (1-|A\cap B|)^2
 &=\sum_{i\in I}\lambda_{Ai}s_i(y_B)+e(A,B),\\[0pt]
 e(A,B)&=\sum_{i\notin I}\lambda_{Ai}\big(s_i(y_B)-s_i(\bar y_B)\big).   \qquad (4)
\end{aligned}
```

**Test.** Partition the row labels $A$ into at most $L$ groups. In each group give one legal deletion $q$, multipliers and common column choices as above such that

```math
 |e(A,B)|\le 1/8\quad\text{whenever }|A\cap B|\le1.                 \qquad (5)
```

No assumption concerns the other entries. The lifts and the node are fixed before trying the different deletions. Widths of different groups need not agree.

**Conclusion.** Some one group deletes at least $`(\exp(s/18)-1)/L`$ positive inequalities. To see this, concatenate the slots $I$ of the different groups, extending their row multipliers by zero outside the group. Count repeated slots with multiplicity **for this auxiliary factorization only**. Multiply by $`8/9`$. The resulting nonnegative product table has total mass between $`7/9`$ and one at disjoint inputs and at most $`1/9`$ at one hit, by (4)–(5). If its width is $t$, then

```math
 \ln(t+1)\ge s/18.                                                \qquad (6)
```

Thus the largest individual width meets the conclusion. Only that group's deletion is executed.

For (6), adapt the [four-entry entropy proof](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) at `676dbacef24cfc41c31edfe48084f5c79a2e8301`. With $`h(p)=-p\ln p`$, $`h(0)=0`$, and $`J(a,x)=h((a+x)/2)-(h(a)+h(x))/2`$, its scalar inequality is $`4(J(a,x)+J(a,y))\ge x+y-a-z`$ when $`xy=az`$ and all entries are nonnegative. Fix the other coordinates disjoint and apply it per slot in the four cases $`00,10,01,11`$. Summing the right side gives at least $`14/9-1-1/9=4/9`$. Thus the mean entropy of the two new vectors averaging $`00,10`$ or $`00,01`$ exceeds the original entropy averaged with probabilities $`1/2,1/4,1/4`$ by at least $`1/18`$. Each choice averages one factor with the other fixed, preserving the product form and both mass bounds on remaining tests. Iterate on independent coordinates. Initial entropy is nonnegative and final entropy at most $`\ln(t+1)`$ by appending the missing mass to each final vector. This proves (6). [Lean](Changes.lean) checks this adaptation for arbitrary real factors using the earlier scalar lemma.

### Why the test is more flexible than agreeing optimizers

If the new negative face is contained in the maximizing faces for every test of a group, then $e=0$. Every positive point optimal at $q$ is also optimal at all these tests. Nonnegativity therefore puts each multiplier's support inside $I$. Singleton groups are always available by perturbing (3) slightly toward $`-r x_{j,0}`$. In general the bound $`L=2^s`$ is too large.

The test also tolerates an arbitrary new common summand given by product lifts. At each exposure restrict that factor in both systems. Use the same lift of a maximizing point of the restricted extra summand in both columns of (4) and append its support multipliers. All its slack changes vanish. In particular start from the simplex lift over all binary words with $Q$ a point. At each node every test is supported on newly tight competitor weights, so one group with zero change suffices. Add segments generated by

```math
 (c_{j,\varnothing}-c_*)-2(c_{j,\{i\}}-c_*),\qquad j=1,\ldots,p,\quad i=1,\ldots,s .
```

Here index the codes in any order. For the chosen join all segments are tied at (2), and unused blocks stay tied during earlier deletions. Test (3) evaluates on its generator at $`-1+2\,\mathbf 1_{\{i\notin A\}}`$. Every two distinct $A$ now have disjoint maximizing faces on the negative side. The addition costs at most $`2ps`$ rows per term, can have arbitrary positive scale, and leaves (5) intact in these product lifts. The example starts with an expensive positive lift. It separates the two conditions and does not give a small pair.

## Growth on a path and the first gap

Suppose the test with at most $L$ groups is possible at each node reached by choosing a maximum-width group, until all blocks are deleted. The number of permanently deleted positive rows alone is at least

```math
 p\,\frac{\exp(s/18)-1}{L}.                                      \qquad (7)
```

There is no multiplication of budgets of alternative children. The sets of **new** rows in this sum are disjoint in the original lift, since rows once converted to equations remain equations. Reaching the final $`C_n`$ needs no added rows. The initial exposure and negative rows only increase the saving. One can instead charge just the successful steps if other steps use the always legal elimination price. The cost in labels is still $k$.

Here are sufficient scales at putative records. Take $`L\le m^\beta`$ for a fixed $`\beta\ge0`$. With $`s=\Theta(\ln m)`$ take the largest power of two $`p\le m/(2(s+1))`$. Then $`p=\Theta(m/\ln m)`$ and $`k=O(\log m)`$.

* For each fixed $`A\ge4`$, take $`s=\lceil18((A-2+\beta)\ln m+2\ln\ln m)\rceil`$. Then (7) is $`\Omega(m^{A-1}\ln m)`$. At records with $`M=o(m^A)`$ this exceeds $`AkM/m`$. The same calculation works for cubic at $A=3$.
* For $`f(m)=m^3/\log_2^2(2m)`$, take $`s=\lceil18(1+\beta)\ln m\rceil`$. The saving is $`\Omega(m^2/\ln m)`$ against a requirement at most $`3kM/m=o(m^2/\ln m)`$.
* A fixed fraction $`\delta\gt0`$ follows if the right side of (7) reaches $`\delta M`$. For fixed logarithmic label budget this certificate alone only guarantees polynomially many rows, even with $L=1$. It gives no uniform fixed fraction for arbitrarily large $M$. For contrast, in the simplex presentation with no addition, fixing $k$ bits loses exactly fraction $`1-2^{-k}`$ of the weights. That presentation is never required of an adversary.

All comparisons use $`1-(1-k/m)^A\le Ak/m`$ for the power target. The logarithmic constant may depend on the fixed exponent. Any use of a modified parent pair must subtract the excess of its cost over $M$ from (7). The **missing step** is to obtain enough nodes satisfying (5) for an appropriately small $L$ on a minimizing pair or after such a charged change. If a new pair is substituted between steps, its cost must be compared at that step. Old rows cannot be charged again by name.

## A pair on which no choice of preimages repairs the test

There is an obstruction on *supplied* lifts, simultaneously for all $q,P$ preserving the full smaller target. Write the full-dimensional $`C_m`$ with one row per facet in the form $`Ax\le b`$ and let $`P_\epsilon`$ have right side $`b+\epsilon u`$. Choose all entries of $u$ positive, avoiding the consistency spaces of every dependent row set. For every sufficiently small $`\epsilon\gt0`$, this polytope is simple, bounded and has exactly the same set of feasible bases throughout that open parameter interval. Indeed the feasibility of each basis is a finite list of affine inequalities in $`\epsilon`$, dependent equalities can be consistent at only finitely many parameters, and the recession cone is unchanged. Every original facet persists by moving a relative interior point slightly to its new equality.

The pair

```math
 Q=P_\epsilon,\qquad R=2P_{\epsilon/2}
```

is legal. For any price choose an optimal basis at $`\epsilon`$. Its nonnegative normal cone is fixed and its vertex varies affinely down to zero, where it remains feasible and optimal. Thus $`2h_{P_{\epsilon/2}}=h_{P_\epsilon}+h_{C_m}`$. The two positive parameter systems have the same maximizing bases, so the faces at each price have the same tight sets and dimension. Each is simple. When $`P F_{C_m}(q)=C_{m-k}`$, the positive face has dimension at least $`D_{m-k}`$ by the sum identity. Therefore **each** side loses at most $`D_m-D_{m-k}`$ rows tight throughout, including over a nested path. For all the scales above (7) would exceed even that entire positive allowance for large $m$. Hence no choices of multipliers, prices, groups of the required width, preimages or order of blocks can make that certificate work throughout the path in these presentations. Their facet count can be enormous.

The same perturbation can start from a bounded positive lift of any pair, in affine hull coordinates with dimension $h$. For its projection $`\pi`$ write $`S_\epsilon=\pi(P_\epsilon)`$ where now $`P_0`$ is that lift. Replace the original pair by $`Q+S_\epsilon,2S_{\epsilon/2}`$. This has cost at most $`a+2b`$ from the products and the common projection, and the positive tight count is at most $`h-D_{m-k}`$. An unbounded lift can first be truncated by at most one paid inequality after removing lineality. Indeed bounded output kills lineality. In the pointed quotient the sum of slacks is strictly increasing on every nonzero recession ray, so cap it high enough to include one preimage per projected vertex. If needed add that row before calculating the new count. The doubled positive budget need not meet a record cap. Large hidden dimension may also invalidate a small-count conclusion.

The first example limits tight-row arguments, even with no ambiguity of preimages. The [second obstruction](polygon.md) separately handles arbitrary replacements of the two fixed lifts. Neither establishes resistance to changing the pair at the minimum $`V(m)`$.

## Circuit scope

For $`G(m)`$ count one physical binary maximum per node in an acyclic graph with free arbitrary real affine maps, signed coefficients, raw bypasses, arbitrary depth, fan-out and redesign. A uniform absolute error on the whole real input space disappears on evaluating at $tw$, dividing each wire by $`t\gt0`$ and taking the limit to infinity. Induction uses continuity at a maximum and kills every bias. This gives the exact support for all prices with the same count. The [reviewed triangular map](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives $`V(m)\le4(G(m)+1)`$. A lower rate for $V$ would transfer. Arbitrary lifts produced here are not thereby circuits. Neither minimum has been shown to exceed the [reviewed counting rate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) $`\Omega(D_m\log D_m)`$, nor has a construction at that rate been given.
