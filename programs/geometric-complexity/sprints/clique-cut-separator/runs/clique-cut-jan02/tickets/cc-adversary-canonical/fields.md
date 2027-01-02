# One fixed interaction matrix forces fractional copies of the violations

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. A small lift on the [canonical nonnegative words](../../../../MODEL.md#the-registered-test) must accept fractional points that decode **exactly** to forbidden arrays. This holds after fixing **all quadratic coefficients** in one section of the cut readings. The original comparison points have different loss polynomials. At a typical tested violation there are many ways to get the same forbidden decoding, each using changes confined to a different, disjoint set of whole edge fields.

The promise allows these fractional points. The implication is a lower bound on using a few exceptional fields to repair a decoded affine test, even when they can be chosen separately for each violation and all lift inequalities are shared. The last section gives an exact cheap payment on the designated bad columns as an adverse control.

## Claim

Use $r$ for mask size, $m=r-2$, $`C=\binom r2`$, $w=dJ$ and $`K=2^{\lfloor w/4\rfloor}`$. Take sufficiently large $q$ and
```math
       p=q+\binom q2,\qquad bp\le m,\qquad 1\le b\le2^{q/100}.
```
There are $b$ disjoint groups of $p+1$ edge fields and a fixed list of $`\binom{q}{\lfloor q/3\rfloor}^b`$ distinct canonical forbidden words $y$. For each $y$ there are $b$ distinct genuine neighbors $`T_j`$, one bit away inside group $j$. On the violating cut the first is tied and the others have strictly positive loss. All designated arrays are positive.

Consider **any** real lift with $`1\le s\le2^{q/100}`$ inequalities, arbitrary equations, affine projection and possibly unbounded fibers, projecting into the bit cube and including the genuine words of the comparison. For all but at most a $`b\,2^{-q/20}`$ fraction of this fixed list, the following holds simultaneously for $`1\le j\le b`$.

* There is a feasible projected word $`z_j`$ with the same decoded array as $y$, agreeing with $y$ **bit for bit outside group** $j$.
* Its maximum coordinate distance to $`T_j`$ is at most $`(s+3)d_j/(CK)`$, where $`d_j=2^{j-1}`$. On the level of the lift, the points over this decoding include a translate of $`1-(s+1)d_j/(CK)`$ times the entire preimage of $`T_j`$.

For a separator, **every** valid affine inequality strictly excluding that $y$ must use raw bits on at least $b$ different fields in addition to an arbitrary affine function of the decoded entries. Indeed, for any proposed representation of the reading, if a group is missed, evaluating it on the corresponding $`z_j`$ gives the forbidden value. The conclusion holds after projection even for a different reading per word. For polynomial lift size choose $`q=\lceil c\log_2 r\rceil`$ with $c$ large enough and $`b=\lfloor m/p\rfloor`$. Thus $`\Omega(r/\log^2 r)`$ whole fields per reading are necessary on almost every designated violation. With $b=1$ this gives an exponential-in-$`\sqrt r`$ obstruction to testing just decoded data on this fixed interaction matrix.

The same conclusion holds for a full signed lift. Use only canonical inputs and count both fields of a decoded edge as one field for this bound. The unused second fields stay zero on the constructed points. An exact shifted Hamming product list on the canonical grid gives a lift by nonnegative variables with the affine Hamming equations and cube bounds at cost its width plus twice the bit length. The statement applies at **every** positive decrease for which that width fits. No lower estimate on the decrease is needed.

## Genuine readings with the same quadratic part

Use the geometry of [the two markers, endpoint pairs and fillers](core.md#one-physical-section-with-adjacent-signs) at `edf6e69deee3b55a9dbfcca089e247574a18b299`. A transversal selects both markers, endpoint $t_i$ of each of the $m$ pairs, and no fillers. Work with homogeneous losses before mass normalization. Each mask gives $`g(j)=(j-1)(j-2)/2`$ on $j$ hits. The constant one, a literal and a product of two literals on distinct axes are readings by using respectively the empty pattern, the opposite literal or both opposite literals and completing by fillers.

In one block of $p$ axes denote the bits by $u_i$ and $`v_{ik}`$ for $`i\lt k`$. Let
```math
 \begin{aligned}
 Q_{ik}&= u_i u_k+3v_{ik}-2u_i v_{ik}-2u_k v_{ik}\\[0pt]
       &= g(u_i+u_k+1-v_{ik})+v_{ik}(1-u_i)+v_{ik}(1-u_k),\\[0pt]
 Q&=\sum_{i\lt k}Q_{ik},\qquad
 G_A=1-\sum_{i\in A}u_i+\sum_{i\lt k,\ i,k\in A} v_{ik}.
 \end{aligned}
```
The first line is the classical [Rosenberg identity](https://www.or.rwth-aachen.de/files/research/theses/2018/These_RodriguezHeck_20180711.pdf#page=68), credited there in Section 5.1.1 to reference 96. Here its only role is as a nonnegative function vanishing exactly at $`v_{ik}=u_i u_k`$. The second line puts it in the genuine cone. Moreover **every** $Q+G_A$ is a nonnegative sum of mask readings. Take $`g(\sum_{i\in A}u_i)`$, keep $`Q_{ik}`$ outside $A$ and for pairs inside use
```math
       Q_{ik}+v_{ik}-u_i u_k
               =2v_{ik}(1-u_i)+2v_{ik}(1-u_k).
```
For a subset $B$ let $`t_B`$ record its membership and all pair bits. Here $Q=0$, $`G_A=g(|A\cap B|)`$. Write $`H_B`$ for Hamming distance from $`t_B`$ on the $p$ axes. The words indexed by $B$ will have block polynomial $`Q+H_B`$ before a common scale and one constant correction. The only changes in a block will be in the **affine** summand.

## Physical positions

Use $b$ independent blocks of axes. Unused axes may be left unused. Choose one filler $a$ and $b$ more fillers $`a_j`$. Give group $j$ the edges
```math
           f_j=\{a,a_j\},\qquad e_i=\{a,\text{endpoint one on axis }i\}
                               \quad(i\text{ in block }j).
```
Here distinct fields can have a common incident vertex. Write $E_f$ for a unit edge. On a transversal $`E_{f_j}`$ reads $1/C$ and $`E_{e_i}`$ reads $`1/C-t_i/(r-1)`$. Thus an integral affine summand $`D=c+\sum l_i t_i`$ in block $j$ is realized on just that group by the signed change
```math
             R_j(D)=C c E_{f_j}+(r-1)\sum_i l_i(E_{f_j}-E_{e_i}).
```

Let $Z$ be the sum of the tight masks in [the kernel proof](core.md#one-physical-section-with-adjacent-signs). Choose one such mask $U$ with one marker and $r-1$ fillers avoiding $a$, and a filler edge $`f_*`$ in it. For each block fix one integral sum $F_j$ of actual masks giving $Q$ by its displayed expansion. For the tuple of sets $`\mathbf B=(B_1,\ldots,B_b)`$ of size $`\lfloor q/3\rfloor`$ per set, use the array
```math
       y=2^{\lfloor w/2\rfloor}Z+U-E_{f_*}
                  +K\sum_j(F_j+R_j(H_{B_j})).                          \qquad (11)
```
An array and its canonical word share a name here. The transversal selecting all $`t_{B_j}`$ has loss $-1/C$. At any other choice on the active axes the loss is positive. Every cut outside the transversals has positive loss by the center estimate. If there are unused axes all their choices at the active minimum are violations.

Put $`T_j=y+d_j E_{f_j}`$. The low $`\lfloor w/4\rfloor`$ bits of $`y_{f_j}`$ are zero, so this changes one bit. Define $`X_j(D)`$ by replacing just $`H_{B_j}`$ in $`T_j`$ by $D$. The rows used are
```math
          T_j=X_j(H_{B_j}),\quad X_j(0),\quad X_j(G_A),
                \quad X_j(D)\text{ for the correction below}.
```
All agree with $y$ outside group $j$. With other blocks fixed, each $`X_j(G_A)`$ is independent of $`B_j`$, which is essential for choosing common preimages. The low constant in its transversal losses is $`(d_j-1)/C`$ modulo $K$. For $y$ this is $-1/C$. The constants distinguish all the groups. Within a group equal loss functions give identical physical words. Indeed the other block strings are determined by the slopes of their Hamming distances, leaving $D$ uniquely determined. Thus identifying all inputs with the same loss polynomial would leave every distinct comparison word here distinct.

Every $`X_j(D)`$ used is genuine. Its transverse reading is the sum of $`(d_j-1)/C`$, the unchanged block contributions and $K(Q+D)$ in the changed block. Use the expansions above or a nonnegative sum of literals for the correction. Subtract these actual mixtures from the perturbation after the scaled center in (11). The difference is in the kernel of all designated readings. The [same basis-minor argument](core.md#one-physical-section-with-adjacent-signs) absorbs the difference using tight masks. In detail the arrays and mixtures after the center have absolute weights or entries bounded by $`K\,2^{O(r)}`$, since all correction coefficients are bounded by $`O(p(s+1))`$ and $`d_j\le2^r`$. Multiplying by $d!$ still gives less than $`2^{\lfloor w/2\rfloor}`$. All physical entries are positive and fit the width $w$. These estimates use $`w=\Theta(r^7)`$. No mask decomposition is read by the lift.

## One affine combination in the given lift

Fix any preimage for every required word, the same one on every occurrence. Use the $s$ physical slacks on the $`X_j(G_A)`$ as nonnegative functions of $A$, fixing $j$ and the other blocks. By [the ordered-bin estimate](core.md#ordering-by-the-actual-product) with $m=q$ and one dominating tie requested, at most $`12s\,2^{3q/2}`$ disjoint pairs $`(A,B_j)`$ fail the following condition. For **each** inequality $i$ some one-hit $`A_i`$ has at least as large a slack as $A$. Here every subset $A$ is available, including the empty one, and the ordering is chosen once per inequality. The result depends on the cross pattern of $A$ and $`B_j`$, so the small common offset in the losses for $`j\gt1`$ has no effect.

Each $`B_j`$ of the indicated size has $`2^{q-|B_j|}`$ disjoint partners. The binomial mode estimate gives an exceptional fraction at most
```math
             12s(q+1)2^{3q/2}/3^q\ \le\ 2^{-q/20}
```
for which no good $A$ exists. Average over the other blocks, then take the union over $j$. This proves the asserted simultaneous fraction.

For any good block abbreviate $`H=H_{B_j}`$, and use the correction
```math
               D=(s+1)H-1-\sum_{i=1}^s G_{A_i}+G_A.
```
It vanishes at $`t_{B_j}`$ because one hit gives zero and no hits give one. Express it using the $p$ literals vanishing at that point. Each coefficient is at least $`(s+1)-s-1=0`$, proving the promised genuineness.

Write hats for lifted points. With $`t=d_j/(CK)`$, form
```math
 (1-(s+1)t)\widehat T_j+
 t\left(\sum_{i=1}^s\widehat X_j(G_{A_i})
              -\widehat X_j(G_A)+\widehat X_j(D)+\widehat X_j(0)\right).
                                                                        \qquad (12)
```
The coefficients sum to one. All equations persist. For each inequality the indexed summand covers the single subtraction in its slack, and every other term is nonnegative. The first coefficient is positive, and **any** preimage of $`T_j`$ works there. This proves feasibility in the original lift, even for unbounded fibers.

In the decoded image, the bracket in (12) equals $`(s+1)T_j-K C E_{f_j}`$, by linearity of $`R_j`$ and the formula for $D$. Hence (12) decodes exactly to $y$. Every summand projects to bits equal to $y$ off group $j$. Inside the group subtract the projected $`T_j`$ from each summand. The remaining distance is at most $`(s+3)t`$ coordinatewise by the triangle inequality. This proves the claim. If the lift excludes $y$, the constructed projected word is fractional, since its second fields are zero and the only binary word with this decoding and zero second fields is $y$.

## How the prescribed violations can escape

On the comparison rows alone the support conclusion is sharp. The sum of the $b$ marked bits at positions $j-1$ of $`f_j`$ is at least one there and zero at all the designated forbidden words. No uniform control on the remaining required words follows from that test.

Even with **every** required signed word, the particular columns (11) have a linear-width exact Hamming payment at a common positive decrease. On a given edge $`e_i`$ in (11) the coefficient in $`H_{B_j}`$ is $+1$ or $-1$ according to the desired bit. Every other contribution to that entry is fixed. Thus the two possible unsigned values differ by $`2K(r-1)`$. Read a distinguishing bit, complementing it when needed. This chooses the desired transversal on every designated column. Fix unused choices to zero. Use these same literal rules at all words, deciding nothing from the hidden law.

Let $F(x)$ be the resulting homogeneous loss multiplied by $2C$. This is a polynomial of degree at most three in raw bits. Indeed each physical edge with decoded weight $z$ and two selected bits $u,v$ contributes
```math
              z\,\big(2-r(u+v)+2Cuv\big).
```
It is nonnegative on every required word and equals $-2$ on (11). More generally retain **all** columns where $`F(y)\lt0`$. To pay $H-e$ there, subtract on the oriented mismatch rectangles the signed terms of
```math
        e\,\frac{F(x)-F(y)}{-F(y)}
```
and add the single nonnegative product $`e F(x)/(-F(y))`$. Each literal monomial difference telescopes, changing one bit at a time. A changed bit contributes its signed difference times a row prefix and column suffix of literals, hence at most one signed product per orientation. There are $O(N)$ such products altogether. Apply [directed absorption](compression.md#from-ordinary-rank-to-one-nonnegative-list). The sum of absolute product bounds is at most $`100 N r^2 2^w`$ by expansion and $`-F(y)\ge1`$. Its reciprocal works as $e$. This is an exact simultaneous payment even for genuine mixtures outside the constructed section. It can be concatenated with one list on the remaining forbidden columns by taking the smaller shift, paying a constant difference and extending right factors by zero. No cost bound for that remaining list follows.

The added constants and mask counts have polynomial bit length. For $Z$, enumerate the patterns of size at most three and count completions containing each edge by binomial coefficients. The printed rules, masks for $Q$, and $O(N)$ monomial instructions require polynomial bit work. All factor evaluations in this control have $`O(w+\log(Nr))`$ bits with the stated rational shift. These formulas are evaluated on demand. The obstruction itself allows unbounded real precision and assumes no generator.

## Scope and checks

[Earlier response bounds](../cc-adversary/slots.md) at `9cd78648e89e0183a125fb7d30eaf6f0ab508d8a` charge a common span across equivalent names. Here the field restriction is **per forbidden word**, tested at one fixed quadratic part on distinct readings. It applies even to post-projection inequalities, and concerns just the promised input geometry. The original free gap, common winner, strict losses and ties are unchanged. The control and the signed restriction use the original Hamming metric, with no column projection onto suffixes or averaging across duplicate names.

[Fields.lean](Fields.lean) checks the two mask expansions and exact bits of the pair penalty, the correction coefficient bound, coverage of a subtraction by different dominating summands, the scalar decoding identity and the incompatible signs. [fields.py](fields.py) checks eight penalty cases, 1,360 affine evaluations, eight one-bit neighbors, 40 comparison readings and 2,208 decoded coordinates. This uses reduced powers and two blocks with two original bits each. The asymptotic counting and the actual-lift argument are by hand. Use [the pinned commands](parity.md#provenance-and-checks) with `Fields.lean` and `fields.py`.

The external disjointness input and the checked kernel precursor are [recorded here](core.md#scope-controls-and-evidence). I also searched the program and cumulative semantic indexes for fixed interactions, pair readings and correlation faces. The [quadratic identity source](https://www.or.rwth-aachen.de/files/research/theses/2018/These_RodriguezHeck_20180711.pdf#page=234) points to Rosenberg (1975). The query for the original title did not resolve locally. I checked the later citation in [Boros and Gruber, reference 20](https://arxiv.org/pdf/1404.6538#page=10) and citation and reference leads for the preprint, with the [same coverage limitations](parity.md#provenance-and-checks). No priority or independent review claim is made.
