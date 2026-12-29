# Large completion rank with tiny fully reached rectangles

**A different test for the same transfer.** This fixes the observations before letting the leaf choose **any** tree. It gives a positive example of proving high minimum rank directly on an incomplete table. On the product used to prove the bound, even the largest fully reached rectangle has a small side. The choice of product may depend on the tree. The small-rectangle conclusion below is local to that product.

There is a second family with $`r=\Theta(m)`$ data sites, one literal position per data bit, and an ordinary linear-size separator. Fix $`t=\Theta(r/\log r)`$ nonadaptive ternary pair sums, each with a nonzero coefficient for **every** unordered pair of data sites. Every binary tree chosen for their zero response has a cut and a promised product of row and column inputs at that cut with the following two properties.

* Every rectangle of constant responses on that product has a side of size $`O(\log\log r)`$.
* Every binary completion on that product of the entries prescribed on the zero response has

```math
\log_2 D=\Omega\left(\frac{r\log\log r}{\log r}\right)
```

where $D$ bounds its binary rank. This exceeds the logarithm of every fixed polynomial in the explicit print length.

The selected trits themselves have a joint arithmetic implementation with $`O(r\log\log r)`$ constant-size field operations, including decoding. This example tests difficult dense interactions without assuming that the number of written mixed coefficients is the physical gate count. It does not require the representation designer to select these trits in the unrestricted problem.

## Two graphs and a fixed print

Let $B$ run through sufficiently large multiples of twelve. Put $`p=\lceil\log_2\log_2 B\rceil`$, $`s=2^p`$, $`r=Bs`$. Split the data into $B$ blocks of $s$ sites. Label the sites in each block by $`u\in\mathbb F_2^p`$. Throughout, $`u\cdot v`$ is a single binary bit, interpreted as zero or one when used in a trit.

Choose a graph on the blocks with maximum degree 512 joining every pair of disjoint sets of $`B/12`$ blocks. The union of 256 permutations as undirected edges works with positive probability, since the probability of a miss is at most $`3^B(11/12)^{256B/12}\lt1`$. Ignore duplicate edges and loops. The number of edges $t$ is $`\Theta(B)`$, since a matching from two disjoint sixths has size at least $`B/12`$ by maximality.

On each block edge put a bipartite graph of at most $`2048s`$ slot pairs joining every pair of sets of size $`s/16`$ in the two blocks. Use **only** pairs with $`u\cdot v=0`$. To see existence, the real matrix $`H_{uv}=(-1)^{u\cdot v}`$ satisfies $`HH^\top=sI`$ by character cancellation. On a set of $`s/16`$ rows and as many columns, the sum has absolute value at most $`s^{3/2}/16`$ by Cauchy–Schwarz. For large $s$ the rectangle thus contains at least $`s^2/1024`$ orthogonal pairs. Draw $`2048s`$ uniform pairs, retaining only orthogonal ones. The probability of any missed rectangle is at most $`4^s(1-1/1024)^{2048s}\lt1`$. The same slot graph can be reused on every block edge. These choices establish existence of fixed wiring. No random tape is available to the representation.

Use all the resulting slot edges in the [fixed masked graph](../bit-common-trees/fixed.md#a-family-with-every-assignment-promised) at `f90992fdf5beb8fc6144fab6c1637ee5170cade1`. In brief, for each slot edge $e=ij$ use the table $`g_e(a,b)=z_e(a\oplus b)`$ and one check and one feedback coordinate. On the tags 00, 01, 10, 11 the successor tags are 01, 10, 00, 00 and the predecessor tags are 00, 00, 01, 00. Successor data table $i$ is $`(0,x_i,1,0)`$, checks are zero and feedback outputs $`c_e\land\neg h_e`$. The predecessor payload on data $u$, checks $c$ and feedback $h$ is $`(0,(g_e(u_i,u_j))_e,h)`$. The tail equations force zero data and $`h_e=c_e\land\neg h_e`$, so checks and feedback vanish. The only edges are from zero to blank tag 01 and, just when all tests vanish on $x$, from there to tag 10 with data $x$. Thus all assignments are promised, with forced bit

```math
\bigwedge_{e=ij}\neg\bigl(z_e\land(x_i\oplus x_j)\bigr).
```

Each mask occurs twice in one record. Pin both copies together in the product below. Each data bit is printed once. The graph has $`O(r)`$ edges and the formula has $`O(r)`$ gates. As in [the prefix family](proof.md), $`N=2m(2\lceil\log_2 m\rceil+4)`$ and every raw bit may be used.

## Dense observations with actual sharing

For each block edge $`e=ij`$ ask for

```math
Q_e(x)=G(x)+\sum_{u,v\in\mathbb F_2^p}(u\cdot v)\,x_{i,u}x_{j,v}\pmod 3,
\qquad
G(x)=\sum_{a\lt b} x_a x_b\pmod 3 ,
```

where $a,b$ in $G$ range over all raw data sites. The controller receives only the $t$ complete trits. Every mixed coefficient is one or two. The forms are independent. A linear dependence must have coefficient sum zero by looking within a block, and then each edge's individual dot-product term must have zero coefficient by its own support.

Here is an explicit circuit accounting, on the entire parameter cube. Compute $G$ once as $`w(w-1)/2`$ in the ternary field, where $`w=\sum_a x_a`$. The block dot-product coefficient matrix is $`(J-H)/2`$ over $`\mathbb F_3`$ with $J$ all ones. The matrix $H$ is the $p$-fold Kronecker power of the order-two matrix with rows $`(1,1)`$ and $`(1,-1)`$. Compute each block transform once by $p$ stages of $`s/2`$ sum-and-difference pairs. Also compute each block sum. Each edge then needs $`O(s)`$ operations for its bilinear evaluation and one final addition of $G$. The total is $`O(Bsp+ts)=O(rp)`$ operations with unrestricted sharing, $`O(p+\log r)`$ bounded fan-in depth and $`O(rp\log r)`$ bits to describe by listing gate addresses. Gates over the three-element field have constant bit cost. A literal list of all the probe summands would instead have $`t\binom r2`$ occurrences and $`\binom r2`$ distinct pairs. The implementation uses only internal arithmetic, exposing no individual transforms to the leaf.

## A product at every chosen tree

The all-zero parameter input fixes the zero response and a tree. As in [the marked cut argument](proof.md#choosing-the-comparisons-after-seeing-the-probes), each side of some edge contains at least $`r/3`$ data bits. At least $`5B/21`$ blocks have at least $`s/8`$ sites on the left, since otherwise the left total is below $`r/3`$. The same holds on the right. These two lists cover all blocks, so one can select disjoint sixths, one per list. For example, assign the blocks in only one list first up to each quota, then use the overlap. A maximal crossing matching between the sixths has at least $`B/12`$ edges. Greedily keep an induced matching by discarding edges that touch a neighbor of a kept endpoint. At most $`1+2(512-1)`$ matching edges are consumed per step. Keep exactly

```math
h=3\left\lfloor B/(36\cdot1024)\right\rfloor=\Theta(B)
```

of these edges. Orient each from the left-rich block to the right-rich block. No other block edge joins two active blocks.

For each such edge $i$, between its available left and right slots the slot graph has a matching of size at least $`s/16`$, again by maximality. Retain exactly $`s/16`$ pairs indexed by $`u\in U_i`$, with partner $`\sigma_i(u)`$ on the right. The maps $`\sigma_i`$ are injective and satisfy $`u\cdot\sigma_i(u)=0`$. Set exactly the masks of these retained pairs to one. Keep the data zero except at the retained slots. A row indexed by $`x\in\Omega=\prod_i U_i`$ has one hot bit at $`x_i`$ per left block. A column indexed by $`y\in\Omega`$ has one hot bit at $`\sigma_i(y_i)`$ per right block. All fixed bits have the same values for every row and column.

On this product the forced bit is $`[x=y]`$. The data weight is $`2h`$, a multiple of three, so $G$ vanishes. The only possibly nonzero responses are the $h$ bits $`x_i\cdot\sigma_i(y_i)`$. In particular every diagonal reaches the zero leaf. In any active pair the full cross matrix of its trit on those slots, including the contribution from $G$, is the restriction of $`J+(J-H)/2=H`$ over the ternary field. It has rank at least $`s/256`$. Indeed the chosen $`s/16`$ columns have full column rank on all rows by $`HH^\top=sI`$, with $s$ a unit in characteristic three. Translate the chosen row set uniformly in the binary label space. The expected intersection with a row basis of those columns is $`s/256`$, and translation merely multiplies each column by a sign. Thus the individual block contributions matter even though the probes share a dense term.

## Thin both index sets together

For sufficiently large $p$ there exists $`T\subseteq\Omega`$ with $`|T|=2^{\lfloor hp/3\rfloor}`$ such that every constant-transcript rectangle on $`T\times T`$ has smaller side below $`24p`$.

For a nonempty such rectangle take the affine spans of each projected row set and of each projected column set **after** applying $`\sigma_i`$. Four corners show that the two difference spaces in block $i$ are mutually orthogonal over $`\mathbb F_2`$. Their dimensions sum to at most $p$. Hence the two products of affine spaces have cardinality product at most $`2^{hp}`$. One of them has size at most $`2^{hp/2}`$. On the column side pull this product back through $`(\sigma_i)_i`$, which cannot increase its size.

There are at most $`2^{1+h(p^2+p)}`$ candidate small sets inside $`\Omega`$, by specifying a base and at most $p$ generators per block, padding with zeros and choosing the side. Sample $T$ uniformly without replacement. A fixed such small set contains at least $`24p`$ sampled points with probability at most

```math
\binom{|T|}{24p}
     \left(\frac{2^{hp/2}}{2^{h(p-4)}}\right)^{24p}
\le 2^{-24ph(p/6-4)} .
```

This uses the union bound on positions of the sample and $`|\Omega|=2^{h(p-4)}`$. The union over candidate sets has probability below one, for example when $`p\ge48`$. This proves the assertion simultaneously for all responses on the restricted product. The sample is an existential choice of a minor. No list of its elements is supplied as advice to either computation.

## Charge the forced zeros together

Let $R$ be an arbitrary binary completion on $`T\times T`$ at the zero leaf. Over $`\mathbb F_2`$ its entrywise product with

```math
A(x,y)=\prod_{i=1}^{h}\bigl(1+x_i\cdot\sigma_i(y_i)\bigr)
```

is the identity. Each factor is a sum of $`p+1`$ separated terms. Distributing gives

```math
2^{\lfloor hp/3\rfloor}\le(p+1)^h \,\mathrm{rank}_2(R)
                        \le (p+1)^h D .
```

This proves the bound since $`\log_2(p+1)=o(p)`$, $`s=\Theta(\log r)`$ and $`p=\Theta(\log\log r)`$. In particular a genuine identity **submatrix** on the reached cells of this product gives at most $`24p`$ rows. The binary filter uses many more prescribed zeros together. The proof works with cancellation and for every mixed completion.

The rank product is the classical idea in [Lubetzky and Stav, Claim 2.5](https://arxiv.org/pdf/0806.1919v1#page=9). The point here is that a probe can have large ternary mixed rank and a cheap **binary** filter on a suitably chosen product. The earlier [all-cut ceiling](../bit-reached-rank/tests.md#no-large-fully-reached-rectangles-across-any-cut) at `dfb324f053c5abc5e8a2c25ee075e914b1bb98f7` instead limits rectangles throughout the fixed-wiring universe. We give no such global ceiling for the present trits. Outside the sampled product there may be much larger rectangles. Conversely the earlier random probes are not known to admit the present binary filter.

[Dense.lean](Dense.lean) proves `filterRank` with potentially different row and column label maps, pointwise orthogonality on the diagonal and a factorization of width $D$ exact on the simultaneous zeros. Its axiom report contains only `propext`, `Classical.choice` and `Quot.sound`. The graph construction, sampling, derivation of the hypotheses and size estimates are hand proofs. Replay with the [pinned toolchain](proof.md#formal-coverage).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-transcripts
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Dense.lean")
```
