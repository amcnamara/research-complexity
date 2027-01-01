# A fourth-root exponent for one simultaneous decrease

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author candidate, unconditional upper bound subject to checking this proof.** I obtain

```math
  2p+\lambda,\quad B(n)
               \ \le\ \exp\!\big(O(n^{1/4}\log(n+2))\big).             \qquad (1)
```

Here $p$ counts the original lift inequalities on the [specified flags body](wires.md#actual-coordinates) and $`\lambda`$ is the cost of one [simultaneous signed decrease and nonnegative excess](../tp-price-shrink/supports.md#price-at-a-prescribed-lift) on all marked rows and all open winners. The bound pays exact terms at **one copy**, permits one common dilation and keeps all mixtures, ties, strict losers and extra vertices. It does not decide polynomial cost or bound $`V(C_n)`$ from above.

The [previous full bound](../tp-escape-plane/plane.md) at `5b2ad3079` has exponent $`O(n^{1/3}\log n)`$. I use its [capped hit identity](../tp-escape-plane/hit.md) at `1bc52e44d` and the same established bit theorem for well-bounded semidefinite slices. There are **no word intervals, supplied order or hidden mask weights in the test**. The [conditional ordering argument](order.md) at `c988d6d71` suggested the target degree. Its order selection problem is bypassed.

## Why the degree can be reset

Use $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`d=\binom k2`$, $`l=k+1`$. Assume $k$ sufficiently large, with fixed smaller cases covered by finite tables. A grid input gives integer pair entries $Y$, each of magnitude less than $`U_*=2^{dJ}`$, using [the exact comparison bounds](../tp-escape-residual/grid.md#statement) at `aacbdcb52`. Check nonnegativity and accept the zero array. For the remaining inputs divide by the mass $`m(Y)=\sum Y_{ij}/\binom r2`$ and write $z$ for normalized pairs and $h$ for their incident sums divided by $`r-1`$. Use Boolean **word** variables $x$ and

```math
 F(x)=1-\sum_i h_i x_i+\sum_{i\lt j}z_{ij} x_i x_j,\qquad
             \delta=\frac{1}{4r(r-1)dU_*}.
```

We need only these signs, by [the direct word formula](../../../../../objective-mixtures/MODEL.md). If a sign fails, some $`F(x)\le-\delta`$ by integrality before normalization, since $`r(r-1)m(Y)F(x)`$ is integral. If $Y$ is genuine, there are weights $`w_A\ge0`$ on masks of size $r$ summing to one with

```math
 F(x)=\sum_A w_A g(J_A),\qquad J_A=\sum_{i\in A}x_i,\quad
       g(j)=\frac12(j-3/2)^2-\frac18 .                                \qquad (2)
```

Fix such weights only for the proof. Write $`v=(1,x_1,\ldots,x_k)^\top`$, $`a_A=(-3/2,\mathbf1_A)^\top`$, so $`a_A^\top v=J_A-3/2`$.

Consider possible **violating words**. At each stage a matrix $B$ will give the necessary condition $`vv^\top\preceq B`$ for every actual violating word, without identifying any such word. On a genuine input, at least half the weight of the masks still needing certification satisfies $`a_A^\top B a_A\le 8l`$. Add this matrix inequality multiplied by a small word moment matrix to all subsequent tests. It gives a cap of order $`\sqrt k`$ on each of those masks **on squares**, so the degree in the cited lemma is only $`O(k^{1/4})`$. Keep each new inequality independently. Repeated conditioning at ever higher degrees would lose the bound.

## One fixed family of tests

Take

```math
 s=\lceil 2+4\sqrt l\rceil,\quad
 m=\max(8,\lceil 4\sqrt s\rceil),\quad t=m+2,\qquad
 T=\lceil\log_2(1/\delta)\rceil+2 .
```

Reduce all polynomials by $`x_i^2=x_i`$. Let $`u_b`$ be the column of characters $`\chi_S=\prod_{i\in S}(1-2x_i)`$ through degree $b$, including one. These are orthonormal under the uniform word law. Use real linear forms $L$ through degree $2t$, normalized by $`L(1)=1`$. Write $`M(L)=L(vv^\top)`$. Given the earlier matrices $`B_j`$, require

```math
 \begin{aligned}
 L(u_t u_t^\top)&\succeq0,\qquad 0\le b\le b_{\max},\\[0pt]
 L(F)&\le-\delta+b,\\[0pt]
 L\big((B_j-vv^\top)\otimes(u_{t-1}u_{t-1}^\top)\big)&\succeq-b I
                         \quad\text{for every earlier }j .            \qquad (3)
 \end{aligned}
```

Here $b$ is a single scalar allowance and $`b_{\max}=16l^2`$. In particular $`M(L)\succeq0`$ and $`\mathrm{Tr}(M(L))\le l`$, since $`L(x_i)=L(x_i^2)\in[0,1]`$. Every actual violating word obeying the earlier conditions gives an evaluation feasible with $`b=0`$. Only the following tolerance will be used:

```math
 C_*=(m+1)^2(s+1)^2 s^2 k^{2m},\qquad
 \epsilon=\frac{\delta}{64l(1+C_*)}.                                 \qquad (4)
```

### What a retained matrix pays

Suppose $`b\le\epsilon`$ and $`a_A^\top B_j a_A\le8l`$. On any word polynomial $f$ of degree at most $`t-1`$ test the last matrix on $`a_A`$ tensored with the character coefficient vector of $f$. With $`\|f\|_2`$ the uniform norm in mean square, this gives

```math
 L(((J_A-3/2)^2) f^2)\le 8l L(f^2)+ 2l b\|f\|_2^2 .
```

Indeed $`\|a_A\|^2\le2l`$. For $`u=J_A-3/2`$ and $`c=s-3/2`$ use $`2c(c-u)=(c-u)^2+c^2-u^2`$. The square term times $`f^2`$ is within the first matrix of (3). Since $`c^2\ge8l`$ and $`c\ge1`$,

```math
                    L((s-J_A)f^2)\ge-l b\|f\|_2^2 .                   \qquad (5)
```

We apply [the cap identity](../tp-escape-plane/hit.md#interval-and-boolean-squares) on just the labels of $A$ with the ambient and tested counts both $`J_A`$. In that proof the only potentially negative summands under $L$ are $`(s-J_A)D_i(J_A)^2`$, with $`\deg D_i\le m`$. All remaining square bases have degree at most $`m+2=t`$. To bound errors, the univariate identity there has a nonnegative polynomial $p$ on $`[0,s]`$ with

```math
       (s-j)\sum_i D_i(j)^2\le p(j)\le (s+1)^2
                    \quad(j=0,\ldots,m).
```

Indeed $`p(x)=g(x)(1-xQ(x)^2)`$ in the notation there, so at these integers $`0\le p(j)\le g(j)`$. Assume $`m\lt s`$. Interpolate each $`D_i`$ at $`0,\ldots,m`$. On $`[0,k]`$ the absolute interpolation coefficients are at most $`k^m`$ by the integer denominators. The triangle inequality on the whole vector gives $`\sum_i\|D_i(J_A)\|_2^2\le C_*`$ even though the count outside the cap can be large. Thus every such later feasible functional satisfies

```math
                         L(g(J_A))\ge-\delta/64 .                    \qquad (6)
```

This is a bound for an *individual mask* deduced from just the matrix retained for that stage. Its error does not accumulate with the number of later stages. The coefficients of the univariate identity do not occur in (3).

## Constructing the next matrix or certifying acceptance

Here is the precise center property needed. Given (3), either accept the input with a guarantee that no violating word survived, or produce a rational positive definite $B$ and, for the proof only, some feasible $`(\bar L,\bar b)`$ of (3) with $`\bar b\le\epsilon`$ and

```math
  vv^\top\preceq B\quad\text{at every surviving violation},\qquad
  B\preceq 8l(M(\bar L)+3\alpha I),\qquad
                        \alpha=1/(100l).                               \qquad (7)
```

This uses only polynomially many linear objective readings on the same slice (3). For $`Q=0`$ or $`0\preceq Q\preceq I/\alpha`$ query a feasible rational point within one of the maximum of

```math
            \mathrm{Tr}(Q M(L)) - P b,\qquad
                              P=(l/\alpha+2)/\epsilon .               \qquad (8)
```

If the returned score is below $`-1`$, accept. A surviving word would give nonnegative score with $`b=0`$. Otherwise the returned point has $`b\le\epsilon`$ by the trace bound. These conclusions allow equality at the threshold.

Start with a query at zero. Round the returned second moment entrywise and symmetrically with absolute error at most $`\alpha/(4l)`$ on a fixed dyadic mesh. Add $`2\alpha I`$ to the rounded matrix. Call this adjusted matrix $D$. It satisfies

```math
             M(L)+\alpha I\preceq D\preceq M(L)+3\alpha I .           \qquad (9)
```

With $C$ initially this $D$, repeat the query for $`Q=C^{-1}`$. If it has not led to acceptance and its returned score is at most $`8l-1`$, every surviving word satisfies $`v^\top C^{-1}v\le 8l`$ by the additive accuracy of one. Set $`B=8lC`$. This implies the first part of (7) by Cauchy–Schwarz. The second follows from (9) because $C$ is a convex combination of adjusted matrices from this stage. Use the same combination of the associated feasible functionals and allowances. **All belong to one input and one fixed system (3)**. This combines test points in a proof of a binary predicate. No candidate cone, factorization or decrease is averaged.

Otherwise use (9) on the new point and update $C$ to $`(1-\beta)C+\beta D`$, $`\beta=1/(2l)`$. Its determinant increases by a factor at least

```math
        (1-\beta)^{l-1}(1-\beta+\beta\,\mathrm{Tr}(C^{-1}D))
        \ge \tfrac12(1-\beta+\beta(8l-1))\gt 2                         \qquad (10)
```

for $`l\ge2`$. Use the nonnegative eigenvalues of $`C^{-1/2}DC^{-1/2}`$ and keep the constant and linear terms in the determinant expansion. Every $C$ is between $`\alpha I`$ and $`(l+3\alpha)I`$, so $`O(l\log l)`$ queries suffice. This proves (7).

## Halving on genuine inputs

Start with no matrices. At each of $T$ stages carry out the center test, accepting if it certifies acceptance and otherwise retaining its one new matrix. Use one final zero query with all these matrices, accepting if its score is below $`-1`$ and rejecting otherwise. A true violation is never lost. Indeed its evaluation is feasible with zero allowance at the start and (7) preserves that property at every step. This proves soundness on **every** signed grid encoding of a forbidden array.

Now suppose (2) holds. Call a mask paid if $`a_A^\top B_j a_A\le 8l`$ for some retained matrix. Write $R$ for the remaining family and $`u=\sum_{A\in R}w_A`$. At a stage returning a center, use the associated $`\bar L`$. Equation (6) on all earlier paid masks gives

```math
 \sum_{A\in R}w_A\bar L(g(J_A))
 \le-\delta+\epsilon+\delta/64\lt0 .
```

In particular $`u\gt0`$. By (2),

```math
         \sum_{A\in R} w_A a_A^\top M(\bar L)a_A\lt u/4 .
```

Hence at least half the remaining weight has $`a_A^\top M(\bar L)a_A\le1/2`$. For each such mask (7) gives $`a_A^\top B a_A\le8l(1/2+6\alpha l)\le8l`$. This proves the halving. The masks just used for the argument are never enumerated or observed. Even if all $T$ stages return centers, the unpaid mass is at most $`2^{-T}\le\delta/4`$. A final query not leading to acceptance would have $`b\le\epsilon`$. Since $`L(g(J_A))\ge-1/8`$ for *every* mask just by the square in (2), (6) gives

```math
        -\delta+\epsilon\ \ge\ L(F)
                 \ge-\delta/64-2^{-T}/8\gt-\delta/2 ,
```

a contradiction. Thus all genuine arrays pass, including those with arbitrarily disparate nonzero mask weights. The right side uses the **grid** separation scale only. No lower bound on an atom of the mixture is assumed.

## Bit size on the prescribed test

Use the established [Grötschel–Lovász–Schrijver result as stated by de Klerk and Vallentin, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2) for (8). It gives a rational feasible reading within the required additive error in bit cost polynomial in the input size, matrix and equation counts and the logarithmic radius ratio under the stated rational interior-ball hypotheses. Here are details for this use.

Use one block diagonal matrix comprising the matrices in (3) with the allowances on the left and scalar blocks for the three scalar inequalities. All entries are affine in the reduced moments and $b$. The cap blocks use degree at most $2t$. Every moment occurs in the first block since every set of size at most $2t$ splits into two of size at most $t$ and characters multiply by symmetric difference. The scalar $b$ occurs as a separate block. Thus a rational affine slice with these designated coordinates and equations for the remaining entries suffices. The signed grid, $T$, and the bit lengths in (4) and (8) are polynomial in $n$.

At uniform word expectation with $`b=b_{\max}/2`$, the first block is the identity. Every unrelaxed matrix in the last line of (3) is at least $`-lI`$, since pointwise $`vv^\top\preceq lI`$, the earlier $`B_j`$ are positive and the uniform character Gram is the identity. Also $`|F|\le 1+r+\binom r2`$ by normalization and nonnegativity. Thus this explicit rational point has an inner ball of radius $`1/2`$ relative to the affine slice in Frobenius norm. For an outer radius every reduced character moment has magnitude at most one by a two-by-two principal minor, and $`\|B_j\|\le 8l(l+3\alpha)`$ by (7). The product entries $`L(v_i v_h\chi_S)`$ have magnitude at most one by expanding the bits in characters with absolute coefficient sum one. Consequently radius $`100l^3`$ times the total matrix order suffices around the stated point. The total order is at most

```math
                  (Tl+1)\sum_{i=0}^t\binom ki+3
                           =\exp(O(k^{1/4}\log k)).
```

The compressed matrix $C$ has polynomial bit size. All rounded matrices use the **same** mesh, which may have $`O(\log l)`$ fractional bits. The updates in a stage take only $`O(l\log l)`$ steps with denominator $2l$ each. At the next stage start afresh. Matrix inversion by minors on $l$ coordinates therefore also uses polynomial bit size, uniformly over stages. The full precision output of one objective reading is not recursively supplied as data to the next. Only its comparison with the stated thresholds and its rounded second moments are needed. Thus one deterministic choice of the finite computations gives Boolean circuits of size as in (1) by unrolling the bit bound. No positive semidefinite block is being counted as one real linear inequality.

## Returning to the actual supports

Apply the resulting fixed Boolean test to each live initial block using [the two-list proof](wires.md) at `cf4cdcf12`. The comparison graph has polynomially many copies and blocks. A marked row forces a contradiction in each copy, either an interior digit or the forbidden terminal input. Each open winner has a successful copy with every initial reading genuine and zero-scale suffixes excluded by the guard. Choose its maximizing flows once. On the actual branch slots this gives one monotone circuit of size $`b_*`$ within (1). Gate demands supply at most one signed dimension per old slot and $`2b_*`$ nonnegative excess terms. For any other starting preimages use [the reverse comparison](../tp-price-shrink/supports.md#price-at-a-prescribed-lift) with additive polynomial overhead.

At the exhibited supports one physical shift has width at most $`2p+2b_*`$. It pays all facet rows at once, including unmarked rows unchanged. Charge the outer lift too, for total at most $`3p+2b_*`$. The [inner body and translation argument](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) then pays every paired column exactly at all genuine prices. Agreement at ties follows by closure of strict exposures, and the negative body includes all its own vertices, even ones never needed as strict winners. This proves (1).

This is a candidate hand proof using the linked comparison, cap and bit results. The center construction is a derivation here. Priority and independent verification are separate. The estimate still permits superpolynomial cost. A bottleneck for the next test is the factor of order $k$ in (7), which becomes a count cap of order $`\sqrt k`$ and then square degree of order $`k^{1/4}`$.
