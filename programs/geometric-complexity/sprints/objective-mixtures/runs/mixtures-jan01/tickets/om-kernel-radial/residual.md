# One remaining block and a test on strict losers

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · 1 January 2027.** Use the [centered body and actual fixed-winner rows](radial.md#domain-and-premises) under the same supplied comparison premise. The first reduction removes paid rows and paid columns at once. The second removes the shift from the remaining decision. The third bounds the spread of a signed obstruction on strict losers whose normalized forms differ in value from the winning form.

## 1. The remaining rectangle

Take sufficiently large $k=3r$, $`u=\lfloor(\log k/\log\log k)^2\rfloor`$, $`b=\lfloor\log k\rfloor`$. Start with all vertices of all closed winning cells on the actual simplex, using **all** vertices of $L$ to define the cells. Include also the rows of [the crossed test (90)](bands.md#3-a-crossed-test-at-high-rare-incidence-rank). These extra actual rows serve as a control.

* Delete the rows paid in [the mixed bound (76)](mixed.md#row-conditions-and-width) with $`J_0=4`$, $v=16$, $b,u$ as above and the list of all consecutive sets of $u$ indices. This includes the segments from uniform. The remaining finite row set is $R$.
* From the vertices of $L$ delete the columns paid in [the projected bound (79)](columns.md) with $`J_0=4`$, $v=8$ and the same $u$. Also delete the columns paid in [the separated groups bound (85)](bands.md#1-more-general-separated-groups) with $s=2$. Write $C$ for the remaining vertices.

Here $G_x(w)$ denotes the word loss, $c_l$ the prescribed normalized form, $`T_l(w)=h_L(w)-w^\top l`$ the true deficit, $`a=\mathrm{xc}(L)`$. Define
```math
 D_*=\min_{M\ge0}\mathrm{rank}_+[c_l(w)+M T_l(w)]_{w\in R,\ l\in C}.
```
For the whole radial and joint prices of [equation (2)](radial.md#equality-of-orders),
```math
                D_*\le D\le J\le D_*+\mathrm{poly}(k).               \qquad (91)
```
Indeed use the deleted rows against every column, then the remaining rows against the two deleted column classes, breaking overlaps arbitrarily. Increase the shifts on these blocks and the remaining rectangle to their common maximum. The increments cost at most $a$ per block via the true deficit factors. Extend the products by zero outside each rectangle. Interpolate on the original closed cells and apply (2) with all words. Every paid piece is polynomial by the stated parameters. Equation (90) shows $`(3/2)^{\lfloor r/2\rfloor}`$ width already on this remaining rectangle at **zero** shift. That particular subtable has polynomial cost with a shift. This also explains why the extra rows do not materially affect (91).

## 2. An exact decision without a scale

Let $F$ be a nonnegative dictionary with $q$ rows on $C$. An adverse witness is one $`w\in R`$ and one real vector $\lambda$ on $C$ satisfying
```math
 \begin{aligned}
   \sum_l\lambda_l&=1,\qquad F\lambda\ge0,\qquad
       z=\sum_l\lambda_l l\in L,\qquad w^\top z=h_L(w),\\[0pt]
                         &\sum_l\lambda_l c_l(w)\lt0 .
 \end{aligned}                                                       \qquad (92)
```
The entries of $\lambda$ may have either sign. Let $p$ be the least $q$ admitting a dictionary with no such witness, zero for an empty rectangle. Then
```math
                       p\le D_*\le p+a+d+1 .                         \qquad (93)
```
A factorization supplies a dictionary with no (92), since the pairing with the deficit row vanishes. Conversely, given $F$ of size $p$ with no witness, use the coefficient vectors of the forms and take the polytope of pairs $(z,f)$ given by
```math
 \sum_l\lambda_l=1,\quad F\lambda\ge0,\quad
 z=\sum_l\lambda_l l\in L,\quad f=\sum_l\lambda_l c_l,\quad
                         f_j\ge-B\quad(1\le j\le d).                  \qquad (94)
```
Here $B$ exceeds all absolute coefficients. This projected polyhedron is bounded because $`\sum_j f_j=1`$ and $L$ is bounded. Its lift costs $p+a+d$, including lower bounds that ensure compactness even if no vertex in $C$ wins at a test row. All $(l,c_l)$ for $`l\in C`$ occur by unit masses. Only actual readings at $`w\in R`$ will be tested.

At each vertex $(z,f)$ of (94) and each such row the gap $`h_L(w)-w^\top z`$ is nonnegative. At a zero gap $`w^\top f\ge0`$ by absence of (92). Finiteness gives one $`M\ge0`$ making
```math
                w^\top f+M(h_L(w)-w^\top z)\ge0
```
everywhere on the polytope, simultaneously. On a lift each valid affine function is a nonnegative sum of slacks plus a nonnegative constant modulo the free equations. This follows by duality at its minimum, which is attained because the image is a polytope. Fix one preimage per $(l,c_l)$. The slacks there and one constant give (93). This proof handles unbounded fibers and arbitrary real changes of preimages.

Compare [DUAL's face center](../om-dual/center.md#the-test) and [the uncentered one-column variant](../om-dual-losers/payment.md#4-centered-variations-on-the-vertices-alone). Their zero baseline on the winning vertices permits a small variation around their mean. Here the normalized baseline can be positive, and the retained list can miss the entire winning face. Condition (92) uses mass one and its actual pairing even then.

## 3. Dispersion on the strict losers

This part applies on **any** finite row and column subtable with (92), including the whole finite decision. Fix a representation
```math
           T_l(w)=\sum_{i=1}^a u_i(w)V_i(l),\qquad u_i,V_i\ge0 ,
```
padding with zeros if necessary. At $w$ call $i$ active if $`u_i(w)\gt0`$. Let $`B_i=\{l:V_i(l)\gt0\}`$ and let $H_w$ be the real span of the indicators of the active $B_i$. Their union on $C$ is precisely the strict losers. Use $`\delta_l=c_l(w)-\phi(w)\ge0`$ at the actual row, with $\phi$ the common normalized value on the **whole** winning face.

For any integer $`s\ge1`$, one can append to any $F$ a fixed list of
```math
                 O\big(a(d+1)s^2\log(2+|C|)\big)                     \qquad (95)
```
nonnegative rows. Every surviving (92) then satisfies the following. Put $`\mu_l=\lambda_l\delta_l`$. For **every** $`h\in H_w`$ the vector $`\nu_l=h_l\mu_l`$ obeys
```math
       \sum_l\nu_l=0,\qquad
       4s|\nu_j|\le\sum_{l\ne j}|\nu_l|\quad(j\in C).                \qquad (96)
```
On the other hand $`\sum_l\mu_l\lt0`$. In particular the constant one on the support of $\mu$ is outside the restriction of $H_w$ to that support. Every active $B_i$ meeting this support contains **more than $2s$ of each sign** of $\lambda$ at strict losers with $`c_l(w)\gt\phi(w)`$. There is at least one such $B_i$, since every $l$ with $`\delta_l\gt0`$ loses strictly. The entire statement remains a polynomial enlargement for any polynomial $s$, since $`|C|\le2^a`$ by lifting the distinct exposed vertices to distinct faces.

**Proof.** Take $`m=O(s^2\log(2+|C|))`$ sign coordinates giving each label $l$ a vector $`b_l\in\{-1,1\}^m`$ with
```math
          |\langle b_l,b_j\rangle|\le m/(4s)\quad(l\ne j).
```
For independent fair signs, the exponential moment at $t$ of one cross sum is $`(\cosh t)^m\le\exp(mt^2/2)`$ by the power series. At $`t=1/(4s)`$ the two-tail probability is at most $`2\exp(-m/(32s^2))`$. The union bound gives the stated existence. No test of a word enters these signs.

Append each $V_i$. For $g$ ranging over the constant one and the $d$ coefficient coordinates of $c_l$, and $b$ ranging over one and the $m$ sign coordinates, append both nonnegative vectors
```math
                      V_i\ \pm\ \epsilon\,\mathbf1_{B_i} g b .         \qquad (97)
```
A common positive $\epsilon$ exists by finiteness. At a putative witness the $V_i$ pair nonnegatively with $\lambda$, and their weighted sum pairs to zero by the face condition. Hence every active $V_i$ pairs to zero. Equation (97) then forces exact zero on the corresponding signed term. Taking linear combinations in $g$ gives $\delta$ and combining the indicators gives any $h$ as claimed. Thus $`\sum_l\nu_l=0`$ and $`\sum_l\nu_l b_l=0`$. Pair the latter with $b_j$ and apply the cross bounds to obtain (96). For nonzero $\nu$ each entry has magnitude strictly below $`\|\nu\|_1/(4s)`$ and each sign has half the total magnitude. Finally $`\sum_l\mu_l=\sum_l\lambda_l c_l(w)-\phi(w)\lt0`$ by (92). This proves all assertions.

There is a further size requirement in case the active sets are independent on many of the differing labels. Let $N$ be the support size of $\mu$ and $t$ the dimension of $H_w$ restricted there. Then
```math
                N\ge\max\{t+4s+1,\ (4s+1)\sqrt t\}.                 \qquad (98)
```
The vectors in (96) form a $t$-dimensional subspace after multiplication by the nonzero weights on the support. Some nonzero vector there vanishes on any $t-1$ specified coordinates. It needs at least $4s+2$ nonzero entries by the sign count. For the other bound take an orthogonal projection $P$ onto this space and $j$ with $`P_{jj}\ge t/N`$ by trace. For $`\nu=P e_j`$ one has $`\|\nu\|_2^2=P_{jj}`$. Now $`(4s+1)P_{jj}\le\|\nu\|_1\le\sqrt{NP_{jj}}`$, giving (98).

Both (96) and the span exclusion are necessary only **after** the paid enlargement. They can be required together in a test against every polynomial dictionary. Indeed if some dictionary has no witness with these properties, appending (95) removes every witness, so (93) applies. Conversely any dictionary without witnesses already passes. These conditions do not say that the active sets are disjoint, or that arbitrary signed changes within their overlaps are impossible. At a fixed row, covering the support of $\mu$ exactly once in real linear combination would eliminate the obstruction. Mere coverage is automatic and does not justify that step.

### Distinct forms

An independent addition ensures **many distinct forms** across the positive aggregate masses, allowing repeated labels of a single form. Group $\lambda$ by equal forms $g$ with total masses $m_g$. Include a list of subsets of forms which, for any $g$ and up to $s$ other forms, has a member containing $g$ and avoiding the others. Use their indicators on $C$. Independent choices with probability $`1/(s+1)`$ per form give success probability at least $`1/(4(s+1))`$ per specified event. There are at most $`(1+|C|)^{s+1}`$ events by ordered padding, so $`O(s^2\log(2+|C|))`$ rows suffice. The negative pairing requires some $`m_g\lt0`$ since all forms are nonnegative on actual rows. If only $s$ other forms had positive mass a listed subset would contradict nonnegativity. This last conclusion counts positive aggregate forms on the whole witness. The two-sided bound (96) on strict losers counts labels, which can repeat a form.

## 4. Verification and scope

[Residual.lean](Residual.lean) verifies the simultaneous negative pairing and subtraction of the baseline, zero on active factors, the two-sided constraint (97), the off-diagonal estimate (96), the sign count arithmetic and the projection inequality in (98). All six declarations passed Lean 4.19.0 at trust zero with warnings as errors, using only `propext`, `Classical.choice` and `Quot.sound`. The polyhedral comparison, enlargement, sign-vector existence, rank and dimension arguments are hand proofs. The control (90) is checked in [bands.py](bands.py). The test uses actual mixtures and the fixed body only. No extra price directions or selection of a minimizing word are needed.

[DUAL's general argument](../om-dual/center.md#two-structural-consequences) bounds witness size **from above** by linear dimension including the dictionary. Here polynomially many extra tests enforce lower bounds on each active part of a remaining witness. The additional rows themselves increase that dimension. No conflict or superpolynomial width conclusion follows. Independent review and priority for (91)–(98) are open.
