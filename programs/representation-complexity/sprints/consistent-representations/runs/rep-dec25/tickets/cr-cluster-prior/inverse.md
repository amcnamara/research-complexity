# The pinned multiplier can cost exponentially more to invert

SYNTH · cr-cluster-prior · candidate adverse test for COINS · 26 December 2026 UTC

Let $B$ be exactly the component-degree truncation $`A_{-1/2}`$ of [cr-fixed-contrast](../cr-fixed-contrast/power.md#truncate-by-component-degree) at `c72031b957f1e9ae924bcd2bf02c2dac1724f527`, with $`\delta=2^{-24}`$ and $`K=\lceil\log_2(n+1)\rceil+1`$.

**Claim.** For all sufficiently large $n$, there is a legal positive-internal comb with maximum bond three and deterministic leaf slices on which $`B>0`$, and **both** $`1/B`$ and $`1/B^2`$ need $`2^{\Omega(n)}`$ edges as exact signed structured-decomposable outputs on any tree. This excludes in particular a separate compatible square list for the inverse square, charging explicit self-products and the final sum. The same claim holds with growing bound $r$ by inclusion, or with growing dimensions by duplication.

This distinguishes two proposals for using the exact list for $`PB^2`$. Producing a small separate list for $`1/B^2`$ and then multiplying the lists fails even allowing a fresh tree for the reciprocal. **Joint** cancellation that never exposes the reciprocal as an output escapes this obstruction. The [subsequent COINS pairing](../cr-fixed-contrast/pairing.md) gives a candidate of quasipolynomial cost. Polynomial cost remains open. These very sources admit polynomial exact lists for $P$ by the [reviewed fixed-bond result](../cr-joins/review.md) since the positive leaf entries agree and the internal log ranges are bounded. There is no unrestricted lower bound for $P$.

## A polynomial test of the actual truncation

Use $`m=n-1`$ internal vertices on a path from the root, one visible leaf at each vertex and one additional leaf at the last vertex. Choose two fair labels on every internal edge. Each attached leaf selects one of two labels according to its bit, or always the first when unused. A third label is never selected. At every vertex fix $`H_v=0`$ on that third slice, writing the actual tensor as $`1+\delta H_v`$. The other entries of $`H_v`$ are free. Taking each of them in $`(0,1)`$ makes the minimum exactly one and respects the contrast, also at the root. Leaf sums are one and $L$ is constant.

For a fixed word, $B$ is a **polynomial** in the free entries. The moment polynomial $`Z(y)`$ has constant one, and every retained term has total degree at most $`m(K-1)`$. A finite binomial expansion through that degree suffices to extract all of them. We can therefore prove a minor polynomial is nonzero by evaluating it with signed entries of unrestricted magnitude. We only use these values to test polynomials. No convergence or claim of legality is needed at the test point.

Write $`h=K-1`$ and $`a=\lfloor(m/h-1)/3\rfloor`$. Use the first $`1+3a`$ consecutive blocks of length $h$ and set $H$ to zero at leftover sites in the test. On the used slices let each $`\delta H_v`$ be a scalar depending on its local bit times a factor for each incident path edge, as follows.

* Within a block give both endpoints the factor $`(1,-1)`$ on their shared index. If just one endpoint is marked, averaging gives zero. If both are marked it gives one.
* Between successive blocks give the earlier endpoint $`(2,0)`$ and the later endpoint $`(0,2)`$. A single marked endpoint averages to one. Two adjacent marked blocks give zero.
* Use constant factors one on any remaining edges. Dummy slices remain zero throughout.

Consequently $`Z(\delta y)`$ sums over independent sets of the block path, with block activities $`w_j\prod_{v\in j} y_v`$, where $`w_j`$ is the product of its site scalars. In the formal negative half power every occurrence of a block uses $h$ degrees. Repetition or adjacent occupied blocks cost at least $`2h\ge K`$ in a single component, so they are discarded. On any fixed set of nonadjacent blocks, setting the other variables to zero gives a product of linear block factors. The coefficient of one copy of each block is therefore the product of $`-w_j/2`$ over those blocks. **Exactly** the independence polynomial at activities $`b_j=-w_j/2`$ remains in $B$.

## An all-cuts specialization

Writing $`D(b)=\begin{pmatrix}1&b\\1&0\end{pmatrix}`$, the path recurrence gives

```math
 B=(1,0)D(b_0)D(b_1)\cdots D(b_{3a})(1,1)^\top,\qquad
 D(-1)^2D(-c)=-\mathrm{diag}(1,c).
```

Indeed the two continuations either permit or exclude the first block. Start with $`b_0=t`$, then take each triple of activities to be $`(-1,-1,-c_j)`$. Give every one of the $h$ leaves in the last block of each triple a distinct prime $`p_i`$ and let $`c_j=\prod_{i\text{ in that block}}p_i^{x_i}`$. These choices use only local scalars. In a variable block multiply each prime factor into its own scalar and insert a single factor two to get $`w=2c_j`$. The other blocks need one scalar equal to $`-2t`$ or $2$, with the rest one. Thus, with $I$ the set of $`ah=\Theta(n)`$ live bits,

```math
 B(x)=(-1)^a\left(1+t\prod_{i\in I} p_i^{x_i}\right).
```

Fix all other bits. For any nontrivial bipartition of $I$ the row products $`u_i`$ are distinct and the column products $`v_j`$ are distinct. Pick a square submatrix of side $N$ equal to the smaller dimension and fix $`d=1`$ or two. Up to an overall sign its reciprocal-power entries are $`(1+tu_i v_j)^{-d}`$. The first possible nonzero determinant coefficient occurs at degree $`N(N-1)/2`$ and is

```math
 \left(\prod_{\ell=0}^{N-1}\binom{-d}{\ell}\right)
 \det[u_i^\ell]_{i,\ell}\det[v_j^\ell]_{j,\ell}\ne0.
```

Expand each column as a series at zero. Repeated degrees give proportional columns. At the first distinct degrees the alternating sum over their permutations supplies the second Vandermonde determinant. This proves the display also for the inverse square. A single sufficiently small positive $t$ works for the finitely many splits and both powers.

Multiply each such minor by the product of the $`B(x)^d`$ denominators of its entries. The resulting polynomials in the free entries have nonzero product by the test. The product cannot vanish throughout **any** open box. Take a box of strictly positive entries so close to zero that $`1/2\lt B(x)\lt 3/2`$ for every word, by continuity from $`H=0`$. Pick a rational point in the box avoiding the zero set. This proves simultaneous full smaller-side rank on a legal instance. Enlarging every internal dimension to an even size and duplicating the two labels equally preserves all normalized moments. At observed edges one may add unused labels with tensor value one. Only the constant $L$ can change.

## Size and scope

On any binary target tree give weight one to the live leaves and zero to the others. Descend while one child has more than two thirds of the weight. At the stopping node a child has between one third and two thirds of the total, giving an edge whose flattening rank is at least $`2^{|I|/3}`$ by the fixed-bit submatrix above.

A smooth structured circuit with $E$ edges on this tree has rank at most $`O(E+1)`$ across that edge. For the descendant scope, stop at gates of exactly that scope. Above it, a sum takes linear combinations and each product touching the scope multiplies at most one through-going quantity by a function of outside bits. Thus the output is a linear combination of the stopped functions with outside-dependent coefficients. Sharing uses each stopped gate once in this span. Multiway products consistent with a common decomposition can first be refined to binary products at linear edge cost. Apply this argument directly to the explicitly expanded compatible sum. Approximation, division gates and simultaneous simplification with the numerator are outside this claim.

[Vergari et al., NeurIPS 2021, Theorems 3.4–3.5 and Appendix B.3](https://starai.cs.ucla.edu/papers/VergariNeurIPS21.pdf#page=20) give computational hardness of general reciprocal compilation and a deterministic real-power rule. Their hardness proof already uses a constant plus a product of unary factors. The test here uses that form inside a signed specialization of the pinned **truncated multiplier** and proves a representation bound regardless of construction time. The determinant argument is elementary. Priority for the application remains open.

[The rational check](inverse.py) uses $`n=21,h=5`$, one triple, and five varying bits. It builds $B$ directly from interval coefficients via $`2ZF'=-Z'F`$ for $`F=Z^{-1/2}`$, inclusion-exclusion and separated intervals. It verifies the signed specialization formula on all 32 words and both full ranks on all 15 splits, then checks the same ranks and positivity on separate legal tensors. The general proof, especially the passage to the open box, is a hand argument.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cluster-prior
python3 -B -Werror "$ticket/inverse.py"
node graph/github_math.cjs "$ticket/inverse.md"
```
