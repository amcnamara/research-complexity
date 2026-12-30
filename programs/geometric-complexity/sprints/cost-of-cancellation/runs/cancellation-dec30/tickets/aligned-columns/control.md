# Aligned order differences at minimum binary cost

This test separates three objects. A mask specifies which independent prices are positive. The input family may correlate these signs. A mark selects residual products for inspection after the prices and continuations have been chosen. It need not be a realizable state of the graph.

**Finding.** A tractable binary hull in dimension $`5q^2`$ has a family of $`2^{q^2}`$ distinct, literally aligned order maps. Four comparisons suffice per independently varying entry. In one minimum graph every first-bank gate responds to every right direction on both sides. Taking arbitrary subsets of **whole gates** keeps off-column rank at most $`2q`$ on the contracted test. Yet in **every minimum redesign** almost every one-slot marking exposes $`\Omega(q^3)`$ off-column rank, even after a dense basis change. The complete repeated family is missing. We spell out exactly which readings are present.

## Starting test on the earlier minimum graph

Use [ordered residuals (15)–(18)](../ordered-residuals/controls.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. There the split-graph maps are $`M_\alpha=-W\mathop{\mathrm{diag}}(\alpha)L_0`$, with $`m=pq`$, $`p=128q`$, $`L_0`$ invertible and every column of $`W`$ reshaping to an invertible $`q`$ by $`q`$ matrix. All independent sign masks $`\alpha`$ are possible. With any **fixed** dual right change of basis at most $`2^p`$ of them give block-diagonal maps modulo any fixed offset. Indeed contract one output right direction against a generic left probe. It sees every column of $`W`$. The resulting row is an injective linear function of the mask, but in an aligned family lies in a translate of a $`p`$-dimensional space. Project on pivot coordinates and count binary points.

Even allowing different bases for each mask, at most $`2^{O(q\log q)}`$ masks can align relative to the same reference matrix $`B`$. It suffices that **one** nonzero output right direction $`w`$ sees only one input right direction $`v`$ on $`M_\alpha-B`$. For some generic $`y`$ the row $`a^\top W`$ has no zero entries, where $`a=\mathrm{vec}(yw^\top)`$. For some $`x`$ we have

```math
 a^\top(M_\alpha-B)=\mathrm{vec}(xv^\top)^\top,\qquad
 -\alpha_i(a^\top W)_i
    =\left[(\mathrm{vec}(xv^\top)^\top+a^\top B)L_0^{-1}\right]_i .        \qquad (15)
```

The zero pattern of the right sides determines the mask. They are $`m`$ quadratics in $`p+3q`$ real variables. The [polynomial count](marks.md#one-list-carrying-all-the-right-probes) gives at most $`(1+2m)^{p+3q}`$ patterns. This tests **all** masks of that representation. Finding one mask yielding the identity, even in every right basis, would not answer the question. The following example changes the input parametrization to one with dependent rows.

## Four independent prices per entry

Take $`t=p=q`$ and $`m=q^2`$. Use the [split-graph support rule](../binary-ancestors/control.md#support-and-exact-tie-behavior) at `f71967663872f154e5793101304ffe06f70b329c`. There are $`m`$ clique options with prices $`Z`$ and $`4m`$ independent vertices with prices $`x`$. Write $`W`$ for cross adjacency with options indexing rows. The support and a minimum graph are

```math
 B_0=\mathbf1^\top[x]_+,\qquad B_j=B_0+Z_j-W_{j,:}[x]_+,\qquad
 f=\max_{0\le j\le m}B_j .                                               \qquad (16)
```

At most one option is possible. Within a case use all available positive independent vertices and any subset of available zero-price vertices. All maximizing cases give the entire winning face by convex hull. Compute the $`4m`$ first positive parts, then the maximum in a chain, starting at the baseline and adding $`[B_j-\text{current}]_+`$ at step $`j`$. There are $`5m`$ binary maxima with $`O(m^2)`$ affine incidences and elementary signed coefficients. The origin and all units are vertices, proving minimality by dimension. The target is fixed for all prices. No mask is supplied to the computation.

Index the $`m`$ entries by $`s=(a,j)`$ with $`1\le a,j\le q`$. Use row-major vectorization and denote the coordinate matrix by $`E_s`$. For each $`s`$ take binary invertible $`q`$ by $`q`$ matrices $`P_s`$ and $`P_s+E_s`$. Their additional properties are proved below. For the powers-of-two left probes $`x_*,y_*`$ as in [the contraction (3)](groups.md), let $`R_s`$ be diagonal with entries $`H^{z_s} z_s^{k-1}/(x_*)_k`$ for $`k=1,\ldots,q`$, using a numbering $`z_s=1,\ldots,m`$ and integer $`H=100 (2q m^q \max_k(x_*)_k)^{2q}`$. Both $`R_s,R_s+E_s`$ are invertible. Any nonzero $`v`$ has $`x_*^\top R_s v\ne0`$ except at most $`q-1`$ indices by univariate root counting.

The gates over $`s`$ have indices $`g=(s,b,c)`$, $`b,c\in\{0,1\}`$. Use columns of $`W`$ and independent price derivatives $`L_g`$ given by

```math
 W_{:g}=\mathrm{vec}(P_s+bE_s),\qquad
 L_g=-(-1)^{b+c}\mathrm{vec}(R_s+cE_s)^\top .                            \qquad (17)
```

Here $`L`$ refers just to this test parametrization. The $`4m`$ by $`m`$ matrix has column rank $`m`$ by taking differences with signs. All $`2^{4m}`$ independent sign masks $`\eta`$ are realizable. Put $`x=L\mathrm{vec}(X)+a_\eta`$ on a common open unit box of $`q`$ by $`q`$ weights. The offset uses one common magnitude larger than every absolute row sum, positive at ones and negative at zeros of $`\eta`$. Set $`Z=W\mathop{\mathrm{diag}}(\eta)x`$. All option prices then give ties with the baseline. The $`m+1`$ winning indicators have differences, option minus baseline,

```math
 \begin{pmatrix}-\mathop{\mathrm{diag}}(\eta)W^\top\\[0pt] I_m\end{pmatrix}.
```

They form a simplex. Decrease every option price to expose the baseline or increase just one and decrease the rest to expose that option. Small generic perturbations preserve these strict winners.

The derivative test (3) before contraction has maps $`M_\eta=-W\mathop{\mathrm{diag}}(\eta)L`$, since baseline minus option for mask $`\eta'`$ evaluated at the prices of $`\eta`$ gives $`W(\mathop{\mathrm{diag}}(\eta')-\mathop{\mathrm{diag}}(\eta))x`$. The constants in these prices need not cancel. On the family $`\eta_{sbc}=\alpha_s`$, with all $`m`$ bits of $`\alpha`$ free,

```math
 M_\eta=\sum_s\alpha_s\sum_{b,c}(-1)^{b+c}
     \mathrm{vec}(P_s+bE_s)\mathrm{vec}(R_s+cE_s)^\top
   =\mathop{\mathrm{diag}}(\alpha).                                      \qquad (18)
```

These are literal order maps. At selector $`a`$ put the right labels with $`\alpha_{aj}=0`$ first, then left $`a`$, then the other right labels and finally all other left labels. This gives exactly (18) on **all** input increments. The $`2^{pq}`$ distinct maps are obtained on one common binary target. In a fixed column $`j`$ there are only $`2^q`$ readings. The repeated subfamily has $`\alpha_{aj}`$ constant in $`j`$ for each $`a`$, again just $`2^q`$ maps, all from diagonal left matrices. A dense simultaneous basis change need not keep the larger family aligned.

Even among the **other** masks, the span of all maps in (17) has dimension at most $`4m`$ and cannot contain every independent order difference for $`q\gt4`$. Those differences span $`q^3`$ dimensions by swapping one adjacent pair as in [order span](../order-span/span.md#a-single-bank-costs-exactly-the-dimension) at `9087907f83b202199f596ee833d80ce5690688dc`. Below we give a separate bound for repeated maps over all masks.

## Exactly which masks align

Take differences from any fixed reference $`\eta'`$. Write $`d_{bc}`$ for $`\eta_{sbc}-\eta'_{sbc}`$ at $`s`$. Before vectorizing factors, define

```math
 F_s=(d_{00}-d_{01}-d_{10}+d_{11})P_s+(d_{11}-d_{10})E_s,\qquad
 J_s=(d_{11}-d_{01})P_s+d_{11}E_s .
```

The difference maps $`X`$ to

```math
 \sum_s F_s\langle R_s,X\rangle+\sum_s J_s X_s.                         \qquad (19)
```

Here the brackets use the entrywise inner product. Consider any output coordinate at diagonal input $`E_{kk}`$. If its value is zero, every corresponding $`F_s`$ entry vanishes. Indeed multiply by $`(x_*)_k`$. The constant term from $`J_{(k,k)}`$ and the coefficients of the distinct powers $`H^{z_s}`$ are integers smaller than $`H`$ in absolute value. Reducing successively modulo $`H`$ proves the assertion. All these test coefficients have polynomial bit length.

Literal off-column zeros therefore force all $`F_s=0`$, by probing each output against some different $`k`$. Since $`P_s`$ is invertible and $`E_s`$ has rank one, $`d_{00}=d_{01}`$ and $`d_{10}=d_{11}`$. Examining input $`E_s`$ forces $`d_{11}=d_{01}`$ as well, since $`P_s`$ has entries outside the single designated column. Thus the differences are **exactly** those constant on each quadruple. Taking zero as reference recovers precisely (18).

Suppose more liberally that the difference can be made repeated by independent changes of input and output right basis. Equivalently it is $`X\mapsto A X T^\top`$ for some real $`A`$ and invertible $`T`$, which may vary with the pair. At any input $`E_{aj}`$ with $`a\ne j`$ the output must have rank at most one. It equals $`J_{(a,j)}`$, which has rank at least $`q-1`$ if its coefficient of $`P_s`$ is nonzero. For $`q\ge3`$ it must therefore be zero or $`\pm E_{aj}`$. For any nonzero column $`A_{:a}`$, these outputs are nonzero for every $`j\ne a`$. Thus $`A_{:a}`$ is a multiple of the $`a`$th unit vector and $`T_{:j}`$ a multiple of the $`j`$th for each such $`j`$.

If every column of $`A`$ is nonzero, both matrices are diagonal, so the literal case applies. Otherwise some $`E_{kk}`$ has zero output, which already forces all $`F_s=0`$. Now the same rank-one argument applies to **all** $`J_s`$, giving literal alignment again. Consequently each row $`a`$ of the difference pattern either vanishes or changes all $`q`$ quadruples in that row. Once the reference is fixed there is at most one nonzero constant difference on each quadruple, by binarity. This proves the $`2^q`$ bound for all masks relative to any common reference, even with pair-dependent basis changes. It is attained from reference zero.

## Whole gates and individual slots

In the displayed circuit the first-bank pairs in (2) at $`g`$ are

```math
 \begin{array}{c|cc}
 \eta_g& U\ \text{pair}&V\ \text{pair}\\[0pt]
 0&(0,-L_g)&(-W_{:g}^\top,0)\\[0pt]
 1&(L_g,0)&(0,-W_{:g}^\top).
 \end{array}                                                            \qquad (20)
```

Indeed the option gradient changes membership at $`g`$ by $`-\eta_g W_{:g}`$ and the coefficient before the hinge bit changes by $`-W_{:g}`$. Every later forward pair vanishes on the test by persistent tying. Both matrices in (17) reshape to full rank up to sign. Thus every first-bank label responds on both sides for **every** nonzero right direction when the left probes may be chosen to witness nonzero response. A given contraction may have zeros.

Keeping both slots of any subset of physical gates produces a difference of the form $`D(\alpha)-D(\beta)`$ on the correlated family, with matrix-valued $`D`$. This follows directly from (20), since each product pair contributes a fixed outer product times the difference of bits. After contracting with fixed left probes and using any right coordinates, every $`D`$ is $`q`$ by $`q`$. Keeping just its off-column entries preserves the difference form, so the joint rank across all masks is at most $`2q`$ by factoring through the two copies of $`\mathbb R^q`$. In the literal basis each quadruple even cancels off-column terms completely. This is a statement about the displayed graph. It illustrates why testing subsets of whole gates is weaker here than marking slots separately.

## Choosing the binary columns

Fix $`q`$ sufficiently large. We require two properties, where the left probe $`y_*`$ is fixed as above with no zero coordinate.

1. Every two distinct option rows of $`W`$, including a zero baseline row, differ in at least $`m/64`$ independent positions.
2. For every nonzero $`w`$, fewer than $`m/4096`$ indices $`s`$ have $`y_*^\top(P_s+bE_s)w=0`$ for **either** choice of $`b`$.

For each $`s=(a,j)`$ independently, put row $`a`$ first and column $`j`$ last in otherwise independent uniform row and column orders. In those orders take a unit upper triangular matrix with independent fair bits above the diagonal, except that position $`(a,j)`$ is forced zero. Undo the permutations to obtain $`P_s`$. Both versions in (17) are invertible.

For the first property look only at one copy of each $`P_s`$ in $`W`$. Fix two option rows, that is, two different matrix positions, or one position versus the baseline. For all but at most $`2q`$ choices of $`s`$, the first position has row different from $`a`$ and column different from $`j`$. Its probability of being strictly above the diagonal is $`(q-2)(q-3)/(2(q-1)^2)`$, at least $`1/4`$ for large $`q`$. There its bit is fair independently of the other position. Hence a difference occurs with probability at least $`1/8`$. For the number $`Y`$ of differences the probability of $`Y\lt m/64`$ is bounded by $`2^{m/64}(15/16)^{m-2q}`$ by using $`2^{-Y}`$. Union over the row pairs.

For any fixed nonzero $`w`$, choose a nonzero coordinate $`w_k`$. Conditional on permutations and columns other than column $`k`$, the free bits above its diagonal have distinct weighted subset sums against $`y_*`$ by the powers of two. Thus for fixed $`b`$ the probability of a zero reading is at most $`2/(q-1)`$ if $`k\ne j`$, by averaging $`2^{-(l-1)}`$ over its uniform position $`l\in\{1,\ldots,q-1\}`$. If $`k=j`$ use $`2^{-(q-2)}`$ instead. To handle all $`w`$ together suppose $`k_0=\lceil m/4096\rceil`$ indices have a vanishing choice. Specify these indices, one choice per index and up to $`q-1`$ of the resulting row vectors $`y_*^\top(P_s+bE_s)`$ spanning all the specified vectors. They lie in a proper subspace. Conditional on those spanning vectors, fix any nonzero normal to that subspace. Each remaining specified vector independently annihilates it with probability at most $`2/(q-1)`$ for large $`q`$. The union bound is at most $`2^{3m}(2/(q-1))^{k_0-q+1}`$, tending to zero. Hence the two properties hold simultaneously for some choice. Fix it once, before any redesign.

On the input side, for any choices of $`c`$ at distinct indices, any $`q`$ of the rows $`x_*^\top(R_s+cE_s)`$ are independent. Indeed the determinant as a polynomial in $`H`$ has leading coefficient a nonzero integer Vandermonde determinant, by taking the $`R_s`$ term in every row. All other products lose at least one power. The sum of the absolute values of their coefficients is bounded by $`q!2^q(m^q\max_k(x_*)_k)^q\lt H`$ by expanding each determinant term. Thus at most $`q-1`$ indices can have a zero reading for any nonzero $`v`$, even with mixed choices.

## The large marked rank survives minimum redesign

Take **any** graph using $`5m`$ maxima, with the ray-error convention of [the prefix lemma](prefix.md). For the same family (18) use only $`\alpha=0`$ and each singleton $`\alpha`$. The first property above forces a prefix of $`\lfloor m/128\rfloor`$ distinct independent coordinates in any gate order, for large $`q`$. They come from at least $`m/512-1`$ distinct quadruples. For each such gate the normalized gap is its original independent price, and (14) gives the coefficient before its bit as availability in the chosen vertex. This proves **exactly (20)** on those gates, also for this redesign. The remaining gates and their dependencies are unrestricted. Choose compatible regions and continuations before making any marks.

Fix any nonzero right vectors $`v,w`$ on input and output. Keep one prefix gate per represented quadruple. Except for fewer than $`m/4096+q`$ indices, both contractions with $`x_*,y_*`$ are nonzero. At each surviving gate the first slot therefore gives, up to nonzero scalar factors, the two arrays of numbers $`\alpha_s`$ and $`1-\alpha_s`$ across zero and the singleton masks. Each family separately is independent for distinct indices. For the complements, subtract the value at zero from that on each singleton. Thus we have at least $`d_0=\lfloor m/1024\rfloor`$ simultaneous choices on distinct gates for every pair of directions.

Apply [the determinant and marking argument (11)–(12)](marks.md#uniformity-after-the-marks-are-revealed) with $`d_0`$ in place of $`d`$ and $`2q`$ parameters. That step uses just these independent choices and linearity of the responses in each direction. It requires no injectivity of the diagonal readings. With failure probability $`2^{-\Omega(m)}`$ over uniform independent ternary marks, every nonzero pair has marked rank above $`d_0/64`$ on these same $`m+1`$ masks. In any two right bases the joint marked rank is at most $`5m`$. Consequently

```math
 \mathop{\mathrm{rank}}\mathrm{Off}(K)\ \ge\ qd_0/64-5m=\Omega(q^3).      \qquad (21)
```

The graph may be redesigned first and the bases may be chosen last. The failure set can depend on the graph. This proves a large hidden rank even at the dimension minimum. The literal off-column blocks vanish before marking. In other bases the original blocks need not vanish, but their joint off-column rank is at most $`2q`$ by the difference form of (18).

**Boundary.** This is an exact binary control at all real prices. It has the full number of different maps of the repeated test at these parameters, with literal alignment and large marked rank under minimum redesign. The maps vary independently down the diagonal, so the control misses the number of **different readings per column** required in (3). Neither it nor the span obstruction proves impossibility of a different cheap graph with the full aligned family. No restriction on general correlation graphs follows from dimension-minimum rigidity in the control.

## Finite checks

[checks.py](checks.py) uses integer elimination. For $`q=2`$ it walks **all** $`65{,}536`$ masks of (17) from reference zero in the literal basis. Exactly $`16`$ give (18) and $`4`$ repeat. For $`q=3`$ it checks $`9\cdot 3^4=729`$ signed differences supported on one quadruple at a time and all $`672`$ mixed triples in the input independence test. With one specified first slot per quadruple, subtracting the row and column for mask zero from singleton rows and columns leaves nine separate off-column matrices, of total rank $`27`$. The finite choices use permutation matrices for $`P_s`$. The large-size distance and probability estimates are separate proofs. The tests do not enumerate adaptive changes of basis.

A second split graph uses $`q=t=p=2`$, four options and eight independent vertices $`(i,a,j)`$. Put $`W_{:g}=e_{ij}`$ and $`L_g=-e_{aj}^\top`$ in coordinate-vector notation. Use the offsets above to set each mask entry to $`A_{ia}`$. These masks give all repeated maps $`X\mapsto AX`$. All $`3^8=6{,}561`$ marks of those first gates keep the literal off-column rank zero. Changing both sides to the Hadamard basis makes that rank positive for $`6{,}480`$ marks. In every case the sum of diagonal ranks is bounded by the number of retained slots plus the off-column rank. This tests the rank step in (7) on a graph already paying separately per column.

Finally, over the $`64`$ split graphs with three independent vertices and two clique options, the script checks $`776`$ feasible first translations. In each case the indicator of the translated layer is affine on the zero layer precisely for the choices in [the prefix lemma](prefix.md).
