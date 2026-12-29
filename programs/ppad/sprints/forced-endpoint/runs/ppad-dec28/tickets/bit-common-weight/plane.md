# Two dense trits and a growing list of grouped trits

Here is a linear bank on the [selectable family](reduction.md#prints-and-admissible-choices) on which the [short-direction test](directions.md) forces an exponential saving. It does so despite all the following checks, simultaneously for **every** choice of tree.

* Each individual data bit on each large block has mixed rows spanning a growing-dimensional space.
* On each large block there is a plane of frequencies with every nonzero direction of rank at least $`0.99k`$ over $`\mathbb F_3`$. In fact the **same two trits** give the plane on all these blocks.
* The numerical rank and directional bounds (2) and (3) of [the earlier price](../bit-linear-bank/price.md) at `6117baad0c91dedea147bdefa071f52f1bb01af0` then allow bond one, even after optimizing the center and decompositions in those bounds. The earlier bank required logarithmically many trits to supply suitable planes on all blocks down to constant size. The simultaneous two-trit claim here starts at a sufficiently large constant times $`\log r`$.

The construction is nonuniform. All probabilities below fix a list prior to any input, history or tree. The number $r$ of data sites is a sufficiently large power of two. Write $`u=\lceil r^{2/3}\rceil`$, $`t=u+2`$. A block means two disjoint ordered sets of $k$ data sites. Large here means $`k\ge4t`$. The observation circuit has $`O(r)`$ wires before free mixing, $`O(r)`$ products, and $`O(rt)`$ coefficients in a direct listing of the mixing. It is nonadaptive.

## One list that samples small-rank matrices

Take the [ternary encoder](../bit-linear-bank/rectangles.md#shared-encoder) from the same revision on the $r$ data sites. Write its coefficient rows as $`C_i`$ and its length as $`M=\Theta(r)`$. Every nonzero ternary input has more than $`3M/5`$ nonzero output symbols. For any nonzero $`r\times r`$ matrix $A$,

```math
\Pr_{i,j}\big[C_i A C_j^\top\ne 0\big]\ge 9/25
```

with independent uniform output indices. For a nonzero row of $A$ use distance first on that row and then on $`A C_j^\top`$ whenever it is nonzero.

For each $`10^6\log_3 r\le k\le r/2`$ take

```math
h=h(k)=\lceil 1000\log_3(e r/k)\rceil .
```

For a given block, embed every nonzero matrix $P$ of rank at most $h$ as the block of a symmetric $A$ on these sites, with transpose on the reversed block and zero elsewhere. Use increasing site order within each side for counting. Arbitrary permutations are absorbed into $P$. At size $k$ there are at most

```math
\binom rk^2\,3^{2kh}
```

choices by two-factor presentations. Their sum over $k$ is $`\exp(O(r))`$ because $`k\ln(e r/k)\le r`$. Some fixed list of $`O(r)`$ independent pairs $`(i,j)`$ therefore hits every such $A$ by the displayed probability and a union bound. Compute each corresponding product of two code symbols once.

## Kernel moments

Take a uniform free vector of coefficients on these products and let $B$ denote its mixed matrix on one block. For any fixed full-column-rank ternary matrix $J$ of size $`k\times h`$, the matrix $BJ$ is uniform on $`\mathbb F_3^{k\times h}`$. Indeed a nonzero linear functional with coefficient matrix $R$ on that space would induce the nonzero matrix $`P=R J^\top`$ on $B$. Testing the induced functional on the product indexed by $`(i,j)`$ gives exactly $`C_i A C_j^\top`$ with the corresponding symmetric $A$. The hit property rules out any functional annihilating the image, so this linear map is onto.

The expected number of full-rank $J$ with $`BJ=0`$ is at most $`3^{kh}3^{-kh}=1`$. If the nullity is $`j\ge0.01 k`$, then $`h\le j`$ for our range of $k$, and there are at least $`3^{(j-1)h}`$ such matrices by choosing successive independent columns in the kernel. Thus the probability of rank below $`0.99k`$ is at most $`3^{-(0.01k-1)h}`$.

Choose two independent vectors of coefficients. In each of the four projective directions their combination is uniform. Allowing all blocks, the probability of any failure is at most

```math
4\sum_{k\ge 10^6\log_3 r}^{\lfloor r/2\rfloor}
     (e r/k)^{2k}3^{-(0.01k-1)h(k)}=o(1).
```

For instance $`0.01k-1\ge0.009 k`$ and $`e r/k\ge2e`$ in the indicated range at large lengths. This fixes two complete trits. Their linear forms and products need linear total wires by sharing the encoder and charging two input wires per product. The only operation involving all pairs of data coordinates was the algebraic expansion for the proof.

By [the earlier plane calculation](../bit-linear-bank/control.md#every-decomposition-in-the-price-passes), for any center and any subtraction of $a$ fixed rank-one directions with arbitrary frequency-dependent coefficients, some frequency in the plane still has residual rank at least $`0.66k-a/2`$. The earlier log cost from that frequency alone at unit bond is bounded below by

```math
aH_2(1/3)+(\log_2 3)(0.66k-a/2)\gt k .
```

Here $`H_2`$ denotes binary entropy. Hence the two earlier numerical estimates cannot force even bond two on large blocks. On smaller blocks the $`4t`$ term already permits unit bond. Extra trits leave the plane available at zero extra frequencies.

## Many independent rows per site

Partition the data into fixed groups of four, and sum the four symbols of each group over $`\mathbb F_3`$. Call this linear map $P_0$. Apply the same kind of encoder to its output and square all the resulting symbols. Use $u$ independent uniform coefficient vectors on the squares as the remaining trits, eventually fixing a joint choice.

For a raw coordinate on one side of a large block, pick one opposite representative per group except the group of that coordinate. There are $`k'\ge k/4-1\ge u-1`$ of them. On these representatives the mixed row of each extra trit is uniform on $`\mathbb F_3^{k'}`$. To see this, the row is the linear combination of encoder rows restricted to the representatives' groups, with coefficients scaled by twice the encoder column of the given group. Restricting to the nonzero part of that column leaves full column rank. A dependence would give a nonzero codeword disjoint from the column, violating distance. This is the [support argument for square mixtures](../bit-linear-bank/control.md#two-frequencies-for-each-large-block).

The probability of rank below $`u/4`$ in the resulting $`u\times k'`$ array is at most $`3^{(u+k')\lfloor u/4\rfloor-u k'}=3^{-\Omega(u^2)}`$ by enumerating factors. There are at most $`r4^r`$ choices of sets and tested site up to ordering and the same bound applies on the reverse side. As $`u^2\gg r`$, one choice works for all large blocks. Thus every individual coordinate there has mixed image dimension at least $`u/4`$.

## Pair differences still force the scalar

On the tree at the all-zero input choose $`k=\lfloor r/3\rfloor`$ sites on each side. Among the left sites in each group use all differences against a fixed representative of that group's left sites. There are at least $`k-r/4=\Omega(r)`$ independent weight-two differences. Their supports may overlap. Each is killed by $`P_0`$, so it contributes nothing from the $u$ extra trits. Its dimension $`b_i`$ in the direction test is at most two because just the first two trits remain.

Consequently the common-weight saving has base-two logarithm at least

```math
(k-r/4)\log_2(72/71)-(4+\log_2 3)t=\Omega(r).
```

The same bound holds for $`\log_2 D`$ for **every** leaf tree and filling, by [the actual image proof](directions.md#one-choice-before-summing-the-ranks). In particular the two dense trits by themselves also force exponential bond by the coordinate case of that proof. This uses the structure of the prescribed trits only. An equivalent physical implementation can use the independent-square normalization, which preserves all these conclusions. An arbitrary new selection of answers can change the direction test.

The kernel estimate, encoder application and the probabilistic choices are hand arguments. The finite quotient step used in the common weight is covered by [Cube.lean](Cube.lean).
