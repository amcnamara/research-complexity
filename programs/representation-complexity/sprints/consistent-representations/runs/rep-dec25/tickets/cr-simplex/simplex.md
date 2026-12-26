# A nonaffine set of four parity cells needs a linear list

DEPEND · `cr-simplex` · `reuse` · candidate hand proof. This answers the [four-cell question](../cr-dyadic/result.md#replay) at `aaabbdc977f00eb62b9914c37165222975d143b7`.

## Decision

Take three disjoint blocks of $n$ signs each, $`n\ge1`$. Record negative-count parities in $`G=\mathbb F_2^3`$. The target $P$ is uniform on all words whose parity vector belongs to

```math
 S=\{000,001,010,100\}.
```

One label drawn from a single prechosen list selects a normalized exponential of an arbitrary real quadratic on the visible signs. The graph, fields and interaction strengths may change with each label, including every interaction across blocks. Component limits are allowed. There are no auxiliary signs, observations or free shared seed. Charge the number $K$ of labels at whole-word total variation at most $`\epsilon=1/100`$.

Write $`B_j=\binom j{\lfloor j/2\rfloor}`$ and $`b_j=2^{-j}B_j`$. Then

```math
 \frac{1-4\epsilon}{8 b_n^3\sqrt{3n-1}}\le K_{\min}(S)
 \le 2(80\sqrt n+1)^2 . \qquad (1)
```

For the affine plane $`A=\{000,011,101,110\}`$ under the same conventions,

```math
 \frac{1-2\epsilon}{2 b_{3n}}\le K_{\min}(A)\le80\sqrt n+1 . \qquad (2)
```

Since $`b_j=\Theta(j^{-1/2})`$, the simplex costs order $n$ and the plane order $`\sqrt n`$. The fixed address lengths are $`\log_2 n+O(1)`$ and $`\tfrac12\log_2 n+O(1)`$ bits. Both profiles have four cells of mass one quarter. Their difference is which cells can occur together. The bounds concern representation size alone.

## A comparison inside one plane

Use block sizes $`\mathbf r=(r_1,r_2,r_3)`$ including zeros, total $N$, parity map $`\pi`$ and

```math
 B(\mathbf r)=\prod_{j=1}^3 B_{r_j},\qquad
 H(N)=\sqrt{\max(1,N-1)},\qquad M(\mathbf r)=B(\mathbf r)H(N).
```

Fix any nonzero linear functional $`L:G\to\mathbb F_2`$. For an unnormalized weight $`f=\exp(q)`$ with $q$ quadratic including a constant, any $`c\in G`$ and $`t\ge0`$, we claim

```math
 \sum_{\pi(x)=c}\min(f(x),t)-
 \sum_{\substack{\pi(x)\ne c\\[0pt]L(\pi(x))=L(c)}} f(x)
 \le M(\mathbf r)t. \qquad (3)
```

Only the other three cells of the plane through $c$ enter with a minus sign. All their mass is charged. No approximation guarantee is conditioned on this plane. In particular a law restricted to a parity equation need not itself be quadratic.

### The product step

First consider an arbitrary finite weighted set with labels in $G$. Within one fixed value of $L$ on its labels, (3) just tests a single label against the rest **of that part**. Call the coefficient for such tests $R$ if all labels in the part and caps satisfy the bound with $R$ in place of $`M(\mathbf r)`$.

We use the [signed row estimate](../cr-pairing/induction.md#the-product-step-from-a-row-estimate) at `25c4fde753344fcd173c3b4d536c6317efa3e761`. Here is the finite argument. Suppose two sets have labels in the same alphabet and single-label coefficients $R$ and $V$. Give word pairs product weights. Clip the mass of pairs with equal labels and subtract the full mass of unequal pairs. Write $`g_i`$ for the total right weight on label $i$ and $g$ for the total on the right. A left word of label $i$ and weight $w$ contributes at most both $`w(2g_i-g)`$ and $`Vt`$, by dropping the cap or using the right test at $`t/w`$ for $`w\gt0`$. Zero weights contribute zero. If no $`g_i`$ exceeds half the total, the sum is nonpositive. Otherwise exactly one label $j$ has $`e=2g_j-g\gt0`$. Every other label has $`2g_i-g\le-e`$. The sum is bounded by the left test scaled by $e$ with cap $`Vt/e`$, hence at most $`RVt`$.

Now suppose both factors have (3) at every cell for the same functional $L$, at costs $R$ and $V$. For a combined label $c$ split the contributing pairs according to the bit $`u=L(\pi(x))`$ of the left word. In that part the right word has $`L(\pi(y))=L(c)+u`$. Translate each right label by $c$. The translated labels belong to the left alphabet with bit $u$, and equality of the labels means that the combined parity is $c$. All unequal pairs in these parts are precisely the comparison terms of (3). The row estimate applies in both parts, so the product has coefficient

```math
 2RV . \qquad (4)
```

This factor two is necessary for abstract weighted sets. Put a unit atom in each of two labels with different bits on each side, using the same labels on both sides. Each factor has coefficient one. At $`c=0`$ and $`t=1`$ both diagonal matches contribute and both cross terms lie outside the tested plane.

### Pairing and closing the bound

Let $`R(\mathbf r)`$ be the supremum of the left side of (3) divided by $t$ for positive caps, all cells and all allowed scores, keeping $L$ fixed. It is finite by cell cardinality and nonnegative by scaling toward zero. Write $a$ and $b$ for the clipped positive mass and the full comparison mass of a test. For $`a\gt b`$,

```math
 (a-b)^2\le a^2-b^2
 \le a^2-\sum_{\substack{i\ne c\\[0pt]L(i)=L(c)}} f_i^2,
```

where $`f_i`$ is the total weight in cell $i$. Expand each square on the right into ordered pairs of words of the same parity vector. Such pairs are exactly $`(x,x^D)`$ for a word $x$ and a set $D$ even in every block, with $`x^D`$ obtained by flipping the signs on $D$. The product of the two clipped weights is at most the product clipped at $`t^2`$. Thus we can sum tests (3) at cap $`t^2`$ on the weights

```math
 f(x)f(x^D)=\exp(q(x)+q(x^D)).
```

For fixed $D$ each interaction crossing between $D$ and its complement cancels in the exponent. This leaves two exponential quadratics whose block parity vectors add to $`\pi(x)`$. Apply (4), divide by $`t^2`$ and take the supremum. Writing $`d_j=|D\cap\text{block }j|`$,

```math
 R(\mathbf r)^2\le 2\sum_{D\text{ even in every block}}
 R(\mathbf d)R(\mathbf r-\mathbf d). \qquad (5)
```

These are auxiliary pairs in the proof. The representation gets no additional words.

The [central count](../cr-two-marks/product.md#counting-the-cuts-and-closing-the-induction) at `6c8cbb8285bd7143e23ab6545c28192e712507d1` gives

```math
 \sum_{D\text{ even in every block}} B(\mathbf d) B(\mathbf r-\mathbf d)
 = B(\mathbf r)^2.
```

Indeed in each block choose two ordered subsets of size $`\lfloor r_j/2\rfloor`$ by their symmetric difference. Choose half that difference for the first set and a common central subset of the remaining sites. The choices multiply across blocks.

Use the [scale calculation](../cr-four-marks/quarter.md#closing-the-bound) at `7130a9f469c0eea16bf9a34d2cc3aff63afe410c`. For $`N\ge5`$ we have $`2H(j)H(N-j)\le H(N)^2`$. For two positive sizes use the sum of the two squares, at most $`N-1`$. For an empty part use $`2\sqrt{N-1}\le N-1`$.

Induct on $N$. Through $`N=4`$ cell cardinality suffices. Each nonempty block contributes $`2^{r_j-1}`$, equal to $`B_{r_j}`$ for sizes one and two. At most one block can have size three or four, with ratio $`4/3\le H(N)`$ in that case. The empty system has one word. Otherwise if $`\lambda=R(\mathbf r)/M(\mathbf r)\gt1`$, each product in (5) is bounded by $`\lambda M(\mathbf d)M(\mathbf r-\mathbf d)`$. Both factors have smaller total size except for the empty or possible full cut, where only one factor has the original size. Consequently (5) and the two identities above give $`\lambda^2 M(\mathbf r)^2\le\lambda M(\mathbf r)^2`$, a contradiction. This proves (3).

## Four tests on one list

Use the plane through each vertex of $S$ that excludes the other three. Write the label bits as $`z_1,z_2,z_3`$.

| Desired cell | Functional $L$ | Other cells in its plane |
|---|---|---|
| 000 | $`z_1+z_2+z_3`$ | 011, 101, 110 |
| 001 | $`z_3`$ | 011, 101, 111 |
| 010 | $`z_2`$ | 011, 110, 111 |
| 100 | $`z_1`$ | 101, 110, 111 |

Each outside cell occurs exactly three times. For each weighted component of the **same mixture** $Q$, take the common cap $`t=2\cdot2^{-3n}`$, the target probability of each supported word. Zero weights and limits follow by continuity. Sum (3) over the four tests and all labels. By subadditivity of clipping the positive terms cover at least the whole overlap $`1-\mathrm{TV}(P,Q)`$. The negative terms subtract exactly three times the mass outside the support, at most $`3\epsilon`$ in magnitude. Thus

```math
 1-4\epsilon\le 4K B_n^3 H(3n)t
 =8K b_n^3\sqrt{3n-1}.
```

This proves the first lower bound. For the affine control $A$ the sole restriction is even total parity. Apply [the reviewed half test](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` to all $`3n`$ spins as one block. The same cap gives $`1-2\epsilon\le K B_{3n}t=2K b_{3n}`$, proving the other lower bound.

## Upper bounds with finite coefficients

Use the supervisor's [pair construction](../../reports/2026-12-26-060558-three.md#use-two-parity-cells-per-group) at `2074e0753552c4a63dc9e6a80fa44363ed196a09`. Group $S$ into $`\{000,001\}`$ and $`\{010,100\}`$, each with probability one half. For the first pair prescribe that the first two negative counts are even. For the second require the sum of the first two counts to be odd and the third count even. For $A$ use just the even total count. Each prescribed parity event has uniform conditional law and density at most four relative to fair signs.

In each group, retain the joint count tuples within $`40\sqrt n`$ of each fair mean. Each count has variance at most $`3n/4`$ under fair signs, so by Chebyshev and a union bound the discarded probability is at most $`4\cdot2\cdot3/6400`$. Use one label per realized retained tuple, with its conditional probability after truncation times the group probability. Penalize the sum of squared deviations from that tuple by strength $`3n\ln 2+\ln 200`$ in the negative exponent. These are real quadratics in the visible signs. Every outside word pays at least one unit of squared deviation. As at least one word has weight one, the normalized component is within TV $`1/200`$ of uniform on the tuple. Convexity keeps the combined error below $`1/100`$. A label specifies both group and tuple. Counting the retained integers proves the upper bounds in (1) and (2).

## Scope of the distinction

The order comparison holds for every fixed $`0\lt\epsilon\lt1/4`$ by adjusting the window and penalty strength. The TV distance from the simplex to mixtures of uniform affine planes is exactly $`1/4`$. A plane contains at most three of its vertices. Conversely mix the four **complements** of the planes in the table equally. Each simplex vertex occurs in three of them and every outside cell in one. The lower bound (1) reaches the same strict threshold for arbitrary quadratic components.

At the assigned error (1) extends to **every** nonaffine four-cell set in $G$. The difference vectors from one vertex to the other three must be independent, since a dependence would put all four in a plane. Thus the set is an affine image of $S$ and the four separating planes and their incidences transport under that map. For the upper bound each pair is an affine line specified by two independent count parities, each on a union of the original blocks. For any affine plane use one count instead. The upper bounds are unchanged. A plane involving $j$ blocks has lower bound $`(1-2\epsilon)/(2b_{jn})`$ by fixing all other spins in each weighted component, using the same cap and summing the test over fixings. The change of coordinates is used only on parity vectors. No change of variables on the visible quadratics is assumed.
