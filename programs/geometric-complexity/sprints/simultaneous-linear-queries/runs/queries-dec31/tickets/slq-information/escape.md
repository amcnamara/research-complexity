# A fixed dictionary can force different choices on different parts of the cube

This is the adverse test for [the section bound (17)](sections.md). Fix an integer $`d\ge1`$. There is a full-grid dictionary with storage at most $`u^3`$ and access $`O_d(u^2\log\log u/\log u)`$ for all large $u$. Inside the grid there is a Boolean cube of dimension $`u-o(u)`$ with the following property.

For each query on this cube take **any** successful list within $`\ell=o(u/\log^{2d+1}u)`$ readings of its minimum in this dictionary. Consider all sections of the resulting spans of degree at most $d$ and width at most $`w=O(\log^d u)`$. Their values together span only $`o(u^2)`$ dimensions. On exact minima every such section vanishes in the main variable rows. This includes all sections priced by (17) for fixed $k$. The target spaces themselves span $`(1-o(1))u^2`$ dimensions.

The scope matters. The choice of cube is specified, the dictionary is supplied, and the slack is additive. There is a different cheap list for these queries in the very same dictionary. There is no obstruction here to favorable redesign or to choosing a different cube.

## Storage

Put $`c=2d+1`$, $`q=2^c`$, $`b=\lfloor(\log_2 u)/4\rfloor`$ and $`h=2u(1+\lceil u/(2b)\rceil)`$. Use the largest multiple $m$ of $`2b`$ with

```math
            1+c+m+(q+2)h/u\le u.
```

For large $u$ this leaves $`m=u-O_d(u/\log u)`$. Split the rows into an anchor, $c$ selector rows, $m$ variable rows and the remaining reserve. The test queries are
$`x=(1,\sigma,z,0)`$ with $`\sigma\in\{0,1\}^c`$ and $`z\in\{0,1\}^m`$. Differences of queries span all the variable rows.

Partition the variable rows in circular order into an even number of subblocks of length $b$. Partition zero pairs consecutive subblocks starting with the first, and partition one does the same starting with the second, wrapping around. Thus every two consecutive subblocks form a block in one of the partitions.

Use $q$ groups indexed by the selector words $`\tau`$ and one further group for general inputs. Each has a private subspace of forms supported in the reserve. Split the reserve coordinate basis disjointly among them, giving dimension $h$ to each selector group and all remaining dimensions, at least $2h$, to the general group. Write $`h_i`$ for the assigned dimension at group $i$. The total assigned dimension is $`O_d(u^2/\log u)`$.

First specify old forms, all supported outside the reserve.

* Group $`\tau`$ uses the partition indexed by the parity of $`\tau`$. Include a basis for $`E_{(1,\tau)}`$ on the anchor and selector rows, extended by zeros. In each block include a basis for $`E_y`$ on that block for every nonzero binary word $y$ of length $`2b`$, again extending by zeros. Throughout, $`E_y=\{yv^\top:v\in\mathbb R^u\}`$ with $u$ output columns.
* The general group takes the [CONSTRUCT rectangular table](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d` projected off the reserve rows, using **half** its bundle width rounded down. Its original width tends to infinity. This increases the number of readings per query by at most a constant factor and reduces the table multiplier to at most $`\sqrt u`$. Use zeros on the reserve when selecting the query. The original construction thus covers all required nonreserve rows at cost $`O(u^2\log\log u/\log u)`$ and storage $`o(u^3)`$.

Append $`h_i`$ zero forms to each group $i$. Replace every form, including the zeros, by itself plus a fixed generic vector in the group's private subspace. The transformed zeros span that subspace. There are at most $`qu(1+\lceil u/(2b)\rceil 2^{2b})`$ old selector readings, so the whole dictionary fits. Reading all transformed zeros and using the general group answers the entire grid, including arbitrary reserve entries. Those auxiliary readings allow subtraction of every offset and give the reserve answers directly. All choices are independent of the data.

## What any short list must contain

For a subset of $p$ positions of one group let $D$ be the span of their old forms and $`a=\dim D`$. The dimension of the new span is $`\min(p,a+h_i)`$. Modulo any specified target $E$ outside the reserve the rank is $`\min(p,a-\dim(D\cap E)+h_i)`$. Indeed, in either projection the independent old columns can be kept with zero offsets, and up to $`h_i`$ further columns can receive distinct basis vectors. The corresponding nonzero minors, and bases on the transformed zeros, can all be imposed simultaneously for all subsets and all test targets by the finite product argument. Also impose that any at most $`h_i`$ offsets are independent in each group.

A pure target outside the reserve needs zero total offset **in each group**. A group contributing at most $`h_i`$ positions therefore has zero coefficients in any such representation. If just one group exceeds this limit and recovers an entire nonzero $E$, then $`E\subseteq D`$ by projection. The two ranks above must differ by $`\dim E`$, forcing $`p\ge a+h_i`$.

For a test input let $r$ count the nonzero blocks of $z$ in the partition given by $`\sigma`$. The matching group can answer using

```math
                      h+u(1+r)\le 3h/2                              \qquad (20)
```

positions, including all its transformed zeros. Every competing list up to this count plus $`\ell`$ has size below $2h$ eventually. Only one group can exceed its limit and it cannot be the general group. The anchor and selector projection forces $`\tau=\sigma`$ since two distinct anchored words are not proportional.

The old span of the chosen positions in that group is a direct sum across the selector part and the disjoint blocks, since every old form lives on just one part. It must contain the direct sum $`B_x`$ of the selector space and the individual $`E_{z_{\rm block}}`$ on the nonzero blocks. Indeed this follows by projecting the query space onto each part separately. Consequently $`a\ge u(1+r)`$, so (20) is the exact minimum.

Project the **whole** selected span off the reserve, including any spare positions in other groups. By $`p\ge a+h`$, its dimension is at most $`u(1+r)+\ell`$ and it contains $`B_x`$. Thus at most $`\ell`$ dimensions survive any linear map killing $`B_x`$. In particular this holds for reading a variable row with $`z_i=0`$, and for differencing two rows in one block when both bits are one.

## Why low-degree sections cannot span the answers

Fix any allowed lists and the stated width bound $w$, increased to an integer at least one. Use the section family in the statement. All error spaces below are subspaces of the space of one output row.

* For row $i$ take the span of all its section values on $`z_i=0`$. This space has dimension at most $`2^d w\ell`$ by the [conditioning argument](sections.md#conditioning-on-earlier-sections) applied on that subcube. The pointwise rank is at most $`\ell`$ and projection does not increase width.
* For any pair $`i,j`$ in the same or consecutive subblocks, fix a parity in which they belong to one block. Take the span of all section row differences on $`z_i=z_j=1`$ with that selector parity. Its dimension is at most $`2^{c-1+d}w\ell`$. A scalar projection nonzero there is nonzero for some fixed selector on at least a $`2^{-d}`$ fraction of the remaining bits, and this selector has conditional mass $`2^{1-c}`$.

The second space actually contains those differences at **both** parities when the two bits are one. Fix the variable bits and apply any functional killing the space. The scalar difference is a polynomial of degree at most $d$ on the selector cube, zero on the prescribed parity. Its square has degree at most $`2d\lt c`$ after multilinear reduction. Every monomial omits a selector coordinate and so has identical means on the two parities by flipping an omitted bit. The square thus has zero mean everywhere. This proves the inclusion by separation.

For a given row $i$ take a circular interval of whole subblocks containing it, of total length $p$ the smallest multiple of $b$ at least $`2(w+d+3)`$. This fits for large $u$. Form $`A_i`$ by summing all the row error spaces there and the pair error spaces for rows in the same or consecutive subblocks there. There are at most $`2pb`$ such pairs, so

```math
           \dim A_i=O_d(p b w\ell)=O_d(\ell\log^{2d+1}u).            \qquad (21)
```

Suppose a section has some value on row $i$ outside $`A_i`$. Fix a linear functional killing $`A_i`$ that detects this value. On a uniform cube input its scalar value in row $i$ is nonzero with probability at least $`2^{-d}`$. The chance that any subblock in the interval has no ones is at most $`(p/b)2^{-b}=o(1)`$. On the remaining event of joint probability at least $`2^{-d-1}`$, the vector of scalar values along the interval equals a **nonzero** multiple of the bit pattern there. Indeed, zero bits have zero value, all active rows within a subblock agree, and every consecutive pair of subblocks has active rows whose values must agree by the two-parity test.

At least $`2^{p-d-1}`$ different patterns occur on this event. Each lies in the span of the projected section values, which has dimension at most $w$. Pivot projection permits at most $`2^w`$ patterns there, a contradiction. Hence all section values on row $i$ belong to $`A_i`$. Summing (21) over the $m$ rows gives $`o(u^2)`$ dimensions. Outside the variable rows there are only $`O_d(u^2/\log u)`$ dimensions anyway. If $`\ell=0`$ the error spaces are zero.

This proves the claimed escape even when the lists are chosen favorably within the additive allowance. Reading the general group and the auxiliary bases instead restores the low-degree choices at the stated full-grid upper rate. A proof from (17) would have to obtain an appropriate presentation while preserving the cost scale of a hypothetical violation of the lower bound. The genericity, degree and dimension arguments here are hand proofs.
