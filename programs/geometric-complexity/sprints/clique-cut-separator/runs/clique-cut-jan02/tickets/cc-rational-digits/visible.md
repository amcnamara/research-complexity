# Reading the common assignments without resolving the layers

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Use [the overlapping boxes](merge.md#statement) at `acdf992fc15ef8e7292ef86ee54790400d1dc09b`. Consider an arbitrary number of layouts with **the same set of markers and same filler set** $F$. The labels outside those sets are literals. Neither set is supplied. Each layer can partition the literals into variables and polarities differently. The scales can be arbitrary positive reals under the radius bound in (1) there. Write $`\theta`$ for the scale of one layer.

## A diagonal that can be read

For a label in one layer let $s$ be the size of its own side of its variable and $t$ that of the opposite side. Assume some scalars $`\alpha,\beta,\gamma`$ satisfy
```math
       t^2=\alpha+\beta t+\gamma(t^2+2st)                         \qquad (1)
```
for every occurrence of every literal label apart from a common set of at most $e$ exceptions. There is a list of $`n^{O(1+e)}`$ attempts using only the word, including the exact signed components of the common assignments whenever they exist. If the assignments conflict the short list in [the merge proof](merge.md#one-list-for-the-corrections) already suffices. This construction has **no exponential dependence on the number of free bits**. It extracts a cube on which the [digit readout](carry.md) can run. It does not yet select arbitrary terms on that cube.

Here are three immediate cases of (1).

* Arbitrary balanced blocks with varying sizes $`s=t`$ use $`\gamma=1/3`$ alone.
* Arbitrary splits of a common total $`s+t=b`$ use $`(0,2b,-1)`$.
* If all opposite sizes belong to $`\{a,b\}`$ use $`(-ab,a+b,0)`$.

To generate the guesses, choose up to three independent rows of (1) from $`1\le s,t\le n`$. Solve on independent columns, zero on the rest. Include the zero rule. One choice works whenever the hypothesis holds, by taking a basis among the required rows. Cramer's rule bounds the absolute coefficients by $`n^8`$. The restriction has content even with no perturbation. The three balanced types $`(1,1),(2,2),(3,3)`$ force the first rule, which fails at $`(1,2)`$. Disjoint repetitions can preclude any bounded exception set. This describes a missing implication in this readout, without excluding recovery by another choice of matrix.

## Computing all but the exceptional diagonal

Guess the core as in [the merge list](merge.md#recovering-the-core-and-paying-for-the-lift), and two markers $`a,b`$. Write $`p=|F|`$, $`q=n-p`$, $`c_j=\binom p{r-j}`$ and $A$ for the number of markers. Temporarily use exact base entries $B$. Put $`B_0=B_{ab}=c_2\sum\theta`$. At the marker $a$, the excess $`U_i=B_{ai}-B_0`$ equals $`c_3\sum\theta t_i`$ on a literal and vanishes on the other markers. Thus the test $`2c_2 U_i\gt c_3 B_0`$ identifies the literals, even under the perturbation. The separation before testing is at least $Q$ in $`U_i`$ units between zero and the lowest possible literal value, and the ratio between $`c_2,c_3`$ in either order is at most $n$. Use the same linear formulas thereafter on the observed array.

For each layer let $T$ be the sum of $`st`$ over blocks, counting each variable once. Write $`V=\sum_i U_i/2=c_3\sum\theta T`$. For literal $i$, count tight patterns containing it by the number of nonfillers. The entries per layer, before core completion, are
```math
 L_2=A+t,\qquad L_3=t(q-2)-\binom t2+T-st,\qquad
 L_4=t(T-st)+(s-1)\binom t2 .
```
In a tight triple there is an opposite pair. When it contains $i$, correct the double count of two opposites. Otherwise use a different variable. A tight quadruple consists of two balanced pairs, in two variables or one. These counts also give the marker formula above. Compare the [single layout entries](../cc-rational-ordered/boxes.md#recovering-the-layout-and-the-pin) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`.

Write $`N_j=c_j\sum\theta L_j`$ for the completed counts. With $`h_i`$ the homogeneous singleton and $`R_i`$ the sum of pair entries from $i$ to other nonfillers, we have $`h_i=N_2+N_3+N_4`$ and $`R_i=N_2+2N_3+3N_4`$. Compute
```math
 \begin{aligned}
 N_2&=A B_0+(c_2/c_3)U_i, &N_3&=3h_i-2N_2-R_i, &N_4&=R_i+N_2-2h_i,\\[0pt]
 W_i&=(2q-3)U_i+2V-2N_3
      =c_3\sum\theta(t^2+2st).
 \end{aligned}
```
The diagonal we want before centering is
```math
 D_i=(c_2/c_3+q-1)U_i-c_3\sum\theta t^2+N_4 .
```
Use $`\alpha (c_3/c_2)B_0+\beta U_i+\gamma W_i`$ for the unknown second moment on good labels. Define the symmetric matrix $K$ on literals with diagonal $`D_i-2U_i`$ and off-diagonal $`B_{ij}-U_i-U_j`$. For the proof only, define the exceptional diagonal with its true second moment.

## Why the matrix exposes the components

Work on a single layer of unit weight. Use $`m_l=s_l t_l`$, $`P_l=T-m_l`$ on each block $l$. Distinct variables give $`B_{ij}=(t_i+t_j)c_3+t_i t_j c_4`$. Same-side distinct and opposite entries in a block of sizes $`s,t`$ are respectively
```math
 S=t c_3+\binom t2 c_4,\qquad O=c_2+(q-2)c_3+(T-s-t+1)c_4.
```
For $S$ add one or two opposite copies. For $O$ allow any third nonfiller, or a second balanced pair with $`(s-1)(t-1)+T-st`$ choices. Thus after subtracting the rank-one matrix $`c_4(t_i t_j)_{ij}`$ from $K$, different blocks do not interact. Within a block the off-diagonal on the side of size $s$ is $`-a_t`$, that on the other is $`-a_s`$, and the cross entry is $`b_l`$, where
```math
   a_t=t c_3+t(t+1)c_4/2,\qquad
   b_l=c_2+(q-2-s-t)c_3+(P_l-s-t+1)c_4 .
```
The diagonal on the side of size $s$ is $`(s-1)a_t+t b_l`$ by substitution. In particular the two opposite constant signs on this block, zero elsewhere, are killed by the whole matrix.

For real $x$ denote by $`E_s`$ the sum of squared deviations from the mean on the side of size $s$, similarly $`E_t`$ on the other side, and put $`v_l=t\sum_{\text{first}}x_i+s\sum_{\text{second}}x_i`$. Orthogonal decomposition into the side means and deviations gives
```math
 x^\top K x = c_4\left(\sum_l v_l\right)^2
 +\sum_l\left((s a_t+t b_l)E_s+(t a_s+s b_l)E_t+\frac{b_l}{m_l}v_l^2\right).
```
For $`s\ge2`$ the first coefficient equals
```math
 t\left(c_2+(q-2-t)c_3+
                 (P_l+(s-2)(t-1)/2)c_4\right)\ge t c_2.
```
For $`s=1`$ the deviation is zero. Apply the same reasoning to the other side.

The coefficient $`P_l-s-t+1`$ can be negative. Here the rank-one term is essential. Put $`\lambda_l=s+t-1\le m_l`$. At most one block can have $`P_l\lt\lambda_l`$, since then $`m_l\gt T/2`$. For this exception abbreviate $`m=m_l`$, $`P=P_l`$, $`v=v_l`$ and $`w=\sum_{j\ne l} v_j`$. Every other block has $`P_j-\lambda_j\ge m-P`$. When $`P\gt0`$,
```math
 (v+w)^2+\sum_{j\ne l}\frac{P_j-\lambda_j}{m_j}v_j^2
 \ \ge\ (v+w)^2+\frac{m-P}{P}w^2
 \ \ge\ \frac{m-P}{m}v^2 .
```
Use Cauchy–Schwarz and complete the square in $w$. The same last bound holds for $`P=0`$ with $`w=0`$. This covers the exceptional deficit since $`m\ge\lambda_l`$. The remaining $`c_3`$ coefficients of the mean terms are nonnegative since $`q\ge s+t+2`$.

Consequently
```math
   x^\top K x\ge c_2\sum_l(t E_s+s E_t+v_l^2/m_l)
        =c_2\sum_{ij\ \mathrm{opposite}}(x_i+x_j)^2 .                \qquad (2)
```
For the weighted sum of layers the right side dominates $Q$ times the sum on the union of the opposite links. The kernel consists exactly of the vectors satisfying $`x_i=-x_j`$ on every link. This last description for a known graph is classical, see [Cvetković, Rowlinson and Simić, Proposition 2.1 and Corollary 2.2](https://www.storre.stir.ac.uk/bitstream/1893/18460/1/Signless%20Laplacians%20Open%20Archive.pdf#page=4). Here the graph is hidden, and the count identities and (2) explain why the matrix from the words suffices.

## Recovery in the presence of error

Suppose the graph is consistent. Guess the exceptional set $X$ with $`|X|\le e`$ and its partition into signed components **restricted to this set**. There are at most $`n^{O(1+e)}`$ attempts, counting assignments to representatives and signs. Put $R$ equal to the other literals. Let $`K'`$ be the matrix computed from $Y$ on rows $R$ and all columns. On the correct guess
```math
             \|K'-K_{R,:}\|_{\rm op}\le n^{12}\eta .
```
Indeed the errors in $`B_0,U_i,V`$ are at most $`\eta,2\eta,n\eta`$, those in $`N_2,N_3,N_4`$ at most $`10n\eta`$ each, and that in $`W_i`$ at most $`30n\eta`$. Use the $`n^8`$ rule bound, the two binomial ratios at most $n$, and multiply the maximum entry bound by $n$.

Write $`L=K_{R,R}`$. Its kernel is spanned by the signed component indicators of components disjoint from $X$. Its nonzero eigenvalues are at least $`Q/n^2`$. To see this extend a vector by zero on $X$ and change signs on one side of each component. For a component meeting $X$ compare each entry to a fixed zero by a simple path. On another component compare to a root, bounding the sum of squared deviations from the mean by that from the root. Each squared difference is at most $n$ times the sum of squared link differences. Sum over at most $n$ vertices and use (2).

Try dyadic $`\kappa`$ with $`n^6/Q\le\kappa\le 2n^6/Q`$. The exact rational inverse
```math
        J=(I+\kappa K'_{:,R})^{-1}
```
has norm at most two. For $L$ instead of the observed block, the inverse differs from the kernel projector by at most $`n^{-4}`$ in operator norm. The perturbation in this inverse is at most $`2\kappa n^{12}\eta`$ by the resolvent identity. Thus entrywise error from the projector is below $`1/(4n)`$. Each component avoiding $X$ contributes a signed constant block of magnitude the reciprocal of its size. Read the nonzero entries with threshold $`1/(2n)`$ and their signs.

For each anchored component let $`z_X`$ be its guessed signed indicator, zero on the other anchors. The true extension $`z_R`$ is orthogonal to $`\ker L`$. Recover it by rounding
```math
                 -\kappa J K'_{:,X}z_X .
```
Indeed this equals $`z_R-Jz_R-\kappa J(K'-K_{R,:})z`$ using $`Kz=0`$. The two errors together have norm at most $`(n^{-4}+4\kappa n^{12}\eta)\sqrt n\lt1/4`$. This estimate is independent of the largest layer weight.

**Scale and bit cost.** Use the common denominator $D$ of the visible rational matrix on the given guess, obtained for instance by multiplying the individual denominators. Its bit length is polynomial in $`n,w`$ by the formulas. Since $`Q\le m(B)\le d2^w+n^2\eta`$, the guesses cover $`1/D\le Q\le 2d2^w`$ using only polynomially many exponents. Include an exact linear algebra branch for $`Q\lt1/D`$. In this case all true signed component vectors are killed exactly in the visible rows, since the residual is smaller than $`1/D`$ in each coordinate and is an integer multiple of $`1/D`$. On the orthogonal complement of $`\ker L`$ the perturbation is below the gap. Therefore the observed principal block has the exact same kernel. Form its orthogonal projector from any rational column basis $Z$ as $`Z(Z^\top Z)^{-1} Z^\top`$ (zero for an empty basis). Extend the anchored components by solving the visible rows with the prescribed entries, requiring orthogonality to that kernel. This also works when $R$ is empty.

Exact elimination for these fixed matrices, comparisons and rounding take polynomial bit work by the minor bound after clearing denominators. Invalid attempts, including a singular proposed inverse or inconsistent component format, can return a fixed default. A circuit unrolls the bounded loops with conditional selection. No approximate sign test is applied to $f$. For each surviving cube its mixed entries are the exact sums
```math
            M_{ab}=\sum_{i\in C_a,\ j\in C_b}\epsilon_i\epsilon_j Y_{ij}
                       \qquad(a\ne b),
```
with the cut-bit slopes $`\epsilon`$ of the recovered components. Obtain the constant and linear terms by the homogeneous formula at zero and singleton assignments, clearing $`r(r-1)`$ if needed. The bit length is $`w+O(\log n)`$. Any visible proposed term can now use the first label of the appropriate sign in each selected component. Charge all attempts including every extra term to [the physical lift](merge.md#recovering-the-core-and-paying-for-the-lift). Wrong attempts can only add legal masks.

## Checks and limits

Run `python3 -B visible.py`. [The exact checks](visible.py) compare the count formulas against [enumeration](../cc-rational-ordered/boxes.py) at the box pin on 70 two-block layouts. They check by rational squares the kernel dimension and domination in (2), including a negative block coefficient. Seven perturbed tests at $`r=17`$ use adjacent scales, with changed sizes, anchors and arbitrary errors on all fields after subtraction. The tests exercise successful guesses. Availability of a successful guess, the very small scale branch, perturbation analysis and all prices are manual. [Visible.lean](Visible.lean) verifies the diagonal, count identities, deviation coefficient and exceptional square inequality at trust zero using only `propext`, `Classical.choice` and `Quot.sound`.

The argument for (2) holds for arbitrary multiplicities. The missing observation is the diagonal when (1) fails widely. Even complete knowledge of the cube leaves selection of the terms in its positive representation. These are distinct issues.
