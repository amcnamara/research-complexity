# Price ceilings after the digit construction

**TRANSFER · scope of the method.** The [separate reductions](transfer.md) survive the refutation of the quadratic query target. This note gives the two ceilings and tests a possible repair that would keep all price coordinates, coefficient signs and independence of a chosen list. Even this repair admits subquadratic lists. It omits the constraints that produce the signs or tight rows.

## What can be inferred

Use $`u=\lfloor n/5\rfloor`$, $`r=\lceil 5\log_2 u\rceil`$, $`b=\lfloor n/(2r)\rfloor`$. Put $`\delta=3-\log_2 7`$ and $`\eta(v)=(\log\log v/\log v)^\delta`$ at large $v$. All logarithms are binary.

[CONSTRUCT, equations (2)–(4)](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) gives $`T(u)=O(u^2\eta(u))`$. [TENSOR's parallel observation](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) pairs length-blocks in a matrix product with the digits. See also [INFORMATION's binary version](https://github.com/amcnamara/research-complexity/blob/2546aa44c06618c9db0788f19a602aa12f364be5/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-information/proof.md). These are author constructions at the cited revisions. The computation below uses CONSTRUCT. The [independent transfer verdict](https://github.com/amcnamara/research-complexity/blob/bdbe4b7ebf9e985aafd91182e8954164729638d0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-check.json) covers the two pre-launch inequalities only.

| Physical model | Lower bound proved | Upper bound on the transferred **right side** |
|---|---|---|
| Signed graph, including uniform bounded error | $`G(n)\ge bT(u)`$ | $`bT(u)=O(n^3\eta(n)/\log n)=o(n^3/\log n)`$ |
| Fixed pair, already the positive lift | $`V(n)\ge P_+(n)\ge bT(u)`$ | $`bT(u)=O(n^3\eta(n)/\log n)=o(n^3/\log n)`$ |

Indeed $`u\sim n/5`$, $`b\sim n/(10\log_2 n)`$ and $`\eta(u)\sim\eta(n)`$. The graph's two columns per gate affect only the storage split. The positive lift uses one column per row, with no loss from the other summand. Neither upper estimate bounds the corresponding physical minimum from above. Actual deletions can exceed the shortest dictionary lists. In particular a physical lower bound of the top order by another argument remains possible.

| Hypothesis on the unrestricted minimum | Circuit implication | Lift implication | Status of the premise in these arguments |
|---|---|---|---|
| $`T(u)=\Omega(u^2)`$ | $`G(n)=\Omega(n^3/\log n)`$ | $`P_+(n),V(n)=\Omega(n^3/\log n)`$ | Refuted by the author construction |
| $`T(u)=\Omega(u^2/\log u)`$ | $`G(n)=\Omega(n^3/\log^2 n)`$ | $`P_+(n),V(n)=\Omega(n^3/\log^2 n)`$ | Open here |
| $`T(u)=\Omega(u^{3/2})`$ | $`G(n)=\Omega(n^{5/2}/\log n)`$ | $`P_+(n),V(n)=\Omega(n^{5/2}/\log n)`$ | Open here |

For each row substitute its own power of $u$ and logarithm and multiply by $b$. In particular $`\eta(u)\log u\to\infty`$, so the two lower thresholds are compatible with the construction. A nonzero query has $`\dim E_a=u`$, giving $`T(u)\ge u`$ and hence only $`\Omega(n^2/\log n)`$ this way. An order improvement over the [reviewed counting bound](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of $`\Omega(n^2\log n)`$ by the displayed right side requires $`T(u)=\omega(u\log^2 u)`$. No class conclusion follows.

## What if the entire price must be a positive sum?

Here is a further adverse example. For any fixed $`0\lt\epsilon\le1`$ and all sufficiently large $u$, one can use $`o(u^{2+\epsilon})`$ fixed vectors in the **original price coordinates**. For every query $a$ there is one list of $`O_\epsilon(u^2\eta(u))`$ linearly independent vectors from this dictionary that expresses

```math
             w=- (a^\top x-U)^2+(a^\top x-U)z^\top y
```

simultaneously for all $`\|z\|_1\le1`$, using strictly positive affine coefficients summing to one. Prices mean the vectors after bit-square reduction. On the boundary the algebraic identity still holds, though the exposure proof needs the open ball. For (3) of the transfer, evaluate at $`z/c`$ and multiply the coefficients by $c$. The claimed storage includes all signs, choices and auxiliary coordinates. In particular it fits the cubic cap. The example makes no change to the number of labels.

### Fixed groups of alternatives

Use CONSTRUCT's power of two $`t=2^d`$ minimal with $`t^t\ge u^4`$. Change the bundle size to $`g=\lfloor\epsilon\log u/\log(2t^2+1)\rfloor`$. For large $u$ we have $`t=\Theta(\log u/\log\log u)`$ and $`g=\Theta_\epsilon(t)`$. Hence

```math
 s=\left\lceil\frac{u}{tg}\right\rceil\space
   \left\lceil\frac{u}{t}\right\rceil 7^d\space
   =O_\epsilon(u^2/t^\delta)=o(u^2).
```

There are $s$ groups, one per tile and leaf, with at most $`(2t^2+1)^g\le u^\epsilon`$ alternatives each. Selection chooses exactly one matrix per group as a function of $a$. To see why the reduction in $g$ is harmless, in each row tile form $g$ digit matrices of side $t$, one per bundle coordinate. Multiply each by the **same** matrix with entries $`t^k z_j`$ from the column tile, with $k$ the zero-based digit index. Pad both banks by zeros. A leaf of the seven-product identity has one right factor common across all $g$ products. Each of the $g$ left factors sums at most $t$ signed digits, so has magnitude less than $`t^2`$. The vector of these left factors selects the table entry containing the leaf output pattern scaled at each bundle coordinate by that left factor. Multiplying by the common right factor and summing leaves reconstructs $`az^\top`$. The ceiling counts include partial tiles. All selected matrices are fixed across $z$.

### Restoring every coordinate

Let $`p=-U^2`$. Form $`k=2s+2u`$ groups for $`w-p`$.

* In $s$ groups, send each matrix $D$ to the price of $`x^\top D y`$, using the preceding selection and coefficients.
* In a second copy, send $D$ to the price of $`-x^\top D x`$. Evaluate the same representation at the second vector $a$ to get $`-(a^\top x)^2`$. This linear identity holds for any second vector. The restriction on $z$ concerns exposure only.
* Use one fixed alternative per remaining group for the prices $`Ux_i`$ and $`Uy_j`$, with coefficients $`2a_i`$ and $`-z_j`$, respectively.

Thus the residual lies in the span of the $k$ selections with affine coefficients. No residual vector involves a pure register price or a price involving only $y$. In the latter unused coordinates choose independent units $`e_1,\ldots,e_{k-1},f_1,\ldots,f_k`$. They fit because $`2k-1=o(u^2)`$ and $`u(u+1)/2`$ such coordinates are available. Add $`f_i`$ as a dummy alternative in group $i$.

For each $a$ retain a basis of the selected residual vectors, replacing every other vector by its group's dummy. Denote the resulting independent vectors by $`v_1,\ldots,v_k`$. The expansion $`w-p=\sum_i\beta_i(z)v_i`$ still has affine coefficients by fixed linear change of coordinates, with zeros on dummies. All basis choices can be fixed in advance for the finite grid. Choose one real $`M\gt k\max_{a,i,\|z\|_1\le1}|\beta_i(z)|`$ before any actual query. This is finite by compactness. No cost is charged for precision.

### Independent positive choices on the whole ball

Set $`q_i=e_i`$ for $`i\lt k`$ and $`q_k=-\sum_{i\lt k}e_i`$. For **each alternative** $v$ of group $i$, store the two price vectors $`p+q_i\pm Mv`$. Storage is at most $`2(2su^\epsilon+2u+k)=o(u^{2+\epsilon})`$. For a query take both vectors for the chosen $`v_i`$ in every group. With matching signs give them coefficients

```math
       \lambda_{i,\pm}(z)=\frac{1}{2k}\pm\frac{\beta_i(z)}{2M}.
```

Both are positive, their sum per pair is $`1/k`$ and their signed difference recovers $`\beta_i(z)/M`$. The contrasts cancel, yielding exactly $w$. The $`2k`$ chosen columns are independent. Taking pair averages and scaled differences gives $`p+q_i`$ and $`v_i`$. The latter are independent in disjoint coordinates from the former. A relation among the former forces all coefficients equal by the $e$ coordinates, then zero by the nonzero $p$ component.

Thus reducing the cap even to a fixed power strictly between quadratic and cubic does not repair this full-price argument. The construction uses two **different dictionary entries** per selected alternative. They can be counted as separate positions. It does not assert that both slots of one physical maximum can be used.

### What is still missing

The displayed lists do not prescribe the forward signs of one triangular gap system. Nor do they yield normals tight simultaneously on the required optimizer preimages. For example, as native objectives the two vectors of a selected pair cannot both be constant on the winning face for nonzero $a$. Their average $`p+q_i`$ takes different values there with $`y=0`$ and $x$ either zero or a singleton of positive weight. The register is then zero or that weight. This also prevents simultaneous native tightness on the sum face by adding the same winning point of $Q$. A section of an arbitrary lift need not preserve that native interpretation. The example leaves realizability by extended representations open. A stronger transfer must retain additional restrictions, for example feasibility before applying the section.

## Exact small checks and controls

[stress.py](stress.py) uses standard-library integer and rational arithmetic. Run `python3 -B "$d/stress.py"` with `d` as in [the proof](transfer.md). The two-label tests below use $`u=2`$ per bank for the identities. They make no asymptotic inference.

1. In row-major order, stack the maps $`a^\top\otimes I_u`$. The matrix with flattened dictionary rows is the right factor. Left rows are the decoder coefficients extended by zeros. The charge is the **union** of their supports per block. Conversely such a factorization supplies the store and selection. One output costs at most $u$ with coordinates and any family of at most $`u^2`$ queries fits by storing all $u$ outputs per query. The digit selection above works for the whole grid.
2. For $j$ readings the space of $a$ with $`E_a`$ covered has dimension at most $`\lfloor j/u\rfloor`$, since independent queries contribute independent copies of $`\mathbb R^u`$. Pivot coordinates bound its grid count by $`K^{\lfloor j/u\rfloor}`$. Already $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt K^u`$ for large $u$, so independent summation cannot reach even the minimum planned milestone. The script checks this failure at four lengths.
3. Set $`h=\lfloor u/2\rfloor`$. For some query every output column requires more than $h$ dictionary columns, since the exceptional fraction is at most $`u(u^3)^h K^{h-u}\lt1`$ for large $u$ by the same pivot estimate and padding. At most $q$ nonzero columns per matrix then gives $`u(h+1)/q`$ readings. The unrestricted case allows $`q=u`$. At the full cap of eight readings the script uses dense matrices with entries $`(1,t,t^3,t^2)`$ for $`2\le t\le9`$. Dual Lagrange polynomials decode both outputs using the same four entries, all four active on each output for $`a=(1,1)`$ despite the unwanted-column zeros. Polynomials of degree below four vanishing on the selected parameters give all annihilators. The single test $`z=(1,23)`$ agrees with simultaneous containment on all 65,536 query/list pairs. The worst minimum is four for this dictionary.

The script also checks 49,365 starting lengths, all 131,072 word scores in the two-bank example with a five-bit register, and 1,024 extreme-point reconstructions with two choices of an independent 24-vector list. This last toy calculation supplies spare contrast coordinates separately and tests a duplicate or zero alternative. Only the asymptotic proof above uses the actual unused coordinates and proves the full-price storage estimate. No formal check of the digit theorem or the full-price example is claimed here.
