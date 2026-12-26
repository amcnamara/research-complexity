# Sharp depth from a linear-size single-NOT source

**Unconditional strengthening of [the parity example](sharp.md).** For every sufficiently large even $w$, on $`N=2w^2`$ independent essential inputs there is an increasing total output with all of the following properties.

* A binary circuit of size $`O(N)`$ and depth $`O(\log N)`$ uses one NOT immediately above $w$ disjoint rows of width $w$. Every input occurs exactly once inside that guard. The output also has a polynomial-size one-NOT formula.
* Any input-independent distribution of positive formulas correct with probability at least $`2/3`$ at every word needs a leaf cap of $`2^{\Omega(\sqrt N)}`$. Positive binary DAGs under the same guarantee need a depth cap of $`\Omega(\sqrt N)`$, regardless of size.

Under the additional [sparse matching premise](transfer.md#a-power-lower-bound-with-any-fixed-aspect-exponent), for infinitely many such lengths a single linear-size source has both this positive depth lower bound and a positive size lower bound $`N^{1+\delta}`$ for some constant $`\delta\gt0`$. This combined statement uses unrestricted source depth. It follows by joining two constructions with a common complemented signal.

## A linear map with inexpensive transpose

We give the elementary existence argument to specify exactly what is used. Linear-size good binary encoders are classical. Compare [Spielman, IEEE Transactions on Information Theory 1996](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=1) and the [encoder and transpose statement in Cslib Frontier, Theorem 7.1](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Linear/MatroidGirthLB/SpielmanEncoder.html). We need only nonuniform binary XOR circuits for the transpose. All constants here are deliberately large.

For $t$ a power of two construct a linear map $`E_t`$ on $t$ bits with $`1600t`$ output bits. Every nonzero input has image of weight at least $`6t`$. Its transpose has a binary XOR circuit of linear size and logarithmic depth. At $`t=1`$ repeat the input. Otherwise let $`m=t/2`$, and set

```math
E_t(x)=\left(\underbrace{x,\ldots,x}_{1536\text{ copies}},
  A E_m(Bx)\right).
```

Here $B$ maps $t$ bits to $m$ and $A$ maps $`1600m`$ bits to $`64t`$.

**First map.** Choose eight independent uniform destination positions in $`[m]`$ per input of $B$, summing all contributions at each destination modulo two, including repetitions. We can ensure $`Bx\ne0`$ for every weight $`1\le s\le t/256`$. If that fails on a particular support, its $`8s`$ contributions land in at most $`4s`$ positions since every count is even. For fixed $s$ the union bound is at most

```math
\binom t s\binom m {4s}(4s/m)^{8s}
\le\left(e^5\,8^4(s/t)^3\right)^s
\le (1/20)^s .
```

The sum is below one. Each row of $`B^\top`$ uses at most eight inputs.

**Second map.** For each of the $`64t`$ output positions take $`D=1024`$ independent samples. Each sample is zero with probability one half and otherwise takes a uniformly chosen input position. Add the samples modulo two. For any fixed nonzero word in the image of $`E_m`$ the weight fraction $p$ is at least $`6/1600`$. Each output bit is one with probability

```math
(1-(1-p)^D)/2\ge (1-\exp(-6D/1600))/2\gt 2/5 .
```

By the bounded independent variables tail bound, the chance of fewer than $`64t/5`$ ones is at most $`\exp(-2\cdot64t/25)`$. The union bound over at most $`2^m`$ words is below one half.

For input position $i$ write $`d_i`$ for its number of sampled appearances. The binomial law has mean below $D$ and second moment at most $`2D^2`$. Thus the expected sum of $`d_i`$ over positions with $`d_i\gt32768D^2`$ is at most

```math
\frac{\sum_i\mathbb E d_i^2}{32768D^2}
\le\frac{1600t}{32768}.
```

With positive probability the weight guarantee holds and that sum is at most $t$, by Markov's inequality. Fix such a choice. Zero every output using an overrepresented position, losing at most $t$ ones on any word. This defines $A$ with bounded fan-in for its transpose and output weight above $`6t`$ on every nonzero word in the image of $`E_m`$.

If $`|x|\ge t/256`$ the copies already give $`6t`$ weight. Otherwise a nonzero $x$ passes through both maps with the required guarantee. The transpose computes the sum of the copies and $`B^\top E_m^\top A^\top`$ on the remaining coordinates. It adds $`O(t)`$ gates and constant depth to the recursive transpose. Summing over powers of two proves the claims. No search for the maps is needed.

## Substitution in the parity proof

Keep $`k=97r`$, $`L=2k`$ and choose $t$ the least power of two at least $L$. Give each of the two groups in a row $`1600t`$ orientation bits for a vector and $L$ extra orientation bits. Write $u,v$ for the vectors, $b$ for the XOR of the two extra strings, and $`u\odot v`$ for the vector of coordinate products. Read the table as

```math
b\oplus (E_t^\top(u\odot v))_{[L]}.
```

Here $`[L]`$ selects the first $L$ outputs. The table remains uniform for a uniform orientation. In a nonconstant character indexed by $`\eta`$, pad $`\eta`$ with zeros to length $t$. Apart from the extra bits its sign is

```math
(-1)^{\sum_{j:\ (E_t\eta)_j=1}u_j v_j}.
```

If both views omit the same group the missing extra bits give exact cancellation. Otherwise this is an inner product on at least $`6t`$ positions. Fixing the other coordinates and using Cauchy–Schwarz as in [the two-view argument](sharp.md#encoding-all-table-bits-at-once) gives correlation at most $`2^{-3t}`$. Summing the nonconstant characters over rows gives $`k2^{L-3t}\le k2^{-2L}`$. The remainder of the signed proof, including the lower bound $`2^{r-1/2}`$ on leaves, applies unchanged.

In each row compute all table bits and their complements together by sharing the transpose circuit. Both signs of a product or XOR cost a constant number of binary AND and OR gates from both signs of the arguments. Input signs are the two ports. The full-row and double tests ensure the correct interpretation on the entire cube as in [the source definition](sharp.md#one-not-and-two-test-inputs). There are $`O(k)`$ data items since the degree is bounded, and each bad-item test reads at most 194 table entries. Hence the positive upper branch costs $`O(k)`$ per row. The lower branch uses shared readiness tests and constant work per item. All disjunctions and conjunctions can be balanced. The total, including the guard and its one NOT, is $`O(k^2)`$ gates and $`O(\log k)`$ depth.

### Prescribing the dimensions and making all ports essential

For every sufficiently large even $w$ take $k$ the largest multiple of $`97\cdot6`$ at most $`w/13000`$. Thus $`k=\Theta(w)`$ and $`2(1600t+L)\le w`$. Take either $w$ or $`w/2`$ rows overall. The first $k$ are the rows just constructed. Enlarge both groups equally to width $`w/2`$, testing the added columns for readiness and doubles and ignoring the added signs when decoding. The two-view proof still holds by fixing unused signs or averaging them out independently.

Use the remaining rows to store all data items as individual ports, reserving at least one entire column per row as padding. There is enough room for large $w$ since there are $`O(k)`$ items and $`\Theta(w^2)`$ available ports. Treat every unused port as padding. Extend the guard to include every row. OR all padding bits into the final answer. If any is one the output is one. Otherwise no data row is full and the original function is recovered on the first rows and the data. This proves total monotonicity. It preserves both compatible test families with padding zero. It also preserves a low true word.

Every input matters individually.

* A padding bit changes the all-zero answer. With every bit zero the lower branch fails on the data requirements and the upper branch has no full row.
* For a port in the first $k$ rows, set just its row to an orientation choosing its mate, with all other rows and data zero. Turning on that port creates a double on a full row and changes the answer to one.
* For a data bit choose one exact full row with a table making that item bad. This is possible since the cycle gives each vertex a nonempty incidence set, and the extra bits realize any table. With all other rows and data zero, switching that item on changes the answer to one.

The total number of gates including all padding and the enlarged guard remains linear in the new length, and depth remains logarithmic. Unfolding the positive branches gives polynomial-size formulas. Use $`A\lor(B\land\neg G)`$ with its one occurrence of the complemented guard, so only one NOT appears in the formula.

## Pointwise randomization

Suppose every positive formula in a distribution has at most $s$ leaves and its pointwise error probability over the draw is at most $`1/3`$. Take an odd number $`T=O(N)`$ of independent draws with sufficiently large leading constant. The majority error probability at a fixed word is at most $`e^{-T/18}`$, so some list is correct on all $`2^N`$ words. A positive formula for majority uses at most $`2^{O(\log^2 T)}`$ leaves. For a threshold $a$ split the input list into halves, and OR over $`0\le j\le a`$ the conjunction of threshold $j$ on the left with threshold $`a-j`$ on the right. Out-of-range thresholds are constants. Each of $`O(\log T)`$ levels loses at most a factor $`2(T+1)`$ in the number of copies. Substitution gives

```math
s\cdot 2^{O(\log^2 N)}\ge2^{r-1/2},
```

so $`s\ge2^{\Omega(\sqrt N)}`$. For depth cap $d$ unfold every draw to at most $`2^d`$ leaves. This forces $`d=\Omega(\sqrt N)`$. Both orders match the [mixed upper bound](mixed.md) for the logarithmic-depth source, by balancing the mask operations and unfolding. The argument also works for any fixed error below one half.

## One source with both lower bounds

For two increasing outputs on disjoint words write $`F_i=A_i\lor(B_i\land\neg G_i)`$ with ordered positive branches $`A_i\le B_i`$. Take

```math
\begin{aligned}
F&=(F_1\lor G_2)\land(F_2\lor G_1)\\[0pt]
 &=((A_1\lor G_2)\land(A_2\lor G_1))\lor
    (B_1\land B_2\land\neg(G_1\lor G_2)).
\end{aligned}
```

If both guards are low the value is $`B_1\land B_2`$. With one high the corresponding upper branch decides, and with both high the answer is one. The first expression proves monotonicity and recovers either component by fixing the other at a low true input. The second uses one shared NOT and linear overhead, even if positive branches are obtained by freezing all outgoing NOT wires. [Join.lean](Join.lean) proves the identity, monotonicity and restrictions.

Use the [power proof](transfer.md#essential-ports-and-actual-gate-count) with $`\alpha=1/2`$, $`m=\lceil\sqrt S\rceil`$ and width **doubled** to $`w=2m`$. The proof only needs at least two columns per pair and $`mw=\Theta(S)`$. Its low true input sets the second selector and one fresh bit, with everything else zero, then uses the diagonal projection. For the other half use the depth example above with $`w/2`$ rows. They join to exactly $w$ rows of width $w$. All ports remain essential by restriction. The final size is $`O(N)`$ with $`N=2w^2=\Theta(S)`$. Restrictions of positive draws preserve both the pointwise guarantee and the size and depth caps. The power estimate $`S^{1+\gamma/2}\gt N^{1+\gamma/4}`$ still holds eventually. Thus one family witnesses both lower bounds. No polynomial upper bound on positive DAG size is excluded by this argument.
