# One common addition for sharing regional coefficients

**Supervisor · mixtures-jan01 · 1 January 2027 · [slack and pin](../../../../../OBLIGATIONS.md).** At `dca0c1719d82c775b694827b685c22d0b631628e`, [KERNEL](../tickets/om-kernel-bases/separation.md) gives an exponential obstruction to sharing even optimized local bases on a supplied body. Its [joint variant](../tickets/om-kernel-bases/joint.md) assumes a successful input. I get a different conclusion **after changing the body**, with a qualification on lower-dimensional cells. The proof uses the external preprint input of [the local review](../tickets/om-check-local/review.md). The review did not test this transfer.

**Result.** One polynomial-size body $H$, fixed by the display alone, suffices. Starting with any physical witness of costs $a,b$, add $H$ to the negative body. There are now exact regional bases of ordinary size whose shifted coefficients across **all** vertices together use the original $b$ functions plus at most the lift cost of $H$. Even the shift can be one common number. A basis need only work on its vertex's own winning region, including every tie. Empty regions are allowed and their losing columns are still charged.

Consequently the minimum under this convention and $B$ are polynomially equivalent. A lower argument using only **full-dimensional** region constraints and their shared coefficients would survive this convention. It would have to survive the addition, too. This is no bound on $B$ without a starting witness, and the additive polynomial may exceed the counting-order budget.

## The parameter

Use only the [fixed common-zero display](../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$, and $`d=\binom k2`$. Take the vector $w$ of label-pair frequencies. Write $`g_x(w)=G_\lambda(x)`$ for word $x$. These are linear forms on the pair space. Mode $00$ pair words give the coordinate forms and the masks span this space by the [pair calculation](../tickets/om-check-local/review.md#coordinates-and-the-two-small-layers). The target map $`g:w\mapsto (g_x(w))_x`$ is injective. All actual frequencies come from probability mixtures of masks. Their losses are nonnegative, with $`g_0=0`$.

For a body $R$, at each vertex $v$ take a basis $`F_{vi}`$, $`1\le i\le d`$, of the linear span of the target **rows**, with all entries nonnegative. Write the identity

```math
             g_x(w)=\sum_i c_{vi}(w) F_{vi}(x)                         \qquad (1)
```

with its unique linear coordinate forms. Take one $`M\ge0`$ for which the matrix on all mixtures and all $(v,i)$,

```math
             c_{vi}(w)+M T^R_\lambda(v),                               \qquad (2)
```

is nonnegative. This forces all coordinates to be nonnegative whenever $v$ wins. At a vertex with a full-dimensional region, (1) is a minimum-width target factorization there. At a vertex with a smaller region the same global identity is required, with signs controlled by (2) everywhere. There is no additional demand for that particular basis to work on an entire larger region.

Let $J$ minimize lift cost plus nonnegative rank of (2) over these choices. For a fixed $`p(n)=n^{O(1)}`$ I obtain

```math
                       B/2\le J\le B+2p(n).                             \qquad (3)
```

## A fixed auxiliary body and its bases

Here is the step beyond minimum rank on actual cells. For the purposes of the finite cone alternative, use

```math
             X=\{y\in\mathbb R^d:g_x(y)\ge0\text{ for every word }x\}.
```

A vector here is a linear test on word columns. In particular all its pair coordinates are nonnegative. It need not be a mixture. These tests neither add rows to the problem nor require any additional objective family. They prevent a hidden sign error when passing back to the original dictionary.

Use exactly the [SWITCH comparison body](../tickets/om-switch-local/local.md) in the pair slots, of cost $p(n)$. Call it $H$ and write $`l_h`$ for the linear pair reading of its vertex $h$. For each such vertex consider the polyhedral cone

```math
             X_h=\{y\in X:l_h(y)-l_j(y)\ge0\text{ for all vertices }j
                         \text{ of }H\}.
```

**Claim.** There is a basis $`z_{h1},\ldots,z_{hd}\in X`$ of pair space whose nonnegative cone contains $`X_h`$. This holds even when no actual mixture selects $h$.

The input to the claim is the residual property from [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19), applied to the zero function. I use the pointwise statement for nonnegative vectors, before restriction to the mixture simplex. See the [independent source check](../tickets/om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` for the exact hypotheses. It reviewed `f3280aebbcf669d73a6d2855a89386d02aa496e0`. The later `44004eeb7de810d77bfb8cfa4e45a647eddef017` clarifies the singleton layer and the support discussion. The pair formula and the comparison body here agree.

For clarity, write $`g_x(y)=b_x^\top y/L`$ with $L=r(r-1)$, integer $b_x$ and $`\|b_x\|_1\le H_0=2dU`$ for the least power of two $`U\ge(n+2)^2`$. Put $`C=2(8H_0+1)`$. On $X_h$ the support sum of the comparison body is the one linear form $l_h$. All its individual convex summands have zero convexity gap on segments there. Thus all the retained signals are affine there, just as on a mixture cell.

Unless $`X_h=\{0\}`$, one of the finitely many successful labels in the [spanning argument](../tickets/om-check-local/review.md#a-single-cone-on-the-closed-cell) holds on an affinely spanning subset of $X_h$ containing a nonzero point. Indeed a finite union of proper affine subspaces cannot contain a relative open set. For that label write the residuals as

```math
 R_0=y,\qquad a_i=\|R_{i-1}\|_\infty,\qquad
 R_i=q_i R_{i-1}-a_i v_i,\qquad R_s=0,\qquad
 C a_{i+1}\le a_i\quad(1\le i\le s\le d).
```

Here $q_i$ are positive integers and $v_i$ are integer vectors. The identities hold throughout $X_h$ by affinity. The inequalities hold because the positive parts of their violations were retained and vanish on the spanning set. At one successful point all the displayed contractions are strict and $a_i$ for $`i\le s`$ are positive.

Set $`P_i=\prod_{j\le i}q_j`$, $`Z_0=0`$ and $`Z_i=v_i+Cq_i Z_{i-1}`$. [SWITCH (2)](../tickets/om-switch-local/local.md#positive-coefficients) yields

```math
               y=\sum_{i=1}^s \frac{a_i-Ca_{i+1}}{P_i} Z_i .
```

Each $Z_i$ belongs to $X$. At the successful point, the first nonzero $`b_x^\top v_i`$ is a positive integer since $`b_x^\top y\ge0`$ and $`|b_x^\top R_i|\le H_0 a_{i+1}\lt a_i`$. Later increments have magnitude at most $`H_0 q_i`$ since $`\|v_i\|_\infty\le q_i`$ by integrality and contraction. Thus a positive prefix stays positive. This sign argument needs only membership in $X$.

**Independence matters here.** At the successful point choose an index $j_i$ with $`|R_{i-1,j_i}|=a_i`$. The residual identity and strict contraction force $`v_{i,j_i}=\pm q_i`$ with the corresponding sign. The new residual vanishes there. A zero coordinate stays zero because its next integer increment has magnitude strictly below one. Thus $`v_{t,j_i}=0`$ for $`t\gt i`$. These triangular pivots imply independence of the $v_i$, hence also of the $Z_i$. Extend by actual pure mask vectors until they form a basis, possible by spanning. If $`X_h=\{0\}`$, use just a pure basis. This proves the claim for all vertices at once. The argument places no bound on their number.

## Paying the coefficients from a supplied table

Take $`F_{hi}=g(z_{hi})`$. Its coordinates $`c_{hi}`$ in (1) are nonnegative on $X_h$. By the finite homogeneous cone alternative there are nonnegative constants $`A_x,B_j`$, depending on $h,i$, with

```math
          c_{hi}=\sum_x A_x g_x+\sum_j B_j(l_h-l_j).                   \qquad (4)
```

Indeed these are exactly the defining halfspaces of $X_h$. Using only the actual mixture rows at this step could introduce linear forms nonnegative on the mask polytope for which we have no factors. This is why the larger test cone was needed.

Fix $M$ at least every $`A=\sum_x A_x`$ and $`B'=\sum_j B_j`$ over the finitely many choices. It depends on the display and the fixed choices for $H$, independently of the input body and factorization. Suppose $Q$ has lift cost $a$ and the full joint table has width $b$. Put $R=Q+H$. For **every** pair of vertices $q,h$, whether their sum is extreme or not, write $`u=T^Q_\lambda(q)`$, $`t_j=T^H_\lambda(j)`$. On actual mixtures (4) gives

```math
 \begin{aligned}
 c_{hi}(w)+M(u+t_h)
    &=\sum_x A_x\big(G_\lambda(x)+u\big)+(M-A)u\\[0pt]
    &\quad+\sum_j B_j t_j+(M-B')t_h .                                  \qquad (5)
 \end{aligned}
```

All terms are paid. The first line uses the **same** $b$ row functions as the given table, including its zero-word column. The second uses only the $p(n)$ negative lift slacks of $H$ via one fixed preimage per vertex and supporting multipliers. Thus even this complete array has width at most $b+p(n)$. The coefficients in (4) need no extra row slots, irrespective of their support or size. No continuity or choice of signs for old kernel corrections has been assumed.

Fix a decomposition of each vertex of $R$ and take its $H$ basis. Every actual support deficit there is $u+t_h$, including ties. The product lift costs $a+p(n)$. This proves the upper estimate in (3). The same algebra also takes a full abstract list of offsets of width $b$ to the array indexed by that list and $H$, at width at most $b+p(n)$. The original list may still lack a cheap physical hull with all its extra columns. This distinction preserves the [minimum-row obstruction](2027-01-01-minimum-rows.md).

## Recovering the actual joint costs

For the lower estimate of (3), suppose $R$ costs $a'$ and (2) has width $b'$. Use the residual calculation of [KERNEL](../tickets/om-kernel-bases/dilation.md) with the weaker hypothesis (1). Fix a common positive $`\gamma\ge M\sum_i F_{vi}(x)`$ over all vertices and words. Then

```math
 \begin{aligned}
 G_\lambda(x)+\gamma T^R_\lambda(v)
   &=\sum_i F_{vi}(x)\big(c_{vi}(w)+M T^R_\lambda(v)\big)\\[0pt]
   &\quad+\left(\gamma-M\sum_i F_{vi}(x)\right)T^R_\lambda(v).
 \end{aligned}
```

The second line uses just $a'$ shared row functions. The body $`\gamma R`$ costs $a'$ and its actual joint width is at most $b'+a'$. This covers every losing vertex as well as ties. The preimage and multiplier arguments permit free equations and unbounded fibers. Hence $`B\le2a'+b'`$. No statement about arbitrary objectives follows. The transfer from the full lift still goes only from that price to an upper bound on $B$.

## Scope of the distinction

[KERNEL's marker test](../tickets/om-kernel-bases/marker.md) forces its charge on full cells, so the weaker definition still encounters that particular obstruction on the **specified body**. Here a table on that body, if supplied, pays (5) on a changed body. The separation [under review](../tickets/om-kernel-bases/separation.md) at `94f5db634625d51b31b1ee885ff7ae80967616ef` tests a stronger convention. It requires the basis even of a boundary-only or never-winning vertex to come from some containing full cell. The later input application `c5d164247d85b1c687ad98d258271d3a718d7548` and the [joint extension](../tickets/om-kernel-bases/joint.md) at `47ae6e80c649ba0abff772ee2a7eb9f54197bb5e` are separate. I have not established the upper estimate for that stronger convention.

A concrete reason to distinguish these statements already occurs at $r=2$. Use probability coordinates $w_i$ on the fifteen pairs. Take three auxiliary readings $`0,-w_1,-\sum_i w_i`$ and an old segment with readings $`0,w_3-w_4`$. The second auxiliary vertex wins only at $`w_1=0`$, the third never wins. At the second vertex replace the first standard basis vector by $`e_1+e_2`$. Its second coordinate form becomes $`w_2-w_1`$. It is nonnegative wherever needed, and a unit shift pays it. But it is negative somewhere on **each** full cell of the sum, for either sign of $`w_3-w_4`$. Thus this prescribed basis cannot be inherited from a full cell. Other choices work in the example. It tests the inference, without separating the two optimized minima.

## Checks and priority

[SharedRegions.lean](SharedRegions.lean) checks four steps, the pivot, triangular independence, the common shift and the final payment. Lean at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [Exact arithmetic](shared_regions.py) checks both full regions, the boundary and empty cases on 123 prices, with 188,928 word and vertex entries including 86,272 strict losses. The two-label control tests the identities, not the preprint construction. The cone transfer, application of the external input and cost comparison are by hand. The nearest comparisons are the cited SWITCH and KERNEL results and [GROUP's redesign](../tickets/om-group/local.md) with [its separate review](../tickets/om-check-regions/review.md). No independent verdict or priority claim for this result. Price growth beyond the counting floor remains open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/shared_regions.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SharedRegions.lean")
```
