# Two adaptive batches and the rank of observed signals

**Confirmed under the assigned hypotheses.** Let $`D_n=n(n+1)/2`$ and let $`C_n`$ be the hull of the binary words with their unordered distinct pair products. With the specified polynomial budgets and uniform ordinary depth $`o(n/\log^4 n)`$, every deterministic protocol approximating $`h_{C_n}`$ to absolute error one on all real inputs has worst-path incremental rank at least

```math
D_n-o(n^2).
```

I checked [two-round-faces at the assigned revision](https://github.com/amcnamara/research-complexity/blob/963e48fe4da1343454330ae6d804aa947f4d8c4f/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/fiber.md#L5-L54). A fixed fractional deficit leaves a single transcript carrying a correlation problem of order $`\Omega(n/\log^3 n)`$. One point of the proof is to preserve a choice among many blocks until the second observation rows are known. Another is to choose a sufficient price radius **before** hearing arbitrary real answers.

[Block construction and uniform inverses](blocks.md) · [Exposure, comparison and replay](checks.md)

## Model and proof by contradiction

Suppose along an unbounded sequence of orders every path has total rank at most $`D_n-\delta n^2`$ for a fixed $`0\lt\delta\lt1/4`$. Each batch observes a finite list of affine functions of the available signals. Its charge is row rank modulo older rows padded by zeros, in formal coordinates for raw prices and all earlier physical maxima, with constants dropped. Denote the charges by $`h_1,h_2`$. Decisions including stopping and arbitrary new constants depend only on answers. Missing batches can be padded with empty ones. Ordinary wiring is signed affine with arbitrary reuse and bypass. The final affine output can include one positive envelope described below.

Maintain an affine substitution from a box about zero in the current price coordinates to the original input. All previous answers are exactly constant on that box. Previously prepared signals are affine there. Up to one common affine term the true support equals

```math
\max_{1\le i\le j} h_{C_b}(v_i)
```

on $j$ independent blocks of order $b$, initially one block of order $n$. The following arguments justify the substitutions and the required incoming box sizes.

### Formal rank on an affine substitution

Let $O$ be the earlier formal row span and $H$ the span after adjoining the current readings. Write the formal signal vector on this box as $`a+Ax`$. Pulling rows back by $`A^\top`$ kills $O$, since earlier answers are constant on a box of positive radius. Thus the new slopes have rank at most $`\dim H-\dim O`$. Their common kernel has codimension at most the batch charge. In any substitution $`x=x_0+Iz`$ with image of $I$ in that kernel, all answers are equal to their values at $`x_0`$. The center itself need not be in the kernel. This gives the same subsequent choices, with no assumption on their regularity. [Batch.lean](Batch.lean) verifies these implications.

### Ordinary layers with unconstrained biases

Here is an independent version with a slightly larger binary register than in [the pin](https://github.com/amcnamara/research-complexity/blob/963e48fe4da1343454330ae6d804aa947f4d8c4f/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/fiber.md#L56-L73). Let $`B=\sum_g\binom{s_g}{2}`$ over physical maxima in one layer, including repeated slots. A zero-cost layer is affine. For $`B\gt0`$ spend

```math
k=\lceil\log_2(1+bB)\rceil
```

bits **per block**, with $`k\lt b`$ ensured by the eventual allowances. In each block let $`\pi`$ retain the first $`b-k`$ bits and their pairs. Write a vector of coordinates as a symmetric matrix $Z$, duplicating its off-diagonal entries, with prices still charging each pair once. Choose nonnegative integers $w$ and $c$ on the retained positions from zero through $B$, extending $c$ by zeros. Use the score

```math
a=(w,-1,-2,\ldots,-2^{k-1}),\qquad
u(Z)=-(bB+1)a^\top Za+c^\top Za .
```

At $`Z=xx^\top`$ the integer discrepancy $`a^\top x`$ can be made zero for every retained word by storing the weighted sum, at most $`bB`$, in binary. If nonzero, the score is at most $`-1`$ since $`0\le c^\top x\le bB`$. Hence all blocks have optimum zero with all the desired completions tied.

Substitute $`v_i=\lambda u_i+\pi^*z_i`$ for an outgoing box of radius $R$ in the maximum norm. Take $`\lambda\gt 8jD_b(R+1)`$ in advance. This protects the gap in every block. A slot comparison is $`\beta+\sum_i v_i(Z_i)`$. If every retained matrix vanishes the comparison becomes constant. Otherwise put $`m_*=\max_i\|\pi Z_i\|_\infty\gt0`$ using entrywise magnitude.

1. Choose a retained component of some $`Z_i a_i`$ containing a weight with coefficient of magnitude $`m_*`$. Along this weight, for fixed others, at most one integer gives magnitude strictly below $`m_*/2`$. The fraction of forbidden grid points is at most $`1/(B+1)`$. There are at most $B$ visible comparisons, so a common set of weights avoids them all.
2. Now $`\beta/\lambda+\sum_i u_i(Z_i)`$ has a tilt coefficient with magnitude at least $`m_*/2`$. Repeat the argument on the $c$ grid to obtain magnitude at least $`m_*/4`$ simultaneously. This remains valid for any bias, even one nearly canceling the square penalty.
3. Variation adds at most $`jD_b Rm_*`$ to each actual comparison. Thus every visible ordering is fixed. Ties that remain are constant throughout the box. One fixed winning slot represents each gate, including all its shared uses.

This counting argument is checked in [Grid.lean](Grid.lean). The incoming box can be bounded using just the dimensions, comparison cap and outgoing radius, since the scores belong to finite lists. Unused bits in a phase allowance can be deleted by a negative singleton center on those bits and zero extension of all remaining prices. This again gives equal offsets in every block.

The sharper simplex choice in the pin also works. In $q$ grid coordinates normalize a nonzero affine form by its largest absolute coefficient, including the constant. The integer simplex of total sum at most $B$ has the following property. Its points where the normalized magnitude is less than $`1/((q+1)!\,(B+1)^q)`$ lie in a proper affine hyperplane. Otherwise $`q+1`$ affinely independent such points give an augmented evaluation matrix with determinant of magnitude at least one. The cofactor bound would make every coefficient strictly smaller than one. Up to $B$ proper hyperplanes cannot cover that simplex. In the product of their equations take the leading coefficient in the last variable, recursively avoid its zeros, then spend at most the degree in that variable choosing the last integer. This proves the uniform margin in both steps even for the smaller register. The larger grid alone suffices for this review.

## Two successive restrictions

Let $L$ bound the ordinary bit loss in **each** of the three phases. For a uniform polynomial comparison bound $`P(n)`$ and a uniform depth bound $`d_0(n)`$ take

```math
L=d_0(n)\lceil\log_2(1+nP(n))\rceil=o(n/\log^3 n).
```

Layers may be arranged by maximum height inside each fixed phase, counting paths from constants. Bypassed signals remain available. No adaptive choice occurs inside a phase. Put $`N=n-L`$, $`s=t-L`$ and $`d=m-L`$. Use the [packing parameters](blocks.md) $`M,J,u,A`$ and set

```math
q=2s+16(s-1)M(m).
```

We will have $`s\ge3`$, $`d\ge1`$, $`N-u\ge r`$ and

```math
D_n-D_N + A + J(D_t-D_s+q)\le\delta n^2. \qquad (1)
```

### First batch

Apply the ordinary procedure and pad to order $N$. The first slope kernel $K$ has dimension $`c\ge D_N-h_1\gt A`$ by (1) and the assumed deficit. [Packing](blocks.md) yields one face with integral exposing score $`u_F`$ and $`j=\lceil(c-A)/D_t\rceil\le J`$ independent blocks of order $t$. Substitute $`\lambda u_F+I(v)`$ with $I$ valued in $K$. The first answer is now exactly fixed. The finite gap and the bounded inverse ensure that on the desired box the true support has just the stated maximum form up to an affine term. Perform all ordinary operations selected by this answer up to the next read, retaining $j$ blocks of order $s$.

### Second batch

Only now do we know these rows. For their common kernel $`K'`$ of slopes on the $j$ blocks,

```math
\begin{aligned}
\dim K' &\ge jD_s-h_2\\[0pt]
 &\ge D_N-h_1-A-j(D_t-D_s)-h_2\\[0pt]
 &\ge Jq\ge jq .
\end{aligned}
```

The block projections together separate points, so some block has projected rank at least $q$. There may be no nonzero variation supported solely on that block.

In this projection set all $s$ singles and the $`s-1`$ pairs incident to the first bit to zero. The remaining edge readings span dimension at least $`16(s-1)M(m)`$. Apply [independent sums](blocks.md#internal-and-cross-sums) to these coordinate functionals on the restricted space. The $m$ groups give arbitrary single and pair coefficients when each group is identified to one bit, unused bits vanish and the first bit is one.

For each block and grouping, form a linear map on **all** current block prices that reads the nonconstant coefficients on these assignments. The previous paragraph proves at least one such map is onto on $`K'`$. It suffices that the restricted variations lift to $`K'`$ with arbitrary changes elsewhere. Every subspace of dimension at least $`jq`$ has this property. The [uniform inverse argument](blocks.md#uniform-inverse-check) now gives a choice with bounded right inverse into $`K'`$. Its output may include singles and incident prices. Their contributions on the chosen assignments are already included in the map, except for the constant, which is linear in the variable prices.

Use zero centers on the other blocks. In the chosen block give its first bit reward one, penalize unused bits other than the first, and subtract squared disagreements along a path in each group. The optimum one has unit gap to the other blocks and to excluded words. Use a large multiple of this center plus the lifted variations. This choice precedes the second answers. Since the right inverse is bounded, the gap dominates the variations in **all** blocks on the requested box. The resulting answer is constant and the support is $`h_{C_m}`$ plus an affine term. The ordinary suffix and padding give order $d$.

### Why the order of choices is valid

For a bounded perturbation in a finite generator hull an exposing multiplier greater than twice the maximum absolute perturbation divided by the positive gap suffices. At each batch the centers belong to a finite list and a uniform inverse bound holds over the possible spaces. For ordinary layers the explicit bound above is uniform even over biases. For fixed $n$, all relevant block dimensions, positive-cost layer counts and paid comparisons have finite ranges. Zero-cost wiring needs no extra radius. Starting with any finite terminal radius, take sufficient incoming radii backwards, maximizing over those ranges. The initial real input domain permits this box.

Now make the substitutions forwards. Only the actual first answer selects the middle phase. Only the actual second answer selects the suffix and envelope. Each choice is executed on a nonempty box with exactly the specified earlier answers. Termination on every input excludes an infinite string of free operations on this fixed transcript. There is no bound here on the binary precision of the resulting original prices.

### Paying for the lost dimensions

Put $`\ell=\lceil\log_2(8n)\rceil`$. Choose small positive constants $`\alpha,\beta,\gamma`$ in that order and take

```math
r=2^{\lfloor\log_2(\alpha n/\ell)\rfloor},
\qquad t=\lfloor\beta n/\ell^2\rfloor,
\qquad m=\lfloor\gamma n/\ell^3\rfloor.
```

For large $n$, $`J\le3n^2/t^2=O(\ell^4)`$ and $`a=\log_2 r\le\ell`$. The three potentially leading costs, divided by $`n^2`$, satisfy

```math
\frac{6Nar}{n^2}\le6\alpha,\qquad
\frac{64M(t)N^2}{rn^2}\le32768\,\frac{\beta}{\alpha},\qquad
\frac{16J(s-1)M(m)}{n^2}\le24576\,\frac{\gamma}{\beta}.
```

For the last bound use $`s\le t`$ and $`m\ell/t\le2\gamma/\beta`$. Choose each displayed upper bound below $`\delta/8`$. Then $`N-u\ge r`$ eventually. The other costs are lower order by $`N(J+1)+N^2/r+1=o(n^2)`$, $`D_n-D_N\le nL`$ and $`J(D_t-D_s+2s)\le Jt(L+2)=o(n^2)`$. This proves (1) and leaves $`d=\Theta(n/\ell^3)`$.

## Terminal envelope at error one

Here is a direct check that also removes the additive two in the pinned inequality for this terminal experiment. Let $`b_*`$ be the uniform polynomial cap on final inequalities, rounded up to at least one. Put $`T=64 b_*^2(d^2+1)`$ and ask for terminal radius $`4d^2T`$. On this one transcript the output, adjusted for the affine target offset, is

```math
H(v)=\max_{y\in P}\{c_y+\ell_y(v)\},
\qquad |H(v)-h_{C_d}(v)|\le1 .
```

Here $P$ is a single nonempty polyhedron with $`b\le b_*`$ inequalities and free equations. Both the intercept and linear coefficients are affine in $y$. Substitution of the ordinary signals preserves this form. A purely affine output is included using a singleton with zero inequalities.

For each $`x\in\{0,1\}^d`$ write $`p(x)`$ for its correlation vector. Put $`z_x`$ equal to $`2d^2(2x_i-1)`$ on the singles and zero on pairs. Choose **one** optimizer $`y_x`$ at $`Tz_x`$. At zero and twice that price its same affine form lies below $H$. Since it attains at the center, this gives $`-3\le c_{y_x}\le1`$.

For nonempty $`A\subseteq[d]`$ put $`w_A`$ equal to one on its singles and minus two on its internal pairs. Its norm in $`\ell_1`$ is $`|A|^2`$. At $`z_x\pm w_A`$ the same target vertex wins since the original gap is at least $`2d^2`$. Comparing the column optimizer to the two perturbed values gives

```math
\left|\ell_{y_x}(Tw_A)-T w_A\cdot p(x)\right|\le2 .
```

Use as matrix entries the nonnegative slacks of the inequalities $`c_y+\ell_y(Tw_A)\le H(Tw_A)`$ at the chosen columns. For $`k=|A\cap\mathrm{supp}(x)|`$ the target score is $`2k-k^2`$ and its maximum is one. Thus the slack differs from $`T(1-k)^2`$ by at most six. For the empty row sum the slacks at $`Te_1`$ and $`-Te_1`$ on a single coordinate. The slopes cancel, so this differs from $T$ by at most eight.

Each probe inequality is attained. Affine Farkas represents its slack on $P$ by a nonnegative combination of the $b$ defining inequality slacks and a nonnegative constant. Equations vanish, and tightness forces the constant to be zero. For the empty row add those two representations. Hence at most $b$ nonnegative rank-one terms suffice, with no boundedness assumption on $P$.

Each disjoint entry exceeds $`T/2`$, so $`b\gt0`$ and some term contributes more than $`T/(2b)`$. Assign it to that term. Take the rectangle of the rows and columns of the assignments to each term. The two cross contributions for any two assigned positions multiply to the product of their assigned contributions. Each is bounded by $`T(d^2+1)`$. If either cross had singleton intersection, its contribution would be at most eight, impossible since

```math
\frac{T^2}{4b^2}\gt 8T(d^2+1).
```

By the disjoint-pair count in [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), such a rectangle covers at most $`2^d`$ disjoint pairs. Covering all $`3^d`$ pairs forces $`b\ge(3/2)^d`$. [Probe.lean](Probe.lean) checks the scalar implications. The chosen $d$ makes this exceed every fixed polynomial in $n$, giving the contradiction.

## Interpretation

The conclusion is a lower bound. The formal rank can exceed the raw dimension because maximum values have separate symbols. Reading every raw price in one batch and evaluating the support in the unrestricted answer computation attains rank $`D_n`$. Thus this observation charge by itself gives no lower bound on work performed on the answers, and it gives no conversion from a general pair of small lifts to a low-rank protocol. The real-box promise matters. On a prescribed finite price set even one generic affine observation separates all its members.
