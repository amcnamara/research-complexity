# Independent proof by approximating the array coordinates

This proves the two assigned bounds in [outside-switches, statements 1 and 3](../outside-switches/statement.md). The proof first fixes one array in each class. A large number of possible bank vectors at any one of its tested cells would make a small lift display a perturbed correlation polytope of forbidden size.

## Notation and prices

Write $`D=2^L`$ for the bank alphabet size in this note, $`N=gr`$, $`P=Nt`$, and $`d=k_*+1=m(m+1)/2\le t`$. Use the least positive $m$ with $`(3/2)^m\gt b+1`$. Put

```math
 \delta=\frac{1}{4b^2m^4},\qquad \rho=\frac{\delta}{t^3},\qquad
 \epsilon_c=\frac{\rho}{128c^3PD}.
```

The target records the binary singles and all unordered distinct pair products. For any polytope use $`F_X(a)`$ for its whole maximizing face. The original identity is $`R=C_n+Q`$ with a lift of $R$ using $b$ inequalities. The crossing price with parameters $`x=(\beta,H)\in\mathbb R^{1+P}`$ gives the score

```math
 Z(x)=\sum_{j,i} y_{ji}\left(\frac{\beta}{D}d_i-\sum_\lambda H_{j\lambda i}S_\lambda\right).
```

Thus $`x_A=(D,A)`$ gives $`z_A`$. We write the same symbol for a price and its linear evaluation. Outside prices $w$ can include all outside pairs. In an allowed primary face for $`e=(j,\lambda)`$ and $`v=A_e`$, every target word has the designated tag, unit selector and banks $v$. In particular the coefficients on the whole free group $j$ are zero at $`w+z_A`$.

## 1. Two applications of one slack calculation

Consider a finite list with one price $`W_A=w_A+z_A`$ on a body $X$ with a lift of size $c$. Write $s$ for the vector of nonnegative inequality slacks and $p$ for the affine output of a feasible lifted point. There is a row $`f_A\ge0`$ with

```math
 f_A\cdot s=h_X(W_A)-W_A(p).
```

This follows by LP strong duality. The support value is finite and attained because the image is a polytope. Free equations cancel, and bounded fibers are unnecessary. Use the following data.

* **Loss.** Take the set of successful arrays in (i). For each choose one witnessing reset, set of $h$ cells and primaries. Use $`X=R`$, $`c=b`$, $`\alpha=1`$. The same reset applies to all chosen cells of that array. Each chosen loss is at most $`\epsilon_b`$ because they are nonnegative.
* **Outer approximation.** Suppose the strict conclusion in (ii) fails. Use all arrays, all $N$ cells, $`X=T`$, $`w_A=0`$, $`c=B`$, $`\alpha=\gamma=1/(ND^t)`$. Multiply the assumed excess bound at $`z_A/D`$ by $D$. At $`z_A`$ the excess is at most $`\gamma\epsilon_B`$.

In either case, for each chosen cell let $a$ be the associated primary, using $`a_{e,A_e}`$ in the second case, and put $`G=F_{F_Q(a)}(W_A)`$. For any $`q,q'\in G`$ there are two lifted points with

```math
 f_A\cdot s,\ f_A\cdot s'\le \alpha\epsilon_c,\qquad
 p-p'=
 \begin{cases}
 q-q' & (X=R),\\[0pt]
 \gamma\pi(q-q') & (X=T).
 \end{cases}                                                     \qquad (1)
```

For the first use a single global winner of $`C_n`$ at $`W_A`$ added to both endpoints. Each slack pairing is exactly that cell's negative loss. For the second, change only this one negative summand. Choose the same maximizing points on every other summand. Both averages with their prescribed translations maximize on $K$ and belong to $T$. Their slack pairings equal the excess. The anchors can be arbitrary fixed words.

## 2. Two subsets suffice to describe the class

Take the linear span of the triples $`(f_A,x_A,w_A)`$. Every triple $`(u,x,w)`$ in the span satisfies on any pair of lifted points

```math
 u\cdot(s-s')=-(w+Z(x))(p-p').                                  \qquad (2)
```

For the outer body all prices here are crossings. Let $V$ be the projection of this span to the row coordinate. Let $U$ consist of the $x$ occurring with zero row. Modulo $U$, the price parameters are linear functions of the row. Represent this map by $`F:V\to U^\perp`$ using orthogonal projection. In particular *every* parameter differing from $`F(u)`$ by an element of $U$ occurs with row $u$ and some outside price. This covers lower-dimensional images, with no independence assumption on the prices.

Fix one array and abbreviate $`f=f_A`$. First choose a basis of coordinate functionals on $V$ by maximizing absolute determinant after dividing each coordinate reading $i$ by $`f_i+\tau`$, $`\tau\gt0`$. Use a fixed ordering and retain one index set $J$ occurring along a sequence $`\tau\downarrow0`$. Let $`h_j`$ be the dual vectors for the **unscaled** readings in $J$. Single-row replacement in the determinant gives

```math
 |h_j(i)|(f_j+\tau)\le f_i+\tau,\qquad
 |f_j h_j(i)|\le f_i,\qquad f=\sum_{j\in J} f_j h_j .             \qquad (3)
```

This includes all zero slots. Now form $`v_j=f_j F(h_j)`$. For $`\eta=1/(8ct)`$ choose a subset $`I\subseteq J`$ maximizing

```math
 \frac{\sqrt{\det \big(\langle v_i,v_j\rangle\big)_{i,j\in I}}}{\eta^{|I|}},
```

with value one for the empty subset. The chosen vectors are independent. Appending an omitted vector multiplies volume by its distance from the selected span, so every omitted vector has distance at most $`\eta`$. Deleting a selected vector shows its distance from the span of its companions is at least $`\eta`$.

Use only $`(J,I)`$ as the label. The subspace

```math
 Y=U+\mathop{\mathrm{span}}\nolimits\{F(h_j):j\in I\}
```

is fixed throughout the class, since a selected vector has nonzero weight. For zero row rank take both sets empty. If there are no successful arrays in (i), its bound is immediate. By (3) and the omitted-vector bound each $`x_A`$ has distance at most $`c\eta=1/(8t)`$ from $Y$.

**Fix one representative array $A$ in the class.** For any other member $A'$ or the representative itself, project $`x_{A'}`$ onto $Y$ to get $`\widehat x=(\widehat\beta,\widehat H)`$. Expand its component perpendicular to $U$ using the selected vectors of the representative. Each coefficient has magnitude at most $`\|x_{A'}\|_2/\eta\le 2PD/\eta`$, by projecting orthogonally off the other selected vectors. Apply the same coefficients to $`f_j h_j`$. By (3) the resulting signed row $u$ satisfies

```math
 |u_i|\le (2cPD/\eta) f_i=16c^2tPD f_i .                          \qquad (4)
```

By definition of $U$ this yields a triple $`(u,\widehat x,\widehat w)`$ in the span. No uniform bound on $`\widehat w`$ is needed.

## 3. A crowded cell would expose a thin summand

Fix one of the representative's chosen cells $e$ and its $G$ from (1). For each class member use $`V_{A'}=-(\widehat w+Z(\widehat x))`$. Equations (1)–(4) and nonnegative slacks give, for all $`q,q'\in G`$,

```math
 \alpha\,|V_{A'}(q-q')|
 \le16c^2tPD\, f_A\cdot(s+s')
 \le 32c^2tPD\,\alpha\epsilon_c .
```

Here a crossing price on a full vector ignores the other coordinates. Since the weight is positive, the width on $G$ is at most $`\rho t/(4c)`$ even though the outside coefficients can be arbitrarily large.

On $`C_n`$ first maximize $a$, then $`W_A`$. Fix the outside word and all free bits outside group $j$ to their values at any surviving generator by a further unary exposure. All $t$ bits of group $j$ remain free. On these target words $`V_{A'}`$ is a constant plus a linear combination of the group bits with coefficients

```math
 H_{A'i}=\widehat H_{ei}-(\widehat\beta/D)A_{ei},\qquad
 |H_{A'i}-(A'_{ei}-A_{ei})|\le 1/(4t).
```

Indeed the two parameter errors are each at most $`1/(8t)`$ and $`0\le A_{ei}/D\lt1`$. The fixed outside word eliminates every variation from the outside part of the price. On the negative side all subsequent exposures only shrink $G$.

**Grid argument.** Suppose more than $`D^{d-1}`$ distinct vectors $`A'_e`$ occur. Retain one member per vector. Let $`M_k`$ be the largest absolute order-$k$ minor of $H$, with $`M_0=1`$. For each $`0\le k\lt d`$ fix a maximizing square. Two grid rows agree on its $k$ columns by pigeonhole and differ by an integer of magnitude at least one on another column.

Augment by this new column and either of the two rows. Subtract the resulting determinants. Expanding in the new row, the coefficient on the new column has magnitude at least $`1-1/(2t)`$. Its cofactor has magnitude $`M_k`$. The other $k$ coefficients have magnitude at most $`1/(2t)`$, and their cofactors are bounded by $`M_k`$. Consequently

```math
 2M_{k+1}\ge\left(1-\frac{k+1}{2t}\right)M_k\ge M_k/2 .
```

Repeated rows in an augmentation simply give zero determinant. Thus $`M_d\gt0`$, and a maximizing square has inverse entries bounded by $`M_{d-1}/M_d\le4`$. [Grid.lean](Grid.lean) proves this extraction with a general pair-error hypothesis.

**Expose the products.** Label the $d$ selected bits by $m$ single bits $`x_i`$ and their $`\binom m2`$ proposed product bits $`u_{ij}`$. Penalize each unselected group bit by its value and each proposed product by

```math
 x_i x_j-2 x_i u_{ij}-2 x_j u_{ij}+3u_{ij}.
```

This is linear on the supplied coordinates. At input weights zero, one, two the latter penalty is respectively $`3u_{ij}`$, $`u_{ij}`$, $`1-u_{ij}`$. Maximizing the negative total penalty keeps exactly the desired product words with all remaining group bits zero.

All exposures just used apply successively to $R$, since faces of Minkowski sums add at each step. They cost only equations in its lift. Read the $d$ selected prices $`V_{A'}`$ on that face, multiply by the inverse square, and subtract the target constants. The target becomes $`C_m`$. The other summand becomes a polytope $Y'$ whose every coordinate has width bounded by

```math
 4d\frac{\rho t}{4c}\le\frac{\rho t^2}{c}\le\delta .
```

Thus $`C_m+Y'`$ would have a lift of size $b$. This step uses $R$ also in case (ii), independently of how the prices were obtained from $T$.

## 4. Contradiction and count

For a nonempty row $`S\subseteq[m]`$ score the singles in $S$ with coefficient one and their internal pairs with coefficient minus two. The maximum on $`C_m`$ is one. Add a single fixed $`v\in Y'`$ to each binary column indexed by $`J\subseteq[m]`$. The slack matrix has a nonnegative factorization of width $b$ by LP duality, and entries

```math
 (1-|S\cap J|)^2+\alpha_S,\qquad 0\le\alpha_S\le m^2\delta .
```

The bound uses the sum of the absolute price coefficients. On a disjoint pair a term pays at least $`1/b`$. Two such pairs for the same term cannot have a singleton cross intersection. Their diagonal product equals the crossed product for that term, but

```math
 m^2\delta(m^2+1)\lt 1/b^2.
```

Each term therefore covers at most $`2^m`$ disjoint pairs by the valid-set bound in [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Here is a direct count. Represent a disjoint pair by a ternary word with symbols unused, left and right. Write $`S_0,S_1,S_2`$ for the respective sets of tails after removing the first symbol in a valid family. The last two sets are disjoint, since a common tail would produce a singleton cross. Both $`S_0\cup S_1`$ and $`S_0\cup S_2`$ remain valid. Their sizes sum to at least the original size, since the overlaps with $`S_0`$ are disjoint. In either union the removed symbol cannot contribute a left-right intersection. Induct from length zero. The empty left row adds at most $`2^m`$ pairs, implying $`3^m\le(b+1)2^m`$, a contradiction. [Rectangles.lean](Rectangles.lean) verifies the count and the threshold argument.

Thus on each cell tested by the representative at most $`D^{k_*}`$ different bank rows occur across the entire class. There are at most $`2^{2c}`$ labels, since each is two subsets of $c$ slots. For (i), a nonempty class has at most $`D^{hk_*+(N-h)t}`$ arrays. The representative supplies the $h$ constrained cells even if other members would have selected different ones. Divide by $`D^{Nt}`$ and sum the class bounds to obtain $`2^{2b-h(t-k_*)L}`$.

For (ii) all cells are tested. Covering all arrays would require $`D^{Nt}\le 2^{2B}D^{Nk_*}`$, contrary to $`2B\lt N(t-k_*)L`$. Hence at some normalized price the excess **strictly exceeds** $`\gamma\rho/(128B^3PD^2)`$. [Counting.lean](Counting.lean) checks both deductions and [Transport.lean](Transport.lean) checks the two-endpoint width and scaling estimates.
