# Convex contact and the cost of sharing one scalar per product block

**BRIDGE · author candidate for [signed](../../../../../../OBLIGATIONS.md).** Use the projection in [Mixed faces](../../../../SPRINT.md). Take $`p,m\ge2`$, with $`p=m`$ for the size comparison. Write $`d=m^2`$, $`D=(p+2m)(p+2m+1)/2`$. Count each physical binary maximum in one acyclic real graph once, with arbitrary signed affine wiring, fanout and depth. All equalities here are exact, deterministic and simultaneous.

**Obstruction.** A convex majorant agreeing near every test has to answer mixed-price queries when just one word is intact and all other rows vary continuously. The [earlier shared products, §§2–4](../mf-bridge/proof.md) at `6e6a8a286b77e31535b2cd2f9a3ada3968503b7d` avoid this by shutting down together. Keeping separate free-bank sums and trying to fill the gap with signed sums of arbitrarily deep blocks controlled by one linear combination of the flags apiece costs at least $`pm^2`$ maxima, even with arbitrary real coefficients. The precise interface and the charge for sharing appear below. At $`p=m`$ this rules out $`o(m^{5/2}/\sqrt{\log m})`$ for this completion. The existence question for general signed graphs remains open. In particular this gives no unrestricted bound for evaluating $`h_P`$ or $`h_{C_n}`$ everywhere.

## 1. What convexity forces

Write $`a_j`$ for selector singles, $`t_{ij}`$ for selector pairs, $`b_j^X,b_j^Y`$ for selector-bank prices and $Z$ for the mixed table. Use only tests fixing $X$. For a real matrix $`A\in[0,1]^{p\times m}`$ define the following prices, with all other coordinates zero.

```math
 w(A)\colon\quad a_i=1-\sum_a A_{ia},\quad t_{ik}=-2,\quad
 (b_i^X)_a=2A_{ia}-1 .
```

For binary $A$ the score is $`1-L`$. Fix any row $j$ and binary word $q$, and allow **every** $A$ with $`A_j=q`$. Mix binary tests having that same row to obtain $`w(A)`$, for example by choosing the remaining entries independently with their specified means.

Let $`g\ge h_P`$ be convex and agree with $`h_P`$ on a neighborhood of every prescribed test. Choose a common small $`\eta\gt0`$ and add $`\eta`$ to $`a_j`$, a vector $y$ to $`b_j^Y`$ and $Z$ to the mixed prices. Denote the perturbed price by $`w_j(A,y,Z)`$. For $`\|y\|_1+\|Z\|_1\lt\eta/4`$ we have

```math
 g(w_j(A,y,Z))=h_P(w_j(A,y,Z))=
 1+\eta+\sum_b [y_b+(q^\top Z)_b]_+,\qquad [u]_+=\max(u,0). \qquad (1)
```

Indeed there are finitely many test neighborhoods. At every binary endpoint receiving this **same** perturbation, the bump breaks the selector tie, and any atom originally losing by at least one stays out. The winners have just selector $j$ active, $`X=q`$ and each free bit maximizing its displayed term. They attain the same value throughout the mixture. Convexity bounds $g$ above by this common value and any such word bounds it below. One can even arrange different prescribed banks at the other labels and use their convex hull by the same argument.

In particular one can expose $`Y=e_b`$ using fixed small private prices in an open box and taking $Z$ still smaller. Between $`q=0`$ and $`q=e_a`$ the change in the table derivative of that answer is $`E_{ab}\colon Z\mapsto Z_{ab}`$. The same open ball of tables works for every such query. This is stronger than agreement of the values at the unperturbed tests.

**Small failures.** In the sprint's two-label, one-bit test, $`XY-s_2X`$ vanishes on all four winners and their convex hull. It reads one on the false atom with the first selector on, $`X=0,Y=1,XY=1`$. Both sides of the exposed price matter. For the new test take $`p=m=2`$ and keep $`q=(1,0)`$ at label one. Average the tests with second word $`(0,0)`$ and $`(1,1)`$. Put just $`Z_{11}=\epsilon\gt0`$ and take the bump zero here. The two endpoint scores have the same maximum $`1+\epsilon`$, attained in both by the first label with $`Y_1=1`$. This forces the same answer at the midpoint for all small $`\epsilon`$.

* At the midpoint the earlier joint certificate has negative margin. The projected lower estimate there is $`1-2\epsilon`$ since all singles vanish, its pairwise lower estimate is at most zero and the zero-table branch loses $`2\epsilon`$.
* Dropping the certificate and giving the earlier two-by-two product routine unit height and the fractional flags $A$ also fails. Its first output entry is $`3\epsilon`$. In the first product the count $`1+1/2`$ gives flag $`1/2`$ at both weights two and one. Both reads pass the positive payload, while the fourth product passes zero on $`-\epsilon`$. The other two contributions to this entry vanish. The free sum at the retained label would already give at least $`1+3\epsilon`$. This failure concerns the indicated extension of the routine. Its original binary contract is intact.

## 2. The product interface

Here is a sufficient condition on an attempted completion for (1) to force a whole vector of products. On these probes assume it returns

```math
 \max\left\{R_j(A,Z),\ c_j(A,Z)+
 \sum_b [y_b+T_{jb}(B,Z)]_+\right\}. \qquad (2)
```

Only this free sum sees $y$. The array of input flags $B$ is $A$ or a continuous recoding, independent of $y$, with the following property for each fixed $Z$. As $A$ varies with $`A_j=q`$, the flags cover the entire cube slice $`B_j=q`$, for each $`j,q`$. For example any separate continuous ramp per entry fixing zero and one works, by the intermediate value theorem. Use the same product map $T$ for all probes. Arbitrary other competitors independent of $y$ fit in $`R_j`$. One may discard any additional convex competitor strictly losing at every binary test, by a common strict margin on small neighborhoods and convexity on their mixtures. A general signed competitor that loses at the tests need not stay out.

Take a small box about zero for $y$ and then a smaller table ball so all sign patterns of the true free coefficients have open sets in that box. Whenever some true coefficient is positive and none is zero, the answer has a decreasing direction in $y$. Thus $`R_j`$ must be strictly below the answer there. On each such open set the free sum in (2) agrees with (1). Its derivatives in $y$ force exactly the same bits at generic points. Comparing constant terms first with all bits positive and then with just bit $b$ negative cancels $`c_j`$, since $`m\ge2`$. Surjectivity now gives

```math
 T_{jb}(B,Z)=(q^\top Z)_b
 \quad\text{whenever } B_j=q\in\{0,1\}^m,
 \quad B_{-j}\in[0,1]^{(p-1)\times m}. \qquad (3)
```

No validity promise about the other rows is available. The argument also applies if the same coverage holds for each $y$ and the entire expression factors as (2) in $`B,Z,y`$ with the two outside terms depending only on $`B,Z`$.

For the lower bound we need less. Work on an open ball in a fixed affine table space $`Z_0+V`$ of dimension $`d'`$, using relative coordinates. Consider scalar answers $`F_{jb}`$, one per query, given by

```math
 F_{jb}(B,Z)=f_{jb}(B)+g_{jb}(Z)+\sum_{\ell\in\mathcal L}
 \phi_{\ell,jb}(\ell(B),Z). \qquad (4)
```

All functions are finite continuous piecewise affine on polyhedral cells. The list of nonzero real linear forms $`\ell`$ is common to all answers, with unused summands zero. Biases can be absorbed into the functions. On each slice $`B_j=q`$ for $`q=0,e_1,\ldots,e_m`$ suppose $`F_{jb}`$ has constant table derivative, independent of the other rows and of $Z$, with the difference between $`e_a`$ and zero equal to $`E_{ab}|_V`$. Equivalently on each slice it is affine in $Z$ with that specified slope difference and may have an arbitrary background-dependent intercept. Examples include (3) and the answers of (1) themselves on the fixed probes $`Y=e_b`$ if they admit (4) with $`B=A`$.

For each form use a subspace $`W_\ell\subseteq V^*`$ containing every difference of table derivatives of its block across cells, for each output. Use the joint span over the outputs. A fixed affine table bypass has zero cost in this accounting. Merge proportional forms, adding their subspaces. We prove

```math
 \boxed{\displaystyle \sum_{\ell\in\mathcal L}\dim W_\ell\ \ge\ p\,d'.} \qquad (5)
```

**Physical count.** In particular take a collection of blocks, each with one scalar flag input and the table as inputs and an arbitrary internal signed graph, followed by arbitrary affine combination of their outputs. A binary maximum is an affine bypass plus a hinge on a difference. After substituting the affine wiring, each hinge gap is affine in the scalar, table and predecessor hinges. The direct table covectors of these gaps span every change of table slope in that block by induction. A block with $k$ physical maxima thus needs at most $k$ dimensions, including all its outputs and all fixed substitutions in additional affine bias inputs. Reuse within the block or of its outputs in many sums is free. For disjoint sets of physical maxima this gives $`N\ge p\,d'`$ for total graph cost $N$, even granting the preprocessing and final readout free in the inequality. More generally a cover charging each gate in at most $r$ such blocks with the same direct covectors gives $`rN\ge p\,d'`$. Merely writing separate formulas for the probes does not certify such a cover.

This includes the earlier rank decomposition with a separate block for each scalar count, even allowing redesign of the entire block beyond integer reads. Common table-only scales may be frozen on a relative open slice of codimension $c$ within an affine cell, retaining $`d'\ge m^2-c`$ when at most $c$ affine scalar constraints are imposed. For example fix the table norm on a sign cell. The flag coverage and (4) must hold on that slice. The old joint guard breaks the coverage. An extra flag-dependent scale passed to every block, an arbitrary lower-dimensional recoding of a word, or a nonlinear computation mixing distinct controls may also escape these hypotheses.

## 3. Charging a shared direction once

**Tree of forms.** Divide each form by its signed first coefficient of maximum absolute value in a fixed order, absorbing this scaling in its functions. Its pivot coefficient is now one. Merge equal forms as above. For each pivot coordinate make a binary tree with its distinct normalized forms as leaves. At a nonsingleton node, split at any coordinate where its forms differ, putting those with the least coefficient on one side and the others on the other side. Label the split by the **row** of that coordinate. Attach to each node the sum of the leaf subspaces below it.

Charge the root space to the row of the pivot. At each split charge the intersection of its two child spaces to the row of the split. Let $`S_j`$ be the sum of all spaces charged to row $j$. The two-space dimension identity telescopes over each tree, so

```math
 \sum_j\dim S_j\ \le\space
 \sum_{\text{roots}}\dim W_{\text{root}}\space
 +\sum_{\text{splits}}\dim(W_{\text{left}}\cap W_{\text{right}})\space
 =\sum_\ell\dim W_\ell. \qquad (6)
```

In particular two leaves in the same tree differing only in row $j$ have $`W_\ell\cap W_{\ell'}\subseteq S_j`$ by the split separating them. This handles arbitrarily many simultaneous collisions without multiplying the cost by the number of pairs.

**Slopes on one slice.** Fix $`j,b,q`$. Suppress the output indices. Write $`x=B_{-j}`$, and examine the open product of the background cube interior and the relative table ball. Terms with pivot in row $j$ already have all their changes of table derivative in $`S_j`$. For a term with pivot outside that row we have

```math
 \ell(B)=u\cdot x+\delta_q,\qquad
 \|u\|_\infty=1,\qquad \delta_q=\ell(B_j=q,B_{-j}=0).
```

We claim its table derivative modulo $`S_j`$ is independent of the background at generic points for any generic fixed table. To see this, consider an interior facet across which this derivative changes and whose normal has nonzero background component. By continuity the full slope jump is a multiple of the facet normal, since the difference of the two affine pieces vanishes on the facet. Thus the normal has the form $`(\alpha u,v)`$ with $`\alpha\ne0`$ and nonzero $`v\in W_\ell`$ up to scaling.

The sum in (4) has no such mixed jump. Indeed on this slice the answer is a function of $x$ plus a fixed linear form in $Z$. Pure background and pure table terms cannot have a wall of this direction. Refine by the finitely many supporting hyperplanes and take a point in the relative interior of the facet avoiding all different hyperplanes. At least one **other** merged form must have a nonzero jump there on the very same hyperplane. Its table jump is proportional to $v$, so $`v\in W_{\ell'}`$ as well. If its pivot is in row $j$, its root pays for $v$. Otherwise its projected background vector is parallel to $u$. Both projected vectors still have their first maximum absolute coefficient equal to positive one. They coincide, including their pivot. The two original forms are distinct and can differ only in row $j$. Their separating split pays for $v$ by (6).

Consequently all background crossings that change a table slope preserve its class modulo $`S_j`$. For clarity, remove from the table ball the projections of all pure table walls and all intersections of distinct hyperplanes whose projected dimension is less than $`d'`$. For a generic remaining table the intersections of codimension at least two still have codimension at least two in the background fiber, or are absent, by the dimension formula for a linear projection. Generic endpoints in the open cube can be joined by a polygonal path crossing one wall at a time. This proves the claim. A table-only wall cannot be crossed on such a path. Background-only walls have zero table jump.

**Matching two slices.** Compare $`q=0`$ and $`q=e_a`$. For a term with pivot outside row $j$, the scalar argument on the closed background cube ranges over an interval of length $`\|u\|_1\ge1`$. The second interval is its translate by a number of absolute value at most one. Choose a single common scalar $s$ in their intersection, independently of the table. They may meet only at this endpoint.

For a generic table, the table slope of $`Z\mapsto\phi_\ell(s,Z)`$ agrees with the slope from each incident side in the scalar argument. Indeed remove the finitely many proper hyperplane sections at $s$ having nonzero table normal. A wall containing the entire constant-argument slice has zero table jump, by continuity. This justifies passage to endpoints from interior backgrounds as well. Choose a table avoiding all these exceptions for all the finitely many forms and both slices. By the background independence already proved, the two table derivatives of this summand at generic backgrounds agree modulo $`S_j`$. The matching background can be chosen separately for each form **after** proving that independence.

Terms with pivot in row $j$ have this property directly by their root charge, including restrictions to a fixed scalar at a wall. The pure table term cancels between slices and the pure flag term contributes nothing. Summing gives $`E_{ab}|_V\in S_j`$ for every $`a,b`$. The restrictions of the coordinate covectors span $`V^*`$, so each $`S_j=V^*`$. Equation (6) proves (5). The zero-dimensional case is vacuous.

**Sharpness for the product.** On $`|Z_{ab}|\le1`$, the following signed sum works in (3) and costs at most $`pm^2+pm`$ maxima, sharing the subtracted hinge for each flag.

```math
 T_{jb}(B,Z)=\sum_a\left([Z_{ab}+2B_{ja}-1]_+-[2B_{ja}-1]_+\right). \qquad (7)
```

This uses a separate scalar flag for each input bit. The obstruction concerns how the mixed signal enters the blocks. It makes no assumption about the signs of the internal contributions or the number of affine pieces one maximum can help generate.

## 4. Scope of the evidence

[Pricing.lean](Pricing.lean) checks the subspace accounting in (6) before summing by row, inclusion at a split, the closed-interval overlap, subtraction of the matched slopes and the scalar convex sandwich for two endpoints. The facet argument, the interpretation of each gate, the application to the product interface and the full dimension conclusion are hand proofs. No independent verdict is asserted.

[check.py](check.py) enumerates the complete one-bit winning set, replays the two midpoint failures with $`\epsilon=1/128`$ against the pinned earlier [code](../mf-bridge/replay.py), and checks (1) by enumeration at 8,192 endpoint or mixture prices with dense mixed signs. The required midpoint value was $`129/128`$, the lower estimate $`63/64`$ and the opened first mode $`131/128`$. Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-convex
python3 -B "$d/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pricing.lean")
```

All five printed Lean dependencies are `propext`, `Classical.choice` and `Quot.sound` only.
