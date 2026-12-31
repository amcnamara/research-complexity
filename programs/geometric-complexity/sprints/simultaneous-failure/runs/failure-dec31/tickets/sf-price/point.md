# One point tests every price at once

**PRICE · [Decision](../../../../SPRINT.md) · [Comparison theorem](price.md)**

Fix a cube of columns in the output of a real lift. For most rows, I give one explicit point which **must belong to the output**, independently of any separating price. This statement holds after arbitrary changes of lift or right sides if the final system is small and keeps the same columns. A second result shows why that geometry alone cannot finish the unrestricted proof. The very same points survive intersections of many suitably translated bodies even when those bodies are allowed unlimited complexity. The exceptional rows can depend on the translation.

## 1. The point and the bound

Let $`c_B`$, $`B\subseteq[k]`$, be vectors in a real finite-dimensional space, quadratic in the indicators of $B$. This includes the fixed selector-one columns on any $k$-trace, their affine images and common translations. Write $`p_A=(1/4)^{|A|}(3/4)^{k-|A|}`$. For each nonempty $A$ of size $s$ let $`P_A(u)`$ be the mean of $`c_B`$ under independent bits, with probability $u$ on $A$ and $`(1-u)/3`$ outside. For $`\theta\gt0`$ set

```math
 y_A(\theta)=P_A(0)+\theta P_A'(0).                                 \qquad (11)
```

This is a signed affine combination of just disjoint and single-hit columns. In ordinary singles and pair coordinates the readings are

```math
 \begin{array}{c|cc}
 & i\in A & i\notin A\\[0pt] \hline
 x_i & \theta & (1-\theta)/3
 \end{array}
 \qquad
 \begin{array}{c|ccc}
 & i,j\in A & \text{one in } A & i,j\notin A\\[0pt] \hline
 x_{ij} & 0 & \theta/3 & (1-2\theta)/9 .
 \end{array}
```

Other readings follow the affine map, for example the selector stays one. The zero internal entries mean that $`s\theta\gt1`$ is already outside the true correlation body. In fact the ordinary price with unit singles on $A$ and pair coefficients $-2$ inside $A$ has support one and reads $`s\theta`$. The sprint selector price has support zero and reads $`s\theta-1`$.

**Forced inclusion.** Let $X$ be the actual output of any real polyhedral system with $b$ inequalities, free equations and arbitrary fibers, containing every $`c_B`$. The system is fixed before testing rows. Allow different positive $`\theta_A`$. Then

```math
 \boxed{\displaystyle
 \sum_{\substack{A\ne\varnothing\\y_A(\theta_A)\notin X}}
        p_A \exp\left(\frac1{2\theta_A}\right)\le256 b .}              \qquad (12)
```

In particular, on the sprint trace, take $`\theta_A=21/(10s)`$. Among rows with $`s\ge k/5`$ the excluded mass is at most $`256 b\exp(-k/21)`$, vanishing even at $`b=2^{k/16}`$. For a price whose scores relative to $`c_\varnothing`$ are zero at disjointness and $\lambda\gt0$ at one hit, the relative score at (11) is $`s\theta_A\lambda`$, with no condition on other hits. When this point belongs to $X$, the fresh normalized loss above any one-hit column is at least $`11/10`$. This blocks every such price, including those invisible on part of the embedding. The price need not meet any extra constraint on the original body for the obstruction to hold. Shattering as in [Section 1](price.md#1-a-statement-on-the-table) rules out success on the required fraction in the $`4k`$ panel.

More generally, for $`b\ge1`$, $`0\lt\eta\lt1`$, the choice $`\theta=1/(2\ln(256 b/\eta))`$ forces simultaneous inclusion except on mass at most $\eta$. In particular the internal mass $`s\theta`$ can grow as $`\Omega(k/\ln k)`$ on a full $k$-bit cube with $`b=k^{O(1)}`$ for fixed $\eta$. This last observation applies to the fixed columns and gives no bound on a virtual pair by itself.

## 2. Proof of (12)

Choose one separating price for **each** missing point. The image is a closed polyhedron, so a strict separation with finite attained support exists. Put $`F(B)=h_X(w)-w\cdot c_B`$ for that row. Let $D,H$ denote the disjoint and single-hit averages $`D_A,H_A`$ in [Section 3](price.md#3-few-rows-allow-a-large-decrease-in-one-quadratic-part). Write

```math
 V(F)=D\!\left[F(B)\left(|B|-\frac{k-s}{3}\right)\right].
```

Deriving at zero on the inside coordinates replaces the disjoint law once per coordinate by a single hit. For each outside coordinate, the logarithmic derivative of its probability factor is $-1$ at one and $`1/2`$ at zero. Hence the exact identity is

```math
 h_X(w)-w\cdot y_A(\theta_A)
 = DF+\theta_A\left(s(HF-DF)-\tfrac32 V(F)\right).                 \qquad (13)
```

If $`DF=0`$, nonnegativity gives $`V(F)=0`$, so this price cannot separate. Rescale to $`DF=1`$. Negative slack in (13) gives

```math
 \frac{s}{2}(1-HF)+\frac34 V(F)\gt\frac1{2\theta_A}.                \qquad (14)
```

The outside probability in (11) is essential. Its derivative pays the cardinality term in the entropy score exactly.

On the disjoint cube, nonnegative quadratic $F$ with mean one satisfies $`\|F\|_2\le16`$. To see this, expand in products of the centered variance-one coordinates. In the fourth-moment estimate of [Section 3](price.md#coefficients-leading-outside-the-row), condition on the other coordinates in $`F=u+\chi v`$, now with $v$ possibly variable. Taking the square root of the averaged inequality and using the triangle inequality gives

```math
 \|F\|_4^2\le\|u\|_4^2+4\|v\|_4^2
 \le \sum_S 4^{|S|}\widehat F(S)^2\le16\|F\|_2^2 .
```

The middle bound is induction on variables, since the coefficients of $v$ correspond to sets containing the removed variable. Use orthonormality and degree at most two in the last step. Interpolation gives $`\|F\|_2^3\le\|F\|_1\|F\|_4^2`$, proving the estimate. The disjoint law with density $F$ therefore has relative entropy at most $`\ln D(F^2)\le\ln256`$ by Jensen under that law. No upper bound on individual disjoint slacks was imposed.

These rows have one nonnegative factorization of width at most $b$ by LP duality, choosing one preimage for each column for all the prices. Apply [the row estimate, equations (1)–(2)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md#result) to this one table. Equation (14) gives (12). Equations and ties introduce no positive constant because the supports are attained.

## 3. The same obstruction with free positive copies

Keep the final $`c_B`$ quadratic. Give the [comparison theorem](price.md#2-why-this-applies-to-reoptimization) its arbitrary visible-output coupling and common feasible tuples, with $L$ blocks and $r$ residual products as in (1) and (5) there. The final output $X$ need only be a polyhedron. Do **not** constrain its total complexity. Each tested block must satisfy the geometric hypotheses there. In particular it can be a previously tightened body retaining comparisons through the empty column.

For $`\theta_A=21/(10s)`$ the following bound now holds for exclusion of the point by **any price**, even with no prescribed disjoint or single-hit scores.

```math
 \Pr\{s\ge k/5,\ y_A(\theta_A)\notin X\}
 \le L\,2^{-k/10+o(k)}+r\exp(-k/21+O(\sqrt k)).                     \qquad (15)
```

Thus even when each block separately is allowed arbitrary complexity, if $`L,r\le2^{k/16}`$ then this same point survives on almost all rows. This use of $r$ charges auxiliary inequalities and any moving translations as in (5). It requires no charge for a block with a common translation.

**Proof.** Choose separating prices as above and normalize $`DF=1`$. Split $`F=W+\sum_\ell g_\ell`$ as in [Section 2](price.md#2-why-this-applies-to-reoptimization). The charge sum is now at most $`F(\varnothing)\le16(k+1)`$. Indeed there are at most $`(k+1)^2`$ coefficients in the orthonormal expansion, each basis product has absolute value at most one at the empty column, and the coefficient norm is at most $16$.

The probability estimate of [Section 3](price.md#3-few-rows-allow-a-large-decrease-in-one-quadratic-part) still holds upon replacing $`a/100`$ in (6) by $`a/(k+1)^{3/2}`$. Here are the changes to that argument, to account for the absence of a pointwise disjoint cap.

* After scaling the offending quadratic part by its own disjoint mean, the charge is at most $`(k+1)^{3/2}`$. Thus at most $`4(k+1)^{3/2}/\gamma`$ reversed strong versus small comparisons occur. Remove centers with more than $`k^{3/4}`$ such comparisons. At most $`O(k^{3/4})`$ centers are discarded.
* The remaining active set still has size greater than $`3s/10`$ for sufficiently large $k$, since $`11/35\gt3/10`$. The bound (8) is unchanged. In the same covering argument use the remaining active indices for both endpoints. Until $`s/4`$ are covered, more than $`s/20`$ remain. Every chosen neighborhood has only $`O(1)+k^{3/4}`$ outside labels.
* A union of at most $400$ such neighborhoods therefore contains at least $`k/20`$ indices with at most $`O(k^{3/4})`$ exceptions to inclusion in $A$. The extra binomial sum costs $`2^{O(k^{3/4}\log k)}`$. This proves the claimed uniform estimate.

Remove the exceptional rows of all $L$ blocks. At any remaining separation, (14) and $`|V(F)|\le16\sqrt{2k/9}`$ imply $`1-HF\ge 10/21-O(k^{-1/2})`$. Put $`m=DW`$, $`h=HW`$. Summing the nonexceptional bounds over blocks gives

```math
 m-h\ge\frac{10}{21}-\frac25(1-m)-O(k^{-1/2}),
 \qquad 0\le m\le1 .
```

In particular $`m\ge1/10`$ eventually, since $`h\ge0`$ and $`10/21-2/5\gt 3/50`$. It follows that $`1-h/m\ge10/21-O(k^{-1/2})`$. The disjoint density $`W/m`$ has second norm at most $160$ by domination by $`F/m`$. As above its entropy costs at most $`\ln(160^2)`$ and its centered size term costs $`O(\sqrt k)`$. The row estimate applied to the residual alone gives the second term of (15). This proof imposes no restriction on how the fresh support splits among the blocks.

## 4. Why changing the winning translation still matters

Take $`X_q=R-q`$ for any fixed $`q\in Q`$, with $`R=C_n+Q`$. Each $`X_q`$ contains the fixed columns. For a cheap positive lift, (12) makes the exclusion probability small uniformly in the choice of this **one** $q$. The following adverse test isolates the gap between this assertion and having inclusion for every $q$ on one common row.

Use the [previous signed permutahedron](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/pairs.md#choices-and-costs) as a summand of $Q$ and take ordinary selector-one columns. The argument works with any additional summands. For every list of $`L\le 2^{k/16}`$ points of $Q$, use (15) on the intersection of those translates. There are only equations tying their outputs and $`r=0`$. Even without any assumption on $`\mathrm{xc}(R)`$, the same $`y_A(21/(10s))`$ belongs to the intersection for all but vanishing probability. This is simultaneous against **all** separating objectives, after imposing the equations.

Yet for every nonempty row $A$, take any $`q_A`$ maximizing the sprint selector price $`w_A`$ on $Q$. The support on $`R-q_A`$ at that price is zero and the point scores $`11/10`$. Thus **every single row** has an excluding translation. In particular

```math
 \forall A\ne\varnothing,\qquad
 y_A\left(\frac{21}{10s}\right)\notin\bigcap_{q\in Q}(R-q)=C_n .
```

The equality follows by separating any point outside $`C_n`$ and taking a maximizer on $Q$ at that separating price. This adverse test is invariant under any replacement of the presentations of these intact bodies, disjoint factor blocks and padding $`(Q+R,2R)`$. It is a lower bound on the number of translates needed for this exclusion, without counting their implementation cost. There is no assertion that this example has a cheap positive lift.

**Remaining decision.** Equation (12) holds for an arbitrary new body of low cost, including after changing hidden inequalities and reoptimizing, whenever the fixed columns remain. Equation (15) additionally handles expensive blocks with the specified comparison property. The quantifier example invalidates the inference from frequent inclusion for each fixed translation at this threshold to inclusion for every translation on some row. It does not rule out using the physical inequalities of both lifts to exclude that example or correlating newly tightened hidden constraints across translations. I have no implication from the unrestricted joint budget to a contradiction. The cubic decision remains open.

## Verification and provenance

[Point.lean](Point.lean) checks the finite relative entropy inequality from a second moment, the outside derivative coefficient, the passage from negative slack to the entropy score, the exceptional mass bound given the entropy inequality and the last scalar price comparison. All five axiom reports on Lean 4.19.0 at trust zero with warnings fatal use only `propext`, `Classical.choice` and `Quot.sound`. Formula (13) on the product law, the moment induction, the entropy input, the geometric transfer and the combinatorial proof of (15) are hand arguments. No independent verdict is claimed.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-price
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Point.lean")
node graph/github_math.cjs "$d/point.md"
node --test graph/test_markdown_math.cjs
```

The [comparison proof](price.md) is at `377300290311d41f753392a7b724099e4fe6b236`. Earlier project sources are at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. The [earlier estimate](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/bound.md#result) controls variable disjoint slacks by a cardinality term and relative entropy. Here the outside derivative accounts for the first exactly, while quadraticity controls the second uniformly in the choice of price. [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) gives the prior prescribed-level result. For the search scope and limitations see the [comparison notes](price.md#checks-and-comparison). I additionally checked semantic and web matches for correlation polytope approximation and unique disjointness. Priority remains open.
