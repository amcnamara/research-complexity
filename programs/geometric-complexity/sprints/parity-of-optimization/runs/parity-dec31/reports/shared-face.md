# Many independent comparisons survive a shared correction

**Supervisor test for [signed reuse](../../../../../OBLIGATIONS.md).** Consider any polynomial-size graph satisfying the unrestricted [parity requirement](../../../SPRINT.md). Fix one paired projection of dimension parameter $d$ from the [anchor test](anchor.md#a-consequence-even-for-the-balanced-family-alone). At least $`\Omega(d^{4/3})`$ different physical maxima must **each** exhibit $`2^{\Omega(d^{1/6})}`$ directions of their input differences over a particular set of tied faces.

This remains true after removing the contributions of $`\lfloor d^{1/6}/8\rfloor`$ shared wires, chosen afresh after seeing each price. It even allows arbitrary corrections of that joint rank. At a common price many independent differences must escape the same proposed explanation. The statement below specifies when the choices are made. It applies already to the weaker coverage requirement on all physical maxima in the anchor test.

**Adverse result.** Even this dispersion is inexpensive if tested on one favorable patch per face. A polynomial collection of comparisons, invisible to final parity, passes that test for every sign pattern but goes completely quiet on another patch of each of those faces. The global size question stays **Open**.

## Prices and physical rows

The original graph has only price inputs and zero, binary addition and maximum, exact values and the prescribed parity at every signed integral input. Allow arbitrary depth, sharing, repetition and redesign. Count each gate once. Place no bound on the lattice summand in $`C_n+2Q`$.

Use $`n=2m+1`$ and $`d=2\lfloor m/2\rfloor`$. Take the [two successive faces and projection](anchor.md#a-consequence-even-for-the-balanced-family-alone) at `2de14f5184095ff3a06eb16240f82d47e2ebc864`. The first face ties the anchor with all ordinary words of size $m$. The second ties it with words choosing one bit per pair in the two banks, with prescribed spares. Keep the anchor, one bit of every pair and all products among the kept ordinary bits. In these coordinates write $`p(x)`$ for the singles and pair products of a $d$-bit word. The projected target is the pyramid

```math
 K=\mathrm{conv}\left(\{(1,0)\}\cup\{(0,p(x)): x\in\{0,1\}^d\}\right).
```

A price in this projection is $`(\alpha,y)`$. To track the wires, take the corresponding faces on **every** wire. Each addition still adds faces. At a strict maximum retain only its chosen input and at a tie keep the maximum. Projecting commutes with these operations. This only restricts a given graph, preserving physical identities and not increasing the count. Real prices refer to exposed faces of the integral polytopes.

At a further price in this projection, choose one reference child at each remaining tie, the same at all uses. Strict comparisons use their winners. A tied maximum supplies the **row** given by the first child's reference slope minus the second's. No averaging over executions is needed. For an output test keep all ties reached by following both children of every reached tie and both inputs of a sum. For a test on all wires keep every tie. These conventions do not discard the cost of any gate.

The rows span all the exposed slope differences of the wires being tested. Indeed subtract the reference slope from any other exposed vertex. At a sum the deviations add. At a maximum a change of child adds or subtracts the same fixed row in addition to the child's deviation. Induction proves the assertion even with reconvergence. Conversely each row belongs to the direction space of the exposed face of its maximum since both reference points belong to it.

## A family of faces with a common sign pattern

Take $`t\ge1`$ disjoint blocks of size $`b\ge 2`$ with $`tb\le d`$. Write a bit as a spin $`2x_i-1`$. Choose a sign word $`\sigma\in\{-1,1\}^b`$ with $`\sigma_1=1`$. In each block $q$ require

```math
       2x_{qi}-1=\theta_q \sigma_i,\qquad \theta_q\in\{-1,1\}.
```

Every block uses the **same** sign word. The $t$ spins $`\theta_q`$ vary freely. Fix spare bits at zero. These words together with the apex form an exposed face. Penalize each wrong equality or inequality with the first bit of its block, and each wrong spare. These penalties are quadratic on bits. Discard constants and set the anchor price to the common winning score.

Let $`W_\sigma`$ be the span of $`(1,-p(x))`$ for these words. Its dimension is

```math
                  r=1+t+\binom t2.
```

Indeed a fixed invertible linear change using the first coordinate as the constant takes each vector to one, the spins, and their pair products. The resulting vector is a sum of coefficient columns times $`1,\theta_q,\theta_q\theta_{q'}`$. These functions are independent even on assignments with at most two positive spins, by changing to bits and taking first and second differences from zero. Each column has a private group of $b$ coordinates reading exactly $`\sigma`$.

* For the constant use the leading one and products of the first spin of block one with all others of that block.
* For a single use its block of spins.
* For a pair use every spin of the first block in that pair times the leading spin of the second.

Thus for each column there is a fixed linear projection under which a vector of $`W_\sigma`$ reads the column coefficient times $`\sigma`$. In particular **linearly independent sign words give a direct sum of their spaces**. Apply the projections to any putative relation, one column at a time.

### What is forced at one price

Take any relative interior price of this pyramid face generic for the projected wires. This means that the exposed wire differences all lie in $`W_\sigma`$. Only finitely many proper hyperplanes have to be avoided inside its annihilator. Then the tied rows span exactly $`W_\sigma`$ in either of these cases.

1. For a valid graph use the output test. By the [lattice characterization](../tickets/po-check/review.md) the restricted output has the target pyramid as a Minkowski summand. This is preserved by taking the two faces and projecting. Hence its exposed differences span at least $`W_\sigma`$.
2. For a graph satisfying just the reduced two-hull equality of [the anchor test](anchor.md) for this pairing, use all wires. For any of the displayed words $x$, refine the price to expose only the apex and $x$ in the pyramid. At a generic such refinement some wire has two winning projected points of different anchor heights by the parity equality. They need not both be vertices after projection. The face nonetheless contains a nonzero segment parallel to $`(1,-p(x))`$, since all its differences are parallel to that edge by genericity. This segment lies in the original wire face by sufficiently small refinement. Do this separately for each $x$ to get span at the **one original price**. No costs at the refinements are added together.

In particular the argument in the second case does not transfer an odd length through a projection that hides an endpoint.

## Removing a common space of changes

Before selecting the sign word, give any list of $`M\ge1`$ real linear spaces of dimension at most $`a\ge1`$ in the row coordinates. A single list may pool all the gates' proposed explanations. Fix $`0\le p\lt r`$. With the exception of at most

```math
                  M^{p+1}\,2^{a(p+1)-1}                              \qquad (1)
```

of the $`2^{b-1}`$ sign words, the following holds at **every** generic price of the indicated face and for every reference choice. Pick any common space $U$ of dimension at most $p$ **afterwards**. Call a tied row covered if it belongs to $`U+A`$ for some listed space $A$, different spaces allowed for different gates. Then

```math
        \mathrm{rank}\{\text{covered rows}\}\le p .
```

In particular one can take at least $`r-p`$ independent actual rows from distinct maxima outside the cover. This independence is for the original rows. Their residuals after subtracting members of $U$ are outside the listed spaces but need not be independent.

**Proof of (1).** A space of dimension $k\ge1$ can meet at most $`2^{k-1}`$ of the spaces $`W_\sigma`$ nontrivially. Otherwise take a maximal independent subset of the sign words it meets. Each contributes an independent nonzero witness by the direct sum property, so their number is at most $k$. All met sign words lie in their span and have coordinate one fixed. This leaves affine dimension at most $`k-1`$. An affine space of dimension $h$ contains at most $`2^h`$ sign words. Split at a varying coordinate and induct, as each of the two sides loses at least one dimension.

Avoid all signs for which $`W_\sigma`$ meets any sum of $`p+1`$ listed spaces nontrivially. Counting ordered choices with repetition gives (1). Now if $`p+1`$ independent rows were covered, write each as a listed part plus a correction in $U$. Some nonzero linear combination cancels the corrections. The original rows are independent, so this gives a nonzero vector in the avoided intersection. This proves the claim.

**Physical interpretation.** Freeze the reference choices. Mark at most $p$ wire outputs and treat all their downstream uses as independent variables, one variable per marked output regardless of fan-out. In each comparison subtract the contributions through those variables, retaining its direct dependence on the original prices. Substitution back recovers its true row by adding a combination of the $p$ actual reference slopes. In particular if marks are nested the substitution uses a variable at the first marked output encountered backwards on each path. One still counts the comparison at a marked gate itself. The proof allows all choices of marks simultaneously, with no bound on their coefficients or their own subgraphs.

## A quantitative consequence for each of many gates

Let $g$ be the number of physical maxima. Put $`l=\lfloor b/(4(p+1))\rfloor\ge1`$ and suppose $`g\le2^l`$. For **each** sign word select any one generic price, references and common correction space of dimension at most $p$. Subtract any member of that space from each tied row there. For each gate also quotient its residual rows by a fixed space of dimension at most $`l-1`$, allowed to depend on the entire table but fixed across signs for that gate. Count distinct nonzero unoriented lines in this quotient at that gate.

There are at least $`r-p`$ physical maxima each with **more than** $`2^l`$ such lines. Indeed pool the lines of all gates having at most that many, lifting each line together with its gate's quotient space. Include the quotient space alone for a gate having no nonzero line. The list has at most $`g2^l`$ spaces each of dimension at most $l$. Its exception fraction in (1) is at most

```math
                    2^{3l(p+1)-b}\le 2^{-b/4}.
```

At each remaining sign word the independent uncovered rows must all come from gates exceeding the count. The list may be made from the observed table since (1) bounds the number of exceptions for **any one** list and the table contains every sign word.

Take $`b=\lfloor d^{1/3}\rfloor`$, $`t=\lfloor d/b\rfloor`$ and $`p=\lfloor d^{1/6}/8\rfloor`$. Then $`l=\Omega(d^{1/6})`$, $`r-p=\Omega(d^{4/3})`$, and any polynomial size meets the hypothesis for large $d$. The use of the real row span requires no bound on integer coefficients. The independent gate count alone is well within polynomial size.

## Adverse test on one patch per sign

Here is a test of that last cost inference in the projected price space, with $`b\ge4`$. It has polynomial cost and its total contribution to parity is zero. It realizes the entire row span on one relative neighborhood per sign word in a **single** graph. Thus the rank and line counts including the shared corrections above hold on these chosen samples. This example fails the all-prices hypothesis.

For the first price per sign use the star penalties defining the face above, each with weight one. A required equality of two bits uses minus their disagreement. A required difference uses minus their agreement. After dropping constants the pair price is respectively $2$ or $-2$. In block one write $`z_i`$ for the pair price of positions one and $i$ when $`i\gt1`$, and put $`z_1=|z_2|`$. Hence $`z_i=2\sigma_i`$.

Use one comparison for each of the $r$ assignments $`\theta`$ with at most two positive spins. For a singleton or pair $S$ of block positions, let $`w_S`$ denote its ordinary coordinate price. Ignore spares. The following expressions describe the gaps used to check the comparison.

```math
 \begin{aligned}
  B_S &=(b+2)\left(2\sum_{(q,i)\in S}\theta_q z_i-(2|S|-1)z_1\right),\\[0pt]
  L_S-R_S &= \max(B_S+w_S,0)-\max(B_S,0).
 \end{aligned}
```

Both slots are ordinary positive supports. For clarity, write $`B_S=P_S-Q_S`$ by collecting positive and negative terms separately, using $`|z_2|=\max(2z_2,0)-z_2`$. Take $`L_S=\max(P_S+w_S,Q_S)`$ and $`R_S=\max(P_S,Q_S)`$. There is no physical subtraction. The comparison is between $`\sum_S L_S`$ and $`\alpha+\sum_S R_S`$. All these last comparisons feed just twice their sum. This costs $`O(r d^2\log(b+2))`$ gates by doubling and adding the bounded integer multiples. Inputs are the price coordinates and zero.

On the prescribed star price $`B_S`$ is positive exactly when all the designated word's bits in $S$ are on. Its magnitude is at least $`2(b+2)`$, more than any $`|w_S|`$. All earlier comparisons are strict. Hence the difference of the final two slots is exactly the word score minus the anchor price throughout a neighborhood. All $r$ comparisons tie on the face, with the independent directions already identified.

For the other price reverse the relation on the first spoke of block one, between positions one and two. Add two correct relations joining position two to positions three and four. Each of the two resulting edge-disjoint paths between one and two imposes the original relation. Violating it costs at least two on those paths, while gaining just one on the reversed spoke. Thus the same words still win and the best original penalty total is now $-1$. Set the anchor price equal to the best score after dropping constants. Only the sign of $`z_2`$ changes among the readings. Every designated word now has the wrong second sign in every block. All earlier comparisons remain strict by the same margins, since the single coefficients have magnitude at most $`b+1`$. All final comparisons are strictly on the anchor side. The whole added graph is quiet on a relative patch of the very same face. These two patches show exactly why evidence at just one chosen price per sign does not settle the cost question.

## Decision and checks

A sufficient additional implication would be that after a justified polynomial-cost redesign of any valid graph of size $s$ there is a simultaneous choice of the sampled prices, references and allowed corrections with at most $`2^{(1+\log_2(s+2))^c}`$ lines per gate for some absolute $`c\ge1`$. The count above would force $`\log_2(s+2)=\Omega(d^{1/(6c)})`$, also if the redesigned graph already exceeds the gate threshold. Setting unused price fields to zero covers intervening lengths. This missing implication must use freedom to choose the prices or global correctness, and cannot be deduced from the sampled ranks alone. No restriction on depth, vertical width or slack was imposed. The unrestricted result is **Open**.

The comparison snapshot is `d999cbc4ad0402cb36551cd1398c326efa97dd42`. The [signed partition argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) treats many fixed subspaces in cut coordinates. The [star direction bound](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-110827-star-directions.md) already gives exponentially many directions at each of linearly many labels in its setting with a fixed quotient, using a different family of faces. Here the repeated signs include an apex coordinate, the shared correction space can follow the price, and the physical test needs only the [paired hull identity](anchor.md). The adverse example uses the same principle of strict margins as [the anchored control](anchor.md#the-two-child-faces). Independent review and priority remain open.

[Exact replay](shared_face.py) checks independent blocks, a correction line against a fixed dictionary, and the two signed-price families. [Lean](SharedFace.lean) verifies independence from the coordinate readings, the affine cube bound, finite encoding count, the common-space cancellation and rank argument and the local margin and detour identities. Exposed-face geometry, physical interpretation, asymptotics and the full control are written arguments.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/shared_face.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/SharedFace.lean")
node graph/github_math.cjs "$r/shared-face.md"
```
