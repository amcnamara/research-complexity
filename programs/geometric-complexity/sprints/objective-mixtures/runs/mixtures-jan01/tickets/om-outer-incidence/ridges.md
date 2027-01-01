# All second pure directions, and all children of a private flag

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Let $`r\ge5`$, $`k=3r`$, $`d=\binom k2`$ and use [direct pair space](incidence.md#1-which-supports-are-charged). Write $W$ for the cone of actual prices and $Z$ for all open winners of a full-dimensional admissible $P$.

1. After exposure at **any** pure price $`w_A`$, **every** other pure price $`w_B`$ exposes a different ridge inside that facet. More generally any list of masks with a private label in each gives a strict descending flag with codimension increasing by exactly one at each step.
2. One common refinement of size $`O(d)`$ makes the vertices of $Z$ on each of those two-step ridges **affinely span it**, simultaneously for all ordered pairs. This also holds at the exposed face of every blend of two pure prices, including ties at a switch. In particular the inner body of any full solution contains a point in the relative interior of each such face.
3. For a fixed flag of $`2\le l\le r`$ masks with private labels, keep one private label per mask. A common refinement of size $`O(d)`$ makes **each** of the $`\binom{k-l}r`$ next masks avoiding those labels expose a different facet of the last face. Its open winners span it. The new mask need not have any private label.

The last refinement may depend on the fixed prefix. The second does not. Each refinement is valid under arbitrary prior redesign and can be added to both bodies of a physical solution. We charge all words and vertices as in [the anchor comparison](anchor.md#3-equivalence-and-proximity). None of these claims asserts that the original pure facets meet pairwise.

## 1. A tight spanning family

Suppose $`A_1,\ldots,A_l`$ have distinct representatives $`u_i\in A_i`$ absent from every other mask in the list. Put $`U=\{u_i\}`$. Use $`S_j=\{i:j\in A_i\}`$ for any label $j$. The prices are independent by the singleton readings at $`u_i`$. For $`1\le l\le r`$ the slopes of words tight on **every** listed mask span

```math
           L=\{a:w_{A_i}^\top a=0\ \text{for all }i\} .                \qquad (1)
```

Here is a specific list. Take pair units for pairs never appearing together. Include mode $01$ on these label sets, where $`j,h`$ below are distinct labels outside $U$,

```math
 \begin{aligned}
 &U,\qquad U\cup\{j\},\qquad
       (U\setminus\{u_i\})\cup\{j\}\quad(i\in S_j),\\[0pt]
 &\big(U\setminus\{u_i:i\in S_j\cap S_h\}\big)\cup\{j,h\}.
 \end{aligned}                                                        \qquad (2)
```

The counts are one or two. To check the span, let a pair vector $y$ annihilate these slopes. Use mass $m$ and singleton readings $`p_j`$ of $y$. Write $`\alpha_i=p_{u_i}`$. All never-present pairs vanish. The first set gives $`m=\sum_i\alpha_i`$, since no two private labels occur together. Adding $j$ gives $`p_j=\sum_i y_{u_i j}`$. Comparing with removal of $`u_i`$ for $`i\in S_j`$ gives $`y_{u_i j}=\alpha_i`$. Thus $`p_j=\sum_{i\in S_j}\alpha_i`$. In the last set removing the shared representatives increases the constant-minus-singleton part by their total, but removes that total twice from the cross pairs. Hence $`y_{jh}=\sum_{i\in S_j\cap S_h}\alpha_i`$. This proves $`y=\sum_i\alpha_i w_{A_i}`$, as required.

For the flag claim expose the masks successively, denoting the last face by $F$. Each point of $F$ gives the same reading on each exposing direction by the nested equalities. Thus its direction space lies in $L$. The face can also be exposed by a single positive sum with successively small coefficients, using finite off-face gaps. In particular it contains an open winner by continuity. At such a vertex a small step in each negative word direction in (2) and for the listed pairs stays in $P$ by admissibility, and stays on the face by tightness. This proves equality of the direction space with $L$. The proof of the span and flag dimension in fact works for larger lists whenever private labels exist, without needing an upper bound on the sizes of the mode $01$ sets.

Two distinct masks always have private representatives. Thus $`F_A=P^{w_A}`$ is a facet and $`F_A^{w_B}`$ a ridge in $P$ for $`B\ne A`$. Distinct such $B$ give different ridges. Otherwise their normals would be proportional by a positive scalar modulo $`w_A`$. The edges outside $A$ in each mask determine the entire mask, since a label outside $A$ is joined to all its other labels. The same span proof gives dimension $`d-l`$ at a generic positive mixture on a private list. Avoid the finitely many proper tie hyperplanes in the weight simplex, so ties imply equality at each mask separately.

## 2. How to test the open-winner span

For any face exposed at $`u\in W`$ its open winners supply support there under **every** further direction in $W$, by [finite gaps](anchor.md#1-there-is-always-a-facet). An exposed subface reached by such perturbations contains a global open winner. In a Minkowski sum, if a segment of a summand is exposed at $u$ and its two ends can win separately over $W$ in the restricted face, the direction is in the span of differences of global open winners whenever one can isolate that switch. The following precise form will suffice.

On the exposed face consider the support as a function of the further direction $`v\in\mathrm{int}\,W`$. For each summand, including the starting body, take its maximizing vertex at generic $v$. Their sum is a global open winner. If a vector $z$ annihilates all differences of these sums, it annihilates every change of the maximizing vertex of **each summand**. Indeed join any two generic directions inside the open convex cone by a polygonal path crossing the finitely many distinct tie hyperplanes one at a time, away from intersections. At a crossing, all nonzero vertex changes are parallel to the same normal, oriented the same way by the crossing direction. None can cancel. This proves the assertion by chaining. It applies also when several summands switch together. Duplicated physical vertices may be identified first.

In particular, adding a segment for a form vanishing at $u$ and taking both signs on $W$ puts that form in the open-winner difference span. A full spanning list therefore gives a relative-interior point by averaging the open winners. The statement extends to successive exposures by taking a sufficiently hierarchical positive sum. The starting body is arbitrary. Admissibility on the refined body follows by the [summand argument](traces.md#4-the-residual-question-after-arbitrary-redesign), since each refined normal cone at a strict open winner lies in the old one at its winning summand.

## 3. One linear-cost summand for all pure pairs

Use the following three supports, with $m$ again denoting the linear mass reading at a variable pair vector $w$,

```math
 \begin{aligned}
 H(w)&=\max_e\max(w_e,m-w_e),\\[0pt]
 J(w)&=\sum_e(2w_e-m)_+,\\[0pt]
 G(w)&=J(w)+\max_e\min(w_e,m-w_e).
 \end{aligned}                                                        \qquad (3)
```

The first is a convex hull of $`2d`$ points and the second a sum of segments. For the third, take variables $`\theta_e\ge0`$ summing to one and $`0\le s_e\le1-\theta_e`$. Project to the coefficient vector of

```math
              \sum_e \theta_e w_e+\sum_e s_e(2w_e-m) .
```

At fixed weights the maximum is $`J+\sum_e\theta_e\min(w_e,m-w_e)`$. This gives (3) at cost $`O(d)`$. Add the sum of these three bodies.

Take $`u=\alpha w_A+\beta w_B`$ with $`0\lt\alpha\lt\beta`$. Label each pair by the two mask bits $`00,10,01,11`$. At $u$ the winners of $H$ are $`m-w_e`$ on $00$ and $`w_e`$ on $11$. The second term of $G$ has winners $`w_e`$ on $10$ and $`m-w_e`$ on $01$. All hinge signs are strict, so the first-order reading of $G$ has just one common linear term in addition to this maximum over ties.

Every displayed alternative can win uniquely among its ties after an actual perturbation. For $`w_e`$ take a law conditioned on containing pair $e$ and positive on all such masks. For $`m-w_e`$ condition on missing at least one endpoint. In each case every other pair can be both present and absent under the conditional law since $`r\ge5`$. A subsequent small move toward the uniform law gives interior directions.

Let $z$ annihilate the open-winner differences and write $`m_z=m(z)`$. By section 2 the coordinates of $z$ must be constant on each class, with values

```math
          00:\rho,\qquad 11:m_z-\rho,\qquad
          10:\sigma,\qquad 01:m_z-\sigma .                            \qquad (4)
```

The $11$ class may be empty. Put $`c=\binom r2`$ and $a$ equal to its size. The class sizes in (4) are $`d-2c+a,a,c-a,c-a`$. Summing gives $`c m_z=c m_z+(d-2c)\rho`$, so $`\rho=0`$. Therefore $`z=\sigma w_A+(m_z-\sigma)w_B`$. At equal positive weights the separate segment sum $J$ gives $`2z_e=m_z`$ on both exclusive classes, since each corresponding form takes both signs. Equation (4) then forces $z$ proportional to $u$. At just one pure price $H$ alone gives the two classes $00,11$ with $`\rho=0`$ by the same sum.

Thus the exposed face and its open winners have dimension at least $`d-2`$ at any unequal positive blend. If the face has dimension $`d-1`$, some two of its vertices differ in their $`w_A`$ readings. On the face the further directions $`w_A,w_B`$ maximize and minimize that reading respectively, since the reading at $u$ is fixed. Open winners attain both extremes. This forces $z$ from (4) proportional to $u$ again. In either case the winners span the full face. Taking $`\beta/\alpha`$ sufficiently large or sufficiently small gives the assertion at every two-step ridge.

## 4. All children of one private prefix

Take $`2\le l\le r`$ and the last face $F$ of section 1. Choose a basis of $L$ among the specified tight slopes, retaining the all-private slope $b$ of (2). For a new mask $C$ disjoint from $U$, every basis slope takes value zero or one on $`w_C`$. Indeed the mode $01$ tests have at most two nonprivate labels. The value of $b$ is always one. Distinct $C$ give distinct restrictions to $L$ since the tests $`U\cup\{j\}`$ give exactly $`1-\mathbf1_{j\in C}`$. Thus they give distinct positive rays on $L$.

Choose two distinct pair units $`e_0,e_1`$ for never-present pairs containing a private label, for instance a pair of private labels and a pair from $`u_1`$ to any different label outside $`A_1`$ giving a different pair. Both have zero reading on all children. For every basis member $a$ include segments for the differences $`a-b`$ and $`a-e_0`$ when nonzero. Include also $`e_0-e_1`$ and $`e_0-2e_1`$.

These nonzero differences take both signs on $W$. Indeed the pair units and the mode $01$ slopes on sets of sizes two through $`l+2\le2r`$ are extreme rays of $`W^*`$ by the [tight-mask spans](../om-dual-losers/columns.md#2-a-list-of-actual-facet-profiles-suffices). For two nonproportional such slopes their difference takes both signs, by testing each tight list in turn. For clarity there is no nontrivial proportionality in the differences used here. A mode $01$ set in (2) can be avoided by a mask also omitting an endpoint of the tested pair, so its slope is distinct from the pair ray. Two different mode sets in the comparison with $U$ can be distinguished by hitting just one set once and missing the other, using labels outside their union for padding. The nonprivate labels added to $U$ number at most two. A nonzero difference involving only pair units is immediate.

At the next exposure $`w_C`$, both special differences tie. So do the comparisons with $b$ for all value-one basis members, and those with $`e_0`$ for all value-zero members. These tied directions span $`L\cap w_C^\perp`$. Indeed the special differences give both units, the zero members follow, and subtracting $b$ from the one members supplies all remaining kernel directions. Section 2 proves the full open-winner span. This is a facet in $F$ because $b$ takes value one. The $`O(d)`$ bound counts only a basis and the two special comparisons. No enumeration of all children is charged.

**Scope.** The private labels are the same structural hypothesis as in [DESCENT's grid result](../om-descent/private-labels.md). Here the weights need not be on a grid and the conclusion is a geometric necessity and a permissible refinement. We do not supply a joint lift for the whole private family. The comparisons use the [same run pin](incidence.md#scope-and-comparison). All-body cost conclusions still require a separate price for the full projection. No external premise or priority claim.
