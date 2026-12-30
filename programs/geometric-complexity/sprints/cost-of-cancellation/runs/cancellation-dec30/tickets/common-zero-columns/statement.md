# Statements for separate verification

Use $`D=n(n+1)/2`$. Take the convex hull $`C_n`$ of all words of $n$ bits displayed by singles and pair products. Suppose $`C_n+Q=R`$ with nonempty polytopes. Denote support by $`h_X`$ and the entire maximizing face by $`F_X`$. Take arbitrary real nonnegative factors of width $b$ with $`h_R(w)-w\cdot z=F(w)Z(z)`$ on every price and every column $`z=p(y)+v`$, where $`p(y)`$ is a displayed word and $`v\in Q`$. Equal sums get one column. A real lift counts inequalities only, allowing free equations, affine maps and unbounded fibers.

At a price retaining a fixed target edge, let $V$ consist of one representative of each projected negative vertex uniquely exposed, somewhere on the open edge wall near a joining price, in the space of prices tying the endpoints. Call $`V\cap F_Q(w)`$ the trace. The joining price exposes both endpoints and a free binary base. For example take endpoints $`(1,0,0)`$ and $`(0,1,0)`$, base $s=t=0$ in bits $`(s,t,z)`$ and joining score $`-st-(s+t)\sum_j z_j`$. On a refinement retaining the edge, keep the endpoint scores zero and take small positive steps on the base. The steps may depend on both polytopes. Delete a slot wherever a boundary row has positive coefficient, when working on its winning grid and translates in its trace.

## A single grid

Suppose a boundary refinement leaves on the base $r+p$ categories and $p+q$ free bits, with all combinations present and no further choices. Each category determines all remaining bits. Assume indicators of categories and their products with individual free bits are affine readings on the grid. Label the categories $`i\in[r]`$ and $`d_t`$ for $`t\in[p]`$. The free bits form a first list of $p$ and a second of $q$. Fix $`p\ge2`$ and $`q,r\ge1`$.

For each array $`\lambda\in[p]^{r\times q}`$ consider a further price whose ordinary category $i$ winners have every prefix of the first list, with item $j$ of the second list set to one above length $`\lambda_{ij}`$, zero below it and free at equality. Category $`d_t`$ winners have prefix length $t$ and all item words. Take any one optimizing translate from the trace at each such price.

For each cell $`(i,j)`$ form the alternating sum of the four column vectors for categories $`i,d_{\lambda_{ij}}`$ and words differing just in item $j$ at the tied prefix with the other items fixed at any optimizing choices for $i$. Do these prices exist retaining the endpoints? Must the union of supports of these differences have size at least $`rq\log_2 p`$ after deletion, and their span have dimension $`\Omega(D\log D)`$ for $`p,q,r=\Theta(n)`$ and $`b=O(D\log D)`$?

## A claim on the weighted readings

Take $`t=\Theta(n)`$ copies indexed by original selectors $i$, with ordinary length categories $`l\in[r]`$ and the reference categories as before. At a fixed boundary, each selector can be fixed by a refinement so the categories are distinct lengths in a chain of prefix words, independently paired with the free cube. Let $`u^\lambda_{ilj}`$ be the preceding mixed columns and $`P_j(s)`$ the sum of the first $s$ units in column $j$ of a $p$ by $q$ matrix. Take any linear maps $`L_{i\mu}`$ from $`\mathbb R^b`$ into that matrix space whose used slots individually vanish on all $`u^\mu_{ilj}`$ and such that

```math
 L_{i\mu}u^\lambda_{ilj}=P_j(\mu_{lj})-P_j(\lambda_{lj})
```

for every choice of indices. Write $`E_{il}`$ for the span of same-cell changes $`u^\lambda_{ilj}-u^\nu_{ilj}`$ over $`j,\lambda,\nu`$. A slot pays at $`(i,\mu,l)`$ if its single-coordinate summand in $`L_{i\mu}`$ is nonzero on $`E_{il}`$. Let $`\rho_s`$ be its number of paying $`(i,l)`$ pairs averaged over uniform $`\mu`$.

If $`b=O(D\log D)`$, must almost every uniform $`(i,\mu)`$ use $`\Omega(D\log D)`$ linearly independent coordinate readings on the span of the mixed columns at $i$ from slots with $`\rho_s\ge n^{2-\epsilon}`$, for each fixed $`0\lt\epsilon\lt1`$? Here use only coordinates paying for at least one $l$ at this $`(i,\mu)`$. The same question allows any distribution on boundary labels, taking the extra average in the definition of load and in the conclusion. The columns may differ across boundaries subject to the one-column convention.

## Separate tractable control

For $`u,v\ge1`$ consider two groups of independent binary coordinates of sizes $`u,v`$, with sums $`K,L`$. Is the hull of their singles and the three additional readings $`\binom K2,\binom L2,KL`$ an affine image of a real polyhedron with $`O((u+v)\log(2(u+v)))`$ inequalities? All objective directions and ties are included.
