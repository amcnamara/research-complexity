# Edited functions of parities in the shifted Hamming matrix

**TARGET · rank · candidate.** At the exact paid $`n^2`$ MCSP threshold we can delete all the specified rows at additive cost $`4N+o(N)`$ in minimum shifted nonnegative rank. The separator recognizes the row set exactly. It uses $`2^{n/2}\mathrm{poly}(n)`$ real affine threshold gates. A second choice of parameters uses more gates, still $`o(N)`$, and polynomially many bits per weight. The proof below gives a common interval for each choice. See the [comparison, attribution and replay](checks.md).

The supervisor proposed splitting addresses into two halves, finding periods, checking representative rows and isolating errors by partitions. I use the [threshold gate comparison, equation (1)](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md) from the algebraic program. The cancellation argument is included below. The verification uses one fixed set of directions and sample points, exact comparison against raw representatives and a choice of equally sized buckets to control precision.

## Decision and inner budget

Take sufficiently large $n$. All logarithms are to base two. Put

```math
N=2^n,\quad k=\left\lfloor\log(n^2\log n/16)\right\rfloor,\quad K=2^k,\quad
t=\left\lfloor n\log n/8\right\rfloor,\quad p=t+1 .
```

Write $`\mathcal A`$ for the accepted truth tables, $`\mathcal B`$ for their complement, using the [exact basis and table order](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md#the-comparison-and-the-maps). Each binary AND or OR, unary NOT and constant costs one gate. Projections, wiring and reuse are free. The inner budget is $`n^2`$. The row family $X$ consists of all distinct tables

```math
x(z)=g(z)\oplus{\bf1}[z\in E],\qquad
g(z)=T(Az),\qquad z\in\mathbb F_2^n .
```

Here $A$ is any binary linear map with at most $k$ output coordinates, $T$ is any Boolean table on those coordinates, and $`|E|\le t`$. Zero padding allows exactly $k$ outputs. Row and column maps use the actual $N$ bits. Write $`H_U=(h(x,y))_{U\times\mathcal B}`$ for ordinary Hamming distance and $J$ for all ones. Define

```math
R(U)=\min_{0\lt\epsilon\le1}\mathrm{rank}_+(H_U-\epsilon J).
```

**Containment.** Pay $`O(nk)`$ gates for the linear map using four gates per XOR. An uncompressed lookup of $T$ could exceed the budget. Instead let $`b=\lfloor\log n\rfloor`$, $`j=\lfloor\log b\rfloor`$ and $`m=2^j`$, so $`b/2\lt m\le b`$. Use the last $j$ output bits as low bits. Precompute their $m$ minterms and all subset ORs of those minterms, at most $`O(m)+2^m=O(n)`$ gates. Each nonempty subset is obtained by adjoining a single term to a previously available subset. On the other $`k-j`$ bits all $`K/m`$ minterms together cost at most $`2K/m`$ ANDs using a binary prefix tree. The needed negations cost $`O(k)`$. For each high minterm AND it with its selected low function, then OR the results. The total for the map and table is at most

```math
4K/m+O(nk)\le (1/2+o(1))n^2 .
```

For edits, split the original address into $`a=\lceil n/b\rceil`$ chunks of at most $b$ bits. All chunk minterms cost at most $`a2^{b+1}`$ ANDs plus $n$ negations and two constants. Each edited address takes at most $`a-1`$ more ANDs. Take the union of the flags and one final XOR. This adds at most $`at+o(n^2)\le(1/8+o(1))n^2`$, with the empty set covered by a constant. Thus $`X\subseteq\mathcal A`$ at total cost at most $`(5/8+o(1))n^2`$. This charge uses the given $t$, including the inner logarithm without rounding it down.

## Fixed samples and a candidate center

Split $`z=(u,v)`$ into $`n-\ell`$ high and $`\ell=\lfloor n/2\rfloor`$ low coordinates. There are $`H=2^{n-\ell}`$ high indices and $`L=2^\ell`$ low positions. A **block** is the row of length $L$ at fixed $u$ inside a single input table $w$. An outer matrix row is an entire table.

Use a fixed set $S$ of full addresses and a fixed set $P$ of high indices. In their respective spaces require each to meet every nonempty affine subspace of codimension at most $`k+1`$ in more than $`4t`$ distinct points. Sizes at most

```math
D=O\big(2^{k+1}(n(k+1)+t+1)\big)=O(n^3\log^2 n)
```

suffice. Indeed each such flat has density at least $`2^{-(k+1)}`$ and there are at most $`2^{(n+1)(k+1)}`$ systems of $`k+1`$ affine equations, allowing zero padding. Draw independently with a sufficiently large constant in $D$. Each mean exceeds $`8t`$, and the probability of fewer than half the mean is at most the exponential of minus one eighth the mean. A union bound works. The probability of any repeated point is $`O(D^2/2^{n-\ell})=o(1)`$. Fix successful sets once for all inputs. The samples are part of a nonuniform circuit.

The period test and the majority step have a direct precedent in [Gopalan et al., §8.2, Lemma 8.3 and Theorem 8.4](https://www.cs.columbia.edu/~rocco/Public/4-27-2011-gossw.pdf#page=23). The fixed samples here must work simultaneously on all edited centers. For a center $g$ let

```math
V(g)=\{d:g(z)=g(z+d)\text{ for every }z\}.
```

This is a subspace containing $`\ker A`$, so its codimension is at most $k$. It may be larger than the kernel. For every $`d\in S`$ test

```math
\#\{z\in S:w(z)\ne w(z+d)\}\le2t . \qquad (1)
```

For $`w\in X`$ at most $`2t`$ tests of individual pairs in this count can change under the edits. Both address lists are injective separately. If $d$ is a period the test passes. Otherwise the center changes on at least one whole nonempty fiber of $A$, hence on more than $`4t`$ starts in $S$. The test fails. Also $`S\cap V(g)`$ spans $`V(g)`$. If its span were proper it would lie in a hyperplane of $`V(g)`$. The other coset of that hyperplane has codimension at most $`k+1`$ in the full space, contradicting the hitting property.

For every input form the span of the passing directions. Reject if its codimension exceeds $k$. Otherwise take a matrix $B$ of independent linear forms annihilating the span, with common kernel this span, and pad with zero rows to $k$. For every $`a\in\mathbb F_2^k`$ take the majority of $`w(z)`$ on $`z\in S`$ with $`Bz=a`$, breaking ties and empty votes to zero. Denote the table by $U$ and the inferred center by $`c(z)=U(Bz)`$. On a member of $X$ the fibers are period cosets. Each nonempty fiber contains more than $`4t`$ samples and at most $t$ edits, so $`c=g`$ everywhere. No such accuracy is required for other inputs.

All of this first stage takes $`\mathrm{poly}(n)`$ threshold gates and wires. It uses only predetermined raw input positions, including the sums $`z+d`$. Count the XORs in (1) with unit weights. To see a depth bound, set failing direction rows to zero. Process the $n$ columns of the resulting matrix in order, marking pivot rows. Each step selects the first unused row with a one in that column by parallel prefix tests, reads its entries by ANDs and ORs, and clears the column in all other rows by parallel controlled XORs. Earlier pivot columns are preserved. Read a nullspace basis by setting one free coordinate at a time and using the pivot equations, compacting the free indices with prefix counts. These operations have polynomial size and depth $`O(n)`$ with unbounded fan-in. Use ordinary parity trees and threshold counts for the fiber votes. In particular the candidate is a syntactically valid center even if an arbitrary input biases all of the samples.

## Full verification

Write $`B(u,v)=B_Hu+B_Lv`$. Evaluate all $L$ inferred bits in each block $`a\in P`$ directly from $`B,U`$. Mark $a$ clean exactly if these bits agree with the entire raw block $`w_a`$. For high index $u$ let

```math
C_u=\{a\in P:a\text{ is clean and }B_Ha=B_Hu\}.
```

Require $`C_u\ne\varnothing`$ for every $u$. For a member of $X$, the fiber of $`B_Hu`$ has more than $`4t`$ sampled indices and at most $t$ blocks can contain an edit. Thus this check passes, even when every edit hits the sampled indices. For **any** input passing the check, every $`a\in C_u`$ satisfies $`w_a=c_u`$ as full blocks. This follows from the linear decomposition and the clean check alone. No sampling assertion about a rejecting input is used.

Use the injectivity condition from [Naor, Schulman and Srinivasan, Lemma 2](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/splitters.pdf), with a separate existence argument for exactly balanced buckets. Choose a power of two $F$ with $`p^2\le F\le L`$ and let $`q=L/F`$. Fix $`R_0`$ partitions of the low positions into $F$ buckets of exactly $q$ points, such that each set of $p$ positions is separated by some partition. A random permutation cut into equal buckets has collision probability at most

```math
\binom p2\frac{q-1}{L-1}\le\binom p2/F\lt1/2
```

on any fixed set of $p$ positions. Thus $`R_0=\ell p+1`$ suffices by a union bound over at most $`L^p`$ sets. If $q$ is polynomial in $n$, the same probability is at most $`p^2 q/L\lt L^{-1/2}`$ for large $n$, so $`R_0=2p+1`$ suffices. These partitions too are fixed independently of the input.

For every high index $u$ and every $`a\in P`$ compare the two **raw** blocks. In a bucket ordered as $`v_0,\ldots,v_{q-1}`$ test

```math
\Delta=\sum_{i=0}^{q-1}2^i\big(w_u(v_i)-w_a(v_i)\big).
```

Two affine gates test $`\Delta\ge1`$ and $`-\Delta\ge1`$. Their OR is exactly the inequality of the bucket strings by binary uniqueness. Let $`d_{ua}`$ be the minimum of $p$ and the maximum, over partitions, of the number of unequal buckets. Then

```math
d_{ua}=\min\{p,h(w_u,w_a)\}. \qquad (2)
```

No bucket counts twice and each unequal bucket has a disagreement. For the other direction, take $p$ disagreements if available, or extend the whole smaller disagreement set to a set of $p$ positions. A partition separating this witness counts every required disagreement. Extra differences in a bucket cannot cancel.

Compute the indicators $`[d_{ua}\ge j]`$ for $`1\le j\le p`$ by thresholds on each partition's count and an OR over partitions. For each $`u,j`$ take the OR of these indicators over $`a\in C_u`$ by masking with the membership gates. Finally require that the sum of these $`Hp`$ output bits is at most $t$. By the representative identity and (2) this sum equals

```math
\sum_u \min\{t+1,h(w_u,c_u)\}.
```

It is at most $t$ exactly when $`h(w,c)\le t`$. In particular $`t+1`$ errors concentrated in one block already force rejection for this candidate. Conversely any successful verification supplies a valid description in $X$, even if the inferred period space was spurious. The circuit therefore computes $`{\bf1}_X`$ exactly on the whole cube. Its rejecting set contains all of $`\mathcal B`$.

## Gate, wire and precision costs

The high labels take $`O(Hnk)`$ gates. Each directly verified bit uses $`O(nk+K)`$ gates and $`O(nk+kK)`$ wires for the linear forms and parallel table selection. Per pair $`(u,a)`$ there are $`O(R_0F)`$ comparison and count gates. For the counts, each of $p$ thresholds per partition reads $F$ inequality bits. Including choices of representatives and all final tests, sufficient bounds are

```math
\begin{aligned}
G&=O\big(\mathrm{poly}(n)+DL(nk+K)+Hnk+HD R_0 F\big),\\[0pt]
W&=O\big(\mathrm{poly}(n)+DL(nk+kK)+Hnk+HD R_0(L+pF)\big).
\end{aligned}
```

Here $G$ counts noninput affine gates and $W$ counts incoming wires with multiplicity. Replicated scores comparing all potential representatives cost wires even when that representative is not selected. In both regimes $`W=O(N\,\mathrm{poly}(n))`$. Every primary bit matters, so $`W\ge N`$. Indeed a word of weight $t$ is in $X$, while every word of weight $`t+1`$ is outside it since a nonzero center has weight at least $`N/K\gt 2t+1`$.

All gates have integer weights. The bucket scores need up to $q$ magnitude bits per weight. All other gates use unit coefficients on their ports and integer cuts of $`O(n)`$ bits. Depth is $`O(n)`$. The only large coefficients are on wires directly from raw inputs to bucket tests, so at most one occurs on any path.

* With $`F=2^{\lceil\log(p^2)\rceil}`$, use $`R_0=\ell p+1`$. Then $`G\le 2^{n/2}\mathrm{poly}(n)`$ and $`q=\Theta(2^{n/2}/p^2)`$.
* With $`q=2^{\lceil 4\log(n\log n)\rceil}`$, take $`F=L/q`$ and $`R_0=2p+1`$. These are admissible for large $n$. Since $`D R_0=O(n^4\log^3 n)`$, the last gate term is $`ND R_0/q=O(N/\log n)`$. Thus $`G=o(N)`$ with polynomial bit lengths.

Neither statement prices an arbitrary affine test as one paid inner De Morgan gate. The separating predicate accepts the specified family and rejects every other table, including the remaining accepted MCSP tables.

## From a shared trace to exact nonnegative factors

Here is my check of the [gate transfer](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit) in the integer setting. Include all $N$ inputs and $G$ gates as nodes and fix one trace $z$ on each table. Write the gate tests as $`\sum_i w_{ji}z_i\ge a_j+1`$ with integer cuts. Combine parallel weights for the identity, retaining individual ports in the path bound. Missing weights are zero. Put $`r_i=[i=o]`$ for the output $o$. In reverse topological order define

```math
b_i=\sum_{j\ {\rm gate}}\lambda_j |w_{ji}|,\qquad
\lambda_i=b_i+r_i\quad(i\ {\rm gate}),\qquad
M=\max\{1,\max_{i\ {\rm input}} b_i\}.
```

Set $`\lambda_i=M,\ a_i=0`$ for inputs. Form the matrix $`\Lambda_{ji}=\lambda_j w_{ji}`$ on gate rows and zero on input rows. Let $`D_0`$ be the diagonal projector on primary bits. Set

```math
f(z)=(M D_0+\Lambda-\Lambda^{\mathsf T})z,\qquad
c_i=\lambda_i a_i+\sum_j \max\{-\Lambda_{ji},0\}.
```

When $`z_i=0`$, the forward score is at most $`\lambda_i a_i`$ and $`f_i\le c_i`$. When $`z_i=1`$, the forward score is at least $`\lambda_i(a_i+1)`$ and $`f_i\ge c_i+\lambda_i-b_i\ge c_i+r_i`$. Use the nonnegative distances to these bounds, $`s_i=c_i-f_i`$ on zero and $`s_i=f_i-c_i-r_i`$ on one.

For traces $`z,z'`$ let $`e=z-z'`$. Every forward use contributes $`\Lambda_{ji}e_je_i`$ and the reverse use contributes its negative. This cancellation is exact, including negative coefficients and shared parents, since the same $`e_i`$ occurs in every child. For each index on which the bit differs the remaining oriented score difference equals the two distances plus $`r_i`$. Hence on $`X\times\mathcal B`$

```math
M h(x,y)= e^{\mathsf T}(M D_0+\Lambda-\Lambda^{\mathsf T})e
=1+\sum_i [z_i\ne z'_i]\big(s_i(z)+s_i(z')\big).
```

The one is paid exactly once because the output bits are one and zero. In each orientation multiply the indicator on one side by its distance and the other side's indicator, and use a second product for the distance on the other side. There are four products per node, two at the output. For $`0\lt\epsilon\le 1/M`$ add $`1-M\epsilon`$ to the output row distance and divide all row factors by $M$. This gives the exact entries $`h(x,y)-\epsilon`$ and width at most $`4(N+G)-2`$ on the full required rectangle.

In the reverse recurrence $M$ is bounded by one plus the sum of absolute path weights. There are at most $`(1+W)^{O(n)}`$ paths since depth is $`O(n)`$, and each path has weight at most $`2^q`$ by the large-coefficient restriction. Thus $`M\le 2^{q+O(n^2)}`$. The multipliers obey the same bound, and scores and margins take $`O(q+n^2)`$ bits. At the endpoint the factors are rational with this bit cost per entry. Other rational shifts may add their own bit cost. A dense listing at width $w$ has $`w(|X|+|\mathcal B|)`$ entries. No efficient listing is assumed.

In particular the second circuit gives a common interval $`0\lt\epsilon\le 2^{-C(n\log n)^4}`$ for some absolute $`C\gt0`$, with width $`4N+o(N)`$. For a minimizing shift on $`\mathcal A\setminus X`$, decrease it if necessary to this endpoint at the cost of one all-ones product. Stack the row rectangles by zero padding at that same shift. Restriction gives the reverse inequality. Therefore

```math
R(\mathcal A\setminus X)\le R(\mathcal A)
\le R(\mathcal A\setminus X)+4N+o(N).
```

The construction does not establish a bound of this scale at shift one or determine the residual rank.
