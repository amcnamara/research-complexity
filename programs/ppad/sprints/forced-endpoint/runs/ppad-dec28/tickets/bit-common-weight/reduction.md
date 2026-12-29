# How much a common weight would have to save

**TENSOR · bit-common-weight · sharing · candidate.** The universal common-weight test is equivalent to an **exponential** saving in a minimum-rank problem with a prescribed zero pattern. This is stronger than asking for an unbounded or superpolynomial saving on a particular list of observations. The rate can depend on the physical budget constant. The equivalence uses the full frequency sum in [inequality (1)](../bit-linear-bank/price.md#a-common-weight-on-all-frequencies) at `6117baad0c91dedea147bdefa071f52f1bb01af0`. Even globally independent extra answers can make that sum much more expensive.

## Prints and admissible choices

Use the [selectable-path wiring and compilation](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`. There are $r$ data bits and $`n=\Theta(r)`$ Boolean parameters, one printed literal per parameter. The vertex length is $`m=\Theta(r)`$ and the complete locality-two print has $`N=2m(2\lceil\log_2 m\rceil+4)`$ bits including the names. Every assignment in the family is promised. With one enable per edge a signal propagates by taking the OR of enabled incoming signals. A tested output must equal the data bit of its index. The forced bit is the conjunction of those comparisons. The family itself has linear Boolean circuitry in $r$. No internal path labels are required of a separator.

Use the [exact adaptive model](../bit-linear-bank/price.md#model-and-order-of-choices). Complete ternary responses alone control future choices, stopping and the binary tree on raw print bits. On a path there are at most $`t=o(r)`$ trits obtained from affine ternary forms, products of two such forms and free final affine mixing. Preprocessing wires at receiving gates and physical products, counting reuse once, total at most $Cr$ for a fixed constant $C$. There is no depth or uniformity restriction. Dense mixing can take $`O_C(rt)`$ coefficients and operations per path. Unrolling can use $`3^t`$ leaves. The leaf can choose any binary tensors and any completion outside its reached promised entries. A width $D$ cut gives binary matrix rank at most $D$, with summed widths for sums on the same tree. There is no computation error or random advice at evaluation.

One can use [the independent square normalization](../bit-linear-bank/squares.md#what-could-still-matter) at the same revision as the price. Polarize using $`uv=(u+v)^2-(u-v)^2`$ over the ternary field. Collect constants and linear terms freely. Discard a square if its vector on distinct Boolean pairs is in the span of earlier retained vectors. The replacement uses those earlier squares and affine terms since $`x_i^2=x_i`$ on the cube. Work along each history in order. This changes the linear constant at most and preserves all trits. The question quantifies over **every** fixed linear constant. This normalization removes redundant products. The actual frequencies in (1) concern the complete replies.

Follow the history of the all-zero parameter input. Choose an edge of its tree and equally many data sites on either side. Link one set to outputs indexed by the other via vertex-disjoint paths in some order. Pin unused enables and tests to zero. Each selected path and its test are controlled together by its own bit. Pin the masks and all inactive data as in [the diagonal restriction](../bit-linear-bank/price.md#what-the-print-permits-us-to-pin). On active data the target is equality of two words in path order. These are products of **promised** inputs, including disagreements.

On any such square let $X$ be any nonempty subset of the diagonal words reaching the history. The earlier maximum-mask argument guarantees at least one large choice with $`|X|\ge 2^{\lfloor r/3\rfloor-4t}`$. One can also take smaller subsets. Freeze the $`\ell\le t`$ probes on the history and subtract their replies, giving the map $`Q:X\times X\to\mathbb F_3^\ell`$. Induction on the replies gives

```math
Q(x,x)=0,\qquad Q(x,y)=0\ \Longrightarrow\ R(x,y)=[x=y]
```

for the actual completed bit matrix $R$. No other values of $R$ are used. The results below work with all such choices or with just maximum masks, provided the same convention is used on both sides of the equivalence.

## Three ranks on the same labels

Put $`K=|X|`$. Over $`\mathbb F_4`$ fix a nontrivial cube root $`\omega`$. Denote entrywise multiplication by $`\circ`$ and put $`P_\lambda(x,y)=\omega^{\lambda\cdot Q(x,y)}`$. Define

```math
\begin{aligned}
L(Q)&=\min_{G(x,x)=1}\ \sum_{\lambda\in\mathbb F_3^\ell}
     \mathrm{rank}_4(G\circ P_\lambda),\\[0pt]
h(Q)&=\min_{H(x,x)=1,\ H(x,y)=0\ \mathrm{if}\ Q(x,y)\ne0}
     \mathrm{rank}_4 H,\\[0pt]
d(Q)&=\min_{R(x,x)=1,\ R(x,y)=0\ \mathrm{if}\ x\ne y,\ Q(x,y)=0}
     \mathrm{rank}_2 R .
\end{aligned}
```

The middle minimum is the directed fitting-matrix version of Haemers' bound on the reached relation. Its off-diagonal entries are free **on** that relation. The last minimum prices the actual binary completion with the opposite zero requirement. There is no symmetry assumption. In $L$ all frequencies share the very same $G$.

```math
K\le h(Q)d(Q),\qquad h(Q)\le L(Q)\le 3^\ell h(Q).
\qquad (1)
```

Indeed $`H\circ R=I`$. A binary factorization remains valid in the extension field. Expanding the products of the factors gives the first bound. For any $G$ the sum of the weighted phases is $`G\circ[Q=0]`$ by character orthogonality in characteristic two. It is feasible for $h$ and its rank is at most the sum of ranks. Conversely a minimizing $H$ used as $G$ makes all phases identical after weighting. These bounds also locate the cost of **adding the matrices before taking rank**. Minimizing that single rank gives exactly $h$.

### A block description

Replace cell $`(x,y)`$ by the $`3^\ell`$-square matrix with entry $`G(x,y)[b=a+Q(x,y)]`$ in position $`(a,b)`$. Its full rank over $`\mathbb F_4`$ is the frequency sum for $G$. On vectors $`v(y)\omega^{\lambda\cdot b}`$ the action is precisely $`G\circ P_\lambda`$ on $v$, times $`\omega^{\lambda\cdot a}`$. The characters form a basis by orthogonality. Thus $L$ minimizes rank on the lifted graph with a single scalar per translation block. This is the abelian decomposition underlying [Dalfó, Fiol and Širáň, Theorem 2.1](https://arxiv.org/pdf/1707.04463#page=4). Here the decomposition is over four elements and uses ranks directly. No diagonalizability of the weighted matrices is assumed. Allowing unrelated weights at different shifts would change the minimum.

For any function $`f:X\to\mathbb F_3^\ell`$, replacing $Q$ by $`Q_f(x,y)=Q(x,y)+f(x)-f(y)`$ leaves $L$ unchanged, by row and column scalings separately at every frequency. Thus **every** $`h(Q_f)`$ lies between $`L(Q)/3^\ell`$ and $`L(Q)`$. The actual completion constraint still uses $Q$. For example if $`Q_j(x,y)=a_j(x)+b_j(y)+x^\top B_j y`$ then taking $`f_j=b_j`$ leaves $`x^\top B_j(y-x)`$ by the diagonal condition. The resulting support problem asks for a row at each $x$ supported on a ternary linear fiber through $x$, restricted to $X$.

A large independent set of the block graph alone cannot prove a near-full rank at the original exponential scale. Over the **ternary** field, the full allowed pattern for $`Q_f`$ with entries zero and one has rank at most

```math
3^\ell\sum_{j=0}^{\min(k,4\ell)}\binom kj
```

on $k$-bit words. First hold $`f(x)`$ fixed in a row class and use the product of $`1-(Q_j+f_j(x)-f_j(y))^2`$. Group its multilinear row monomials, then sum the bounds over the classes. The same argument groups block rows by $a$ and gives the same estimate for the entire lifted pattern with $`G=1`$. Every identity restriction of that pattern has at most this many labels, $`2^{o(r)}`$ for $`t=o(r)`$. This is a limitation on one lower-bound method for $L$. It makes no comparison of the two fields' ranks of a general matrix.

## Appending replies

Let $`Q'=(Q,U)`$, where the $s$ additional trits have also been centered so $`U(x,x)=0`$ on the chosen $X$. Then

```math
L(Q')\ge 3^s L(Q).
\qquad (2)
```

For each added frequency $`\eta`$, the old frequencies see the single admissible weight $`G\circ\omega^{\eta\cdot U}`$. Their sum of ranks is at least $`L(Q)`$ regardless of how the extended optimum uses cancellations. Sum over $`\eta`$. Equality holds if $U$ is zero, or more generally of row-minus-column form. [Charge.lean](Charge.lean) verifies rank subadditivity and the extraction in (1), and the slice argument (2) for arbitrary unit-diagonal multipliers. The affine and graph interpretations are by hand.

### Independent extra probes on the actual print

The selectable graph has at least two outgoing edges from each input. Fix two and observe the product of their enable bits, one candidate trit per input. The $r$ candidates have disjoint pairs of variables. They are independent modulo affine terms on the Boolean parameter cube. Every candidate vanishes on **every** admissible path pinning above, since two different selected edges cannot leave the same vertex. They also vanish at the all-zero input.

Append $`s=o(r)`$ of them after the old responses. This costs $`O(s)`$ extra wires and products per history. One square of the sum of the two bits and direct affine terms suffice per product. Choose candidates independent modulo the old responses' off-diagonal vectors by extending a basis, possible since the old dimension is at most $t$. Even if the old *squares* already span some of the candidates, normalization keeps every complete response unchanged. The choice can be made on each history separately. Use exactly the old tree at all its extensions. All admissible products and reached subsets from the old zero-input history remain available with identical filled entries required. The frequency sum is multiplied by exactly $`3^s`$ for **every** common weight. If using all histories and all disjoint-linkage squares, only extensions by zero can reach these squares, so the same argument works for that convention.

One may even ensure independence modulo constants as functions restricted to the old zero-input history. On the full $n$-parameter cube this history has probability at least $`2^{-4t}`$ by the nonzero multilinear indicator of degree at most $`4t`$ and the leading-monomial support argument. The $r$ products under uniform independent inputs are independent Bernoulli variables of mean $`1/4`$. Any codimension $j$ affine subspace of ternary product values has probability at most $`(3/4)^j`$, by conditioning on the free coordinates and testing the pivots. Hence their affine span on the old history has codimension $`O(t)`$. Greedily choosing coordinates outside both the dependence space on that history and the span of the old coefficient vectors leaves enough choices. At stage $i$ the first test forbids at most $`O(t)+i`$ coordinate vectors and the second at most $`t+i`$. This argument permits $s$ much larger than $t$.

## The change in asymptotic target

For an observation scheme with its chosen trees let

```math
A=\max_{X,Q}\log_2(K/h(Q)),\qquad
B=\max_{X,Q}\log_2(K/L(Q)).
```

The maxima run over the same admissible cuts, masks, linkages and nonempty diagonal subsets. We have $`A-t\log_2 3\le B\le A`$. Consider every sequence of such schemes at unbounded sizes, including subsequences, with sublinear trit count and any fixed linear physical bound. Then the following statements are equivalent.

1. Every sequence admits a superpolynomial common-weight saving, $`B/\log_2 r\to\infty`$.
2. Every sequence admits an exponential saving on the zero pattern, $`\liminf A/r\gt0`$.
3. Every sequence admits an exponential common-weight saving, $`\liminf B/r\gt0`$.

The second implies the third by (1), and the third implies the first since $`N=\Theta(r\log r)`$. If the second fails, pass to a subsequence with $`A=o(r)`$. Append $`s=\lceil A/\log_2 3\rceil+1=o(r)`$ independent probes as above. Equations (1) and (2) give $`B_{\rm new}=B-s\log_2 3\lt0`$. The new sequence respects a fixed linear bound and defeats even a saving by a factor of one. This proves the contrapositive. For a fixed initial cost bound the addition uses only $`o(r)`$ more resources. There is no need to know $A$ efficiently, since the test allows nonuniform design.

The converse construction depends on the actual listed frequencies. Replacing a bank by one that drops every trit constant on a selected restriction would change that test. The value $h$ already ignores such padding. The equivalence holds despite physical square normalization.

**Decision boundary.** A positive answer would imply exponential binary bond for any scheme with these budgets, by the first inequality of (1). Conversely, if any such scheme has $`\log_2 D=o(r)`$ along a subsequence, it has $`A=o(r)`$. Adding the probes above keeps the same trees and can keep the very same leaf scalars on the refined histories. It yields a failure of the frequency test. A large $h$ alone gives no cheap completion. A failure of the test would therefore still require a separate estimate of $d$ and, for an upper bound on the bit, compatible trees and scalars on all histories.

Replay with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The axiom reports for `extract` and `extend` contain only `propext`, `Classical.choice` and `Quot.sound`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Charge.lean")
```
