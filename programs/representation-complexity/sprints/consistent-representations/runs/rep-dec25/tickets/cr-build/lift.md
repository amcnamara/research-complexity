# Reusing a real matrix at every product

TIMING · `cr-build` · 26 December 2026 · simulation · candidate construction

There is a polynomial conversion for a class of nested overlapping sums with arbitrarily many products. After padding, the order of a product of two scaled orthogonal matrices is the **larger** of their orders. An overlapping sum has a different cost. I give a sufficient condition computable on the source DAG and a family on which changing the local lists takes the output down to two real squares. Even a single block can require exponential size for one square on every tree.

## Model and scope

Use [Loconte, Mengel and Vergari, AAAI 2025, Definitions 1–4 and Section 6](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6), also [arXiv v3](https://arxiv.org/pdf/2408.11778v3#page=6). The goal is pointwise equality, with arbitrary signed real amplitudes and a common tree. All sizes count edges, including explicit `Multiply` and the final sum. The output normalization can be absorbed by scaling. There is no inference-time, finite-precision or learning guarantee.

Take a smooth monotone structured-decomposable circuit with $S$ edges, binary products and nonnegative univariate inputs. Drop unary products and binarize sums with linear overhead. The results hold on bits and on explicit finite singleton tables where products are tractably summed. For other domains they apply provided the required singleton square roots are available and **all** same-variable input products required by compatibility, including between the compiled squares, can be integrated efficiently. This proviso can require products of four square roots. Definition 1 uses general singleton functions. Proposition 3 is Boolean, Question 1 omits a domain qualifier, and the next paragraph discusses extending to non-Boolean inputs. The sufficient condition below leaves even the general Boolean case open.

## Construction

For each gate $g$ compute a matrix $`A_g`$ of order $`2^{k_g}`$ such that, pointwise,

```math
A_g^\top A_g=A_g A_g^\top=g I.
```

Use a singleton square root at a leaf with $`k_g=0`$. Scale a matrix by the square root of any incoming weight. At a binary product, use $`k_g=\max(k_1,k_2)`$. Repeat the smaller matrix in diagonal blocks up to the larger order and multiply the matrices. This multiplies the two norm factors, in either order. Only this step needs multiplication across scopes.

At a binary sum use $`k_g=1+k_1+k_2`$. With weighted children $A,B$ of orders $a,b$, form

```math
X=A\otimes I_b,\qquad Y=I_a\otimes B,\qquad
C=\begin{pmatrix} X&Y\\ -Y^\top&X^\top\end{pmatrix}.
```

The two operators commute, also after transposition of either. Hence the cross terms of both Gram matrices vanish, and each diagonal block equals the sum of the two norm factors times identity. Each entry is zero or a signed copy of **one** child entry. The tensor factors were introduced only to index copies. Directly using arbitrary matrices of equal order can fail, for instance a quarter turn and a reflection. If the weighted children have disjoint support, pad to the larger order and add entrywise instead. Zero norm forces the whole matrix to vanish. This optional rule needs a support certificate. The unconditional recursion uses the overlapping rule at every sum.

Write $`D=2^{k_{\rm root}}`$. No intermediate order exceeds $D$. Store one bundle of entries per reachable gate. A product uses $`O(D^3)`$ edges for the scalar products and their sums, and any sum uses $`O(D^2)`$. Signs, copying and zero entries can be implemented by unary weighted sums on the same scope. Thus the entire DAG costs $`O((S+1)D^3)`$. The coefficients can be arbitrary reals. Every nontrivial split remains a source split. A column at the root gives $D$ real amplitudes with the required squared norm on **every** assignment. Even charging a fresh copy and a separate compatible self-product for each output, the total is at most

```math
O\big((S+1)^2 D^7 + D\big).
```

Consequently $`k_{\rm root}=O(\log(S+2))`$ suffices. Without support shortcuts, $`k_{\rm root}`$ counts sum occurrences when retaining both children of each sum and a maximizing child of each product in the unfolded circuit. Copies matter in this count even when gates share storage.

For instance, take $N$ disjoint blocks, each a sum of $q$ products of arbitrary nonnegative univariate tables. All $`q^N`$ combinations may contribute simultaneously. Direct concatenation and tensor products give that many entries. The bound above uses $`D=2^{q-1}`$ for any binary grouping of the blocks. This is polynomial for logarithmic $q$, with arbitrary tables and arbitrarily many factors. For $h$ levels of overlapping binary sums on both branches with interspersed products of equal cost, the recursion instead gives $`k=2^h-1`$ from scalar leaves. The sufficient condition is sensitive to nesting.

The construction can start at an internal scope with a known compatible list of scalar amplitudes. Apply the sum formula to the scalars, using the listed values as order-one matrices. Charge their circuits too. In particular, the list need not be the list obtained by unrolling the source.

## An exact change of lists

Take a product of $N$ disjoint Boolean blocks of the following form. The numbers $`p_j`$ are distinct primes, $T$ a positive integer, and the block length parameter $m$ can vary by block.

```math
F(x,y,z)=\sum_{i=1}^{q} x_i+T y\prod_{j=1}^m p_j^{z_j}.
```

Pad the terms by constant ones to the same scope. This gives a monotone source with $`O((q+1)(q+m+1))`$ edges per block on any chosen internal tree. All $`(q+1)^N`$ paths contribute at all ones. The raw list uses the $q$ flags and the root of the last product. The preceding recipe with these lists uses order $`2^q`$.

Group the flags by count first. On a prefix chain store all indicators of exact prefix count, using the two previous counts selected by the next bit and its complement. This uses $`O(q^2)`$ edges, with the first bit as the base. Weight the final counts by their square roots. The resulting amplitude $u$ and $`v=\sqrt T y\prod_j (\sqrt{p_j})^{z_j}`$ are padded to the block scope and satisfy $`u^2+v^2=F`$. Compose the order-two matrices with top row $`(u,v)`$ and bottom row $`(-v,u)`$ throughout, using a common target tree joining the count scope and the remaining variables in each block, then joining blocks in any order. The *entire product* has two amplitudes. With $`L=\sum_{\rm blocks}(q^2+m+1)`$ they use $`O(L)`$ edges and the explicit squares and sum use $`O(L^2)`$. This redesign is exact for arbitrary simultaneous choices including zeros. At two distinct singleton flag inputs $u$ equals one, while on the union it equals $`\sqrt 2`$. It is not additive on the raw choices.

## Why one square can be expensive here

For a suitable polynomial-bit integer $T$, fixing one flag to one, all other flags to zero and $`y=1`$ leaves a table on $m$ bits with **full signed square-root rank at every bipartition**. Choose the first $m$ primes, put $`M=\prod_j p_j`$, and take $m$ sufficiently large. There are at least $m$ primes through $`4^m`$, since every integer through that bound is a square times a squarefree number, giving at most $`2^{\pi(4^m)}2^m`$ such integers. Hence $`\log M=O(m^2)`$. All logs here are natural.

For all integers $`1\le a\le M`$ simultaneously, arrange that $`1+aT`$ has a prime above $M$ to odd exponent. No such prime can divide $`1+bT`$ for distinct $b$ in range, since it would divide $`a-b`$. Here is a counting proof of existence. Take $`U=\lceil\exp(16\log^2 M)\rceil`$ and sample $T$ uniformly from the integers through $U$ starting at one. Each integer from one to $`X=1+MU`$ with no such prime is a square times a squarefree factor whose primes are at most $M$. For $`s=1-1/\log M\ge3/4`$, summing the upper bound $`(X/n)^s`$ on one for such $n$ bounds their number by

```math
X^s\left(\sum_{j\ge 1}j^{-2s}\right)
\prod_{p\le M,\ p\ {\rm prime}}(1+p^{-s})
\le 3 X^s M^{\mathrm e}.
```

Indeed $`p^{-s}\le\mathrm e/p`$ and $`\sum_{i=2}^M 1/i\le\log M`$. For each $a$ the map from $T$ is injective. The union bound gives failure probability at most $`3M^{1+\mathrm e}X^s/U\le 6M^{2+\mathrm e-16}`$. This is a nonuniform existence argument. It does not require certifying a successful draw in polynomial time.

All $`2^m`$ subset products are different. Thus each entry of the restricted table has a private prime of odd valuation. Their square classes are independent over the rationals, so all products of distinct entry roots are linearly independent over the rationals. For completeness, induct on adjoining these roots. If the next radicand had a root in the preceding field, every independent sign flip there would preserve that root up to sign. In the subset-product basis the different monomials have different sign characters, so the root would be a rational multiple of a single monomial. Its square cannot have the new private prime to odd exponent. This proves quadratic extension at each step, with both signs available and earlier flips extended by fixing the new root. In any square minor the determinant expansion uses distinct entry subsets with coefficients $`\pm1`$, whatever signs the amplitude chooses. It cannot vanish.

In an arbitrary target tree choose an edge with between $`m/3`$ and $`2m/3`$ of these $m$ marked leaves below it by following a heavier child until first below or at the upper threshold. Fix all other blocks at assignments of value one. Any amplitude with $E$ edges separates at this edge into at most $`E+1`$ products, by stopping at gates of the lower scope and collecting their coefficients. At a product above that scope only one child contains it. Sums are linear and shared gates can be collected once. Fixing the other variables preserves this upper bound. Hence one square requires $`E+1\ge 2^{m/3}`$. The compiled square retains the lower bound by the paper's `Multiply` convention. For $`q=N`$, use $`m=N^2`$ in the first block and $`m=1`$ elsewhere for an exponent linear in the total visible dimension. Even the restricted table $`1+T\prod_j p_j^{z_j}`$ is the sum of just two products of singleton functions.

## Attribution and checks

* [Shapiro, Theorems 2 and 7 and Lemma 3](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf) gives the classical full-rate case and tensor and doubling constructions. The block calculation here uses the same orthogonal-design method on function-valued matrices. [Vergari et al., Theorem 3.5](https://starai.cs.ucla.edu/papers/VergariNeurIPS21.pdf#page=21) covers deterministic powers. The count construction is an example. [The earlier separator bound](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/information-dec20b/j20-coins-monotone.md) works for arbitrary Boolean sources and remains the general comparison here.
* [Fawzi et al., Example 5.18](https://arxiv.org/pdf/1407.4095#page=22) gives the prime matrix argument. [Wang and Van den Broeck, Theorem 2](https://arxiv.org/pdf/2408.00876v2#page=3) and [Loconte et al., Theorem 1](https://arxiv.org/pdf/2408.11778v3#page=3) already separate one square. The point of the private primes is full rank on **all** cuts for one two-product source with polynomial-bit parameters, giving a matched one-versus-two control. Priority is open.
* [Lean](Lift.lean) verifies the product and overlapping matrix identities, including the commuting tensor embeddings, on real square matrices. With the pinned Lean 4.19.0 and trust zero both printed axiom lists are `propext`, `Classical.choice` and `Quot.sound`. The circuit accounting, counting argument and rank proof are by hand.
* [Python](lift.py) checks 256 nested assignments, a failed commutation control, 4,096 exact two-amplitude tests over the integers extended by $`\sqrt 2`$, and 32 private primes by testing nonsquare residues after stripping small factors. It builds three-choice blocks $`x_1+x_2+y4^z`$ and compiles all four squares explicitly. For three blocks all 4,096 assignments pass. The shared amplitudes have 210 edges. The compiled sum has 2,218 with sharing or 6,988 with separate squares. Consistent with the [pinned SPFlow constructor](https://github.com/SPFlow/SPFlow/blob/3bd9aea614327ad315f96da1519cac0ef2dbca6b/spflow/modules/sos/socs.py#L82-L126) the outputs share scope and shape. The check also enforces equal recursive splits, which scope and shape alone cannot ensure.

From the repository root, set `T` to this ticket directory and run

```sh
python3 -B "$T/lift.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Lift.lean")
node graph/github_math.cjs "$T/lift.md"
```
