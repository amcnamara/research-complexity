# The same obstruction on a bit interval

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [fixed quadratic part](fields.md) can be arranged so that **every** comparison row is bitwise below **every** violation. This gives a lower bound for the **total** reading obtained by adding an increasing nonnegative correction to *any* decoded affine test valid on the genuine grid. It holds even when both parts depend on the column, the corrections are nonlinear, and an arbitrary product list pays only their sum. There is also an implication for unrestricted lifts. Most violations have a feasible fractional point below them with exactly the same transversal losses. These implications concern the [actual promise](../../../../MODEL.md#the-registered-test). A small list on the particular bad columns remains possible.

## Two conclusions

Take $`p=q+\binom q2\le r-2`$ with $q$ sufficiently large, $`C=\binom r2`$, $w=dJ$ and $`K=2^{\lfloor w/4\rfloor}`$. One can take $`q=\Theta(\sqrt r)`$. The genuine words $`X_A`$ indexed by every subset of $[q]$ and the violations $`Y_B`$ indexed by subsets of size $`\lfloor q/3\rfloor`$ have pairwise different loss polynomials on one section. They are positive arrays in canonical binary, with all second fields zero. Write $`u\preceq v`$ for bitwise order, including on fractional points. There is one genuine $`Z_0`$ with
```math
                     Z_0\preceq X_A\preceq Y_B
                     \qquad\text{for all }A,B .
```

1. Let $E$ be the sum of $`s\le2^{q/100}`$ arbitrary nonnegative products on these rows and columns. On at most a $`2^{-q/20}`$ fraction of the columns can the following hold. Choose **any** affine reading $a$ of decoded entries nonnegative on every genuine array of the grid. Choose any function $h$ with $`0\le h(X_A)\le h(Y_B)`$ for every $A$. Require
```math
       E(X_A,Y_B)=a(X_A)+h(X_A)\quad\text{for every }A,\qquad
                         a(Y_B)+h(Y_B)\lt0 .                          \qquad (13)
```
Both choices can depend on the column. This includes nonnegative increasing functions of the raw digits or of the decoded entries. A positive column rescaling is immaterial. The reading at the violation is part of the test, with **no** extension constraint on the products. If a small lift with at most $`2^{q/100}-1`$ inequalities admits a valid affine inequality of the form (13) on its projection, its slack is such a sum. Indeed fix one preimage per row and use affine Farkas on the given lift, including a constant product. The conclusion also covers any sublist of an exact Hamming payment, independent of the cost or form of the remaining terms.

2. Take **any** lift inside the bit cube with $`1\le s\le2^{q/100}`$ inequalities containing all genuine inputs. Apart from at most a $`2^{-q/20}`$ fraction of $B$, there is a feasible projected point $v$ with $`Z_0\preceq v\preceq Y_B`$ decoding to a prescribed strictly smaller forbidden array $`Y'_B`$. That array has **exactly the same** loss polynomial as $`Y_B`$ on the section. Its own canonical word is below $`Y_B`$ too. In particular, a genuine separator must admit such a *fractional* point. Every projected affine reading strictly excluding $`Y_B`$, written as an affine function of decoded entries plus a bit correction increasing on this interval, must have strictly **negative** decoded linear part on $`Y_B-Y'_B`$. This follows by subtracting its nonnegative value at $v$. Here the decoded part need have **no** prior validity. A reading depending affinely only on transversal losses cannot work with such a correction.

Both conclusions allow unbounded fibers, equations, arbitrary precision and full sharing. The second applies to a Hamming factorization at every admissible positive decrease by adding cube inequalities and using the usual affine Hamming equations. These add at most $2N$ inequalities. The two conclusions are separate. The first uses **no comparison between copies of a loss polynomial**. The second locates a forced fractional point with a different decoding from the word at the top of the interval.

## Building the interval

Use the [markers and fillers](core.md#one-physical-section-with-adjacent-signs) and [one block of pair bits](fields.md#genuine-readings-with-the-same-quadratic-part) from `040aa28b0dd568ca367edad2baab4edc6623bdeb`. Use the first $p$ axes and allow every choice of any unused axes. In unscaled homogeneous readings, $Q$ is a genuine sum of masks on the transversals, $`Q+G_A`$ is also such a sum, and
```math
        Q(t_B)=0,\qquad G_A(t_B)=g(|A\cap B|),\qquad
                     g(j)=(j-1)(j-2)/2 .
```
The affine polynomial $`G_A`$ has slopes of absolute value at most one. Let $`H_B`$ be Hamming distance on the $p$ axes from $`t_B`$. Take four distinct fillers $a,b,c,c'$ (the letter $a$ now denotes a filler). Realize $Q$ by the mask sum $F$ avoiding $a,b$, possible since there are still $r$ other fillers. With the tight center $Z$ of [the kernel proof](core.md#one-physical-section-with-adjacent-signs), put
```math
 Z_0=2^{\lfloor w/2\rfloor}Z+KF,\qquad
 M=2^{\lfloor5w/16\rfloor},\qquad L=2^{\lfloor3w/8\rfloor},\qquad
 \beta=(r-4)p/2 .
```

For $`j\in\{a,b\}`$ write $`f_j=\{j,c\}`$, $`e_{ji}^u`$ for the edge from $j$ to endpoint $u$ on axis $i$, and $E$ with an edge subscript for its unit vector. Use $`f'=\{a,c'\}`$, $`f_*=\{a,b\}`$. Set
```math
 \begin{aligned}
 S_j &= \sum_{i=1}^p(E_{e_{ji}^0}+E_{e_{ji}^1}),\\[0pt]
 W_j &= M(S_j+\beta E_{f_j}),\\[0pt]
 R_j(D) &= C d_0 E_{f_j}+(r-1)\sum_i d_i(E_{f_j}-E_{e_{ji}^1}),
                   \qquad D(t)=d_0+\sum_i d_i t_i,\\[0pt]
 P &= (L-2)S_a+(L-1)E_{f_a}
                          +((\beta-1)(L-2)-2)E_{f'} .
 \end{aligned}
```
In readings multiplied by $2C$, each matched pair of edges in $`S_j`$ contributes $4-r$, and any filler edge contributes two. Thus $`W_j`$ reads zero, $`R_j(D)`$ reads $2CD$ and $P$ reads $-2$. The coefficients are integers even for half-integral $`\beta`$.

Use the actual arrays
```math
 \begin{aligned}
 X(D)&=Z_0+W_a+K R_a(D),\qquad X_A=X(G_A),\\[0pt]
 Y_B&=Z_0+W_b+K R_b(H_B)+P,\\[0pt]
 T_B&=Y_B+E_{f_*},\qquad
 Y'_B=X(H_B)-E_{f_a}.
 \end{aligned}                                                       \qquad (14)
```
Every change from $`Z_0`$ is confined to edges incident to $a$ or $b$. Those entries initially have all low $`\lfloor w/2\rfloor`$ bits zero. In $X(D)$ all changes are nonnegative even integers below $L-2$, for all coefficients of $D$ bounded by $`10(p+1)(s+2)`$ as used here. The $a$-edges involved have changes $L-2$ or $L-1$ at every $`Y_B`$. These include every needed binary place. Even after subtracting one on $`f_a`$ the resulting digits fit since that edge offers $L-1$. This proves the interval assertions on words. Both $`T_B`$ and $`Y_B+2E_{f_*}`$ are one bit from $`Y_B`$.

In unscaled readings $X(D)$ gives $K(Q+D)$. Both violations give $`K(Q+H_B)-1/C`$. Their negative cuts are exactly the transversals having the active word $`t_B`$. The adjacent words have respectively zero and positive loss there. The slopes distinguish the $`G_A`$ from each other, and the $`H_B`$ from each other. The constant offset modulo $K$ separates the two lists.

For all arrays in this proof the perturbations of entries and of readings off the scaled center are bounded by $`L\,2^{O(r)}`$. This includes the two additional controls below, with one or two copies of the center. Every entry remains positive and fits the field, and every nontransversal has positive loss. To establish genuineness it suffices to give a nonnegative mask representation of the transversal polynomial with total weight at most $`L\,2^{O(r)}`$. As in [the kernel proof](core.md#one-physical-section-with-adjacent-signs), the remaining difference uses tight masks with each signed weight bounded by $`d!\,L\,2^{O(r)}\lt2^{\lfloor w/2\rfloor}`$. This proves genuineness of $`X_A`$, $`X(0)`$, $`X(H_B)`$ and the two neighbors by the displayed expansions, since nonnegative sums of literals and a nonnegative constant are available.

## Controlling the total reading

For $`|A\cap B|=1`$ and $`|A'\cap B|=0`$ respectively the following are genuine **integer** controls.
```math
 \begin{aligned}
    2T_B-X_A &\quad\text{reads}\quad K(Q+2H_B-G_A),\\[0pt]
    X_{A'}+T_B-CK E_{f_*} &\quad\text{reads}\quad K(2Q+G_{A'}+H_B-1).
 \end{aligned}
```
In the first line $`2H_B-G_A`$ vanishes at $`t_B`$ and has nonnegative coefficients in the literals vanishing there. In the second, $`G_{A'}+H_B-1`$ has the same property. Both follow because every slope of a comparison has absolute value at most one.

Fix a column satisfying (13). Use $a$ again for its affine reading and write $c=a(0)$ and $f$ for its linear coefficient on $`f_*`$. Then
```math
     0\le a(T_B)=a(Y_B)+f\lt f-h(Y_B),\qquad c\ge0.
```
In particular $`f\gt0`$. Applying validity at the first control and then the second gives
```math
 \begin{aligned}
 E(X_A,Y_B)&\le 2a(T_B)+h(Y_B)\lt 2f,\\[0pt]
 E(X_{A'},Y_B)&\ge CKf+c-a(T_B)\gt (CK-1)f .
 \end{aligned}                                                        \qquad (15)
```
There is no constraint on readings at larger intersections. One can even allow $`h(X_A)\le D h(Y_B)`$ with $`D\ge1`$ on one-hit rows, replacing the upper constant two by $`\max(2,D)`$ and requiring $`s\max(2,D)\le CK-1`$. Only nonnegativity of the correction is used on disjoint rows.

By [ordering each product separately](core.md#ordering-by-the-actual-product) with one dominating tie, there are at most $`12s\,2^{3q/2}`$ disjoint pairs for which some product has no dominating one-hit comparison in that column. Each column has $`2^{q-\lfloor q/3\rfloor}`$ disjoint partners. Thus the fraction of columns with no surviving pair is bounded by
```math
                12s(q+1)2^{3q/2}/3^q\le 2^{-q/20}.
```
On a surviving disjoint pair each product is bounded by the entire payment on some one-hit row of that column. Hence (15) is impossible. This proves the first conclusion. The controls require validity on the genuine grid, but no product evaluation on any control. Even using the grid only to determine the allowable affine readings leaves the rank test on distinct loss polynomials.

## A feasible fractional subword

Fix a preimage of each required word and apply the same ordering to the $s$ lifted slacks at $`X_A`$. For a surviving disjoint $A$ choose a one-hit $`A_i`$ dominating it for slack $i$. Take the genuine correction $X(D)$ with
```math
                 D=(s+1)H_B-1-\sum_i G_{A_i}+G_A .
```
It is a nonnegative sum of literals by the same vanishing and slope check. With hats denoting preimages, use $`t=1/(CK)`$ in
```math
       (1-(s+1)t)\widehat X(H_B)
       +t\left(\sum_i\widehat X(G_{A_i})-\widehat X(G_A)
                              +\widehat X(D)+\widehat X(0)\right).
```
As in [the affine combination](fields.md#one-affine-combination-in-the-given-lift), the total coefficient is one, and for each inequality its chosen summand covers the only negative term in the slack. The bracket decodes to $`(s+1)X(H_B)-KC E_{f_a}`$ by linearity of $`R_a`$. The projection therefore decodes to $`Y'_B`$. Every bit fixed at both ends of the interval has that same value in **all** summands. The cube bounds on the feasible projection supply the rest of the bitwise order even though the combination has a negative term. If the lift separates the promise, the point cannot be integral. Its second fields vanish, so an integral point would be the forbidden canonical word itself.

This calculation uses one preimage per word, with no simultaneous choice of a new witness for different comparisons. The signed version uses the very same canonical slice. No assumption is made on other names, the free gap or fractional points.

## Limit and evidence

The columns $`Y_B`$ themselves still admit the [linear-width cubic payment](fields.md#how-the-prescribed-violations-can-escape) against all genuine signed words at a common positive decrease. Indeed the one-endpoint entries at filler $b$ have two possible values differing by $2K(r-1)$. They reveal the bits of $`t_B`$ by fixed literals. The same argument for $`Y'_B`$ uses filler $a$. Two such lists may be combined by assigning columns, taking a common smaller decrease and padding by zero. The order obstruction concerns **how the payment is made**.

[Interval.lean](Interval.lean) checks the reserve identity, the two scalar bounds from the genuine controls, the strict sign on the decoded difference and the final contradiction from (15). [interval.py](interval.py) tests 168,128 transversal readings, 124 controls of each kind and 6,864 decoded coordinates at reduced powers. It stores changes on the varying fields and adds the common reading directly. The center estimate, asymptotics, product ordering and lift argument are by hand. Use the [pinned commands](parity.md#provenance-and-checks) with `Interval.lean` and `interval.py`.

The [input to the ordering estimate](core.md#scope-controls-and-evidence) and [quadratic identity](fields.md#scope-and-checks) are unchanged. I searched for monotone corrections, interval order, nonnegative rank and lift projections in the program and cumulative indexes and checked the offline title graph, with the [same coverage limits](parity.md#provenance-and-checks). The additional argument here is the common bit interval and the two genuine controls. Priority and independent verification remain open.
