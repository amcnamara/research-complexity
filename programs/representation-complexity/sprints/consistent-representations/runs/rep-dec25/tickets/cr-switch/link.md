# The price of a norm identity at a fixed full-rank switch

**COINS · cr-switch · simulation · 26 December 2026 UTC · candidate.** Keep the mixing matrix fixed. Even when both its numerical entries and the diagonal data tables are known before choosing the linear operators, a path construction preserving norms for every incoming vector can require exponential dimension. Its outputs still have exponential span **after fixing any nonzero incoming vector**. Thus counting a register too large for the chosen starting vector is not the explanation.

## The extra assumption and the result

Pin any setting of the switches, yielding $k$ stretches of diagonal data separated by $`k-1`$ copies of $`M=\left(\begin{smallmatrix}1&1\\[0pt]1&2\end{smallmatrix}\right)`$. Each stretch has two branch weights, each the product of its local positive entries. Include boundary factors on the first and last stretches. Divide out the common weight of branch zero in each stretch, writing $`t_i`$ for the positive square root of the ratio of branch one to branch zero. The normalized scalar is

```math
P(t)=\sum_{z\in\{0,1\}^k} w_z\prod_{i=1}^k t_i^{2z_i},\qquad
w_z=\prod_{i=1}^{k-1} M_{z_i z_{i+1}} .
```

Assume each $`t_i`$ takes at least three distinct values. Two data bits with choices $I$ and $`\mathop{\mathrm{diag}}\nolimits(1,4)`$ give $`1,2,4`$. Longer stretches and unrestricted magnitudes are allowed. The restored common factor in an amplitude is a product of positive singleton functions, so it preserves the span over inputs.

**Rule being tested.** For this setting of the switches, on a real register of dimension $D$ choose one square matrix at the start for each first state, one at each link for each ordered pair of neighboring states and one at the end for each last state. Let $`U_z`$ be the ordered product along path $z$, acting from first to last. Allow arbitrary real matrices and dependence on the entire instance and the pinned switches. The dependence on the data bits inside each stretch is solely through its two square-root weights. Require

```math
F(t)=\sum_z \sqrt{w_z}\,U_z\prod_i t_i^{z_i},\qquad
F(t)^\top F(t)=P(t) I_D . \qquad (6)
```

The target for a chosen unit input $e$ uses the coordinates of $`F(t)e`$. Equation (6) requires the norm law on **all** inputs to the register. It also requires local factorization of the coefficient matrices along the two-state paths. Neither follows from the cost of arbitrary compatible squares.

**Theorem.** For $`D=(2u+1)2^{4a+b}`$, $`0\le b\lt4`$, (6) is possible exactly when

```math
k+1\le\rho(D)=8a+2^b . \qquad (7)
```

Moreover, for every nonzero $e$ in any realization of (6),

```math
\dim\mathop{\mathrm{span}}\nolimits_t F(t)e
\ \ge\ 2^{\lfloor(k-1)/3\rfloor} . \qquad (8)
```

These assertions also hold if the links are independently prescribed strictly positive two-by-two matrices of positive determinant. Negative nonzero determinants may first be made positive by choosing the next state's naming in order from left to right. This just permutes paths, possibly reciprocating some ratios and changing the removed singleton factors.

Take $`2k`$ data bits with a switch at every gap. Pin alternate gaps to identity within pairs and full mixing between pairs. Even if other switch settings are treated separately, a target agreeing with the selected vector there needs at least the right side of (8) scalar outputs after any fixed isometry or removal of redundant directions. Charging the final sum alone gives at least that many edges minus one, before charging the self-products. This claim about compression keeps the specified vector up to an isometry. It does not constrain other factorizations of its squared norm.

## From the finite grid to two cross comparisons

The entries of the norm identity have degree at most two in each $`t_i`$. The input contains a Cartesian product of three distinct choices per coordinate. Successive univariate interpolation proves the identity for independent formal variables. The coefficient of $`\prod_i t_i^{2z_i}`$ comes only from the pair $`(z,z)`$. Hence every $`U_z`$ is orthogonal. All local matrices are invertible since they occur in such square products.

Choose coordinates at each internal state by applying the product along a fixed remaining suffix from that state to the end, without the scalar weights. Then every prefix product in the new frame is orthogonal, since it is a complete path with that suffix. Each local matrix becomes a quotient of two orthogonal products and so is orthogonal. Orthogonal frame changes can now set both initial maps to identity, and set the two stays at the next link to identity whenever we arrive at that link. The argument below makes an additional orthogonal change on the outgoing state one after each link. These changes can be absorbed into the incoming maps of the following link.

Let $`P_0,Q_0`$ be the two current matrix sums of prefix amplitudes, including the latest stretch variable. They obey

```math
P_0^\top P_0=p I,\qquad Q_0^\top Q_0=q I
```

where $`p,q`$ are the corresponding classical prefix weights.

Starting with the full norm identity, extract the constant and quadratic coefficients of the **last** variable. The final two branch maps are orthogonal, so this proves both squared prefix identities there. At the preceding link, either outgoing squared prefix identity, after removing its latest stretch monomial, gives a squared norm of the sum of two transformed incoming states. The constant and quadratic terms in the **preceding** variable isolate the two input states. Both multipliers are positive and the two maps are orthogonal. Proceed backward. This proves the identities at every cut. In particular $`P_0P_0^\top=pI`$ and $`Q_0Q_0^\top=qI`$ as well.

Write a link in these frames, before inserting the next data variable, as

```math
P'=aP_0+bGQ_0,\qquad Q'=cHP_0+dQ_0 .
```

Here $`a,b,c,d`$ are the four positive square-root weights with $`ad\gt bc`$, and $`G,H`$ are orthogonal. At the assigned link $`a=b=c=1`$, $`d=\sqrt2`$. In each squared prefix identity, the coefficient linear in the current variable must vanish. For $`L=G,H^\top`$ this reads

```math
P_0^\top LQ_0+Q_0^\top L^\top P_0=0 .
```

Multiply by $`Q_0`$ on the left and $`Q_0^\top`$ on the right and divide by $`q\gt0`$. Thus with $`K=P_0Q_0^\top`$ we have

```math
K^\top L+L^\top K=0 . \qquad (9)
```

Both comparisons hold on the entire linear span $`\mathcal K`$ of the current cross products. At the terminal merge one may remove the first matrix by an orthogonal change of output basis and apply (9) for the relative final matrix.

## Carrying the old comparisons through the link

Using $`G K^\top=-K G^\top`$ from (9), the new cross product before the next stretch variable is

```math
P'Q'^\top=acp H^\top+bdq G+K D_0,\qquad
D_0=ad I-bc G^\top H^\top . \qquad (10)
```

As the latest incoming $`t_i`$ varies, the three terms displayed have degrees zero, two and one, respectively. They are pure monomials in that variable. Thus the new cross span contains $`H^\top,G`$ and $`\mathcal K D_0`$ separately by interpolation. The next stretch multiplies this product by a positive scalar and changes no span. This step allows cancellation of all interior alternate paths with their actual coefficients. In particular we have not deleted any positive entry of $M$.

We maintain the following facts in the current frames.

1. The cross span contains a symmetric positive definite matrix.
2. For every earlier link $j$ the span contains $`U_j C_j`$ and $`V_j C_j`$ for skew orthogonal matrices $`U_j,V_j`$ and a symmetric positive definite $`C_j`$ commuting with both. Subscripts here label links, separately from the path notation in (6).
3. The original pair $`G_j,H_j`$ at each link in its chosen frames is skew orthogonal. Operators from different links anticommute, for any choice of member of the pair.

Initially the two amplitude sums are $`I,t_1 I`$. The initial cross span contains $I$.

Suppose the next orthogonal matrix $L$ satisfies (9). If $K$ is the positive definite member of the span, then $`KL`$ is skew. Its two Gram matrices are equal, so $`L^\top K^2 L=K^2`$. Thus $L$ commutes with $K$ by the positive square root, and is itself skew. Applying (9) to the skew $`U_j C_j`$ shows that $L$ anticommutes with that product. Hence it commutes with its square $`-C_j^2`$, and therefore with $`C_j`$. It anticommutes with $`U_j`$ and likewise $`V_j`$. This applies to both $`G,H^\top`$.

In particular $`D_0=ad I-bc GH`$. Define

```math
C=(D_0^\top D_0)^{1/2},\qquad W=D_0 C^{-1}.
```

The matrix $`D_0`$ is invertible because $`GH`$ is orthogonal and $`ad\gt bc`$. It is normal. The positive definite $C$ commutes with $`G,H`$, since its square is $`((ad)^2+(bc)^2)I-adbc(GH+HG)`$. Thus $W$ is orthogonal and $`W G=G W^\top`$, $`W H=H W^\top`$ by conjugating $`GH`$ to $`HG`$. Also $`W+W^\top`$ is positive definite, since $`D_0+D_0^\top`$ is bounded below by $`2(ad-bc)I`$ and commutes with $C$.

Change the outgoing state one by $`Q'\mapsto WQ'`$. Right multiplication in (10) by $`W^\top`$ gives the new span members

```math
\mathcal K C,\qquad U=G W^\top,\qquad V=H^\top W^\top . \qquad (11)
```

Both $`U,V`$ are skew orthogonal. Their product $`UV^\top=GH`$ recovers the matrix determining $W$. Therefore any later orthogonal matrix anticommuting with both $`U,V`$ commutes with $`GH`$, hence with $W$, and anticommutes with the original $`G,H`$. This verifies the recovery used for earlier pairs in step 3. The current $`C,W`$ commute with all earlier pairs and their frame changes by the two sign reversals in $`GH`$. They commute with the earlier $`C_j`$ and the positive definite member of the span by (9) as just shown. Thus (11) preserves positivity and symmetry of each old multiplier after multiplication by $C$. For the new pair take multiplier $I$. This completes the induction.

## Register dimension

There are $`k-1`$ pairwise anticommuting skew orthogonal generators by taking $G$ at each link. The relative terminal merge satisfies (9), giving one more generator by the same argument. Together with $I$ these give a Hurwitz–Radon family of $`k+1`$ orthogonal matrices with pairwise skew relative products. The classical real theorem gives (7). See [Lenzhen, Morier-Genoud and Ovsienko, pp. 1–2](https://arxiv.org/pdf/1007.2337v2#page=2) for the norm identity and [Leopardi, Lemma 2](https://arxiv.org/pdf/1504.02827v5#page=7) for the matrix bound.

For sufficiency use the [orthogonal transport construction](../cr-joint/train.md#proof-of-the-height-theorem) at `efa1be87be07838a5b4024691bf266f7836f8a6f`. There are $`k+1`$ events counting the first split and last merge. Assign one family member to changes of state at each event, identity to stays, numbering the external state zero. In two paths between a split and the next remeeting, the intervening choices change state together or stay together. The common intervening product conjugates each generator to itself up to sign, using a family containing $I$ with the other members skew and pairwise anticommuting. The two endpoint matrices therefore give a skew relative product for this excursion. Group pairs by their last excursion and common suffix. Contracting both preceding prefixes against that skew product kills the cross contribution on every incoming vector. This gives (6). The older necessity argument uses pruning by free transition weights. The backward coefficient extraction and (9)–(11) here replace that use of pruning.

The least $D$ satisfying (7) is $`2^{k/2+O(1)}`$. One can implement the upper construction on the pinned inputs with two registers, one per current state. The ordered product of the diagonal singleton square roots and the link maps uses real width $`2D`$. Even separate compilation of the $D$ outputs and their paired self-products costs $`O(nD^5+D)`$ edges including the sum, for $n$ data positions. To handle all switch patterns at exponential cost, use a different event at every potential switch and make an identity choice a literal stay. The same excursion check holds. This is only an upper bound for the rule.

## Why the chosen input cannot hide all the dimension

Fix a nonzero register vector $e$. As $t$ varies on the given grid, the span of $`F(t)e`$ equals the span of $`U_z e`$ by multilinear interpolation, since all $`w_z\gt0`$. In our chosen frames, each link has the following four orthogonal maps before the scalar weights,

```math
0\to0:\ I,\qquad 0\to1:\ WH,\qquad
1\to0:\ G,\qquad 1\to1:\ W .
```

Split the links into $`s=\lfloor(k-1)/3\rfloor`$ consecutive triples, staying at zero on any remainder. Begin and end each triple at zero. Use three alternatives within a triple, staying at zero, visiting one just after the first link, or visiting one after the first and second links. Writing $`X=W_1 H_1`$, $`Y=G_2`$, $`Z=G_3`$ within this triple, the corresponding maps are

```math
I,\qquad A=YX,\qquad B=Z W_2 X . \qquad (12)
```

Here $`X,Y,Z`$ are skew orthogonal and pairwise anticommute by the previous induction. Operators (12) from distinct triples commute, since there are two skew factors per nontrivial alternative and frame changes commute across links. All chosen paths have the same initial and final state, so the fixed output frame is immaterial.

We have

```math
A^\top=-A,\qquad B^\top=-Z W_2^\top X,\qquad AB=B^\top A .
```

Indeed $`AB=-Z Y W_2`$, and $`W_2^\top Y=Y W_2`$. Consequently the symmetric part $`S=(B+B^\top)/2`$ commutes with $A$ and $B$. The skew part $`Z(W_2+W_2^\top)X/2`$ is invertible and anticommutes with $A$. In general **$B$ itself need not be skew**.

The symmetric parts from all triples commute with every alternative. Take a common real eigenspace on which the projection of $e$ is nonzero. On this space the corresponding $S$ at each triple is a scalar $`\lambda I`$. Orthogonality of $B$ and invertibility of its skew part give $`|\lambda|\lt1`$. Replacing $B$ by

```math
C'=(B-\lambda I)/\sqrt{1-\lambda^2}
```

therefore yields a skew orthogonal map anticommuting with $A$. This replacement uses only the linear span of the allowed alternatives. Products of $`I,A,C'`$ over the triples on this projected seed belong to the projected path span by expansion. The projection commutes with all alternatives because they preserve each common eigenspace.

Complexify that real subspace. The commuting $`A_j`$ have joint eigenspaces with eigenvalues $`\pm\mathrm i`$ at each triple. Choose a joint sign pattern on which the projected seed has a nonzero component. For every subset $T$ of triples, use $`C'_j`$ at positions in $T$ and the spectral projector for the chosen sign of $`A_j`$ at other positions. Each projector is a complex linear combination of $I$ and $`A_j`$. The resulting vector can have components only in sign patterns differing from the chosen one on a subset of $T$. Its component differing on exactly $T$ is nonzero, since precisely the original chosen component maps there and each $`C'_j`$ is invertible and reverses just sign $j$. This gives $`2^s`$ independent vectors by triangularity under inclusion. Complexification has complex dimension equal to the original real dimension, and projection did not increase dimension. This proves (8).

## Which assumptions matter

* If one link has rank one, the right factor in (10) may be singular. With rank-one links throughout, assigning the two positive factors to the neighboring stretches gives a product of binary sums. The two real coordinates of a complex product suffice for all lengths. For switches between identity and the all-ones matrix, insert the imaginary phase on an initial or newly entered state one at each reset. This handles every switch setting with one constant-width train, as in [the baseline construction](../cr-range/absorb.md#the-remaining-baseline) at `0b3e0a672b325ed5fec7aa8cd90885e8a44298ee`.
* A complex scalar or a quaternion multiplied by local matrices acting as left multiplication by units satisfies the all-input law if it satisfies it on a single unit seed. This follows from associativity and multiplicativity of norm. Thus the fixed-link lower bound covers these local choices even with angles chosen after seeing the weights. Arbitrary rotations applied to just one seed lack that implication.
* If only two data values are available per stretch, quadratic interpolation is unavailable. The chosen two-bit stretches make this a genuine Boolean test. It costs no new promise on inputs of a target intended for the entire family.
* The two-bit example has a fixed menu. Its full optional-switch law has a polynomial-size compatible target by [the earlier construction](../cr-words/ratios.md#counting-directions-without-a-magnitude-bound) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3`. That construction uses rounded directions and signed corrections with auxiliary outputs. Equations (6) and local square-matrix factorization are additional restrictions that cannot be deduced from the existence of small targets. Even realizations on the same tree with other data features can evade them.

## Verification

[Link.lean](Link.lean) checks the carried mixed coefficient in (10), preservation of skew relative products under common right multiplication, and the three identities following (12) from their local matrix premises. Run [the pinned Lean command](cuts.md#verification-and-a-finite-failure-of-extension) with `Link.lean`. All three reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. Interpolation, the positive polar factors, relation between frames, spectral reductions, application of Hurwitz–Radon and edge counts are hand proofs.

Run `python3 -B link.py` here. [The integer replay](link.py) checks a nonsymmetric frame example. It verifies seven signed permutation generators from the imaginary octonion multiplication table as real matrices. Use three disjoint pairs $`G,T`$ with $`G`$ the exit and $T$ the entry at a link, and the seventh generator at the final merge. For the link $M$ take $`H=(T-G)/\sqrt2`$. Then $`D_0=W=(I-GT)/\sqrt2`$, $`WH=T`$, and the weighted stay is $`I-GT`$, so the calculation uses integers. The program multiplies matrices, without any use of octonion associativity.

All 81 four-stretch matrix identities passed. Over the eight basis seeds the output ranks were $`7,8,8,7,7,8,8,7`$. Both symmetric and skew parts of the longer excursion had rank eight. Reversing the middle stay to its transpose while keeping the other choices broke every matrix identity. These examples test the signs and the nonsymmetric correction. They give no evidence of necessity beyond the argument. No independent review or priority finding is claimed.
