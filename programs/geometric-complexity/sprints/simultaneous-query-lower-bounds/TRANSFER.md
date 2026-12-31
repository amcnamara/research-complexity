# The dimension lost on deleting one Fourier level

**Proposed test for independent review.** This is a route to the simultaneous lower bound. The conjectural inequality in the sprint is outside the opening review.

## The test space

On $`X=\{-1,1\}^m`$ use uniform measure. Take an arbitrary finite list $`v_1,\ldots,v_L:X\to\mathbb R^j`$ of vector functions. Charge

```math
 s=\sum_i\Pr_x[v_i(x)\ne0].
```

Write $`V=\mathrm{span}_{\mathbb R}\{v_i\}`$ as a space of functions. Put $`\mathcal H_1=\{x\mapsto W^\top x: W\in\mathbb R^{m\times j}\}`$. The projection $`P_1`$ keeps just the Fourier coefficients at singleton subsets. Thus $`(P_1 v)(x)=\sum_{r=1}^m x_r\mathbb E_z[z_r v(z)]`$. Stack the functions as columns of a real matrix $A$, using one row per pair of a sign word and an output coordinate. Let $R$ stack $`v_i-P_1v_i`$.

**A. Exact dimension and realization.**

```math
 \Delta=\mathrm{rank}(A)-\mathrm{rank}(R)
      =\dim(V\cap\mathcal H_1).
```

Indeed the second matrix spans the image of $`I-P_1`$ on $V$, whose kernel there is the intersection. The map $`W\mapsto(x\mapsto W^\top x)`$ is injective by orthogonality of the signs. Its inverse image of the intersection is a matrix space of dimension $`\Delta`$. Choose a linear section expressing its functions in the columns of $A$, for example using a fixed basis sublist. The coefficients are $L$ linear measurements of $W$ on that space. At request $x$, only the indices where $`v_i(x)\ne0`$ are needed to return the whole vector. Expected access is at most $s$. Dependencies may be deleted without increasing cost or changing the intersection.

Conversely let a real matrix subspace $E$ of dimension $d$ have $L$ fixed scalar linear measurements. At each $x$ let a common list recover $`W^\top x`$ by a linear decoder for all $`W\in E`$. The list and decoder are independent of the data. For each index take its vector of decoder coefficients at $x$, putting zero outside the list. The resulting $V$ contains the image of $E$. Thus $`\Delta\ge d`$ and $s$ is at most expected access. Extra matrices may also be recoverable.

**B. The direct implication for the original grid.** Let $`T(u)`$ be minimum worst-case common access for a fixed dictionary of at most $`u^3`$ arbitrary linear measurements of a real $`u\times u`$ matrix with requests $`a\in\{0,\ldots,u^4-1\}^u`$. Print a sign word as $`x=a-b`$ with $`a=(1+x)/2`$ and $`b=(1-x)/2`$ coordinatewise. Subtract the two answers, reusing common measurements. Part A gives a list on $`m=j=u`$ with $`L\le u^3`$, $`\Delta=u^2`$ and $`s\le 2T(u)`$. Any lower bound on $s$ for every such list transfers with this factor two. This direction requires no amplification argument.

**C. A tight scale example.** Set $`m=j=u\ge2`$. Divide the coordinates into blocks of size at most $`h=\lfloor\log_2 u\rfloor`$. Use for each block, sign pattern on it and output coordinate the vector function equal to the corresponding unit vector on that pattern and zero elsewhere. The list has length at most $`u\lceil u/h\rceil 2^h\le u^3`$ and exactly $`u\lceil u/h\rceil`$ active indices at every request. Each $`x_r e_l`$ is a linear combination over the patterns of its own block, so the intersection is full. This is an example on signs. The [checked upper bound on the larger alphabet](../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) uses additional ideas.

## What would close the problem

A universal estimate $`\Delta=O(s\log_2(2L))`$ would give the matching grid lower bound by B. By A this estimate is equivalent to the corresponding mean-access inequality on **all** rectangular data spaces. For the reverse passage from a bad rectangular example to faster dictionaries, audit the earlier [amplification argument](../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) separately. A fast scheme on signs alone does not by inspection handle the full alphabet.

The obstacle is simultaneous cancellation across every Fourier level other than one, including the constant coefficient. The rank of the first-level matrix alone overstates the recovered dimension. For example, scalar indicators of the $m$ rows of an invertible sign matrix have first-level rank $m$. For $`m\ge4`$ no nonzero linear form on signs is supported on just those $m$ words, since fixing all signs except one with nonzero coefficient shows support at least half the cube. Thus $`\Delta=0`$ in that example. Neither a conditioning hypothesis nor a restriction on the number of bits in a measurement is available.
