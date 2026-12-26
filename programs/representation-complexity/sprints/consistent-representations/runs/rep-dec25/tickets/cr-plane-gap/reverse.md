# The missing comparison for a plane of four parity cells

DEPEND · `cr-plane-gap` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

## Statement

For three disjoint blocks of $n$ signs each, let $`\pi(x)\in G=\mathbb F_2^3`$ record the parities of their negative counts. A target $P$ has profile $p$ on $G$ and is uniform inside each cell. A label drawn with fixed probabilities from one prechosen list selects a normalized exponential of an arbitrary real quadratic on all visible signs, or a limit. Each label can redesign every field and interaction, including cross interactions. There are no auxiliary signs, observations or free shared seed. Charge all $K$ labels once and require whole-word TV at most $`\epsilon`$.

Write $`B_j=\binom j{\lfloor j/2\rfloor}`$ and $`b_j=2^{-j} B_j`$. For any affine plane $H$ in $G$ and $`z\in H`$, put $`T=H\setminus\{z\}`$ and $`\rho=\max_{i\in T} p(i)`$. I obtain

```math
 2(p(H)-2p(z))-1-4\epsilon
 \le 32K\rho\, b_n^3\sqrt{3n-1}. \qquad (1)
```

A fixed positive left side forces $`\Omega(n)`$ labels. No other cell conditions are needed. At $`\epsilon=1/100`$ the [supervisor's extremal profile](../../reports/2026-12-26-070558-planes.md#the-largest-gap-and-its-witness) from `a054637fda21dee90c37630e3d1e8b8c4787d0d3` has $`p=(0,2,2,2,1,1,1,1)/10`$ in binary order. Use the first four cells and omit zero. This gives $`K\ge1/(40 b_n^3\sqrt{3n-1})`$. The [pair construction](../../reports/2026-12-26-060558-three.md#use-two-parity-cells-per-group) at `2074e0753552c4a63dc9e6a80fa44363ed196a09` gives $`O(n)`$. In particular, the distance $`1/20`$ from the plane hull is a genuine obstruction for arbitrary visible quadratic lists of length $`o(n)`$.

The [earlier comparison](../cr-simplex/simplex.md#a-comparison-inside-one-plane) at `0d9a4bb25aae424787e878254bd6708e5960c621` bounds a single cell against three others in the plane. Here **all three other cells contribute positively**. Products from different cells will be essential.

## What to clip

Use arbitrary block sizes $`\mathbf r=(r_1,r_2,r_3)`$, including zeros. Define

```math
 N=\sum_j r_j,\quad B(\mathbf r)=\prod_j B_{r_j},\quad
 h(N)=\sqrt{\max(1,N-1)},\quad M(\mathbf r)=B(\mathbf r)h(N).
```

For any finite nonnegative weight $f$ on words with labels in $G$, let $`F_i`$ be the full mass of cell $i$ and $`A_i`$ its mass after clipping each atom at $`t\gt0`$. Use a set as subscript for a sum over cells. Define

```math
 J(f;H,z,t)=2A_T-F_G-2F_z .
```

For $`f=\exp(q)`$ with $q$ a quadratic including a constant I claim

```math
 J(f;H,z,t)\le4M(\mathbf r)t. \qquad (2)
```

The full charge includes mass **above the cap inside** $T$. In (1) take $`t=8\rho\,2^{-3n}`$, the highest target atom in $T$. If $`\rho=0`$, (1) is immediate. Incorporate each label's probability into its weight. The sum of clipped masses covers at least the overlap on $T$, hence at least $`p(T)-\epsilon`$. The full masses sum to one, with at most $`p(z)+\epsilon`$ in the omitted cell. This proves (1) from (2), including zero weights and component limits by continuity. No error guarantee on a conditional distribution is used.

## Two inputs from the dyadic bounds

Use [the clipping theorem](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` with [independent check](../cr-thresholds/review.md) at `da940943257207aec5d2839e593d6920dd0b27ca`. For $`p_0=2,4`$ the respective costs are $`D_2=B(\mathbf r)`$ and $`D_4=M(\mathbf r)`$. In any one cell $i$, ignoring any $`k\le p_0-2`$ other cells, the clipped mass is bounded by the full mass in all remaining cells outside $i$ divided by $`p_0-1-k`$, plus $`D_{p_0}t`$. In particular

```math
 A_i\le F_z+F_{G\setminus H}+M(\mathbf r)t\qquad(i\in T). \qquad (3)
```

We also use two parts of the [reviewed product proof](../cr-thresholds/proof.md#why-the-cutoff-gives-exactly-the-requested-comparison).

* Removing fractions of atoms from at most $`p_0-1`$ cells leaves every cell with at most $`1/p_0`$ of the remaining total. The sum of fractions in each affected cell is at most $`D_{p_0}`$. The removal takes largest atoms first with at most one partial atom per affected cell.
* Under products on disjoint words with labels added, the cost for $`p_0=4`$ is at most twice the product of the two quarter costs. This holds for arbitrary finite weights passing those tests.

Call the two balance conditions half and quarter balance.

## Bounding the test on a product

Let $f,g$ be two exponential quadratics on separate words, with sizes $`\mathbf r_1,\mathbf r_2`$ and costs $`B_i=B(\mathbf r_i), M_i=M(\mathbf r_i)`$ in this section. Suppose (2) holds on each side with $`R_i`$ in place of $`4M_i`$ for all planes, omitted cells and caps. Write $`fg`$ for product weights with labels added.

**If $g$ has half balance**, the product has cost at most $`3M_1 R_2`$. Indeed, remove fractions from $f$ to attain quarter balance. In the retained part use the full positive weights as an upper bound, scaling each row by its retained fraction. The resulting convolution satisfies the plane comparison with zero excess.

To see this, normalize the two retained totals when positive. Any half-balanced probability is a mixture of uniform pairs. For example, lay out its cell intervals on the unit circle, and sample a uniform point and its antipode. The two labels are distinct almost surely and either point has the given law. For a pair with difference $`d\ne0`$, the convolution is invariant under $d$ and every mass is at most one quarter. If translation by $d$ interchanges the planes $H$ and $`G\setminus H`$, the mass in $H$ is one half. If it preserves $H$, subtracting twice the mass at $z$ from the mass in $H$ leaves just the mass of the other pair in $H$, at most one half. This proves the assertion by mixing.

For each removed fraction of a left row of weight $`w\gt0`$ and label $i$, its original signed contribution before scaling is

```math
 w J(g;H+i,z+i,t/w)\le R_2 t .
```

The fractions sum to at most $`3M_1`$. Splitting the row contribution linearly avoids changing the cap on a fractional row. The argument works for any half-balanced right weight passing the stated test.

**If $g$ has a dominant cell $j$ above half**, trim that cell to equal all the others combined, writing $`g=g_0+g_1`$ for retained and removed weights. At most $`B_2`$ atoms have positive removed weights since the sum of removed fractions is at most the integer $`B_2`$ and at most one is partial. The $`fg_1`$ part therefore has cost at most $`B_2 R_1`$ by testing a column at a time.

The half-balanced $`g_0`$ passes the new test at cost $`2M_2`$. Indeed, use $`U_i`$ for its cell totals. If $`j\notin T`$, the full mass of $T$ is at most half. If $`j\in T`$, the clipped mass in $j$ is at most $`U_z+U_{G\setminus H}+M_2 t`$ by (3) on the original $g$, since all cells outside $T$ are unchanged. The other two positive cells together have at most $`U_j-U_z-U_{G\setminus H}`$, because $`U_j=U_G/2`$. Thus clipped mass on $T$ is at most $`U_G/2+M_2 t`$, as required.

Apply the first case to $`fg_0`$ and use subadditivity of clipping. In either case, if $`R_i\le\lambda M_i`$ with $`\lambda\ge0`$, then

```math
 J(fg;H,z,t)\le (3\lambda+6) M_1 M_2 t . \qquad (4)
```

Only one factor ever pays the recursive cost. Trimming to half balance without rechecking the signed test could remove a term charged in full.

## Squaring with the excess inside the three cells

Return to a single $f$. Put $`M=M(\mathbf r)`$ and write

```math
 a=A_T,\qquad b=F_T-A_T,\qquad c=F_z,\qquad d=F_{G\setminus H},\qquad
 r=J(f;H,z,t)=a-b-3c-d.
```

It suffices to consider $`r\gt Mt`$. For each $`i\in T`$ apply (3) to $`A_i`$. The excesses $`F_i-A_i`$ are nonnegative and sum to $b$, so

```math
 \sum_{i\in T}(F_i^2-A_i^2)\le 2(c+d+Mt)b+b^2.
```

Define $`Y=a^2-\sum_{i\in T}(F_i^2-A_i^2)-3c^2-d^2-2cF_T`$. Substitution gives

```math
 Y-r^2\ge 2b(r-Mt)+4cd+2r(2c+d)\ge0. \qquad (5)
```

Let $`L=H+z`$ be the linear plane. Each nonzero $`v\in L`$ partitions $H$ into the pair $`\{z,z+v\}`$ and another pair $`\{i_v,j_v\}`$ inside $T$. Write $`E_v`$ for the two unordered pairs of difference $v$ in $`G\setminus H`$. Expanding $Y$ gives exactly

```math
 \begin{aligned}
 Y&=Y_0+2\sum_{v\in L\setminus\{0\}}Y_v,\\[0pt]
 Y_0&=2\sum_{i\in T} A_i^2-\sum_{i\in G}F_i^2-2F_z^2,\\[0pt]
 Y_v&=A_{i_v}A_{j_v}-F_z F_{z+v}
       -\sum_{\{k,l\}\in E_v} F_k F_l .
 \end{aligned}\qquad (6)
```

Indeed each unordered pair in $T$ and each exterior pair occurs once, and the three partners of $z$ run through $T$. Keeping only equal-cell pairs would miss the second term in the first line of (6).

## A different cut calculation for each difference

For a subset $D$ of sites let $`\partial D\in G`$ record its three size parities, $`\mathbf s`$ its three sizes, and $`x^D`$ the word flipped on $D$. For any labels $`i,i+v`$, the ordered pairs of words with those labels are exactly $`(x,x^D)`$ with $`\pi(x)=i`$ and $`\partial D=v`$. Put

```math
 W_D(x)= f(x) f(x^D)=\exp(q(x)+q(x^D)).
```

At fixed $D$ all crossing terms cancel in the exponent. This is a product of exponential quadratics on the two parts, whose parity labels add. The product of two clipped weights is bounded by the product clipped at $`t^2`$. Use $`M_D=M(\mathbf s)M(\mathbf r-\mathbf s)`$.

For $`v=0`$, (4) gives, provided the two factors at every such cut have costs at most $`\lambda`$ times their respective $M$,

```math
 Y_0\le \sum_{\partial D=0} J(W_D;H,z,t^2)
 \le (3\lambda+6)t^2\sum_{\partial D=0}M_D. \qquad (7)
```

For $`v\ne0`$ in $L$, use the quarter test on $`W_D`$ at $`i_v`$ ignoring just $`j_v`$. This charges half the full mass in the other six cells. Flipping $D$ leaves $`W_D`$ unchanged and shifts the labels by $v$, so each of the three comparison pairs contributes exactly the mass at one representative. Summing over these $D$ yields exactly the three full products subtracted in $`Y_v`$. The positive contribution dominates the ordered clipped product at $`i_v,j_v`$. The reviewed quarter product bound gives

```math
 Y_v \le 2t^2 \sum_{\partial D=v} M_D . \qquad (8)
```

No independent draws or cuts are supplied to the representation.

## Counting cuts and closing the induction

For each prescribed $`v\in G`$,

```math
 \sum_{\partial D=v} B(\mathbf s) B(\mathbf r-\mathbf s)\le B(\mathbf r)^2 .
```

In a block of length $m$ choose an ordered pair of subsets by their symmetric difference of size $k$, using $`\lfloor k/2\rfloor`$ of it for the first subset and a common subset of size $`\lfloor(m-k)/2\rfloor`$ outside. This counts $`B_k B_{m-k}`$ pairs per chosen difference. For fixed parity of $k$ the two subset sizes are fixed, so there are at most $`B_m^2`$ choices. Multiply over blocks. This includes the [even case](../cr-two-marks/product.md#counting-the-cuts-and-closing-the-induction) at `6c8cbb8285bd7143e23ab6545c28192e712507d1`.

For $`N\ge5`$, $`2h(j)h(N-j)\le h(N)^2`$ for all $`0\le j\le N`$. For positive part sizes the sum of the two squares is at most $`N-1`$. At the endpoints $`2\sqrt{N-1}\le N-1`$. Consequently each sum of $`M_D`$ in (7) and (8) is bounded by $`M^2/2`$.

Induct on $N$. Through size four each cell has size at most $M$. Each nonempty block contributes $`2^{r_j-1}`$ words of a given parity, equal to $`B_{r_j}`$ through size two. At most one block can have size three or four, contributing ratio $`4/3\le h(N)`$. Unattainable cells have size zero. Thus $`J\le A_T\le 3Mt`$ in these cases.

Now let $`\lambda`$ be the larger of four and the supremum of $`J/(Mt)`$ at the current block sizes over all scores, planes, omitted cells and positive caps. This is finite by cardinality. Smaller parts satisfy the bound with four by induction, while an empty or full cut can use $`\lambda`$ for the original sizes. If $`\lambda\gt4`$, take the supremum using only tests with $`r\gt Mt`$. Equations (5)–(8) give

```math
 \lambda^2\le (3\lambda+6)/2 + 2\cdot3\cdot2/2
 =3\lambda/2+9 .
```

This fails already at four and the difference increases thereafter. Thus (2) holds. In particular the proof allows all real interaction strengths, and all clipping comparisons keep the full negative contributions. It uses no comparison on strict quadratic threshold sets.
