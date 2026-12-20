# Hidden sums, explicit squares and the cost of linear compression

**COINS · j20-coins-inception · 20 December 2026.** This tests the comparison after (6) in [Loconte, Mengel and Vergari v3, Section 5](https://arxiv.org/pdf/2408.11778v3#page=6). The unrestricted polynomial reverse direction remains open.

| Conversion or restriction | Result |
| --- | --- |
| Compatible monotone multiplier times an explicit compatible sum of squares to Inception | Polynomial and exact. This direction was already claimed. Below we count the gates for the full product model. |
| Inception with $d$ Boolean observations and size $S$ to explicit compatible squares | Exact size $`(S+2)^{O(1)}2^{O(\sqrt{d\log(S+2)})}`$. In particular this is subexponential in $d$ for polynomial-size sources. |
| Same reverse direction, allowing relative error $`\eta`$ | Polynomial in $S$, $d$ and $`1/\eta`$, simultaneously on all entries and preserving zeros. This is a consequence of existing tree embeddings. |
| Exact linear compression of the given hidden amplitudes, even with an optimized monotone multiplier | Exponential cost for a single linear map. The obstruction extends to a menu with an adaptive choice represented by separate structured circuits. A change of amplitudes outside this model can make the answer cheap. |

## Two scores and the size convention

On a finite observation word $x$, write the product model ($`\mu\mathrm{SOCS}`$) and the Inception model respectively as

```math
H(x)=M(x)\sum_{j=1}^r c_j(x)^2,\qquad G(x)=\sum_u |A(x,u)|^2,\qquad A(x,u)=\sum_w C(x,u,w).\qquad (1)
```

Use [Loconte et al., Definitions 1–5](https://arxiv.org/pdf/2408.11778v3#page=4) and [Wang and Van den Broeck v2, Definition 5 and Theorem 3](https://arxiv.org/pdf/2408.00876v2#page=4). The circuits have smooth sums of equal scopes and decomposable products of disjoint scopes. Products of the same scope share a split, giving a binary variable tree for singleton inputs. The monotone $M$ and the signed real $`c_j`$ use a common tree. The augmented $C$ uses its own tree, with complex parameters allowed. The sum over $w$ is inside the modulus and the sum over $u$ outside it. This distinction is essential. An empty latent list has one assignment.

Charge every edge of the circuit, including auxiliary gates, selector inputs and the explicit list of compiled squares when required. We work over reals in the circuit size model. The constructions use singleton Boolean inputs. For finite explicit leaf tables charge also their entries. A subset-scope table in Wang's broader Definition 1 can then be expanded in assignment indicators, choosing the existing common splits wherever they occur. Indeed, starting at the root scope, sums keep the scope and every nontrivial product at that scope uses the same split. Complete missing splits arbitrarily and expand any earlier terminating leaf down that tree. This only costs polynomial overhead in charged table size and number of bits. Free unbounded joint lookup leaves would change the comparison. Categorical auxiliary labels of polynomial alphabet can use indicator inputs or binary codes with the unused values set to zero. Consistently refine higher fan-in products. For size estimates $S$ can include this polynomial preprocessing. We exclude identically zero scores when normalizing. Positive global rescaling converts between proportional scores and equal laws.

## The prior forward direction with gate accounting

[Wang and Van den Broeck, Appendix A.1 (6)–(9)](https://arxiv.org/pdf/2408.00876v2#page=11) already place both classes on the left inside Inception. Their (8) displays a single squared factor. Their (7) supplies the selector for an explicit list. Here is how to combine the two operations for the full Definition 5 while preserving shared splits.

For the monotone circuit use one state per reachable gate at each tree node. An internal state expands nonnegatively as a sum over pairs of child states with coefficients $`B_v(i,j,k)`$. Follow same-scope sums to the first products and add all their coefficients on each pair. A leaf state stores a nonnegative table on one observed bit. Fix the root state to the output. If the source has $S$ edges, all state sets have size at most $`S+1`$.

Put one private label for the state at every nonroot node in $u$. For any fixed tuple the lifted amplitude $`L(x,u)`$ is the product of the square roots of the selected local coefficients and leaf entries. Then $`\sum_u L(x,u)^2=M(x)`$. This uses no square root of a general overlapping sum. To realize it recursively, a gate for state $i$ at $v$ sums over pairs of child states with weights $`\sqrt{B_v(i,j,k)}`$ and multiplies the result by the indicator of its own state label when present. Use a common tree obtained by adjoining that label above the old subtree, below the next parent. The construction has $`O(d(S+1)^3)`$ edges with categorical labels. Each assignment selects one state at every node.

Extend every $`c_j`$ by constant ones on the new labels, at exactly the same splits. Take the compatible product with $L$, then add an outer root selector $j$ by summing the products with disjoint selector indicators. This implements the augmented amplitude $`L(x,u)c_j(x)`$ with no $w$ needed. The extra outer sum in (1) gives $H$. Each extended circuit costs at most $`O((d+1)(S+1)^2)`$ even by inserting separate padding at each old gate. Multiplication uses at most a constant times the product of the two sizes and there are at most $`S+1`$ selector terms. Indicator expansions of constant ones and binary labels also have polynomial cost. This is a size clarification of a prior inclusion.

## Exact reverse conversion by preserving local inner products

Marginalize $w$ first by summing its singleton tables and using smoothness and decomposability. For complex amplitudes take real and imaginary parts with two gates per old output and a constant number of products per multiplication. One more outer bit selects the part. We can therefore assume a real amplitude $A$. Write it as a tree of local tensors with bond dimensions at most $`S+1`$, just as above but with signed coefficients.

Fix $`1\le k\le d`$. Give observed leaves weight one and hidden leaves weight zero. Going bottom up, cut above each nonroot node whose remaining subtree has weight at least $k$. There are at most $`d/k`$ cuts. Each component has at most $`2k`$ visible leaves and may have arbitrarily many hidden leaves. Set $P$ to the product of dimensions on the cut edges. For each component $B$ let $i_B$ denote the tuple of states on **all** incident cut edges and $`D_B`$ its alphabet size. Thus

```math
P\le(S+1)^{d/k},\qquad \prod_B D_B=P^2 .
```

The amplitude is a sum over consistent bond assignments $i$ of products of local functions $`a_B(x_B,u_B,i_B)`$. For each visible assignment in each component take the Gram matrix

```math
K_B(x_B)_{j\ell}=\sum_{u_B}a_B(x_B,u_B,j)a_B(x_B,u_B,\ell) =\sum_{s_B=1}^{D_B} b_B(x_B,s_B,j)b_B(x_B,s_B,\ell).\qquad (2)
```

The last equality is a real PSD factorization allowing zero padding. Its table can be constructed without enumerating all hidden assignments. For two fixed incident tuples contract two copies of the local tree, sharing each hidden input and summing over it at the leaf, with paired internal bonds. This costs polynomially many operations in $S$ per entry. A square root or a Gram decomposition at each visible assignment costs polynomially many real arithmetic and square-root operations in $`D_B`$. Singular matrices cause no problem. A zero diagonal has a zero row and column, which can be discarded before a positive pivot.

For one tuple $s$ of all local root labels define

```math
h_s(x)=\sum_i\prod_B b_B(x_B,s_B,i_B).
```

Then the score is exactly

```math
\sum_s h_s(x)^2=\sum_{i,i'}\prod_B K_B(x_B)_{i_B,i'_B}=G(x).\qquad (3)
```

In particular the bond sum remains **inside** each square. Treating separate bond values as separate squares would discard the terms for unequal bond assignments. This is the difference from exposing a nonnegative mixture in the [monotone construction](j20-coins-monotone.md).

Choose a single tree joining the nonempty visible component scopes, with an arbitrary fixed binary subtree on each. Empty visible components contribute scalars. For fixed $s$ and $i$, compile each signed local table by an assignment sum on that subtree and multiply over the common tree. This costs $`O((d+1)2^{2k})`$ edges in all. Sum the $P$ terms, then square by the compatible product algorithm. There are at most $`P^2`$ distinct $s$ tuples. Zero products can always be padded on full scope. A safe total size, including the constant monotone factor one, is

```math
O\left((d+1)^2 P^4 2^{4k}\right).\qquad (4)
```

For $`\log_2(S+2)\le d`$ take $`k=\lceil\sqrt{d\log_2(S+2)}\rceil`$. Otherwise use a single assignment table of pointwise square roots. This proves the upper bound. It is polynomial, for example, if a decomposition has $`O(\log S)`$ visible bits per component and polynomial $P$. Wang's Theorem 3 by itself gives an ordinary structured circuit, without the explicit square decomposition in (3).

## Relative accuracy is a different problem

View $`A(x,\cdot)`$ as a vector in the product of the hidden spaces. A single structured linear map can simultaneously preserve its squared norm at every visible word to relative error $`\eta\in(0,1)`$ with polynomial dimension. Use [Ma and Solomonik v1, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/2205.13163v1#page=4), the Gaussian tree embedding result. For a tree with $N$ embedding nodes, output and internal dimensions of order $`N\log(1/\delta)/\varepsilon^2`$ suffice to preserve the norm of a fixed input with failure probability at most $`\delta`$. Give observed leaves a dummy dimension one. Align the embedding with the augmented tree, with a local Gaussian map at each leaf and an internal map from two child indices to one parent index. This is the bottom-up linearization in their corollary. Take $`\varepsilon=\eta/3`$ and $`\delta=2^{-d-1}`$. The union bound and squaring give the asserted simultaneous relative error. Zero vectors stay zero. If normalizing the resulting scores, the probability ratios on support lie between $`(1-\eta)/(1+\eta)`$ and $`(1+\eta)/(1-\eta)`$.

Contract the map with $A$ at each hidden leaf and pair the two bond indices at every internal edge. The bond dimensions and local tensor sizes are polynomial in $S$, $d$ and $`1/\eta`$. Drop empty visible scopes as constants, absorb unary maps, and compile each output coordinate as an amplitude on the same visible tree. This gives a polynomial explicit list of compatible squares. Randomness is used to show existence of fixed parameters. No runtime sampling or free latent summation remains. The next test shows the cost of asking for equality from this operation.

## An exponential obstruction for exact linear compression

Fix an integer $`n\ge4`$. We give one polynomial-size, real, nonnegative augmented amplitude with $`2^n`$ joint hidden assignments. Consider the following attempted compression.

* Provide $`1\le r\le 2^n`$ fixed real linear maps $`R_j`$ on the hidden vector. Their descriptions are free for the lower bound.
* At each visible word choose one map, with a Boolean indicator $`I_j`$ for each choice. Exactly one indicator is one. Use any smooth structured circuits of at most $B$ edges each for the indicators. They need not share trees.
* Allow a separate monotone structured multiplier $M$ with $L$ edges and **any** tree. Ask for exact equality

```math
G(x)=M(x)\sum_{j=1}^r I_j(x)\|R_j A(x,\cdot)\|^2 .\qquad (5)
```

A fixed linear compression is the case $`r=1`$. A positive global normalization can be absorbed in $M$. Complex outputs of linear maps on real input vectors may be split into real and imaginary coordinates. Rank below refers to the resulting real map.

**Bound.** Either a map has rank $`2^n`$, or

```math
(L+1)(B+1)\ \ge\ \frac{2^{2n}}{2r} .\qquad (6)
```

The word length is $`O(n\log(nr))`$ for $`r\ge2`$ and just $`32n`$ when $`r=1`$. A fixed compression thus requires exponentially many rows or an exponentially large multiplier in the visible bit length. This bound even permits a signed structured $M$. It assumes the linear maps act on the **given** vector of hidden amplitudes. It is not a lower bound on a circuit free to replace that vector.

### A visible family that tests quadratic forms

Let $`p(a)=\bigotimes_{i=1}^n (1,a_i)`$ for $`a\in\mathbb R^n`$, with coordinates indexed by the hidden bits $`u\in\{0,1\}^n`$. For $`z=(a,b)`$ put $`f(z)=p(a)+p(b)`$. Use two independent settings $`z,w`$ (here $w$ denotes a visible setting, with no inner latent variables in this example). Each scalar coordinate ranges over the integers from zero to $`2^k-1`$, represented by $k$ bits. Set $`k=2`$ for one map and $`k=\lceil\log_2(16nr)\rceil`$ otherwise. An additional $`24n`$ visible bits $y$ specify a scalar

```math
T=1+\sum_{\ell=1}^{24n}\gamma_\ell y_\ell,\qquad A(z,w,y,\cdot)=f(z)+T f(w).\qquad (7)
```

Use positive real $`\gamma_\ell`$ algebraically independent over the rationals, fixed before the competitor. Such a finite set exists by choosing each outside the countable algebraic closure of the preceding field. This is a real-weight example without a bit-precision assertion.

The amplitude has a small monotone circuit. For each position group its hidden bit with the four corresponding visible scalar fields in a common subtree. A factor in a product vector is one when the hidden bit is zero and the selected scalar when it is one. Compute the scalar by a weighted sum of its binary digits padded by constant ones. Pad all unused fields likewise. Join the position trees, adjoin the marker bits as a separate subtree, and use the same splits in the four summands of (7). This needs only polynomially many edges and has strictly positive score because the all-zero hidden coordinate is positive.

### Choosing the settings even after seeing the maps

For a real symmetric matrix $D$, if $`f(z)^\top Df(z)=0`$ identically, first take $`b=a`$ and then polarize to obtain $`p(a)^\top D p(b)=0`$ for all $a,b$. The vectors with binary $a$ span, since $`(1,0),(1,1)`$ span in each coordinate. Hence $`D=0`$.

Suppose no map has full rank. A zero map cannot be chosen at any input by positivity and can be ignored. Write $`D_j=R_j^\top R_j`$. For each remaining map the two polynomials

```math
U_j(w)= f(w)^\top D_j f(w),\qquad V_j(z,w)= U_j(w)\|f(z)\|^2-U_j(z)\|f(w)\|^2
```

are nonzero polynomials. Otherwise the preceding test would give a zero map or $`D_j`$ a nonzero scalar multiple of the identity. For multiple maps their joint product over $j$ has total degree at most $`6nr`$. It cannot vanish on the whole product grid of side $`2^k`$ by iterated univariate interpolation. Fix settings with all these polynomials nonzero. For a single map take a grid point where $`V_1`$ is nonzero, possible by degree at most two **per coordinate**. Exchange the two settings if needed so $`U_1(w)\ne0`$.

At these settings, on every entry where label $j$ is used, the multiplier must be

```math
M=\frac{m(T)}{s_j(T)},\qquad m(T)=\|f(z)+T f(w)\|^2,\qquad s_j(T)=\|R_j(f(z)+T f(w))\|^2 .\qquad (8)
```

Both quadratics have positive leading coefficient and their ratios at zero and at infinity cannot agree, by $`V_j\ne0`$ (a zero constant denominator is allowed). Thus (8) is a nonconstant rational function bounded at infinity. It must have a finite complex pole after cancellation. The denominator is nonzero on the selected entries. No condition is needed at the unselected entries.

### Independent trees and a dense submatrix

Fix a label $j$ used on at least a $`1/r`$ fraction of marker words at the chosen settings. The matrix of $`MI_j`$ will be studied using one balanced marker cut from each of its two factors. Give only marker leaves weight one. Descend while a child has weight above $`16n`$ and finally take the heavier child. Both cut sides have at least $`8n`$ markers. Pad any absent variables as constant leaves, which costs polynomially many gates, or place them in an extended tree without changing the rank bound. In the latter case each new cut just restricts to an old cut or separates only dummy variables. Across the chosen cut of each circuit the ordinary matrix rank is at most its edge count plus one. Stop expansion at the subtree scope, grouping by its gates as in the [common-cut argument](j20-coins-socs.md#what-compatibility-buys).

In the two-by-two array of cut intersections there is a pair of opposite corners each of size at least $`4n`$. Otherwise two smaller corners share a row or column, contradicting its total. Use the first corner for row bits and the opposite corner for column bits. After all other bits are fixed, each factor has the stated rank bound in this matrix orientation, possibly transposed. Multiplying separated sums entrywise proves that the matrix of $`MI_j`$ has rank at most $`(L+1)(B+1)`$.

Let $F$ be the field generated over the rationals by the coefficients of $m$ and $`s_j`$. Its transcendence degree is at most six, even when the competitor used the original marker weights. Among the weights in the two corners all but at most six can be chosen jointly algebraically independent over $F$. Indeed the transcendence degree of their union with $F$ is at least the number of weights, by their original independence. Retain $`2n`$ such row weights and $`2n`$ column weights, writing $E$ for the field obtained from $F$ by adjoining these $`4n`$ weights.

One must choose the fixed bits carefully. For the remaining $`20n`$ bits the offset $`\beta=1+\sum_{\ell\ \mathrm{fixed}}\gamma_\ell y_\ell`$ is algebraic over $E$ at at most $`2^6`$ settings. To see this, the rational span of those binary settings has dimension at most six. If it had dimension seven, the seven independent linear forms in the remaining weights would be algebraically independent over the field of the retained weights over the rationals. Extend their coefficient rows to an invertible rational matrix to see this. Together with the retained weights they would have transcendence degree $`4n+7`$, whereas the algebraic closure of $E$ has degree of transcendence at most $`4n+6`$. A rational subspace of dimension six or less meets the Boolean cube in at most $`2^6`$ points by projection onto pivot coordinates.

These exceptional settings cost less than $`1/(2r)`$ in total fraction. Choose a nonexceptional setting of the fixed bits leaving density at least $`1/(2r)`$ for $`I_j`$. Now the offset and all retained weights are jointly algebraically independent over $F$. This avoids assuming independence after an arbitrary conditioning on the other weights.

### The pole minor

Index rows and columns by binary words of length $`2n`$. Average the number of selected cells on the matchings $`x\mapsto x\oplus e`$ over shifts $e$. Some shift has at least $`2^{2n}/(2r)`$ selected cells. Keep the square submatrix with these row words and their matched columns in matching order. Its diagonal masks are one.

Its determinant is a rational expression over $F$ in the offset and the retained weights. Use the fixed numerical mask values as zero or one. Masked-out entries are identically zero, all others use (8). We show this expression is nonzero by a **formal specialization**, leaving the mask and the two quadratics fixed. Take row weights $`a_i=2^i`$ and column weights $`-(-1)^{e_i}a_i`$. Adjust the free offset so the marker at matched entries is $`\alpha+\tau`$, where $`\alpha`$ is a finite pole and $`\tau`$ an indeterminate. The entry in row $x$ and column matched to row $`x'`$ then sees

```math
T=\alpha+\tau+\sum_i a_i(x_i-x'_i).
```

For unequal words the last sum is nonzero. Use a common positive rescaling of the $`a_i`$ if needed to avoid the finitely many differences of poles. Thus all off-diagonal entries are regular at $`\tau=0`$ and all diagonal entries have the same pole with nonzero leading coefficient. Multiplying the matrix by the corresponding power of $`\tau`$ and evaluating at zero leaves a nonzero scalar identity. The determinant cannot have been the zero rational function. Independence over $F$ makes it nonzero at the original parameters. This proves (6).

### A single map already fails with integer weights

For $`r=1`$ one may instead take $`\gamma_\ell=2^{\ell-1}`$ in (7). Only the multiplier cut is needed. Each side has at least $`8n`$ marker bits, so its subset sums yield at least $`2^{8n}`$ distinct values. At the settings giving (8), each column as a function of the row sum is a translate of the same rational function, and has no pole on the input grid. Two such translates can share a pole only if the difference of their shifts is a difference of two poles. There are at most two distinct finite poles, hence at most two other columns to avoid for each choice. Greedily retain $`2^{8n-2}`$ columns with disjoint pole sets. If a linear combination vanishes on all rows, its numerator after clearing denominators has degree at most $`2\cdot 2^{8n-2}`$, less than the number of row values. It must vanish identically. Each translate has a pole unique to it among the retained columns, forcing its coefficient to vanish. Therefore $`L+1\ge2^{8n-2}`$ whenever the single map has rank less than $`2^n`$. This version has only $`32n`$ observed bits and polynomial bit length in the source.

### Why this is a restriction on the conversion

The very same law has an inexpensive monotone redesign. Expand the norm square in (7) into sixteen products of the coefficients $`1,1,T,T`$ and terms

```math
p(a)^\top p(b)=\prod_i(1+a_i b_i).
```

For repeated scalar factors, their squares are nonnegative polynomials in the binary digits after Boolean reduction. This also handles $`T^2`$. Use the same grouped tree and pad unused digits. Thus one can take $`M=G`$ and the constant square one. No single linear functional on the original hidden vectors needs to produce that constant. This explicitly falsifies a transfer from the obstruction to an unrestricted class separation.

## Decision, sources and reproducibility

* The general reverse question asks for **one** small monotone multiplier times polynomially many compatible squares, allowing complete redesign of the amplitudes. Equation (3) preserves all local Gram matrices but can pay the product of their ranks. The relative-error argument can mix hidden coordinates before testing norms. The obstruction (6) shows why the latter operation cannot simply be made exact, even with adaptive selectors and an independent structured multiplier. A possible reopening condition is an exact way to change the Gram factors while keeping their global contraction and paying only polynomially many labels. A separation would have to control those changes too.
* The [TIMING comparison at `911523d72`](j20-timing-inception-status.md) checked the explicit open sentences in the cited versions and found no direct previous resolution. I checked the repository archive, the model texts, tensor sketches and the earlier [monotone separator bound](j20-coins-monotone.md). The forward accounting and relative approximation are applications of prior work. The hidden Gram construction and the exact restricted obstruction are derivations here. Literature priority and independent verification of these proofs remain open.
* [Python](j20-coins-inception.py) checks all 16 selector words in a small forward construction, 6,561 signed block replacements including 2,304 failures of an incoherent summation, four spans of quadratic measurements, 6,561 examples of the monotone redesign, and leading pole matrices for all 65,535 nonempty masks of size four by four. It does not test transcendence numerically. [Lean](j20-coins-inception.lean) checks replacement of a real Gram block inside any fixed environment, the two-cut count and the polarization step. At trust zero the axioms reported are `propext`, `Classical.choice` and `Quot.sound`. Circuit compilation, embedding application, interpolation, field and pole arguments remain human proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-inception.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-inception.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-inception.md
node --test graph/test_markdown_math.cjs
```
