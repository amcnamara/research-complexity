# Two probes and an exact conditional draw

Use the [graph cells](cells.md) and the [two-order model](lower.md). For a graph $X$ denote its cell by $C$ and that cell's representative by $`A_C`$. The sampler and compiler are in [shared.py](shared.py). Each order uses only its own rank. The key idea is to compare a common representative with another member of its orbit. The common bit cancels in the correlated comparison. It also makes all outputs agree **across** parts on an invariant table.

## The rank supply

For $`u\ge2`$ let $`N=2^{u^2}`$, $`k=\min\{j:j!\ge N\}`$, $`v=k+3`$, $`V=v!`$ and $`R=\lfloor V/N\rfloor`$. We have $`2u\le k\le u^2+1`$. Indeed $`(2u-1)!\lt2^{u^2}`$ follows by induction from $`u=2`$ and $`(2u)(2u+1)\lt 2^{2u+1}`$ for $`u\ge2`$, and $`(u^2+1)!\ge 2^{u^2}`$. In particular

```math
(k+1)(k+2)(k+3)\le R\le V/N\lt k(k+1)(k+2)(k+3).
```

We need $d$ slots for every graph with both $`Nd\le V`$ and $`d\,u!\mid V`$. Let $`\nu_2`$ denote the exponent of two. Choose

```math
b_0=\lfloor\log_2 R\rfloor-\lfloor\log_2 u\rfloor,\qquad
b=\min\{b_0,\nu_2(V/u!)\},\qquad
d=2^b\max\{m\ge1:2^b m\le R,\ 2^b m\mid V/u!\}.
```

The maximum exists by $`m=1`$. Even at finite sizes $`b\ge\lfloor\log_2 u\rfloor+1`$. For $`b_0`$ use the lower bound on $R$. For the valuation, the interval from $`u+1`$ through $`2u+3`$ contains at least $`\lfloor(u+3)/2\rfloor`$ even integers. This suffices.

Eventually $`b=b_0=\Theta(\log u)`$ and $`m=\lfloor R/2^{b_0}\rfloor`$ works. Indeed $`m\lt2u`$, while $`k\ge u^2/\log_2 k`$ by $`k!\le k^k`$. Thus the interval $`u+1,\ldots,v`$ eventually has length greater than $2u$ and contains a multiple of $m$. Even after removing this multiple, at least $`\lfloor(v-u)/2\rfloor-1\ge b_0`$ even factors remain. It follows that

```math
\beta=Nd/V,\qquad 0\le 1-\beta\lt N2^{b_0}/V=O(1/u)\qquad\text{eventually}. \qquad (5)
```

Use the first $Nd$ ranks, starting at zero, as pairs $`(X,j)`$ by dividing by $d$. The quotient gives the row-major graph integer and $`0\le j\lt d`$ is the slot. For each cell $C$, all $`d|C|`$ such ranks form one part. Its weight is exactly $`d|C|/V`$. The $b$ low bits of the slot are uniform independently of the graph on the active ranks, including conditional on any cell.

The remaining $`V-Nd`$ ranks are inactive. Use consecutive parts, repeatedly taking the largest factorial no greater than the remaining length, or the whole remainder if it divides $V$. Every part size divides $V$. There are $`O(v^2)`$ such parts, since a greedy expansion below $`v!`$ uses $`i!`$ at most $i$ times before dropping to a smaller size. They have no effect on the leading count. Thus

```math
L\le (1+O(u^{-2}))N/u!+O(v^2)=(1+O(u^{-2}))N/u! .\qquad (6)
```

## Sampling

For the first rank $r$ and one fresh independent uniform rank $t$ below $V$, `Plan.mate(r,t)` implements the second draw. On an active part take $`j'=t\bmod d`$ and $`i=\lfloor t/d\rfloor\bmod u!`$. Because $`d\,u!\mid V`$, these are independent uniform indices in their ranges. Use the cell lift on $i$ to obtain $`X'`$ and output rank $`d X'+j'`$. On an inactive part of length $a$ starting at $s$, output $`s+(t\bmod a)`$.

For each fixed first rank in a part of size $a$, every possible mate in the part has exactly $`V/a`$ preimages among the fresh ranks. The conditional law depends only on the part. The second marginal is uniform since a part of size $a$ has weight $`a/V`$ and each rank within it receives conditional probability $`1/a`$. Both input ranks can be supplied as uniform orders by ranking. Decoding a returned rank into an order uses permutation unranking. The sampler uses no rejection, oracle or further randomness. Neither evaluation is given the other rank or the fresh random index.

## Compiler and relative error

On an inactive rank output zero. On an active rank $`(X,j)`$ apply the permutation word from the low $b$ bits of $j$ to $X$, obtaining $Y$ in its orbit. Query exactly $`f(A_C)`$ and $`f(Y)`$ and output their XOR. There is no adaptivity in the construction.

**Word distribution.** Use the bounded list of [indexed generators](../logic-path-density/generators.md#source-and-what-is-being-imported) at `c19951696a22f903c88b2ed672190cfbea6974ee` and the [padded norm estimate](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons) at `867341d17871d6552ca64d5765f11ceae3d906cc`. The external published input is [Kassabov, 2007](https://doi.org/10.1007/s00222-007-0065-y) with the precise [v1, Corollary 2.2 and Theorems 2.3 and 3.1](https://arxiv.org/pdf/math/0505624v1#page=12) estimates as used in the indexed construction. No stronger expansion or efficient canonization hypothesis is needed.

Let the list length be $`a\le u`$, $`c=\lfloor\log_2 a\rfloor+1`$ and pad with identities up to $`2^c`$ entries. Read $`\lfloor b/c\rfloor`$ consecutive letters of $c$ bits, ignoring extra bits. The earlier bound on the centered norm of one letter is $`1-1/J`$, where $`J=8a\,2^{2c}B^2`$, $`n_0=(2^{45}-1)^6`$ and $`B=u^3`$ for $`u\lt n_0`$, $`B=2n_0^3`$ otherwise. Both $J$ and $c$ are bounded by absolute constants. The mean word operator $P$ maps $f$ to the expectation of $`f(Y)`$ at each $X$. It preserves orbit means and fixes orbit constants. Its norm on the orthogonal complement of these constants is at most

```math
\lambda=(1-1/J)^{\lfloor b/c\rfloor}\lt1,\qquad \lambda\longrightarrow 0.
```

Strictness uses $`b\ge c`$. The constants make the general numerical estimate weak at small sizes.

**Conditional variance.** Use uniform graph measure. Write $\Pi$ for averaging within each orbit and $H$ for averaging within each cell. These are orthogonal projections, $`H\Pi=\Pi`$ and $`\Pi H=\Pi`$. With $`w=f-\Pi f`$, the source discrepancy is $`\Delta=2\|w\|_2^2`$.

On an active part the mean of the second queried bit is $HPf$. The output mean is this value or its complement, according to $`f(A_C)`$. Complementing both readings leaves their disagreement unchanged. The **same** anchor also forces zero output on every part of an invariant table, even if different orbits have different invariant bits. Simply outputting $`f(Y)`$ would fail the ordinary test, for example on the invariant parity of the number of arcs.

Conditional on an active part, two independent draws disagree with probability $`g(HPf)`$ for $`g(x)=2x(1-x)`$. Average over active parts with their graph weights. The linear term is unchanged since $HP$ preserves the overall mean. Use $`f^2=f`$ and orthogonality of $`\Pi f`$ and $HPw$. Thus the exact loss and the uniform accuracy bound are

```math
\begin{aligned}
D&=\beta\,\mathbb E g(HPf)
   =2\beta(\|f\|_2^2-\|HPf\|_2^2)
   =\beta(\Delta-2\|HPw\|_2^2),\\[0pt]
\beta(1-\lambda^2)\Delta &\le D\le\beta\Delta .
\end{aligned}\qquad (7)
```

The relative error bound $`1-\beta(1-\lambda^2)`$ tends to zero and is strictly below one at every size. The cell-count argument never discards an exceptional graph in this estimate.

**Extremes.** On an entire orbit forming one cell, $`HPw=0`$ there. On any orbit of size $t$ with one exceptional bit, its contribution to $\Delta$ is $`2(1-1/t)/N`$. Even if it is split into many cells, (7) charges the loss against that contribution by applying the calculation on the orbit alone. A balanced orbit has contribution $`t/(2N)`$, with exactly the same multiplicative guarantee. The bound also holds simultaneously on mixtures of these inputs. Each positive output witnesses unequal bits in a single orbit. Conversely, positive source disagreement makes $`D\gt0`$ by (7), hence some pair of ranks within one part differs. This gives ordinary path disagreement as well. The ordinary test only requires the zero equivalence.

## Uniformity and through-bound transfer

Use [path recognition and full ranking](../logic-path-random/traversal.py) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d`. Only directed spanning paths at the designated sizes are eligible. Such a path has no nontrivial automorphism, so the uniform order gives a uniform traversal rank. Use $`V_0(0)=0`$, $`V_0(1)=2`$ with no calls, then $`V_0(u)=k(u)+3`$ for $`u\ge2`$. The map increases strictly by $`k!\lt kN\lt 2^{2u+1}N`$. Return zero at other sizes and off the paths. Sizes zero and one admit no source disagreement. At every bound $n$ a source witness through $n$ exists iff a path witness through $`V_0(n)`$ exists. This also preserves the complementary invariance test.

The map, inverse on its range, ranks, moves and keys are computable in polynomial bit time on unary sizes. For example, compute $`V_0`$ by integer multiplication, scan sizes for inversion and use lexicographic factoradics for traversal ranking. $V$ has $`O(u^2)`$ bits by the bound on $`V/N`$. There are only $`O(u^8)`$ possible multiplicities to inspect since $`R=O(u^8)`$. All inactive lengths can be found with polynomially many divisions. [The cell algorithm](cells.md#labels-from-four-vertices) uses only a fixed power of $u$ operations on polynomial-length data, and the word has $`O(\log u)`$ letters with polynomial-time index computations. This also bounds the pair sampler. For a clocked source add at most twice the supplied polynomial clock at matrix length $`u^2`$ to the work of a single evaluation. Nothing in the compiler inspects the source description or the unary bound.

## Checks

Run `python3 -B checks.py`. [The tests](checks.py) verify the allocation, factorial divisibility and strict rational error certificates at sizes two through 64. They check every interval length, and test the sampling endpoints of all intervals through size 16 and selected intervals above that. Two exact controls exercise the probability bound.

* At $`u=2`$ there are 5,040 ranks, 280 slots per graph, ten active parts and one inactive part. The program verifies all path decodings, query addresses and outputs on three representative tables. For each part it enumerates every fresh rank to check conditional multiplicity. Integer counts from these addresses on all 65,536 tables give $`D=(8/9)\Delta`$. All 1,024 invariant tables and only those tables have ordinary zero disagreement.
* On eight vertices the orbit with exactly one loop and no other arcs gives cell sizes 1, 1, 1, 1 and 4. For all 256 assignments on that orbit with other bits zero, enumerate every word seed at each starting point and compare direct weighted disagreement with the exact loss in (7). For the positive cases $`D/\Delta`$ ranges from about 0.619873 to 0.972946. One defect at the last loop gives about 0.872826 and setting the last four loop positions to one gives about 0.797762. These are finite-size measurements.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-shared/Energy.lean
```

[Energy.lean](Energy.lean) checks invariance of the disagreement formula under complementation and the weighted squared loss on one orbit given conservation of the mean. Scale both the orbit fraction of ones and the cell means to denominator $V$, which is divisible by every orbit size and every part size. Use graph counts as weights. Lean 4.19.0 reports `propext` and `Quot.sound` for `xor_invariant`, `aggregate` and `loss`. The conditional sampler, indexing, conservation premise and contraction bounds are justified by hand.
