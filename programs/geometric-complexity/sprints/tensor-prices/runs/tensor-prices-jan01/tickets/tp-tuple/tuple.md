# A polynomial body defeats all subthreshold tuples

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · [Section 6](../../../../TRANSFER.md#6-coordinated-recovery) · 1 January 2027. Author argument. The input is the [direct common-winner family](../../../../../objective-mixtures/MODEL.md), with $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$ and $`d=\binom k2`$. All real mixtures are allowed.

**Counterexample to the universal quantifier.** There is a single real polytope $H$ per size with a polynomial lift of size $p$ such that, for $Q=H$, every tuple in (2) satisfies

```math
 (3/2)^m\le (p+d)^t.                                                   \qquad (A)
```

This applies even with a different choice of missed single hits for every test. It holds for $Q=H+R$ with $p$ increased by $`\mathrm{xc}(R)`$ for any other summand. Thus even $`t=o(m/\log n)`$ fails for one fixed polynomial budget exponent. The construction below uses an established rational approximation theorem, with no comparison preprint as a premise.

**Stronger numerical statement.** For every $`\epsilon\gt0`$ a single dilation of $H$ gives a nonnegative table $Y$ of width at most $p$ satisfying

```math
 S\le Y\le (1+\epsilon)S,\qquad Y=M\ \text{when }T=0.                 \qquad (B)
```

The right side uses the actual losses of the dilated body. This retains all rows, all words and all vertices, including losers. Even the contact restriction alone admits equality at width $p$ with entries unconstrained elsewhere. Exact width on the whole table remains open. In particular the body is allowed to depend on the requested relative accuracy in (B).

## 1. One color for a whole row

Write $w$ for the vector of pair frequencies and $L=r(r-1)$. For word bits $`s,t'`$ and label indicators $v_i$ put

```math
 M(w,x)=b_x^\top w/L,\qquad
 b_{x,ij}=2t'(1-s)+r(s-t')(v_i+v_j)+L v_i v_j.
```

This follows by summing all pairs for the mass and incident pairs for each singleton. At a pure mask with $j$ hits the value is $`t'(1-s)+(s-t')j+\binom j2\ge0`$. We use positive pair coordinates for the support $`h(w)=\max_{z\in H}w^\top z`$, embedding $H$ by **negating** its label pair slots. Its deficit is $`T_z=h(w)-w^\top z`$.

The body in Section 3 has this property. At any two rows sharing a maximizer, the sets $`Z(w)=\{x:b_x^\top w=0\}`$ are nested. This property passes to a Minkowski sum by fixing a decomposition of the common maximizer. Each component must win at both rows because their nonnegative deficits add.

Color each row by the dimension of the span of $`\{b_x:x\in Z(w)\}`$. There are at most $d$ colors since $`w\ne0`$. Strict inclusion of zero sets strictly increases this dimension. A newly vanishing vector had nonzero pairing against the previous row, hence lay outside its span. So among the rows of one color at which a given vertex $z$ wins, the zero set is **identical**.

For each color take all its rows times the columns $`(x,z)`$ with $`M(w,x)\gt0`$ at some row of that color winning at $z$. Every such rectangle is legal. At a contact use identical zero sets, and off contact $`T_z\gt0`$ suffices. These rectangles cover every positive contact, including all tied vertices. Another $p$ rectangles cover positive deficits by support duality. Indeed fix a preimage of each vertex in the lift and pair its inequality slacks with optimal supporting multipliers at each row. Free equations contribute zero, and attained finite support suffices even with unbounded fibers. This gives exact nonnegative width at most $p$ for the deficit table.

In each test pull back this same list by the row and column maps separately. Intersect one rectangle per test. These $`(p+d)^t`$ rectangles cover all disjoint pairs and avoid all single hits if (2) holds. Each covers at most $`2^m`$ of the $`3^m`$ disjoint pairs by [Kaibel and Weltge, corrected v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) (KW, established). This proves (A). The maps can be completely arbitrary subject to separation of arguments. No price for fractional or separately optimized restrictions is being substituted for the same joint support.

## 2. Checking the proposed adversaries

At the starting revision `4529bbda0f9b89ce95cd552baaf13095d3828b3b` the [layer bound](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) gives polynomial width on logarithmic moment rank **and all its segments to uniform**. The [deletion bound](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) separately handles arbitrary weights on the specified families. On the sum of the two bodies the union is still covered. Use the first dictionary on its rows plus the deficit of the second, and vice versa, padding the unused row coefficients with zeros. Fix the decomposition of each sum vertex once. These bounds alone leave other rows untreated.

For example, partition the $3r$ labels into triples and draw one independent uniform label in each. Every representation of this price takes exactly one per block by the zero pairs within blocks. Its moment rank is $2r+1$ by the $2r$ independent within-block contrasts and the constant direction. No positive uniform component is possible. Even a positive background with equal disagreement outside logarithmically many exceptions is impossible for large $r$. On each untouched block its normalized singleton probabilities would have to be equal by pairwise exclusivity, forcing disagreement $2/3$. Across two untouched blocks the sum of the nine disagreements is four, contradicting six. Nor can any representation pass the first deletion. Conditional on a chosen label being present or absent, every other block is still uniform by the pair readings. For a passing mask the expected number of exchanges from it is at least $`2(r-1)/3\gt1`$. This rules out the promised families, without asserting failure of their particular lifts on this row.

One may take both old bodies as $R$ in (A) and hence include this row along with every other mixture on **one** polynomial sum. The simpler $H$ alone suffices. Neither the [packing repair](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md) nor [segment crossings](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/crossings.md) gives a charge per change of maximizer. The proof never counts changes as inequalities.

## 3. Geometry needed on a closed cell

Here is the precise input, proved in Section 5. Set $`B=2d(n+2)^2`$, so $`\|b_x\|_1\le B`$, and take $C=4B$. A polytope of polynomial lift size in pair space has the following property on each vertex cone $`N_z=\{w:h(w)=w^\top z\}`$. There are fixed integers $`q_i\ge1,v_i\in\mathbb Z^d`$ for $`1\le i\le h_0\le d`$, with $`\|v_i\|_\infty\le q_i`$, and signals linear there satisfying throughout the cone

```math
 R_0=w,\quad a_i=\|R_{i-1}\|_\infty,\quad R_i=q_i R_{i-1}-a_i v_i,
 \quad R_{h_0}=0,\quad Ca_{i+1}\le a_i.                               \qquad (C)
```

The norm also defines $`a_{h_0+1}`$. For a word let $j$ be the first index with $`b_x^\top v_j\ne0`$. If none exists, the word form vanishes throughout the cone by the recurrence. Otherwise

```math
 (q_1\cdots q_j)b_x^\top w=a_j b_x^\top v_j+b_x^\top R_j,
 \qquad |b_x^\top R_j|\le B a_{j+1}\le a_j/4.
```

Whenever $`a_j\gt0`$ the sign is fixed by the nonzero integer. At $`a_j=0`$ it vanishes. As positive scales form an initial interval, the nonzero word sets on that cone are nested. Two rows sharing any point as maximizer also share a vertex by a fixed convex decomposition. This proves the input to Section 1. It also proves one weak sign for each form on the **entire** normal cone, needed next.

## 4. Keeping every column

Let $U$ be the vertices that win strictly somewhere on the actual price domain. They attain the support everywhere there. Indeed the pure pair vectors span pair space. For a form vanishing on all masks, swapping two labels gives coefficient differences summing to zero over every $`(r-1)`$-subset of the remainder. Swapping again makes those differences constant and then zero. All coefficients coincide and vanish. Thus distinct vertex readings differ on some price, and the untied prices are dense in the simplex. A strict vertex also wins on a relatively open set containing positive mixtures.

For $`u\in U`$, the sign property in Section 3 gives $`b_x^\top w\ge0`$ everywhere on $`N_u`$. Each nonzero word form is strictly positive on positive mixtures by the same spanning argument and pure nonnegativity. By polyhedral duality $`b_x/L`$ is a nonnegative combination of $`u-z`$ over vertices $z$. Take $`\gamma\ge1`$ at least every coefficient sum, over finitely many $u,x$. Then $`u-b_x/(\gamma L)\in H`$. Fixed preimages of these points paired with the support multipliers give one dictionary of width $p$ for $`M+\gamma T_u`$ on all listed columns. This is the [exposed-list argument](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-exposed-list.md).

For every vertex $z$, even if it wins only on a boundary or never wins, fix $`u_z\in\mathrm{conv}(U)`$ with $`0\le T_{u_z}\le T_z`$ simultaneously at all mixtures. Indeed the vector of pure readings of $z$ lies in the compact convex hull of the listed reading vectors plus the closed negative orthant. Otherwise a strict separator must be nonnegative, so normalizing gives a mixture contradicting support equality. Use one fixed convex combination of the listed columns for $`u_z`$. This is the existence direction of [domination](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-dominance.md#1-statement-and-coordinates). **No difference of deficits needs a separate payment for (B).**

Use the physical body $`\lambda H`$, $`\lambda\ge\max(1,\gamma/\epsilon)`$, indexing columns by their undilated vertices. Then

```math
 S=M+\lambda T_z,\qquad
 Y=(M+\gamma T_{u_z})+\lambda T_z,\qquad
 0\le Y-S=\gamma T_{u_z}\le\epsilon\lambda T_z.
```

Both terms have the same support multipliers, so $p$ factors suffice by adding the scaled slack columns. At contacts even the first term alone suffices. Thus $`\eta(H)\le p`$ in [Section 5](../../../../TRANSFER.md#5-contact-reduction-after-arbitrary-dilation) with all boundary rows included. Near-zero gaps are covered by the same inequality. The analogous result for $H+R$ adds its extra deficit exactly with $`\mathrm{xc}(R)`$ more factors.

Consequently $`Y/(1+\epsilon)`$ is dominated by $S$, and multiplying each of its nonnegative rank-one terms by weight $`1+\epsilon`$ yields a numerical cover of cost at most $`(1+\epsilon)p`$. For a product of $t$ tests the corresponding approximants have width at most $`p^t`$ and factor $`(1+\epsilon)^t`$, also after positive row and column scaling. Even the positive leakage test (4) therefore encounters a polynomial one-copy ceiling, with its stated dependence on the maximum entry. Sending $`\epsilon`$ to zero changes the body. Exact payment would require removing an excess on losers, possibly by a joint refit. Neither the [minimal support condition](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-supports.md) on a refitted factorization nor an upper bound on $B(n)$ follows.

## 5. Supplying the comparison geometry

This supplies (C) directly. The residual idea and retaining intermediate comparisons are prior methods. See [SWITCH](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-local/local.md) at `44004eeb7de810d77bfb8cfa4e45a647eddef017` and the [local review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c`. Their input was [Black et al., v1, Sections 4 and 6–8](https://hexagonmath.org/pdf/2612.00451v1) (V4). Here a nonuniform list of offsets as in [layers, Section 5](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md#5-a-common-finite-set-of-rounding-choices) suffices, since only existence of a polytope is needed.

**Rational input fact.** Use [Lenstra, Lenstra and Lovász, Math. Ann. 261 (1982), Proposition 1.39, p. 525](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) (established). For rational $`y\in\mathbb Q^d`$ and rational $`0\lt\delta\lt1`$ there is a polynomial-time choice of $`v\in\mathbb Z^d`$ and integer $q$ with

```math
 1\le q\le 2^{d(d+1)/4}\delta^{-d},\qquad \|qy-v\|_\infty\le\delta.
```

Use this fact only for a finite Boolean map on bounded bit strings. Take $`\delta=1/(4C)`$, $`J=2^{d(d+1)}(4C)^d`$ and a power of two $`N\ge J/\delta`$ with polynomial bit length. On the mesh of step $`1/N`$ in $`[-1,1]^d`$ the map has polynomially many Boolean gates by unrolling the polynomial number of time steps, representing each transition by a circuit of polynomial size. Signed output bits use polynomially many places.

**One stage.** For input $R$ take $`a=\|R\|_\infty`$. If $`a\gt0`$, round each coordinate of $R/a$ to $`\lfloor N(R_l/a+1)+\theta\rfloor/N-1`$, using one offset $`\theta\in\{0,1/K,\ldots,(K-1)/K\}`$, $`K=4d^2`$. With exact digits the rational fact on this rounded vector gives

```math
 R'=qR-av,\qquad
 \|R'\|_\infty\le(\delta+J/N)a\le a/(2C).
```

Every coordinate equal to zero or of absolute value $a$ goes to zero by integrality. Also $`\|v\|_\infty\le q`$ by the same estimate. Thus $d$ exact stages suffice to reach zero.

All comparisons are implemented by homogeneous linear operations and binary maxima. At scale $a$ encode bits as $`0,a`$. Start with $`z=N(R_l+a)+\theta a`$. In descending binary places starting at $2N$ take

```math
 e=\min(a,\max(0,a+2K(z-2^j a))),\qquad z\gets z-2^j e.
```

Before the first nonendpoint digit, $z/a$ differs from the starting ratio by an integer. Thus failure requires its initial fractional part to lie strictly between $`1-1/(2K)`$ and one, spoiling at most one offset per coordinate. With no failure the digits are the ordinary floor. Use minimum, maximum and subtraction from $a$ for Boolean gates. To select $`R_l`$ by a bit use $`\min(e,[R_l]_+)-\min(e,[-R_l]_+)`$, since $`|R_l|\le a`$. The signed binary weights implement $`R'`$ exactly at endpoint digits. At zero scale the signals give zero, and after a bad digit their values can be ignored. Retain the norm and also $`[C\|R'\|_\infty-a]_+`$ at each stage.

**One finite list for all inputs.** With independent uniform offsets at $d$ stages, the conditional failure chance at each stage given previous success is at most $d/K$. Hence a fixed input fails with probability at most $1/4$. A polynomial number of complete offset strings suffices simultaneously. Indeed there are $`K^d`$ possible strings. For each, fix the outcomes of all binary maxima in all possible ways. There are $`2^{\mathrm{poly}(d,\log B)}`$ resulting descriptions in total. Within a description every gate comparison and each digit endpoint equality is a linear test on the original input. Include all these forms and the zero-scale tests. The signs, allowing ties, determine success for **every** string. The number of sign patterns of $F$ forms in $d$ dimensions is at most $`(F+1)^{2d}`$. Choose up to $d$ independent vanishing forms to fix the flat and then count open regions on it by inserting hyperplanes one at a time, with new regions bounded by those cut out on the inserted hyperplane. Thus the logarithm of the number of patterns is polynomial. A union bound on one representative per pattern proves the assertion. Fix a successful list once. No random choice is made in the table.

**Physical cost and ties.** Keep the polynomial gate list of all chosen strings. Write each signal as a difference of convex parts by splitting signs on linear operations and using

```math
 \max(A-B',E-F)=\max(A+F,E+B')-(B'+F).
```

Pay for the sum of all new convex maxima. In the epigraph computation each maximum has two lower bounds linear in the input and nondecreasing in earlier maxima, so minimizing their sum gives exactly this support function. If the system is $`Ay\ge Dw`$ in the maximum variables $y$, the dual body is $`H=\{D^\top z:A^\top z=\mathbf1,\ z\ge0\}`$. It is nonempty and bounded in projection because the minimum is attained and finite in every direction. This costs $p$ equal to twice the number of binary maxima, including all shared calculations once.

On each full-dimensional vertex cone the support is linear. Every summand has nonnegative convexity gaps, so all are linear there by homogeneity. Consequently every retained signal is linear there. Finitely many labels consisting of string, integers and stopping length cover the cone by their successful inputs. Some label succeeds on a linearly spanning subset since a finite union of proper subspaces has empty interior. Fix it. The residual equations, the zero terminal signal and the zero positive parts enforcing contraction extend linearly from that subset to the whole cone. This gives (C), even along its boundary. This construction uses no assumption about a general optimizer.

## 6. Scope and checks

The extra step beyond local nesting is that the **same row color** works at all of its winning vertices. The numerical argument instead uses a single dominating convex combination per column and allows small overpayment. In (B), $Y$ itself is $`(\lambda+\gamma)`$ times the deficit of the point

```math
 \frac{\lambda z+\gamma u_z-b_x/L}{\lambda+\gamma}\in H .
```

In particular the entire positive support is pulled back from deficits at points of $H$. Expanding these points by fixed convex combinations of vertices gives the same support cover count as for the deficit matrix alone, since the zero word embeds the latter. This also sharpens (A) to $`(3/2)^m\le p^t`$, using that positive dilation preserves support. The points need not be vertices usable as probes. We have made no such substitution in (2).

The earlier independent verdict concerns the local result under its own premise. The transfer, offset argument here and consequences are hand derivations awaiting independent review. The [sprint controls](../../../../controls.py) passed, including 87,360 mixed entries. They test the supplied examples only. Priority is open. The obstruction concerns support and relative approximation of the common-winner table. It gives no exact factorization of the losing columns, bound for the full signed sum lift, or complexity class implication.
