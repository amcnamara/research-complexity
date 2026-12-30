# A register test for signed computations with shared support gates

**A lower limit on the protection in [windows.md](windows.md).** A single register with any prescribed $k$ discarded bits, $`m=n-k\ge1`$, can simplify **every** list of fewer than $`2^k`$ planar support gates on affine inputs at once. It leaves each equivalent to at most one binary maximum on the projected derivative. The polygons can have arbitrarily many vertices and overlap on all coordinates. The consumers can share these values through an arbitrary signed network. The width of the register is independent of $n$.

This extends the supervisor's weighted-sum method in [the earlier FACE proof](../face-transfer/projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b`, with the [CHECK correction](../check-depth/review.md#repair-for-paths-that-skip-gates) at `8cc0adacd0a635709d6830de6c9320275e05a665`. Two changes matter. Use weights with small **sum**. Then change the normal within the same exposing cone so that a surviving difference must solve a vector equation. A scalar comparison costs one degree. For a high-dimensional support gate the equation gives several independent constraints.

## Statements and costs

Use one finite acyclic graph on all real prices, with arbitrary signed real affine gates, constants, biases, finite nonempty maxima and gates $`v\mapsto h_K(v)`$ for arbitrary nonempty polytopes $K$. Count physical evaluations once, allowing any fan-out and reconvergence. Coordinate inputs of a gate are earlier scalar outputs. Even the support gate's internal complexity is free here, including any shared lifting variables or description. Two evaluations on different arguments are two calls. We bound this mode of **observing** a representation. An implicit joint optimization with no such decomposition need not expose separate calls.

Let $`T(t)=t(t+1)/2`$. Use the following schedule, with each gate starting immediately after its last predecessor finishes. Inputs and constants start at time zero.

* Affine gates, singleton supports and unary maxima take zero stages.
* An ordinary maximum of $`s\ge2`$ slots takes one stage, debited $`\binom s2`$ comparisons including repeated slots.
* A support gate with affine dimension $`r\ge1`$ takes $t$ stages for the least $t$ with $`r\le T(t)`$. Its successive debits are $`r-T(t-1)`$ followed by $`t-1,t-2,\ldots,1`$. The total is $r$. A maximum can alternatively be charged as support of a simplex.

Write $d$ for the largest total number of stages on a path, including paths from constants, and $`G_i`$ for the sum of debits at stage $i$. Define

```math
G=\sum_i G_i,\qquad
L=\sum_i\lceil\log_2(G_i+1)\rceil
\le d\bigl(1+\log_2(1+G/d)\bigr)
```

for $`d\ge1`$, by concavity. Use $`L=0`$ at depth zero.

1. If this graph computes $`h_Q`$ and $`n-L\ge1`$, a chain losing $L$ prescribed bits keeps the full smaller correlation hull on $`C_n`$ and reduces $Q$ to a projected point. More bits may be deleted afterward. All restrictions are exact.
2. If also $`C_n+Q=R`$, **every** lift of $R$ with $b$ inequalities satisfies $`b\ge(3/2)^{n-L}`$ when $`n-L\ge1`$. Equations are free. No bound on real coefficients, auxiliary dimension or boundedness of the lift is needed. Computing $`h_{C_n}`$ itself requires $`L\ge n`$.
3. For polynomial $b$ and $G$ we get $`d=\Omega(n/\log n)`$. For $`G=O(n)`$ and polynomial $b$ we get $`d=\Omega(n)`$, since $`d\log(1+O(n)/d)=o(n)`$ if $`d=o(n)`$. The same conclusions hold for the target alone. With only ordinary maxima, $G$ is the slot-pair budget. In particular a single loss per layer of $`\lceil\log_2(B+1)\rceil`$ suffices for total comparison budget $B$. For a parallel signed sum of polynomially many supports of affine dimensions at most $r$ plus affine terms, polynomial positive cost forces $`r=\Omega(n^2/\log^2 n)`$.
4. In general, to keep even a **nonpoint** after every qualifying chain losing $k$ bits requires $`L\gt k`$, hence $`G\gt d(2^{k/d-1}-1)`$ for $`d\ge1`$. This is a price on the supplied computation. It is not a lower bound on the inequalities in an arbitrary lift of $Q$.

## One algebraic fact

For nonzero real polynomials with degree bounds $`e_j`$, some vector of nonnegative integers $w$ satisfies

```math
\sum_i w_i\le\sum_j e_j,\qquad f_j(w)\ne0\quad\text{for all }j.
```

Take a maximum-total-degree monomial of their product with nonzero coefficient and exponents $`\alpha_i`$. Use [Alon, Theorem 1.2](https://www.math.tau.ac.il/~nogaa/PDFS/null2.pdf#page=2) on the grids from zero through $`\alpha_i`$. This is also immediate by inducting on variables using the leading coefficient in the last variable. Its degree drops by at least the last exponent, which is the extra integer budget needed to avoid the univariate roots. The empty product works. [Register.lean](Register.lean) checks the simultaneous statement using mathlib's Combinatorial Nullstellensatz. Even without changing the normal this improves the old loss from $`\lceil\log_2(2nB+1)\rceil`$ to $`\lceil\log_2(2B+1)\rceil`$ for quadratic comparisons.

## What a surviving difference must satisfy

Identify the singles and distinct pairs with a symmetric matrix $Z$, diagonal equal to singles and each off-diagonal pair repeated. Thus a generator is $`zz^\top`$ for a binary column $`z=(x,y)`$. A bilinear expression on $Z$ is a linear score in the original coordinates. Choose $l$ spare bits and put

```math
a=(w,-1,-2,\ldots,-2^{l-1}),\qquad
\sum_i w_i\le 2^l-1 .
```

When $`l=0`$ there is no negative block. The primary score $`-a^\top Za`$ maximizes at zero. Every retained word extends by storing its weighted sum in binary. All scores $`e_i^\top Za`$ vanish on that face. Use them successively for further tie breaking **before** projecting to the retained principal block $`\pi`$. On the target the face is unchanged, and its image is the full smaller correlation polytope.

For any polytope in the same coordinates, all differences on its final maximizing face now satisfy

```math
Za=0 .
```

This costs at most the current number of bits plus one face scores, each with polynomial bit length. Alternatively use a **single** score when finitely many differences are of concern. List the pairs of vertices in each currently tested image and the ordinary comparisons at this stage. Let $F$ bound the total number of these pairs. Use

```math
-(F+1)a^\top Za+c^\top Za .
```

For each listed difference with $`Za\ne0`$ the score is a nonzero affine polynomial in $c$. The algebraic fact gives nonnegative integer $c$ with sum at most $F$ avoiding all these ties. On target generators the integer discrepancy $`z^\top a`$ is either zero or has absolute value at least one. The perturbation is at most $`F|z^\top a|`$ in magnitude. Hence the exact target face stays the same. Dense score entries use $`O(1+l+\log(1+F))`$ bits. Even if a support gate is given by a lift with $`b_g`$ inequalities, at most $`2^{b_g}`$ image vertices are possible, by their distinct tight sets upstairs. No cheap enumeration is assumed. The successive scores avoid any need to know that bound.

## How much dimension disappears?

Let $V$ be a real linear space of symmetric $m$ by $m$ matrices. Put $`s=\max_x\dim Vx`$. Then

```math
\dim V\le T(s).
```

For $`V\ne0`$ choose $x$ of maximal evaluation rank with $`x^\top A x\ne0`$ for some $`A\in V`$. A nonzero minor and a nonzero quadratic can simultaneously be kept nonzero. Put $`W=Vx`$. If $`Z\in V`$ kills $x$, then $`Zy\in W`$ for all $y$. Indeed take $`A_1x,\ldots,A_sx`$ a basis of $W$. The vectors $`A_i(x+\epsilon y)`$ together with $`Z(x+\epsilon y)=\epsilon Zy`$ always have rank at most $s$. For nonzero $`\epsilon`$ rescale the last vector and pass to the limit by continuity of minors. This is the kernel-to-image part of the [Flanders–Atkinson lemma, de Seguins Pazzis, Lemma 2.2](https://arxiv.org/pdf/1306.5722#page=10).

Symmetry then forces the range of every such $Z$ into $`W\cap x^\perp`$, of dimension $`s-1`$. Symmetric matrices supported on it have dimension $`T(s-1)`$. Add the rank $s$ to get the inequality. Equality holds for the full symmetric space on $s$ coordinates.

Now take a current support with variation space $U$ of dimension $`r\le T(t)`$ **before** projection. The goal in this stage is dimension at most $`T(t-1)`$ **after** projection.

* If $`\dim\pi U\le T(t-1)`$, nothing is required.
* Otherwise the evaluation fact for $`V=\pi U`$ gives maximum rank at least $t$. Set $`h=r-T(t-1)`$, so $`1\le h\le t`$. Choose $h$ matrices in $U$ whose retained blocks evaluated on $w$ give a nonzero minor of order $h$ as a polynomial. Use those same rows for the full vectors $`Za`$. Their minor has this nonzero polynomial as its degree-$h$ part, since discarded coefficients of $a$ are constant. Its degree costs $h$.
* Keeping the minor nonzero implies $`\dim\{Z\in U:Za=0\}\le r-h=T(t-1)`$. The tie rule puts all surviving differences in that kernel. Projection can only decrease this dimension.

In particular a dimension-two support falls to dimension one at cost **one**. Ignoring the mixed entries of $U$ without the leading-part argument would not justify this step.

## Simultaneous restrictions with reuse

For any polytopal support the one-sided derivative at a price $u$ in direction $v$ equals $`h_{F_K(u)}(v)`$. Only slots tied at the base price can win sufficiently near it along this ray. The same rule through a finite graph drops biases at affine gates and takes each maximum over its entire tied set. A support gate takes support of its maximizing face on the incoming slopes, because it is a finite maximum of linear forms. For a fixed direction every intermediate computation is affine for a sufficiently small positive step. Keep one derivative output per original gate. First differentiating at zero gives the same support at the output, with homogeneous inputs throughout.

At stage $i$, all predecessors of each scheduled gate are now linear in the current prices. For a support gate with incoming linear map $A$, absorb the map into the polytope as $`A^\top K`$. Subsequent restrictions on this gate use its current image, whose dimension cannot have increased. For a gate in a later stage retain the graph of its derivative even if some inputs cease to matter. It still has at most its original dimension or number of slots. This scheduling handles wires skipping any number of earlier stages.

Charge each scheduled support as in the preceding paragraph on dimension loss. At first activation $r$ is at most the declared dimension. At each later activation the triangular bound from the previous stage holds. Thus the minor cost never exceeds the scheduled debit. For a scheduled ordinary maximum, use one nonzero linear or affine polynomial per slot pair with visible difference $`\pi Z\ne0`$. Some retained component of $`Za`$ has a nonzero linear part in $w$, exactly because the retained block is nonzero. Avoiding its zero prevents a tie through the full score sequence. Invisible ties become identical linear forms after projection.

All these demands together have degree at most $`G_i`$. Use $`l=\lceil\log_2(G_i+1)\rceil`$ and the algebraic fact. Apply the common scores to the graph by differentiation and project by precomposing with the transpose of the selector. All ordinary maxima scheduled now are linear afterward. Each support gate is linear by its last stage. No outgoing consumer incurs a second copy. If $`n-L\ge1`$ every stage has enough bits. The final linear support determines a point by testing opposite directions.

At every stage faces of a sum add and linear maps preserve sums. On the positive side impose the maximizing value as an equation and compose the output with the map. A translate of $`C_{n-L}`$ remains at the end. The [Kaibel–Weltge bound](https://arxiv.org/pdf/1307.3543v6#page=3), with [the checked free-equation and unbounded-lift convention](../check-depth/review.md#terminal-lift-and-exact-count), proves the stated price. For the target alone, the retained $`C_{n-L}`$ cannot be a point.

## A sharper obstruction for overlapping planar inputs

Suppose $`h_T`$ is computed from $J$ arbitrary planar supports on affine inputs, followed or accompanied by a signed affine and ordinary maximum network of maximum depth $`d_0`$ and comparison budget $`B_0`$. No planar gate may depend on another nonlinear output in this particular version. All inputs may overlap. A single register with $`2^k\gt J`$ has the budget to turn each into at most a segment. The other gates simply differentiate, without any need to kill their ties. The projected support now has ordinary maximum depth at most $`d_0+1`$ and comparison budget at most $`B_0+J`$.

Consequently, if every such restricted support forces the [line bound](windows.md#integer-probes) for $`M=2^p`$, then either

```math
J\ge2^k\qquad\text{or}\qquad
1+2^{p-1}\le(1+B_0+J)^{d_0+1}.
```

This allows arbitrary auxiliary sharing within the supplied oracles and arbitrary signs at readout. In particular for $`k=\omega(\log n)`$, $`p=n`$, polynomially many such evaluations and comparisons and $`d_0=o(n/\log n)`$, universal protection is impossible. The [pyramid](windows.md) has this form with $`d_0\le2`$ and $`B_0=O(D)`$ beyond its planar calls. Thus logarithmic loss is the correct order for this model. The cost is the number of evaluations in such a presentation, even if the underlying geometry is expressed by another lift. No bound in terms of general lift size follows.

**A sharp test for the register family.** Fix one retained bit. For each of the $`2^k`$ possible register words, include the comparison of the zero column against the correlation generator with that word, the chosen bit one and every other retained bit zero. In every weighted register exposure one of these comparisons is an unavoidable visible tie. Both generators actually belong to the target face, so even changing to any other normal exposing the same face cannot separate them. This shows the threshold for simultaneous comparison avoidance within that family. It does not assert the necessity of retaining a particular circuit gate.

## Checks and scope

[contract.py](contract.py) tests 35 small symmetric evaluation families, equality for the full symmetric space through order five, 90 minors and 22 immediate projection drops with hidden entries, 36 simultaneous lists with the perturbed score checked on every binary word, and the sharp comparison lists through seven spare bits. With one spare bit the symmetric matrix with rows $`(2,1),(1,0)`$ is visible and ties at both plain squares on the binary weight grid. Its product with $`(w,-1)`$ never vanishes there. This is why the change of normal matters. Run `python3 -B contract.py` here.

These are exact real restriction arguments. The small probes in the upper construction test the restricted output, not an approximation propagated through the derivatives here. Arbitrary common additions remain possible. The low-rank and depth hypotheses must hold for the presentation under test.
