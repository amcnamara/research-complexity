# When lengths determine the output inner products

SQUARE · [Boolean transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

There is a sharp tradeoff between the directions in which a whole cut passes and the freedom to change the output. It applies to any vector on a positive product law over bits. A separate selector example has unbounded output dimension, forces every exact readout to be an isometry, passes every singleton and many larger cuts, and still prevents real composition on three planes.

## Hypotheses and bound

Work with [the linear output test](kernels.md#order-of-operations) and actual word amplitudes $z$. Let $`f=\prod_i f_i(x_i)\gt0`$ be their squared length. Write $`a(x)=z(x)/\sqrt{f(x)}`$ and let $V$ be their real span, of dimension $r$. The vector is **rigid** here if every real linear output map preserving the length at each word is isometric on $V$. No length condition on any other input is imposed on such a map.

For a row block $A$, the whole span passes the exterior length equations exactly when

```math
 \langle a(u,d),a(v,d)\rangle
 \quad\text{is independent of the exterior word } d
 \quad\text{for all words } u,v \text{ on } A .
 \qquad (1)
```

Indeed rescale the rows by the reciprocal local square roots and factor out the exterior square root. Equality of the quadratic forms on all row combinations is equivalent by polarization to equality of these Gram entries. This is a condition on the initial data. Synthetic composition after the map is still tested **without** mixed observed inputs.

Call bit $i$ good if (1) holds for both $`\{i\}`$ and its complement. Let $b$ count the other bits. If the vector is rigid, then

```math
 r\le 2^{b+1},\qquad
 \prod_{j=1}^s q_j \le 2^{s+b}
 \quad\text{on any }s\text{ disjoint tested blocks of good bits}.
 \qquad (2)
```

The second inequality concerns simultaneous norm composition and even [its independent polarized restrictions](kernels.md#a-vanishing-criterion-for-simultaneous-substitutions) after any allowed readout. Blocks touching the other bits can take arbitrary paired substitutions with nonzero pairing. At most $b$ blocks touch such bits. The first inequality is sharp at every $b$.

In particular if the output span of a given solution exceeds the first bound, a **single** exact linear readout can lower its dimension. The new solution may lose (1). The theorem does not iterate that operation under a fixed cut guarantee.

## Rigidity and the two sides of a cut

Rigidity is equivalent to the condition that the only real symmetric operator $D$ on $V$ with $`\langle a(x),D a(x)\rangle=0`$ for all words is zero. One direction uses $`D=M^\top M-I`$ restricted as a form to $V$. For the other, if there is a nonzero $D$, change sign if needed to make its largest eigenvalue $`\lambda`$ positive. Then $`I-D/\lambda`$ is positive semidefinite, singular, and has value one at all observations. Factor it as the Gram of a map with fewer than $r$ outputs, extending the map linearly off the observed span. The [same readout and square costs](kernels.md#order-of-operations) apply. Thus rigidity is equivalent to **no exact linear compression of that span**. This is the projector span condition for extremality in the full real correlation elliptope, [Li and Tam, Theorem 1](https://people.wm.edu/~cklixx/corr.pdf#page=2). It includes perturbations that break (1).

For each good bit $i$, equality (1) on the **complement** gives an orthogonal operator $`R_i`$ sending $`a(0,d)`$ to $`a(1,d)`$ for all assignments $d$ to the other bits. Indeed the assignment preserves the Gram of the two lists, so is a well-defined isometry of their spans. Complete orthonormal bases to extend it. The **singleton** equation says the inner product of these two vectors is a constant $`c_i`$. Hence the quadratic form of

```math
 D_i=\tfrac12(R_i+R_i^\top)-c_i I
```

vanishes on all words with bit zero. It vanishes on the other words too, since $`R_i^\top D_i R_i=D_i`$. Rigidity now gives

```math
 R_i^2=2c_iR_i-I .
 \qquad (3)
```

For two good bits write $`U=R_i`$ and $`W=R_j`$. At the double-zero corner $v$ of every such face of the cube we have $`UWv=WUv`$, since both reach the same observed corner. This equality propagates to $`Uv`$ by

```math
 UWUv=U^2Wv=2c_i UWv-Wv=WU^2v .
```

Exchange the roles to propagate to $`Wv`$, and apply the first step again at $`Wv`$. All corners have now been covered. The words span $V$, so the operators commute on $V$.

## Counting planes and charging composition

Simultaneously diagonalize the commuting orthogonal operators over the complex numbers. One can diagonalize successively on the common eigenspaces since each is preserved by the remaining operators and their inverses. Combining conjugate eigenvectors and using real bases for real joint eigenvalues gives an orthogonal splitting into lines and real planes. On a plane all actions are rotations, identified with multiplication by complex numbers of modulus one. On a line they are signs.

Let there be $L$ summands. For each assignment $y$ of the $b$ remaining bits take the word with all good bits zero as a seed. All other words with this $y$ are obtained by applying the corresponding good-bit operators to that seed. Thus the squared length of the projection onto a summand is constant for each seed and its orbit. If $`L\gt 2^b`$, some nonzero linear combination of these projectors has quadratic form zero on every seed and hence every word. The projectors are linearly independent, contradicting rigidity. This proves $`r\le 2L\le2^{b+1}`$.

Now write the actual word amplitude in each plane as the seed coordinate times the individual rotation factors and the original positive square roots. Group the good-bit factors in each tested block. Arbitrary real multilinear substitutions still give a product of one complex linear form in real variables per block with a complex coefficient depending on the remaining inputs. Its squared modulus is the product of the squared moduli. The same holds on a line with real factors. Orthogonality adds these squared lengths across the $L$ summands with **no cross terms**, also after the common isometry. Polarize this polynomial identity over the reals before complexifying. Each local factor becomes a bilinear form of rank at most two, even after independent left and right maps. Pair and fix the remaining slots. The resulting matrix across left versus right has rank at most $`L2^s`$, whereas the required product of pairings has rank $`\prod_j q_j`$. This proves (2). The argument also allows pins after the map.

When all bits are good one gets either a product of signs or one complex product, times the positive square roots and a constant unit factor. In the plane case any partition with two noncollinear factor values in each block attains simultaneous dimension two by complex multiplication. The same row normalization as in [the tilted example](kernels.md#two-directions-attainable-three-impossible) applies. Complement equations for all bits by themselves imply every equation (1), by changing the common exterior one bit at a time. In this case the normalized Gram depends only on the coordinatewise integer differences of words. For comparison, [Yang, Xie and Stoica](https://arxiv.org/abs/1505.02510v3) prove a Vandermonde decomposition in the multilevel Toeplitz setting for rank strictly below every side length. Here the side lengths are two. We require extremality among **all** real correlation matrices and obtain the bound even with exceptional bits.

## Equality in the dimension bound

Fix $`L=2^b`$. Use $b$ seed bits indexing $`y\in\{1,\ldots,L\}`$ and two controls for each column of an $`L\times L`$ Sylvester sign matrix $H$ with $`HH^\top=LI`$. Let $`t_j`$ be the sum of the two bits in column $j$, and put $`\zeta=\exp(2\pi\mathrm i/3)`$. Take the $L$ complex coordinates of the normalized output to be

```math
 a_\ell(y,t)=
 \frac{1+\mathbf 1_{\ell=y}}{\sqrt{L+3}}\,
 \zeta^{\sum_j H_{\ell j}t_j}.
 \qquad (4)
```

Use real and imaginary parts and multiply by $`2^{|x|}`$ for the full bit word $x$, giving the linear-size monotone product source $`4^{|x|}`$. A control acts by common rotations, so its complement passes. Its singleton inner product is $`-1/2`$. A seed bit also passes the singleton test since two different seeds at the same phases have inner product $`(L+2)/(L+3)`$. For fixed seed all phase tuples are available since $H$ is invertible modulo three. Changing one seed bit changes the complement Gram. Indeed take the pair of control assignments whose phases are all one and all one except for a factor $`\zeta`$ in the old seed plane. The change in the weight of that plane changes this inner product. Exactly $b$ bits therefore fail the two-sided test.

To prove rigidity, let a symmetric quadratic form vanish on (4). On each plane write the form as a scalar multiple of squared modulus plus the real part of a complex multiple of the coordinate squared. Cross terms between planes are real parts of multiples of the product and the product with one conjugation. On the full phase grid the nonconstant characters here have frequencies $`\pm 2e_\ell`$ and $`\pm e_\ell\pm e_k`$ for $`\ell\lt k`$, all distinct modulo three. Since all seed weights are positive, orthogonality kills every nonscalar coefficient. The constant equations on the remaining plane scalars have matrix $`(3I+\mathbf1\mathbf1^\top)/(L+3)`$, which is invertible. Thus the form is zero, giving full span and rigidity in $`2L`$ dimensions.

For $`n=b+2L`$ bits this design works on any common tree. For each plane use two complex unary products, one for the unrestricted base weight and one for the extra seed indicator. Complex multiplication is implemented by a fixed real bilinear circuit on child scopes with shared real and imaginary components. There are $`O(n)`$ edges per output and $`O(n^3)`$ suffice for all explicit squares and the sum.

## A rigid example blocking even three planes

The dimension bound explains why requiring every direction of every cut would be too strong for an unbounded rigid example. It remains possible to pass many one-sided tests. For $`m=2^h\ge4`$ take one selector bit $s$ and $`m-1`$ payload bits $x$. Use the standard [skew Hadamard doubling, Theorem 4](https://www.cs.ox.ac.uk/teaching/courses/projects/sample/3rdYear/Implementing%20Hadamard%20Matrices%20in%20SageMath.pdf#page=7) with the identity removed,

```math
 C_1=[0],\qquad
 C_{2k}=\begin{pmatrix} C_k & C_k+I\\ C_k-I & -C_k\end{pmatrix},
 \qquad J=C_m/\sqrt{m-1}.
```

Block multiplication gives $`C_m^2=-(m-1)I`$ by induction, and $`C_m`$ is skew with every off-diagonal entry a sign. Thus $J$ is skew and orthogonal. Let $`\sigma=(1,1-2x_1,\ldots,1-2x_{m-1})^\top`$ and set

```math
 z(s,x)=2^{s+|x|}J^s\sigma/\sqrt m .
 \qquad (5)
```

Again the source is the product of unary powers of four. The two selector masks times each weighted sign are $`2m`$ products shared across all outputs on any tree. Dense sums take $`O(m^2)`$ amplitude edges in total. Even separate quadratic compilation of each output square costs at most $`O(m^5)`$ including the sum.

Let $`K=M^\top M`$ for any length-preserving linear readout. Comparing coefficients of the distinct nonconstant sign monomials of degrees one and two at $`s=0`$ and $`s=1`$ shows that both $K$ and $`J^\top KJ`$ are diagonal. If their diagonals are $d$ and $e$, then $`d_iJ_{ij}=J_{ij}e_j`$. Any two rows share a nonzero column, so all $`d_i`$ are equal. The observed length gives $`K=I`$. All following tests are therefore unchanged by any allowed readout.

* Every payload subset $A$ passes (1), with joint rank $`|A|+1`$. The common exterior rotation cancels and one sees the constant and precisely the signs in $A$. The selector alone passes with rank two by skew symmetry.
* No other proper nonempty row block passes. If a block includes the selector and a payload bit $j$ but omits a payload bit $k$, compare the row with selector zero to the row with selector one and sign $j$ flipped. The normalized inner product is $`-2\sigma_j\sum_i \sigma_i J_{ij}/m`$. Changing exterior sign $k$ changes it since $`J_{kj}\ne0`$.
* For **any** partition use a single baseline on payload-only blocks, the weighted sum against $`2^{|x_A|}`$. On the block containing the selector use the two weighted sums separated by selector value. Each summand of (5) uses baselines everywhere except possibly the site of its sign. The [two-kernel argument](kernels.md#a-vanishing-criterion-for-simultaneous-substitutions) forbids two payload-only planes, hence forbids **three** simultaneous planes anywhere. The independent mixed bound there also applies.
* Two blocks really can compose. Separate the selector from all payload bits. The signs span $`\mathbb R^m`$ and the output on synthetic inputs has the form $`u w+v Jw`$ with scalar weights absorbed into the inputs. Its squared length is $`(u^2+v^2)\|w\|^2`$. This attains dimensions two and $m$ simultaneously.

## Checks

[Lean](Rigidity.lean) checks the diagonal argument with common columns, propagation of commutation through all corners given (3), and the dimension count given detection by seed evaluation. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](rigidity.py) checks (5) at eight bits, including all 254 directed proper cuts, of which 128 pass. It checks (4) for zero, one and two seed bits on 4, 32 and 1,024 words respectively. The symmetric projector ranks are 36 for the selector and 3, 10 and 36 for the three phase grids, witnessed modulo 1009 after removing row scales and a fixed coordinate scaling. General proofs, including the spectral splitting, polarization and circuit costs, are by hand. No independent verification or claim of priority.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map
python3 -B "$ticket/rigidity.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Rigidity.lean")
node graph/github_math.cjs "$ticket/rigidity.md"
```
