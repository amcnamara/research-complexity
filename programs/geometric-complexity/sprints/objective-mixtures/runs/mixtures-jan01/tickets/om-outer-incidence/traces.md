# Keeping every open winner and dropping whole neighborhoods of marks

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** The [first control](incidence.md) keeps all marks but only some winners without a full joint input. Here keep **all** winners on open regions of the [whole simplex](../../../../MODEL.md). One simultaneous indicator lift can handle neighborhoods of all the marked neighbors constructed there, after a common refinement of cost $`O(D)`$. This includes every anchor and every choice of checkerboards in that proof. It applies to **any** starting outer polytope. If the starting body is admissible then so is the refinement.

For the desired uniform super-counting bound one can therefore **discard those neighborhoods** on the refined bodies. The remainder must itself be expensive. There is also a separate counting lower bound for the indicator lift, even with *all* marks discarded. The two observations distinguish the cost forced by the list of points from the extra cost of avoiding the remaining coordinate faces.

## 1. A sign test of linear cost in the pair dimension

Use [the pair coordinates](incidence.md#1-which-supports-are-charged), $`k=3r`$, $`d=\binom k2`$, $`u=\lfloor r/2\rfloor`$, with $r$ sufficiently large. To the zonotope (3) there add segments from zero with the following readings, for all labels $a$ and all ordered pairs of distinct labels as appropriate,

```math
\begin{aligned}
 H_a &= p_a-m/2,\\[0pt]
 L_{ai} &= p_i-\tfrac5{4u}(m-p_a),\qquad
 U_{ai}=p_i-\tfrac2u(m-p_a),\\[0pt]
 E_{ij} &= w_{ij}-p_i/(10u).
\end{aligned}                                                    \qquad (1)
```

These are linear forms on the same pair space. Every generator is nonzero, as is seen on pure masks. In an open mixture region we can avoid the finitely many ties of (1) and use a full-support law. Superscripts $+,-$ below denote indicators of the two strict signs. The following statements are used at such a law.

* Call $a$ high when $`H_a^+=1`$.
* Give $i$ a low annotation if some high $`a\ne i`$ has $`L_{ai}^+=U_{ai}^-=1`$.
* Disqualify $i$ if it is high or some high $`a\ne i`$ has $`L_{ai}^-=1`$ or $`U_{ai}^+=1`$.

Both annotations on one label are allowed. At least one of the following holds.

1. There is no high label.
2. At least $`k-u+1`$ labels are disqualified.
3. Some ordered pair has $i$ low, $j$ low or high, and $`E_{ij}^+=1`$.

Otherwise fix a high $a$ and a set $V$ of $u$ labels that are not disqualified. Every $`i\in V`$ is low, with $`p_i\gt 5(m-p_a)/(4u)`$ by that same $a$. For $`j\in(V\cup\{a\})\setminus\{i\}`$ we have $`w_{ij}\le p_i/(10u)`$. Put $`S=\sum_{i\in V}p_i`$. The mode $01$ word on $`V\cup\{a\}`$ has loss at most

```math
 (m-p_a)-S+\sum_{i\in V}\sum_{j\in(V\cup\{a\})\setminus\{i\}}w_{ij}
 \ \le\ (m-p_a)-9S/10\ \lt\ 0 .                                    \qquad (2)
```

The double count is safe by pair nonnegativity, and $`m-p_a\gt0`$ by full support. This contradicts the direct loss.

## 2. The excluded set of normals

Define $`\mathcal Y`$ by the following **strict** conditions for some nonempty set $A$ and a disjoint $u$-set $V$. No other signs are required.

* $`H_a\gt0`$ on $A$ and $`H_a\lt0`$ elsewhere.
* For every $`a\in A`$, $`i\in V`$, require $`L_{ai}\gt0\gt U_{ai}`$. For $`a\in A`$ and $`i\notin V\cup\{a\}`$, require $`L_{ai}\lt0`$ or $`U_{ai}\gt0`$.
* For $`i\in V`$ and $`j\in (V\cup A)\setminus\{i\}`$, require $`E_{ij}\lt0`$.

These include **every** vector $`y=w_A+\delta b`$ in [incidence, (2)](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope). Indeed for a pure anchor $A$ all its $`p_a`$ equal one there. The mass is $`1+\delta(1+\xi)`$. The bank singleton values divided by $`\delta`$ are $`4/(3u)+\xi/2`$ on $V$ and $`(r-4/3)/(2r-u)+\xi/2`$ elsewhere. Only the former lies strictly between $`5(1+\xi)/(4u)`$ and $`2(1+\xi)/u`$ for large $r$. All anchor labels are high for small $`\delta`$, and no others are. For an edge inside $V$ the entry divided by $`\delta`$ is at most $`\xi(q+\tau)\lt 1/(12r^2)`$ by the bounds on the uniform bank pair probability and the perturbation. This is below $`(4/(3u))/(10u)`$. Cross edges to $A$ have zero entry. This proves membership.

The new segments are independent of $`\delta`$. Decrease it, if necessary, to preserve every strict sign at each pure anchor. The exposed faces of these segments at the pure and marked rays intersect. Thus in the refined sum the old ties still give the two facets and their common ridge. All the direction-cover lower bounds survive. In particular the neighborhoods just defined cannot be removed cheaply by a lift providing inward translations for those rays.

## 3. One indicator projection

Let $P$ be the sum of any starting body $`P_0`$ of lift cost $`p_0`$ and any positive multiple of the refined zonotope. Use the product lift first. Choose one preimage at each open winner, and any supporting certificate for the old summand of each marked facet in $`\mathcal Y`$. On the segments use their own endpoint certificates. Each winner has an exposing mixture as in section 1, since the region has nonempty interior. At its chosen preimage every segment of (1) has the forced endpoint. Its two slack indicators are precisely the positive and negative sign bits, in the order of lower and upper bounds.

Use the whole indicator box. For each low or disqualification annotation, introduce variables in $`[0,1]`$ for its displayed conjunctions and disjunctions. For a conjunction bound the output above by each input. For a disjunction bound it above by their sum. Use the same rule for a variable $N$ for the conjunction of all negative $H$ signs and variables $`B_{ij}`$ for the pair conditions in alternative 3. Write $`D_i`$ for the disqualification variables. Require

```math
       N+\frac{\sum_i D_i}{k-u+1}+\sum_{i\ne j}B_{ij}\ \ge\ 1.         \qquad (3)
```

The low and disqualification variables are shared across all pairs. The total number of inputs to all these constraints is $`O(d)`$ apart from the original box. The literal Boolean values supply preimages for every winner by (2).

Now impose that all coordinates in a marked certificate support vanish. A positive segment reading forces the **negative** sign bit to zero since its upper slack has a positive multiplier. A negative reading forces the positive bit to zero. Thus all signs opposite to the strict conditions defining $`\mathcal Y`$ vanish. Every other coordinate may remain fractional. Because $A$ is nonempty, $N=0$. Only members of $A$ can contribute as high and only members of $V$ as low. No member of $V$ can contribute to $`D_i`$. Every potential $`B_{ij}`$ is zero by the last strict condition. The left side of (3) is at most $`(k-u)/(k-u+1)`$, a contradiction.

This gives cost $`O(p_0+D)`$ in the product lift. By [the one-shift comparison](incidence.md#1-which-supports-are-charged) the resulting marked submatrix admits one strictly positive subtraction at width $`O(p_0+D)`$. Applying that comparison in the other direction proves a bound $`O(p+p_0+D)`$ in **every** lift of $P$ with $p$ inequalities and any choices of preimages and certificates. Nothing requires the strict subtraction in the new coordinates to be inverse polynomial.

## 4. The residual question after arbitrary redesign

If $`P_0`$ is admissible, every open winner of $P$ decomposes with an open winner of $`P_0`$. Indeed a fixed decomposition is optimal termwise throughout its winning region. The normal cone of that old vertex has nonnegative pairing with every word loss vector because its incident facets do. The cone at the new vertex is contained in it. Thus $P$ is admissible. This refinement also preserves any physical input with all its columns, as shown in [incidence, section 4](incidence.md#4-testing-simultaneous-contacts).

For $`p_0=O(D\log D)`$ take the product lift. Define the residual price by keeping every open winner and avoiding just the marked supports with normals **outside** $`\mathcal Y`$. Intersect a qualifying indicator polytope with the one in section 3, sharing its box coordinates and retaining both sets of hidden variables. Intersection costs at most the sum and retains all required points. Thus dropping $`\mathcal Y`$ changes the price by at most $`O(D\log D)`$. The same holds for any lift of this order.

Consequently the proposed uniform super-counting lower bound for each fixed budget constant is equivalent, with changes of constants, to one on these residual systems for the refined bodies. In one direction the full bound applies to the refinement, then subtract the stated overhead. In the other, a cost at counting order on an infinite sequence of the original admissible systems gives, by (1) of [incidence](incidence.md) and the [facet transfer](../../reports/2027-01-01-facet-shrink.md), physical pairs at that order. Their capped outer bodies refined as here still have cheap indicator lifts, hence cheap residual systems. This second implication need not preserve the supplied original body.

## 5. What the indicators cost even without any marks

For every admissible $P$ with polynomial lift size and **every** choice of preimages, even just containment of the required indicators inside the box forces

```math
                h\ge(2-o(1))r^2\log_2 r .                           \qquad (4)
```

Here $h$ counts the inequalities of the indicator lift alone. To see this, take the list of open winners $Z$ of $P$. From admissibility and finiteness, one dilation of $P$ contains all points $`\gamma z-a_x`$ for $`z\in Z`$ and every word. At an unmarked facet this follows by sign. At a marked facet the slack at $z$ is strictly positive. The open list supplies the support everywhere by continuity. Fixed lift slacks in the dilation and the supporting multipliers of each mixture therefore pay the entire joint table on this list with width at most $p$, including ties and losing sums. Equivalently take the negative body $`\gamma\,\mathrm{conv}(Z)`$ just for this width test. Its lift cost is unknown and is not needed for the lower bound.

Apply [GLUE's incomparable lists, (1)](../om-glue/blocks.md#claim-and-cost). Its hypothesis holds since the number of active word indices in any of its slices is at most the polynomial $p$. This gives $`2^{(2-o(1))r^2\log_2 r}`$ pairwise incomparable winner lists on $Z$. The result uses only the stated width and actual rows, including generic positive averages on tight masks.

For each of those prices choose any dual optimum in the original lift of $P$ and let $I$ be its positive support. The cube face $`\sum_{i\in I}t_i=0`$ intersects **any** qualifying indicator polytope in an exposed face. Its required points are exactly the indicators belonging to the price's list, by complementary slackness in either direction. Thus these are distinct nonempty faces, with no dependence on a preferred preimage. They lift to distinct faces in every indicator extension. A polyhedron with $h$ inequalities has at most $`2^h`$ faces other than the empty face by the active sets, even with free equations and unbounded fibers. This proves (4).

The same list argument forces this counting bound on $p$ itself. It cannot by itself show a higher order for $h$, since the whole indicator box already realizes these traces with $2p$ inequalities. The missing step is to force additional cost for avoiding the residual marked faces at the same time. The exhibited near-pure neighborhoods fail to do so even when the **entire** open list is used.

**Scope.** Author deductions at the [run comparison](incidence.md#scope-and-comparison), with the same direct loss, one-way transfer and fixed-order limits. For comparison, [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21) relates monotone separation to a shifted rank. Here (3) gives an explicit geometric separation for a partial list of forbidden cube faces. The [direction method](../om-switch-outer/menu.md) requires its witnesses to pair nonnegatively with every pure price. This indicator projection has no such requirement. The residual lower bound and independent review remain open.
