# Which output vectors can be placed, and what do they cost?

Keep the [global doubling identity](force.md#model-and-range), with freedom to inject the nonconstant outputs into distinct eligible physical links and to choose the remaining constants. Put $`T(v)=\sqrt{\ln v/\ln\ln v}`$. We show that **one raw coordinate per old label is sufficient** at order $`V=\lceil C vT(v)\rceil`$ for every $`|R|\le C_0 V^2/(\ln V)^2`$, with $C$ sufficiently large for fixed $`C_0\gt0`$. By [raw necessity](force.md#two-consequences), it is also necessary at this scale for $`a=o(v/T(v))`$, even with a single old central weight. This characterizes vectors up to placement in this range. It does not say that every prescribed layout of those coordinates works.

## A positive map outside the comparator model

Place one copy of every old label in the output vector. On the remaining copy, partition into blocks of four and keep any leftovers raw. For bits $`x_1,x_2,x_3,x_4`$ of a block take the following four outputs. The pairs used in the first two rows are a path and its complement.

```math
\begin{aligned}
p&=x_1 x_2\lor x_2 x_3\lor x_3 x_4,\\[0pt]
r&=x_1 x_3\lor x_1 x_4\lor x_2 x_4,\\[0pt]
u&=x_1\lor x_2\lor x_3\lor x_4,\\[0pt]
z&=(x_1 x_2)(x_3 x_4).
\end{aligned}
```

Products mean AND. This costs six pair products, four binary ORs for $`p,r`$, three for $u$ and one further AND for $z$, for $`14\lfloor n/4\rfloor`$ binary gates altogether. The block outputs have the same total weight as the four inputs. At weight two precisely one path contains the chosen pair. At weight three every triple spans an edge of each path. The other weights are immediate.

**No sequence of disjoint comparison layers on the original doubled wires realizes this vector** when there is at least one full block. Allow permutations throughout, but no additional copies or access to old inputs. The claim concerns realizing the outputs jointly on the whole cube.

* If a comparator on two positive functions outputs an exact raw bit $`x_i`$ as its AND, both functions dominate $`x_i`$. At the top word missing $i$, one operand must be low. By monotonicity that operand is at most $`x_i`$, hence equals it. For an OR, both operands are at most $`x_i`$ and one is high at the singleton $i$, again forcing equality. In either case the two operands are comparable, so the gate implements fixed routing on all inputs.
* Replace every comparator with comparable operands by its fixed wiring. No remaining comparator can output a raw bit. Thus each required raw output must be an untouched wire, traced back through permutations. Remove one such wire per input and both wires of any leftover label.
* On the remaining distinct inputs the first comparator would identify words related by swapping its two input positions. Every later output would be invariant under that transposition. No transposition within a block preserves $p$, since the only symmetries of the four-vertex path are the identity and reversal, which exchanges two pairs. For a swap between blocks, a singleton word changes which block has $u$ high. Without a comparator the residual outputs are not a permutation of inputs either.

The separation is for the stated supply of wires. The residual coordinates may all be placed in a part of the host too small to contain a physical clique. They are charged, and contribute to the promised weight, without changing the required clique decisions.

## Placement of an arbitrary residual vector

There are exactly $`2n`$ nonconstant coordinates by (1). After reserving one raw coordinate per label, the remaining $n$ positions carry a vector of weight $`|x|`$. Use [the prior groups and padding](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#matching-upper-bound) with this entire vector substituted for the spare copy. Here is why the wiring works for any such functions.

1. Set aside $`2v`$ vertices with no outside connections. They have at least $n$ eligible internal pairs eventually because $`|R|=o(v^2)`$ at this choice of $V$. Use $n$ such links for the residual outputs. All other internal links are zero. The group has size below $`K=\lceil V/2\rceil`$.
2. Split the rest evenly into two sides. Discard from group selection the at most $`V/8`$ right sites missing more than $`8C_0 V/(\ln V)^2`$ left neighbors. Each kept right site misses at most fraction $`f=24C_0/(\ln V)^2`$ on the left. Let $`u=\lceil\sqrt{8\ln V/\ln(1/f)}\rceil`$. From $`2v`$ uniform disjoint groups of $u$ left sites, some choice has at least $v$ groups each missing adjacency to at most fraction $`f^{u/2}`$ of kept right sites, by averaging since the expected missed fraction is at most $`f^u`$. Fix those $v$ groups. A uniform disjoint selection of $v$ such groups on the right misses any given group pair with probability at most $`f^{u^2/2}\le V^{-4}`$. Fix a selection with every group pair adjacent. The sizes fit for sufficiently large fixed $C$.
3. Index one group on each side by each old vertex. Place the raw bit for $`i\lt j`$ between an actual site in left group $i$ and one in right group $j$. These links are distinct. Use a multipartite graph with one part per used site. Its two alternatives require the site's old vertex to be chosen or omitted, respectively, the actual site requiring chosen. Use the [membership counter](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/exchange.md#records-for-a-guessed-graph) on the $v$ named bits with sum $`k=\lceil v/2\rceil`$. Padded binary addition, one part per input and full adder plus a root record, uses at most $`37v`$ vertices. All within-part links are zero. Across parts, apart from the raw links, use one exactly for consistency on shared names. Each raw link joins different names. A transversal clique selects exactly $k$ vertices and requires all internal raw pairs. Conversely any such old clique supplies a transversal.
4. Let $p$ be the number of parts and $z$ the excess vertices over one per part. We can arrange $`V\ge64(37v+4uv+2v)`$, so $`p,z+2v\le V/64`$. Use [the shift construction](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/exchange.md#padding-to-the-physical-threshold-and-promise). Add $`K-p`$ fully joined singleton parts. The remaining $`V-K-z-2v`$ independent spares each get optional links to one representative per part except two new singletons. A spare has degree at most $`K-2`$. Thus the physical clique bit equals the old bit everywhere.

Before adjustment let $`c_0`$ count fixed ones and let $J$ count options. The placement satisfies

```math
\binom{K-p}2\le c_0,\quad c_0+2n\le\binom{K+z+2v}2\le N/3,
\quad c_0+J\ge2N/3,\qquad J=(V-K-z-2v)(K-2).
```

Indeed $`K+z+2v\le13V/25`$ and $`K-p-1,K-2,V-K-z-2v\ge12V/25`$ eventually. For a source band beginning at $`b_0\in I_N`$ and old block beginning at $l$, set exactly $`b_0-2l-c_0`$ optional links high. This count lies in $`[0,J]`$. The physical weight at old weight $t$ becomes $`b_0+2(t-l)`$. All negative positions are tied consistently, even those also read positively. Unused vertices from the group selection may carry any of the constant records or spares.

## Conditional circuit size

Keep the ordinary size premise $`n^{A_0}`$ eventually. In addition assume, for each sufficiently large $v$ at the chosen $`V(v)`$, a single signed HC circuit of size at most $`N^B`$ with $`|R|\le C_0V^2/(\ln V)^2`$, correct on **all** graphs at all $`D=D(V(v))\to\infty`$ consecutive weights in its band $`[b_0,b_0+D-1]\subseteq I_N`$. The exponents and support constant are fixed. Count binary AND and OR and unary NOT including input negations, with free constants, wires and fan-out. The map itself is positive.

Consecutive old weights have step two physically. The exact span for width $d$ is $`2d-1`$, so put

```math
d=\lfloor(D+1)/2\rfloor,\qquad M=\lceil n/d\rceil,\qquad
q=\lceil\log_2 M\rceil .
```

Let $P$ count **all** binary gates in one shared implementation of the preprocessing vector. Changing the constants for a block does not change these gates. If the preprocessing differs between blocks, charge every distinct gate in the union instead. The placement above only changes constants. Each of the $M$ blocks covering weights one through $n$ uses a separately wired source, with the last block shortened if needed. All negations of its signed inputs become constants. The [ordered selector](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#conditional-circuit-budget) yields one exact output with at most $q$ NOTs and size at most

```math
P+MN^B+2n^2+4(2^q-1)+q+2M+1. \qquad (11)
```

All prefix thresholds use at most two binary gates per entry. Pad to a full ordered tree with empty blocks starting at weight $`n+1`$. At each depth OR the conjunctions of active flags and right-start thresholds, negate that decision once and send the two polarities down under each node's flag. Exactly one node is active per level. This costs at most four binary gates per internal node and one inversion per level. Mask and OR the real leaf answers, requiring positive weight at the end. This includes $`M=1`$ and handles zero. Use zero off triangular lengths and supply direct circuits for finitely many initial sizes.

* Two raw vectors give $`P=0`$. The four-input example gives $`P=14\lfloor n/4\rfloor`$. The comparison tree with a raw copy and leftover raw labels in [the sharpness test](force.md#incidence-and-certification-are-different-counts) costs $`2(2^{a-1}-1)`$ when $`2^{a-1}\le n`$.
* For a specified residual vector of $n$ functions of arity at most $a$, a positive DNF of minimal high sets per coordinate gives $`P\le n(a+1)2^a`$. This guarantees polynomial cost at any fixed $`a\le C_2\log_2 n`$ with constant $`C_2`$. For larger growing arity, a fixed polynomial cost for an arbitrary supplied map must be justified separately. The structural lower bound is independent of that cost.

Since $`N=O(n\ln n/\ln\ln n)`$, if $`P=O(n^H)`$ at a fixed exponent, (11) is $`O(n^{\max\{H,2B+2\}})`$. It saves $`\log_2\min(n,d)-O(1)`$ NOTs relative to $`\lceil\log_2 n\rceil`$ conditionally. No implication from ordinary size to the required signed source is established. The obstruction does not imply a circuit lower bound for unrestricted positive preprocessing or arbitrary redesign.

## Finite checks

Run `python3 -B blocks.py` here. [The controls](blocks.py) test all block words, the six transpositions and all 28,224 pairs of increasing four-bit operands for the raw routing observation. They also check 8,176 doubled words including leftovers, 335 contexts in the [promise-only padding test](support.md#if-the-weight-law-itself-is-promised) and 39,824 shift endpoints for both parities. The separation for arbitrary layer counts, the support estimates and the upper construction are hand proofs.
