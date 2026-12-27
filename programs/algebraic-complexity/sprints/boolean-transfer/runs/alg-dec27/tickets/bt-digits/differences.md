# What additive differences see

## Formal degree under differences

Subtract the constant term first. Use independent formal directions $`z_1,\ldots,z_t`$, each with $N$ coordinates. In characteristic two consider

```math
 \Delta^t P=\sum_{J\subseteq[t]}P\left(\sum_{j\in J}z_j\right).
 \qquad (16)
```

The largest $t$ for which this is nonzero is the binary weight $D$ of the formal polynomial (zero for a constant). This is [Drápal and Vojtěchovský, Theorem 4.8](https://arxiv.org/pdf/1509.05707v1#page=15), also [published in Linear Algebra and its Applications](https://doi.org/10.1016/j.laa.2009.03.052). Here is the binary calculation. Every bit $`(i,b)`$ of a monomial chooses one direction and contributes $`z_{j,i}^{2^b}`$ by Frobenius. Summing over $J$ leaves precisely the assignments using every direction. For $t=D$ these are bijections for the terms of weight $D$. Their output monomials distinguish all the choices and the source. Thus the test is exact formally.

The circuit cost of (16) is $`O(2^t(s+tN+1))`$. At $t=D$ the result is additive in each direction. It can still have very high **ordinary** degree. For example, for $`P=x^{2^b}`$ one gets $`z^{2^b}`$ at $t=1$. On bits this is $z$. In another example $P=x^3$ gives $`u^2v+uv^2`$ at $t=2$. This polynomial is nonzero formally and zero on bits. On a Boolean direction that repeats a variable the different placements of its distinct bits can cancel. Similarly $`P=x^2+x`$ has positive formal digit weight and represents zero. Consequently obtaining the top difference alone supplies neither a formal source of degree $D$ nor all Boolean coefficients.

## A limitation for transformations using only output probes

There is an unconditional obstruction even with a **small promised source**, uniform output powers and a target of degree at most $h$ that can have arbitrary off-cube coefficients. It is a restriction on the information and the dependence on that information. A construction inspecting intermediate gates is outside this model.

Take $`1\le D\lt N`$, $`Q=2^b\gt h\ge D`$ and $`1\le t\le m=\binom ND-1`$. Fix a particular subset $I_0$ of size $D$ and index the remaining subsets of size $D$ by $I$. For $`\lambda\in\{0,1\}^m`$ let

```math
 P_\lambda=\left(x^{I_0}+\sum_{I\ne I_0}\lambda_I x^I\right)^Q .
 \qquad (17)
```

The promise is $`|\lambda|\le t`$. Every such source has digit weight **exactly** $D$ and admits a DAG of size $`O(b+(t+1)D)`$ by listing the selected terms and squaring. One may pad sizes equally with additions of zero.

Consider one fixed deterministic transformation for these public parameters. It has no access to the source description, and reads the hidden polynomial only through the following replies.

* A probe substitutes polynomials in formal variables with coefficients in a finite-dimensional commutative unital binary algebra $B$. It returns the result through total formal degree $h$ about zero. All nonconstant formal variables, including auxiliary directions, count toward the truncation. Translations are allowed. Only the retained coefficients are accessible. Charge the dimension of $B$ per probe. Choices can depend on earlier replies. Use a fixed worst-case budget $u$ and a protocol defined on every mask, even though only the sparse masks need a correct answer. Branches and early stopping are functions of the previous replies.
* The output is a binary polynomial $`R_\lambda(x)`$ of degree at most $h$ agreeing with (17) everywhere on the Boolean cube for the promised masks. On all masks require that each value $`R_\lambda({\bf1}_I)`$ has Boolean algebraic degree at most $t$ as a function of the hidden mask. This condition holds in particular for fixed probes with postprocessing of degree at most $t$ in the scalar reply coordinates, including linear extraction from the retained parts of additive differences. For adaptive probes it is a condition on overall dependence, including the adaptation.

**Claim.** Under those assumptions,

```math
 u\ge \binom ND-1.
 \qquad (18)
```

First, on every branch the result of a probe is constant in its formal variables. Raising a polynomial to $Q$ sends every positive-degree term to degree at least $Q$ or to zero, even over such a coefficient algebra. Each reply therefore conveys at most $`\dim_{\mathbb F_2}B`$ bits. Fixed substitutions have affine dependence on the mask by (17). A deterministic adaptive transcript with total budget $u$ has at most $2^u$ leaves, by splitting each reply into bits and completing the binary tree to depth $u$.

Second, on the promised masks, $`R_\lambda({\bf1}_I)=\lambda_I`$ for each $`I\ne I_0`$. Distinct subsets of size $D$ cannot contain one another. A Boolean polynomial of degree at most $t$ vanishing on the ball of radius $t$ vanishes everywhere. Indeed its squarefree coefficient at any subset of size at most $t$ is the sum of its values on all subsets thereof. Apply this to each displayed equality after moving the mask bit to the other side. Thus the output recovers **every** mask, using the promised bound on dependence. There must be at least $2^m$ distinct transcripts, proving (18).

For example $`N=D^2`$, $h=2D$, $t=D$ and the smallest $Q\gt h$ give a polynomial-size source and $`u\ge D^D-1=M^{\Omega(D)}`$. This already blocks a small probe budget with overall dependence through degree $D$. The parameter $h$ can instead be any fixed multiple of $D$ at least one. With arbitrary finite coefficient algebras the charge in (18) is dimension, so this does not assert that every representation of a large algebra requires that many ordinary gates.

## Why the dependence condition matters

For $t=1$, remove the known first monomial from each reply. Probe the all-ones input and each input with a single coordinate set to zero. For each $i$ the sum of the first answer and the corresponding deletion answer gives $v_i$, the incidence bit of the possible extra monomial, zero if absent. Now return

```math
 x^{I_0}+e_D(v_1x_1,\ldots,v_Nx_N).
```

This works on every promised mask with $N+1$ scalar probes and $O(ND)$ gates. Its unrestricted dependence can have degree up to $D$. The source degree, digit weight and even the desired output degree alone do not enforce the extra hypothesis of (18).

More generally, arbitrary nonlinear decoding has a small information bound for the entire source class. A nonzero Boolean polynomial of degree at most $D$ is one on a fraction at least $`2^{-D}`$ of the cube. For a nonconstant example take a variable with nonzero first difference and induct on degree. Each successful difference witnesses one successful endpoint in its pair. The class of binary DAGs of size at most $s$ has at most $`2^{O((s+1)\log M)}`$ descriptions up to the usual topological encoding. Two with different Boolean representatives and digit weights at most $D$ differ on at least that fraction of inputs. A union bound gives a fixed list of $`O(2^D(s+1)\log M)`$ scalar probes separating all different functions in the class. Recovering a cheap **circuit** from this information is precisely what the counting argument does not provide.

The estimates concern the whole cube and exact deterministic computation. The last existence proof uses independent uniform samples only to choose a list in advance. Neither it nor (18) establishes a lower bound on the cost of the best arithmetic circuit for $L(P)$ or on an unrestricted Boolean implementation.

## A choice at each product

There is a useful local improvement of [the direct lift](lift.md). In characteristic two

```math
 AB=A(A+B)+A^2=B(A+B)+B^2 .
 \qquad (19)
```

In (11), (13) and (15) one may use the price of **any** of the three mixed products in (19), including $AB$. Recompute the parameters of the mixed product after cancellation in its ordinary digit variables, before carrying. Indeed $`\widehat{A+B}=\widehat A+\widehat B`$, and adding the lift of the correction square needs just a shift of the corresponding child and an addition. No recognition of a square above this node is needed.

More explicitly, in the zero-cost case a request for the lift of a gate at shift $i$ uses the child lifts at $i$ and possibly one child lift at $i+1$. Every extra unit of shift traverses an original gate. Start at the output at shift zero and keep only reached requests. The shift of any reached variable is at most $s$. Each gate and shift combination adds constantly many binary gates if the chosen ordinary product has no doubles. This yields $`O((s+N+1)(s+1))`$ gates when the entire presentation has price zero. Otherwise the same sharing applies within a level of (15). A positive-cost node may copy the earlier child circuit at one extra shift, covered by the polynomial overhead in that proof.

For $B=A+1$, take the second product. Its mixed part is $A$ times one, hence has no doubles. This works **at the product itself** before adding another $A$ above it. In [the example (9)](obstruction.md) form each bilinear term from separate pools, multiply disjoint matched pairs by the elementary symmetric prefix recursion and then multiply by the selector in a third pool. All products making $G$ have disjoint input variables. With (19) the entire given DAG has $H=0$. Thus the direct lift is polynomial even on a presentation for which every low-degree choice of cuts in (6) has exponential charge in $D\log N$.

## Changing just the chain defeats both price tests

Keep $G,N,D,j$ as in [the proof of (9)](obstruction.md), including $`j=\lceil 2\log_2 n\rceil`$. Use the **same output** $`P=G^{2^j}`$. Build it through all integer powers,

```math
 A_1=G,\qquad B=G+1,\qquad
 U_t=A_t B,\qquad A_{t+1}=U_t+A_t=G^{t+1},
 \qquad 1\le t\lt2^j .
 \qquad (20)
```

This still has polynomial size since $`2^j\lt 2n^2`$. It shares $B$ throughout. Its formal multilinear representative is still $G$. On **this presentation** the obstruction (9) persists and the final product alone has, for every choice in (19),

```math
 p\ge |\mathrm{supp}_{\rm mon}(G)|\ge N^{\Omega(D)},\qquad c\ge jD .
 \qquad (21)
```

Here the support counts surviving monomials. Thus (15) charges at least order $D$ along a path and the bounded number of layers with $c=O(D)$ allowed in (13) cannot cover even that last product. The hypotheses guaranteeing a sublinear exponent in these tests fail together. The example admits a simple reorganization by repeated squaring, so this is a boundary of the stated tests on a given DAG.

**Proof for the cuts.** All gates $`G^{2^b}`$ still occur. Thus the output price, balanced partition and large final set cases of (9) carry over verbatim. For a jump write $q=2^b$, $`U=S_{b-1}\setminus S_b`$. On $U$ the radix is $q$. At $`U_{q-1}=G^q+G^{q-1}`$ the two children are now $`G^{q-1}`$ and $G+1$. The zero remainder row is still mandatory. Each degree $D$ monomial of $G_U$ occurs as a quotient monomial in that row alone. Indeed the power $G^q$ uses all its $D$ variables to produce this monomial and the lower power has every individual exponent below $q$.

Use the letter $q-1$ on the left and one on the right. For any $`T\subseteq U`$ of size $D$, use the indicated letter on $T$ and zero elsewhere. The two child rows both equal the constant $`[x^T]G`$. On the left use

```math
 G^{q-1}=\prod_{h=0}^{b-1} G(x_1^{2^h},\ldots,x_N^{2^h}).
```

Every factor must take exactly $T$ in order to fill all those positions. There is no remaining variable or exponent to choose. As before, select in each basis any coordinate taking value one on the constant row one. On the indicated letters the weight $D$ slices of both scalar tables give the coefficients of $G_U$, forcing large prefix rank in every order by the same weight restriction as in (9).

Finally in (4) for zero output remainder set every $z_i$ outside $U$ to zero. That forces both letters outside $U$ to vanish, even if a smaller cut there could have caused a carry. Inside $U$ the right letter is zero or one, so the only nonzero pair is $`(q-1,1)`$. Each degree $D$ monomial in this restriction therefore has coefficient $`([x^T]G)^2=[x^T]G`$. There are at least $`N^{\Omega(D)}`$ such monomials by the rank bound after deletions. This also rules out the sparse choice at (4), completing (9) for (20).

**Proof for the direct lift.** At the last product put $`A=G^{2^j-1}`$ and $`G_h=G((Y_{i,h})_i)`$. Then

```math
 \widehat A=\prod_{h=0}^{j-1}G_h,\qquad
 \widehat B=G_0+1,\qquad
 [\widehat A\,\widehat B]_{(j+1)D}
   =G_0^2\prod_{h=1}^{j-1}G_h .
```

Brackets select ordinary total degree in the digit variables. The other two choices in (19) change the raw mixed product by $`\widehat A^2`$ or $`\widehat B^2`$. Neither affects this component, since $j\gt1$ and their possible degrees are $2jD$, $2D$ and zero. For each monomial of $G$, choose its square at position zero and the same monomial in each other factor. This is a surviving term since the digit blocks are disjoint and squaring preserves coefficients. Its double set identifies the monomial, and the true carries run from zero through $j-1$ on every one of its $D$ variables. This proves (21).

## Finite checks

Run `python3 -B differences.py` here. [The test](differences.py) imports [radix.py](radix.py) and [lift.py](lift.py). It checks the top and next differences on 31 monomials, the rank 191 of the degree-two restriction on the radius-two ball in 19 bits, all 20 promised one-term masks in the six-variable cubic example and a cubic dependence outside that promise. The product test covers all pairs of multilinear polynomials on two variables and all pairs of affine forms on four variables, 1,280 pairs altogether. It checks three mixed products per pair and a hidden power chain of length 120. For (20) it tests four power-of-two stages, nine product choices at the last three stages and 164 placements with a surviving monomial at the jump. The estimates in growing dimension are hand proofs.
