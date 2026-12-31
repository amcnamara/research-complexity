# Mixing the payload coordinates can make every affine regrouping expensive

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · author counterexample.** For each fixed $`0\lt\alpha\le1`$ there is a single table of sibling responses with $`\Theta_\alpha(dm)`$ positions at the register dimensions. It obeys the simultaneous identities, including every diagonal zero. At each child every list of affine combinations spanning the required coefficient vectors costs $`\Omega_\alpha(dm^2)`$ **coefficient appearances**. This holds even if the test of affineness is restricted to an arbitrary set of at least $`2^{\alpha d}`$ masks chosen after seeing the table. The responses are forced by the full equations at fixed multipliers.

The obstruction is to a cheap conversion on the given physical coordinates. There are already $`\Theta_\alpha(dm)`$ active positions at this one parent. No inference for a stage with very few active positions or for the unrestricted rate follows. The physical realization, including the cost of keeping all prices, is a separate step.

## 1. What the actual positive lift gives

Use the [full ordinary register tree](../../../../SPRINT.md#statement-for-check) on $`d=2\lfloor n/6\rfloor`$ data bits, $`m=\lfloor n/3\rfloor`$ payload bits and $`t=\lfloor n/(3r)\rfloor`$ registers of $`r=\lceil\log_2(d+1)\rceil`$ bits. Work with one pair of real lifts of a nonempty polytope $Q$ and $`R=Q+C_n`$ of widths $`a,b`$. Here $`C_n`$ is the convex hull of bits and pair products in dimension $`D=n(n+1)/2`$. All objectives apply, equations are free, the output can be affine and fibers unbounded. Count each physical inequality once, repeating the argument from scratch for each redesign. The unrestricted target concerns all $`a+b\le n^3`$.

At the chosen parent of stage $h$, continue each child $V$ to a leaf. Fix one negative terminal optimizer $`q_V`$ on each such leaf. For data empty or singleton and payload zero or unit, use the word with all registers matched to that leaf and any spares zero. Lift the sum of $`q_V`$ and the word image once on the positive side. Each of these columns is used at every row, including losing crosses. Let $`D_\ell(V)_{ij}`$ be the mixed difference of the positive slack at position $`\ell`$, with signs $`+,-,-,+`$ in the order
```math
       (\{i\},e_j),\quad(\{i\},0),\quad(\varnothing,e_j),\quad(\varnothing,0).
```

Fix nonnegative optimal positive multipliers $`\gamma_{A,p}`$ at every cumulative payload price at child $A$. Write $`S_A`$ for their combined support at this child minus all ancestor payload supports. For payload step $p$ put $`u_{\cdot p}(A)=-\gamma_{A,p}+L_{A,p}\gamma_{A,p-1}`$ on $`S_A`$, with $`L_{A,p}`$ the previous-price weight and the second term omitted at the first step. Use the stipulated payload order. Then
```math
 \sum_{\ell\in S_A}u_{\ell p}(A)D_\ell(V)=(A-V)e_p^\top,\qquad
 D_\ell(A)=0\quad(\ell\in S_A).                                      \qquad (1)
```

Indeed optimal duality writes the positive loss at each preimage as the sum of physical slacks times the same multipliers. The equation residuals vanish. Every displayed column wins at the ancestor payload prices, by the successive minima on $Q$ and matching on $`C_n`$. Each earlier position therefore has **individual** slack zero throughout this grid by nonnegativity. The same argument at $`V=A`$ gives the second part of (1). Subtracting the previous price multiple removes its dependence on the word, and the inherited price at entry into this stage already has zero loss. The negative loss at $`q_V`$ is constant across the four words. The elementary target loss is $`T(T+1)/2-Ty_p`$ with $`T=(A-V)\cdot x`$. Its mixed difference is $`-(A_i-V_i)[p=j]`$. This proves (1) with the indicated sign. The sets $`S_A`$ at the successive nodes on any single path are physically disjoint by their definition. Choosing new witnesses at a different parent does not allow one to count two different paths as disjoint.

This uses [JOINT, (14)](../pr-joint/many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa` and the [mixed grid](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`. The supervisor obtained the simultaneous version independently in the [sibling cost calculation](../../reports/2026-12-31-142300-sibling-cost.md) at `3836a7fe86a8c1e9f0cc35fd7b14e902175b5952`. We make no assumption about small signed coefficients.

**The affine test.** If $`D_\ell`$ is affine on the whole cube and $`\ell`$ is active on a fraction $`p_\ell\gt0`$ of its masks, its linear part has rank at most $`\log_2(1/p_\ell)`$. Its zero set is an affine flat of codimension equal to that rank, containing at most $`2^{d-\mathrm{rank}}`$ binary vectors by projection to free coordinates. For a uniform child, except with probability at most $`1/4`$, every active position has $`p_\ell\ge1/(4b)`$. Equating linear terms in (1) then expresses the $`dm`$-dimensional identity up to sign as a sum over $`\ell`$ of maps with ranks at most $`\log_2(4b)`$. On input indexed by $`(k,p)`$ the summand first combines over $p$ with $`u_{\ell p}(A)`$, then applies the linear part in coordinate $k$ to get the output $`(i,j)`$. This gives the supervisor's intended charge of $`dm/\log_2(4b)`$ if affine responses can always be used.

## 2. A small obstruction and the operation to be tested

A first test uses a selector bit $s$ and free mask bits $`a_i`$. Put $`r_0=1,r_1=2`$. For one payload use signal coefficients $`r_s[a_i=c]`$ at the two positions for each $i$. Also use $`[s=w]`$ and $`[s=w]\,(1+a_i)`$ for both $w$. For this paragraph take the sign of (1) on the right and use the displayed coefficients as signed $u$. At an end $`(t,v)`$ all gates of color $t$ and matching signals must be zero. Varying $a$ at $`s=t`$ forces the right signal value $`(c-v_i)e_i/r_t`$. The remaining gates are uniquely determined by expansion in $`1,1+a_i`$ of the missing affine expression on $`s\ne t`$, including the missing selector coordinate. One can also use the parity of at least three spare selector bits for the gate, with separate two-orientation positions for the selector coordinates. Give a selector bit position indexed by $c$ coefficient $`[s_i=c]`$ and response $`(c-v_i)e_i`$ for its own coordinate, with $`s_i,v_i`$ now the corresponding selector bits. The signal law then depends on parity and fails to be affine. With one selector, fixing it makes the responses affine on that slice. The supervisor's different-selector variant tests the total function span. The construction below instead tests the cost of **grouping**.

At a child $A$, use any list of coefficient vectors $f$ on $`S_A`$ spanning all $`u_{\cdot p}(A)`$. Require each matrix function
```math
                           G_f(V)=\sum_\ell f_\ell D_\ell(V)
```
to agree on $`X\subseteq\{0,1\}^d`$ with some affine function of the full $V$. Charge $`\sum_f|\mathrm{supp}(f)|`$. Allow $X$ and the list to depend on the child and the entire table. A position used in several vectors counts several times **in this test only**. The supervisor's (4) lower bounds such appearances on a path for the full cube. To use that argument to lower bound physical cost, one would need a suitable upper estimate on appearances in terms of the once-counted positions.

## 3. A mixed array with a unique solution

Fix an integer $`q\ge2`$ with $`\log_2(q+1)/q\lt\alpha`$. Partition the bits into $`g=\lfloor d/q\rfloor`$ full blocks of length $q$ and, if necessary, a last shorter block. Use $`A_B`$ for the pattern of $A$ on block $B$. Write $`\mathcal W`$ for the space of scalar functions of $`(A,p)`$ that are sums of arbitrary functions of $`(A_B,p)`$ and common quadratic terms $`A_iA_j`$ on bits in **distinct** blocks with coefficients independent of $p$. For each end $V$, write $`\mathcal W_V`$ for its subspace vanishing at $`(V,p)`$ for all $p$.

Define the nonnegative matrix $U$ with rows $`(A,p)`$ and the following columns. In (1) use $`u_{\ell p}(A)=-U_{A,p;\ell}`$ and let $`S_A`$ be the support union over $p$.

* Use the $m$ columns $`[p=j]`$.
* In each block $B$ of length $l$, for each pattern $v$, put $`N_l=m(2^l-1)`$ columns. They are zero at $`A_B=v`$. At $`(a,p)=(A_B,p)`$ with $`a\ne v`$ use the corresponding row of a strictly positive invertible $`N_l`$ by $`N_l`$ matrix $`H_{B,v}`$.
* For each cross-block pair $`i\lt j`$ put four columns indexed by $`(c,e)\in\{0,1\}^2`$,
```math
 L_{ij}^{ce}(A)=[A_i\ne c]+[A_j\ne e]+(A_i-c)(A_j-e).
```
Each vanishes exactly at the indicated two-bit match, is otherwise at least one and has coefficient one on $`A_iA_j`$.

The width $F$ and the active count at any $A$, writing $P$ for the number of cross-block pairs, are
```math
 F=m+\sum_B 2^{|B|}N_{|B|}+4P,\qquad
 |S_A|=m+\sum_B(2^{|B|}-1)N_{|B|}+3P.                             \qquad (2)
```
Both are $`\Theta_q(dm)`$ for the register dimensions.

**Exactness through the common Hessian.** The columns outside $`S_V`$ form a basis of $`\mathcal W_V`$. Indeed only one $L$ per cross-block pair survives, with distinct leading monomial. After subtracting these terms the remaining function is additive over blocks, zero at $V$ for each $p$. Subtract each summand's value at its own end pattern. The constants removed sum to zero, and the resulting representation is unique by varying one block at a time. Each remaining block has exactly the invertible matrix $`H_{B,V_B}`$. This also proves $U$ spans $`\mathcal W`$ by adding the $m$ constant columns.

For fixed $V$, apply this basis fact to each entry of the matrix function $`(V-A)e_p^\top`$ of $`(A,p)`$. The zero constraints in (1) permit exactly the columns outside $`S_V`$. Thus $D$ is **unique**, even after arbitrary signed changes keeping the full equations and zeros. All $L$ positions have zero response since the required mixed function has zero common Hessian. Constant positions vanish as well. For each block only pattern $`v=V_B`$ can respond. Its responses are supported on data rows in $B$. For $`i\in B`$ their rows at index $i$, regarded as $m$-vectors indexed by payload, are the rows of
```math
 H_{B,v}^{-1} Z_{v,i},\qquad
 (Z_{v,i})_{(a,p),j}=(v_i-a_i)[p=j]\quad(a\ne v).                   \qquad (3)
```
Here local indices denote the corresponding bits of the pattern. In particular all these functions depend only on $`V_B`$, even if the unknowns at first were allowed to vary with all the other blocks.

**Choosing the matrices.** Require $`H_{B,v}^{-1}`$ to send the vector $`(|a\triangle v|)_{a\ne v,p}`$ to a strictly positive vector, where distance counts mismatches. This holds in an open set of strictly positive matrices near identity. Also require for each $`B,i\in B`$ that **every $m$ rows** pooled in (3) over all $v$ are independent. For a fixed selection the determinant is a nonzero polynomial in the inverse matrices. Indeed each $`Z_{v,i}`$ has column rank $m$. The selected rows of the inverse matrices can be given preimages of distinct coordinate vectors and then completed to bases, separately at every $v$. The product of finitely many nonzero polynomials is nonzero and cannot vanish on an open set. Thus all requirements hold together. One may choose rational matrices. Their heights have no role.

## 4. The cost survives large restrictions

Call a block good for $X$ if all its pattern indicators agree on $X$ with affine functions of $V$. If $`b_0`$ full blocks are good, then
```math
             |X|\le (q+1)^{b_0} 2^{d-q b_0}.                       \qquad (4)
```
Indeed all functions on $X$ are spanned by restrictions of multilinear monomials, as is seen from point indicators. In any monomial using at least two bits of a good block, replace the product of those bits by an affine function on $X$. This is possible since the product is a sum of pattern indicators. Reduce powers using the bit equations. Total degree drops, even if other blocks gain bits. Induction leaves monomials with at most one bit from each good block. Counting them gives (4). If $`|X|\ge2^{\alpha d}`$ then at least
```math
         g-\frac{(1-\alpha)d}{q-\log_2(q+1)}=\Omega_\alpha(d)
```
full blocks are not good, for the fixed choice of $q$.

Fix any such block $B$. A linear functional on functions on $X$ annihilates all affine functions and is nonzero on some pattern indicator, by extension of a basis. Denote its values on the indicators by $`c_v`$. Since $`\sum_v c_v=0`$, there is a $`v_*`$ with $`c_{v_*}\ne0`$ and $`v_*\ne A_B`$. It occurs on $X$. Choose $i$ where $`v_*`$ and $`A_B`$ differ.

Apply the functional to row $i$ of $`G_f`$ for any vector on the proposed list. With $`f_{B,v,h}`$ its entry at slot $h$ in the indicated pattern, (3) gives the vector equation
```math
      \sum_{v,h}c_v f_{B,v,h}(H_{B,v}^{-1} Z_{v,i})_{h,*}=0.         \qquad (5)
```
No other block contributes, and the common Hessian slots have zero mixed response. By the independence property any $f$ with at most $m$ nonzeros in this block has zero contribution at $`v_*`$. But at this pattern row $i$ of the functions for the required coefficient vectors $`u_{\cdot p}(A)`$ gives all $m$ signed coordinate vectors, by (1). At least $m$ list members must therefore have **more than $m$** appearances in the block. Summing over disjoint blocks proves
```math
                  \sum_f |\mathrm{supp}(f)|=\Omega_\alpha(dm^2).     \qquad (6)
```
Using the $m$ given vectors gives an upper bound $`m|S_A|`$, of the same order. This applies at every child, including when $A$ is outside $X$. One may even replace the spanning requirement by spanning the $m$ required **output functions** on $X$.

The order of the tests matters. The full equations first determine (3). The restriction is for the later affine grouping test. Re-solving only the restricted equations while forgetting the original crosses would admit other arrays. The number of scalar functions spanned globally by (3) is at most $`\sum_B2^{|B|}=O_q(d)`$, so this example is not an obstruction to all tests of global function dimension. An unrestricted new physical basis is also a separate question.

## 5. Comparisons and checks

The supervisor's two-bit control following (4) of [the sibling cost note](../../reports/2026-12-31-142300-sibling-cost.md) already activates all patterns except the matching one and defeats affine replacement. Its affine cancellations are cheap. Here the positive basis mixes the payload coordinates and the full simultaneous zeros force the inverse matrices. The [mask-face calculation](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-083034-mask-faces.md) at `c926c8e234f3e85a22f31efb1a9298b22f01dcf1` tests predetermined spaces. We allow the grouping vectors themselves to depend on the child. The [erasure test](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-091534-erasure.md) at `91d3654604790295a3ac5ddde5d5979dfc3ec680` concerns retaining all readings when the erased activation weight is small. It gives no bound on the support of a basis canceling nonlinear responses. [JOINT's signed test](../pr-joint/many.md) can force large individual terms. Our cost ignores their magnitudes entirely.

[Natarajan Ramamoorthy and Rashtchian, v1, Theorem 1, pp. 4–5](https://arxiv.org/pdf/1910.11921v1#page=4) identify rigidity of a binary query set with a threshold for systematic linear query time. Their model reads the original binary coordinates and gets redundancy bits as fixed binary linear functions. Here the positions are arbitrary real inequalities. There is neither a designated collection of original bits nor the stated field. Even the signed equations for the mixed differences would not establish those hypotheses. The [ITCS version](https://doi.org/10.4230/LIPIcs.ITCS.2020.35) is a publication locator, with the comparison made to v1.

I searched the program and semantic indexes for erasures, masks and linear data structures, and the offline academic graph for systematic linear data structures. The local graph was marked stale. The academic title scan found the preprint under its arXiv and S2AG records. The S2AG data gave 12 citations and zero references for arXiv:1910.11921 and did not resolve the ITCS DOI. The Crossref-to-arXiv lookup gave no links for the preprint. The snapshots include S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref-to-arXiv of July 2026 and arXiv 316 with changes through 29 December. Coverage and version correspondence are incomplete. Priority is open.

[Mask.lean](Mask.lean) checks the elementary mixed difference, the implication from independence and (5) for short vectors, and the cost given a factorization of the identity through the long vectors. At Lean 4.19.0 with trust zero these declarations report only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](masks.py) checks 14,832 minors and 312 mixed coordinates on two-bit blocks with two and three payloads, four selector signals and 255 restrictions on three bits. These tests do not use a real cofactor threshold. The lift deduction, open-set argument, restriction count and assembly are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design-02
python3 -B "$d/masks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mask.lean")
node graph/github_math.cjs "$d/masks.md"
```
