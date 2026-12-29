# A matching list with two possible cells per selected group

Use [the model in (4)](rank.md#claim-and-quantifiers) and the [common literal list convention](../bit-joint-helpers/products.md#model) at `8add699f30d268900e5fb960ce4c8911220ca79c`. Put $`K=\lceil\log_2 n\rceil`$, $`k=\lfloor\log_2 K\rfloor\ge2`$, and $`b=2^{k-1}`$. Reserve one of the $k$ register bits for cell selection.

## Group parities as the only affine readings

Use the [slabs of switches](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. In each copy split the two sweeps $`0,\ldots,m-1`$ and $`m-2,\ldots,0`$ separately into slabs of $`k-1`$ consecutive directions, with the last possibly shorter. In a slab choose $`k-1`$ varying label bits including those directions. Fix the rest in all possible ways to partition the slab into cells of $b$ positions each. Each switch stays within a cell. A final slab consists of the comparisons in aligned blocks of $b$ consecutive positions, respecting pairs. The cell count $G$ and group count $g$ are

```math
G=\frac M b\left(512\left(
\left\lceil\frac{m}{k-1}\right\rceil+
\left\lceil\frac{m-1}{k-1}\right\rceil
\right)+1\right),\qquad g=G/2 .
\qquad (12)
```

Here $`M/b`$ is even. Pair the cells by any fixed matching and assign sides zero and one in each pair. For each cell $i$, cancellation of internal wires gives $`D_i`$ equal to the weight of the entering word minus the weight of the leaving word, both of length $b$. Count the target as leaving for comparisons. This holds even if different switches violate the count in opposite directions. The sum of the $`D_i`$ is $`2n+1-2\sum_{j=1}^{2n}a_j`$ for activities $`a_j`$.

Build a balanced binary tree with the $g$ groups as leaves. Each node has the parity of the changes beneath it. Expose just the left child's parity at each internal node. These are affine in original bits. Follow left for one and right for zero. The root is odd, and each visited node is odd. Write $`P_u`$ for the conjunction of path literals to group $u$. Exactly one such group is visited, with exactly one odd member $`i_*`$.

By [the incidence argument (6)](rank.md#parities-and-offers), every odd vector of cell parities occurs, so every odd group vector occurs. The left readings with the fixed root determine every leaf parity by downward recursion. Thus all $`2^{g-1}`$ readings occur, and their rank is exactly $`g-1=\Theta(S/(K\log_2 K))`$. Unit parity vectors for the two members of the same group produce identical readings and force different cell choices. There is no affine-only selection at those readings.

## One joint setting and all terms

The root register $z$ contains the side $t$ of $`i_*`$, a sign $`\sigma`$ encoded by one bit and $`k-2`$ magnitude bits $`j_\ell`$ encoding $j$, where

```math
D_{i_*}=\sigma(2j+1),\quad \sigma\in\{-1,1\},\quad
0\le j\lt b/2.
\qquad (13)
```

Indeed $`|D_i|\le b`$ and $b$ is even. These are $`2b\le K`$ possible joint settings. Given the readings and $z$, output the cell on side $t$ of the visited group and the scalar $`\sigma/(2j+1)`$.

Use [the zero-literal expansion (4)](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) at `f1042abec81a545675a1af3423c3d1340807ba59` with $`\log_2 b=k-1`$. For $`J=\{0,\ldots,k-3\}`$ take one distinguished token and blocks of $`2^{\ell+1}`$ tokens for $`\ell\in J`$. Let $`c_U`$ be the fraction of the $`(b-1)!`$ permutations in which exactly the blocks in $`U\subseteq J`$ have a token preceding the distinguished token. Thus $`c_U\ge0`$, $`\sum_U c_U=1`$ and

```math
\sum_{U\subseteq J}c_U\prod_{\ell\in U}(1-j_\ell)=\frac1{2j+1}.
\qquad (14)
```

The event is that the distinguished token is first among itself and all blocks with $`j_\ell=1`$. There are exactly $`2j+1`$ tokens in this comparison. For $`k=2`$ the set of blocks is empty. These weights are fixed rationals.

For each cell $i$ in group $u$ on side $`\tau_i`$, each switch or individual comparison $`v\in i`$, and every complete lifted local valuation $p$ with nonzero integer change $`e_v(p)`$, let $`C_{v,p}`$ be the indicator of that forbidden pattern. For each $`s=\pm1`$ and each $`U\subseteq J`$ print

```math
s\,e_v(p)c_U
\;\cdot\;
C_{v,p}\,P_u\,{\bf1}\{t=\tau_i\}\,{\bf1}\{\sigma=s\}
\prod_{\ell\in U}(1-j_\ell).
\qquad (15)
```

The side in (15) belongs to the same register as the sign and magnitude. Every occurrence is evaluated at the same root output. Summing over all patterns yields the local change on that input, including changes of magnitude two. Equations (13) and (14) make the full sum

```math
\sum_u P_u\sum_{i\text{ in }u}{\bf1}\{t=\tau_i\}
D_i\,\frac{\sigma}{2j+1}=1 .
```

Both sides are present in the printed sum. Each source is on **one** fixed side, so the extra side literal does not double the number of its masks. Summing both signs and all masks gives absolute mass before collection

```math
2\sum_{v,p}|e_v(p)|\le1024S+32M.
\qquad (16)
```

Indeed there are at most 256 local lifted patterns per switch of magnitude at most two and 16 per comparison of magnitude at most one. There are at most $`b(256S+16M)`$ terms of at most $`8+\lceil\log_2 g\rceil+k`$ literals. The common denominator $`(b-1)!`$ takes $`O(b\log_2 b)`$ bits. Compute the weights by subset subtraction in increasing cardinality, using that for zero-bit set $T$ the sum over $`U\subseteq T`$ equals $`1/(1+\sum_{\ell\notin T}2^{\ell+1})`$. This uses at most $`3^{k-2}`$ subtractions. At logarithmic $K$ the indexed proof including rational coefficients takes $`O(SK\log_2^2 n)`$ bits.

## Physical definitions

Decode boundary words by XOR. Each cell uses $`O(b)`$ fan-in-two gates to count its two words by balanced additions, since level $a$ uses $`O(ab/2^a)`$ gates with ripple carry. Compare and subtract to obtain sign and magnitude, taking a fixed sign at zero. Drop the low magnitude bit and keep the next $`k-2`$ bits, a total definition even on unselected cells. Separately compute parity by XOR.

Within a group, use the first cell's parity to choose the first register for one and the second for zero. Include the chosen side as a bit. XOR both parities. At each higher node use the left parity to multiplex the two whole registers and XOR the child parities. Only the root register and the specified left parities above the groups are exposed. The internal wires used to determine a side are not extra readings. The definition circuit, including every leaf, takes

```math
O(bG+kG)=O(S/\log_2 K)
\text{ binary gates and input incidences},\qquad
O(k^2+\log_2 g)=O(\log n)\text{ depth}.
\qquad (17)
```

This cost is separate from the literal occurrences in (15). All other links may be arbitrary. No random bits or independent choices per use are needed. The identity concerns consistent substitution only.

## Two inputs with identical readings

Take $`n=129`$, $`K=8`$, $`b=4`$. Pair the cells on labels $`\{0,1,2,3\}`$ and $`\{0,4,8,12\}`$ in the first two slabs of the first copy. Call them $A$ and $B$. Use zero for all variable raw sites except the following. Give their common wire at label zero the value $`x\in\{0,1\}`$. Give $B$ outputs at labels $`0,4,8`$ value one. Lift each variable value $y$ by $`(0,y)`$.

Then $`D_A=4-x`$, $`D_B=x-3`$. Exactly four other cells are odd. One in the first slab has three initial ones at labels $`256,257,258`$. Three in the third slab receive one each at labels $`0,4,8`$ because its active directions are $`4,5`$. Pair these four among themselves and pair the remaining cells arbitrarily. The only odd group is $`\{A,B\}`$ on both inputs. All affine readings coincide. The register changes from side $B$ with total $`-3`$ to side $A$ with total $3$.

At $`x=1`$ the four changes of $A$ are $`2,2,-1,0`$. They **all** receive $`1/3`$. Giving the negative change its own unit factor would give $`1/3`$ for the sum, and ignoring changes of two would give $`-1/3`$. This test concerns two complete first-link assignments on the same partition.
