# A costly crossing on an easy path

**BARRIER · candidate counterexample for the uniform obligation.** On a family with a unique endpoint other than zero, one printed bit gives the forced colour. Even approximating the number of red-to-blue crossings, itself a bit on the family, needs exponential width on **every** binary tree of the printed bits. One change to one truth-table entry makes that crossing count the actual forced colour. The same exponential lower bound then holds for every completion of the full promise. A small ordinary circuit still computes this restriction.

This separates two requirements. A bound on an intermediate quantity must survive discarding it. Even an unavoidable answer property needs a cost conversion for unrestricted implementations. The examples refute the corresponding general conversions on restrictions. They leave the full uniform time question open.

## What is measured

Use the [two local constructions and single-entry change](maps.md). The skeleton is fixed before the free input bits $`x\in\{0,1\}^n`$. The printed length $N$ includes all names and tables. Work at locality three for the path and two for the pair control. Each occurrence of $H$ below denotes the same graph inner product

```math
H(x)=\bigoplus_{\{i,j\}\in E(G)} x_i x_j .
```

The auxiliary graph $G$ on the **input indices** has bounded degree. It is distinct from the directed graph on vertex strings. Use one input gate per bit, one AND per edge and a binary XOR reduction. Thus $`g=O(n)`$, $`N=\Theta(n\log n)`$ and the varying printed positions are exactly $n$ single bits.

| Quantity on the intact controls | Unrestricted exact cost at a fixed skeleton | Width in the original coordinates |
|---|---|---|
| Forced answer $b$ on both sides, also chosen on mixed controls | One printed bit | One |
| Extra source count $H$ in the pair control | $`O(n)`$ bounded fan-in gates | $`2^{\Omega(n)}`$ |
| Red-to-blue count $H$ on the unique path, on either side separately | Same | $`2^{\Omega(n)}`$ |
| Forced answer after changing entry $111$ on the blue control | Same | $`2^{\Omega(n)}`$ |

A complete basis AND, OR, NOT implements each XOR with constant overhead. The same uniform gate evaluator suffices on all these synthetic lists, using at most polynomial time on tapes by rescanning earlier rows for each reference. Parsing or rejecting an invalid list can be time capped. No advice is needed by this implementation. When the answer is $b$, a header scan and a first-row read alone suffice in linear time on every string, with a default on truncation. For fixed valid lengths its position is fixed.

For width, allow any real-valued tensor network on a subcubic tree with one leaf per printed bit, arbitrary scalar entries and exact contractions. A cut index with $R$ values gives a sum of $R$ left-times-right functions by fixing the index. Thus the matrix rank at that cut is at most $R$. Charge the maximum index dimension, **not its logarithm**. The bound also applies directly to the maximum real cut rank. Pinning printed bits only takes submatrices. Unbounded precision and arbitrary dependence of the tree on the fixed wiring are allowed. The lower bound permits root mean square error $`\delta\lt1/2`$ under uniform $x$ at any fixed such $\delta$, in particular pointwise error $1/3$. This measures numerical error on a real function. It imposes no magnitude convention on a sign-only test.

## One input cube against every tree

Take $n$ a multiple of 24. Some simple $G$ of maximum degree 40 has an edge between every two disjoint sets each of size at least $n/4$. Indeed take 20 independent uniform permutations, joining $i$ to its image and discarding loops and duplicate edges. For a fixed pair $A,B$ one permutation misses from $A$ to $B$ with probability at most $`(1-|B|/n)^{|A|}\le e^{-n/16}`$, by sampling without replacement. The union bound $`3^n e^{-20n/16}\lt1`$ proves existence. Randomness is used only here. The full descriptions allow all such wirings, and the cheap upper bounds apply to every wiring. This proof does not supply a uniform generator of the good graphs.

Give weight one to each free input leaf and zero to other leaves. Some edge splits the free inputs with at least a third on either side. Walk toward any side of weight greater than half until there is none, then take the heaviest incident side at that vertex. There are at most three sides. On the resulting sets $A,B$ the binary adjacency matrix across the cut has rank $s$ over $`\mathbb F_2`$ with

```math
40s\ge \#\{\text{nonzero rows}\}\gt |A|-n/4\ge n/12 .
```

Indeed fewer than $n/4$ rows can miss $B$, and $s$ basis columns cover all nonzero rows. Thus $`s\ge n/480`$. This proof still gives $`s\ge n/960`$ after **any** fixing of up to $n/8$ input bits, since the new sides have sizes at least $7n/24$. Fixing bits adds at most linear and constant terms to the remaining quadratic.

Let $`Z=(-1)^H`$. On a cut of binary rank $s$, the sign matrix drops to $`(-1)^{a^\top M b'}`$ after row and column sign flips, with $M$ the crossing adjacency and $a,b'$ the two input blocks. Its rows are characters indexed by $`M^\top a`$. Each of $`2^s`$ distinct orthogonal rows repeats equally often. On $p$ free bits the squared operator norm is therefore $`2^{p-s}`$. With inner product and squared norm **averaged** over the free cube, every real table $T$ satisfies

```math
|\langle Z,T\rangle|^2 \le 2^{-s}\,\mathrm{rank}(T)\,\lVert T\rVert_2^2. \qquad (1)
```

Indeed each unit singular vector pair of $T$ contracts with $Z$ by at most its operator norm. Cauchy–Schwarz bounds the sum of singular values of $T$ by the square root of its rank times its Frobenius norm. Dividing the unnormalized squared bound by $`2^{2p}`$ gives (1).

For a numerical approximation $Y$ to $H$, let $`T=1-2Y`$. The squared distance to $Z$ is at most $`4\delta^2`$. Expanding that distance and completing the square in (1) gives

```math
R+1\ge\mathrm{rank}(T)\ge(1-4\delta^2)2^s. \qquad (2)
```

In particular this is $`2^{\Omega(N/\log N)}`$ width on the indicated lengths. A deterministic selector may even read $`n/8`$ individual bits adaptively before choosing a tree. Some positive-probability transcript has conditional mean square error at most the original average. Its residual law is uniform on a subcube, so the second bound on $s$ applies. This argument would fail for conditioning on arbitrary predicates.

## Different branches may choose different cuts

A stronger version prices even global parity probes. On the same full cube let $`1-2Y=\sum_j T_j`$. Each real term may use its **own** tree. Take a balanced cut there and call the rank of that term there $`k_j`$. For any $`B\gt0`$ satisfying the displayed energy condition,

```math
\sum_j\lVert T_j\rVert_2^2 \le B\Big\lVert\sum_j T_j\Big\rVert_2^2
\quad\Longrightarrow\quad
B\sum_j k_j \ge (1-4\delta^2)2^{n/480}. \qquad (3)
```

To see this, put $`p_j=2^{-n/480}k_j`$. By (1),
$`2B\langle Z,T_j\rangle\le B^2p_j+\lVert T_j\rVert_2^2`$.
Sum and apply the condition, then divide by $B$ and expand the squared error. This uses one sign function across different matrix shapes. Without control of cancellation, the displayed premise can be costly.

For a partition into transcripts let $`D_j`$ be the branch indicator, and $`Y_j`$ its chosen tree's total real output, of width at most $R$. Apply (3) with $`T_j=D_j(1-2Y_j)`$. Disjoint supports give $B=1$. At the chosen cut of each tree, multiplying sums of separated terms gives
$`k_j\le\mathrm{rank}(D_j)(R+1)`$. The branch indicator cannot be omitted. A selector already knowing $H$ can choose between two constant trees.

Even if the selector asks up to $q$ adaptive affine parity queries of the printed bits, a fixed transcript specifies at most $q$ affine equations. Each indicator has rank at most two at every cut, since a parity sign factors across any split. Multiplying and summing over at most $`2^q`$ transcripts yields

```math
4^q(R+1)\ge (1-4\delta^2)2^{n/480}. \qquad (4)
```

This grants arbitrary query choices, even dense parities, at unit price each. Polynomial width still requires linearly many such answers. Reading all $n$ bits suffices if the branch computation is free. The guarantee charges worst-case depth and width. It allows no nonlinear gate before selection for free.

## Two redesigns with different effects

**Discard the count.** On the path controls evaluate the signed difference modulo two and XOR the correction $dH$. The result is $b$ even on the mixed switches since the difference is $`b+dH`$. A circuit can compute $H$, the two counts (two bits suffice per count) and this correction. Another implementation keeps just the printed entry $110$. On the pair controls one may similarly read the second binary digit of the non-distinguished endpoint count $`1+2H`$ and discard it. Both controls allow the same total convention outside their syntactic format by using the projection there too, with zero on truncation. A polynomial scan can check the row templates, indices and order without evaluating the encoded data. No promise recognition is charged or needed.

In particular $H$ varies while the projection's output and all inspected positions stay fixed. No decoder of that transcript recovers $H$. Even if given all raw printed bits, a decoder required to return a small tree for the statistic cannot meet (2). With arbitrary gates and those bits, recovery is cheap here.

**Keep the value, change the coordinates.** There is an invertible linear map of the $n$ free bits after which $H$ is a parity of disjoint products plus a linear function. To eliminate a quadratic term, write the quadratic part as
$`x_i x_j+x_i L+x_j M+Q`$ over $`\mathbb F_2`$, with $L,M,Q$ on the other coordinates. Use $`y_i=x_i+M`$ and $`y_j=x_j+L`$, leaving those others unchanged. This gives $`y_i y_j+Q+LM`$. Carry existing linear terms through the substitution and use $`x_k^2=x_k`$ to collect new linear terms. Repeat on the remaining coordinates. Each step is invertible and leaves previously extracted products alone.

Dense coefficient updates cost $`O(n^3)`$ bit operations on indexed arrays overall and $`O(n^2)`$ bits of storage. The final coordinate map costs $`O(n^2)`$ binary XOR gates. A tree grouping each pair first now has width two. Pass the two indicator entries for its local contribution, incorporating incident linear terms, and combine by XOR with other pairs and singletons. All coefficients can be zeros and ones. These new leaf values can mix inputs from both sides of the original cuts. This evasion keeps the very same $H$, including when it becomes mandatory.

The [cubic control](affine.md) addresses the natural objection that the rank bound might always vanish under linear changes. It still forces exponential width in the number of free bits for any invertible affine change on those bits, even allowing limited redundancy. Its ordinary Boolean circuit has quadratic size.

## Which implications fail?

1. **Optional statistic.** A uniform time bound $T$ on a promised subfamily does not imply a real tree representation of the extra source count or unsigned crossing count of width $`(N+T)^{O(1)}`$ there, even allowing the tree to be redesigned. The path case has no disconnected nontrivial component at all.
2. **Actual answer.** Every completion on the full locality-three problem restricts to the promoted $H$ on a promised cube. This proves the width obstruction for the answer itself, independently of behavior on mixed inputs. It also forces the same high width for the difference across the two adjacent copies with entry $111$ pinned to one versus zero at $b=d=0$. Nevertheless the single uniform circuit-list evaluation on those copies is cheap. Hence a general polynomial time to polynomial width conversion valid also on restrictions fails. A purported conversion *specific to full-domain separators* would need a premise that cannot be tested on these restrictions alone.
3. **Relativization is separate.** Giving an otherwise unrestricted machine an auxiliary oracle leaves the printed inputs unchanged. For the oracle consisting of valid descriptions with some red endpoint other than zero, copying the $N$ input bits and one membership query already decide the full promise. Thus no exclusion for **all** such oracles can follow from the rank bound, which is unchanged. The redesign counterexamples above use no oracle.

The remaining uniform obligation requires a necessary cost on the full promise that grows faster than every polynomial in total length for one fixed locality. Neither a large intermediate width nor a large output width supplies that conversion here.

## Changing the maps as well

Here is a stronger failure of a different implication, that one can recover the optional bit in polynomial **time** from the answer procedure and the original input relative to every shared oracle. Change the pair template so that one rule can query an external set $A$. Take $`z=(w,q)`$ with $`|w|=n`$, $d=0$ and

```math
F^A(w,q)=(w,\neg A(w)\land\neg q).
```

Allow at most one member of $A$ of each length. The extra source count is the bit indicating whether length $n$ has a member. The forced answer is still $b$, for either $b$. On the empty slice a deterministic exact observer correct for every oracle must query every one of the $`2^n`$ addresses there, since any unasked address could be the sole member. Calls to the projection give no extra information. The gate list uses $`O(n\log n)`$ bits including the $n$ names in that special query. Reading one oracle answer costs one query, with query writing charged separately in time.

There is even a single oracle defeating every polynomial time observer. Enumerate clocked deterministic machines. At each stage use a fresh length larger than all lengths previously settled, with $`2^n`$ greater than the current clock bound on the template. Fix $b=0$, run with previous answers and zeros elsewhere and put one mark at an unqueried address of length $n$ if the output was zero. Otherwise leave that length empty. Settle every remaining length through the largest of $n$ and the lengths just queried as empty, preserving earlier decisions. This fixes the error permanently.

The oracle gate depends on $n$ vertex inputs. This example leaves fixed locality and the explicit-table format. Printing the oracle slice itself would already spend $`2^n`$ bits. The query argument cannot justify an ordinary time lower bound on the printed controls.

[Comparison, exact scope of the checks and replay commands](evidence.md)
