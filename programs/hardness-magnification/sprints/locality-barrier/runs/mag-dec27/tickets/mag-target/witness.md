# Shifted Hamming distance on edited decision trees

**TARGET · rank · candidate obstruction.** At the exact $`n^2`$ De Morgan threshold, a family of $`2^{\Theta(n^2\log n)}`$ distinct accepting rows against **every rejecting column** costs at most $`2N+o(N)`$ nonnegative summands for every $`0\lt\epsilon\le1`$. The same bound holds after growing the family to touch the decision boundary. Deleting these rows changes the full minimum by at most this additive amount. Whether the remaining rows attain superlinear rank is open. [Sources and verification](checks.md)

## The comparison and the maps

Fix $`N=2^n`$. Write $A$ for the truth tables of Boolean functions on $n$ inputs with at most $`n^2`$ gates and $B$ for all other $N$-bit strings. Take the table order in [CSLib Frontier, MCSP.Basic](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Basic.lean#L78-L90) and the exact [yesSet](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Basic.lean#L197-L218). The [pinned basis](https://github.com/leanprover/cslib/blob/b4c4db6e49352b4aafc625fd2a1e793002aca4dd/Cslib/Computability/Circuit/Boolean/Basic.lean#L12-L50) charges binary AND, binary OR, unary NOT and both constants. Input projections, reuse and output wires are free. No promise or advice changes the decision.

Use Hamming distance $h$. For $`U\subseteq A`$, put

```math
M_\epsilon(U)_{xy}=h(x,y)-\epsilon,\quad (x,y)\in U\times B,
\qquad R(U)=\min_{0\lt\epsilon\le1}\mathrm{rank}_+(M_\epsilon(U)).
```

Counting circuit descriptions gives the following upper bound $D$.

```math
|A|\le D=(n^2+1)(n+n^2)\big(5(n+n^2)^2\big)^{n^2}=2^{O(n^2\log n)}.
```

Choose a length, an output and at most two earlier wire indices per gate. Thus $`|B|=2^N-|A|\gt 2^{N-1}`$ for large $n$. Since the cube is connected and both sides occur, some opposite pair has distance one. The displayed shift interval is exactly the interval admissible on the full matrix.

**Rows.** All claims below are for sufficiently large $n$. Define

```math
b=\lfloor\log_2 n\rfloor,\quad q=\lceil n/b\rceil,\quad
s=\lfloor n^2/8\rfloor,\quad d=\lfloor n/5\rfloor,\quad
t=\lfloor nb/8\rfloor.
```

Let $C$ be the tables of binary decision trees on the **address** bits, with at most $s$ internal nodes, depth at most $d$, and constant leaves. Use no repeated test on a path, since its answer would already be determined. Different paths may choose different tests. Map a tree $T$ and a set $E$ of at most $t$ table locations to

```math
x_i=T(i)\oplus{\bf1}[i\in E],\qquad i\in\{0,1\}^n.
```

Call the image $`X_t`$. Fix one tree per center and then one center and edit set per distinct row, for example the first in a fixed order. There is no assumption of unique nearest trees. The decision trees describe the inputs to MCSP. Its outer decision circuit remains unrestricted.

**Columns.** Index by $`y\in B`$ with the identity map on all $N$ bits. Equivalently, index by subsets of addresses whose characteristic vector is absent from the above circuit list and return that vector. This is a mathematical restriction with one column per rejecting input. No efficient labelling procedure for arbitrary tables is assumed. The next construction also gives a family indexed by free bits with full affine span. All $`|X_t|(2^N-|A|)`$ entries are specified, including entries outside any selected pattern. No completion is left to choose.

**Columns with a fixed prefix.** Take $`L=2\lceil\log_2(D+1)\rceil=O(n^2\log n)`$. Let $`\omega`$ be the lexicographically first word of length $L$ at distance at least two from every prefix of $A$. Such a word exists because $`(L+1)D\lt2^L`$ for large $n$. Set $`e_0=0`$ and use the unit vectors of length $L$ otherwise. Then

```math
(\lambda,u)\longmapsto(\omega\oplus e_\lambda)\mathbin\Vert u,\qquad
0\le\lambda\le L,\quad u\in\{0,1\}^{N-L}
```

gives $`(L+1)2^{N-L}`$ distinct rejecting columns. A prefix decoder on the binary bits of $`\lambda`$ needs $`O(L)`$ gates for all indicators, by the same prefix extension as below. Complement the indicators where $`\omega`$ has ones and wire through the suffix. This uses $L$ fixed bits of nonuniform information. Counting specifies $`\omega`$ without giving an efficient uniform procedure to find it. The rank bound uses the larger set $B$, so none of its factors rely on seeing that prefix.

## Why all those rows are accepted

Compute the $n$ negations once and provide the two shared constants. Each split is a multiplexer using two AND gates and one OR gate. Split the address into $q$ consecutive chunks of length at most $b$. For each chunk build the indicators of every word by extending prefixes one literal at a time. The cost per chunk is less than $`2^{b+1}`$. To flag the edited addresses, AND the $q$ relevant indicators for each point and OR the resulting terms. This costs at most $tq$ gates, using the shared zero for an empty list. XOR the flag with the tree output using at most four gates. The resulting inner DAG costs

```math
n+2+3s+q\,2^{b+1}+tq+4\le n^2.
```

Indeed $`qb\le 2n`$ and $`2^b\le n`$. For $`b\ge16`$ each of the decoder and flag costs is at most $`n^2/4`$, leaving at least $`n^2/8`$ after the splits for all other charges. This proves $`X_t\subseteq A`$. Even the zero center alone contributes $`\binom Nt\ge (N/t)^t=2^{\Omega(n^2\log n)}`$ rows. The centers themselves have this order of log cardinality too. Use a complete tree on the first $j$ bits where $`2^j`$ is the largest power of two at most $`(s+1)/2`$. At each of its $`2^j`$ leaves independently select one of the remaining $`n-j`$ bits to output by one final split. The $`(n-j)^{2^j}`$ tables differ on some address, use $`2^{j+1}-1\le s`$ splits, and have depth $`j+1\le d`$.

## One factorization for all the trees

For a column $y$ and a state $`w=(P,k)`$, let $`p_w(y)`$ be the minimum number of disagreements with $y$ on the addresses in $P$. Here $P$ fixes $j$ coordinates, $`0\le j\le d`$. The subtree can split at most $k$ times in total, with $`0\le k\le s`$, and descend at most $`d-j`$ levels. It may stop at once. Let $o$ denote the root state with every address and budget $s$.

An action $a$ includes its state $w$. Define its column factor $`v_a(y)`$ as follows.

* A leaf at $w$ assigning the constant $z$ has factor $`|\{i\in P:y_i\ne z\}|-p_w(y)`$.
* A split at $`w=(P,k)`$ chooses one free bit and budgets $`k_0+k_1=k-1`$ for the two half-cubes. Its factor is $`p_{w_0}(y)+p_{w_1}(y)-p_w(y)`$. Require $`k\ge1`$ and $`j\lt d`$.

Every factor is nonnegative. Both minimizing children can be used together, because their address sets are disjoint and the budget accounts for both. Conversely, any permitted tree can be annotated with these actions by distributing unused budget to either child. For action $a$ let $`u_a(c)`$ count its occurrences in the chosen tree for center $c$. Each nonroot price occurs once with each sign. The leaves partition the addresses, so

```math
h(c,y)-p_o(y)=\sum_a u_a(c)v_a(y).
```

The same action set works for all trees and all columns. Its size is at most

```math
K=(s+1)(2+ns)\sum_{j=0}^d\binom nj2^j
\le (s+1)(2+ns)8^d(5/4)^n=o(N),
```

since there are two stops, at most $n$ tests and at most $s$ budget splits per test. Indeed, insert $`8^{d-j}\ge1`$ in the sum and extend the binomial expansion to obtain $`8^d(5/4)^n`$. Its base $`8^{1/5}(5/4)`$ is strictly less than two. In particular, a separate factor for each full decision tree would overcharge by an exponential amount.

## Paying for every edited bit, including at the boundary

Let $`\rho=\min_{y\in B}p_o(y)-1`$, so $`\rho\ge t`$. For **any** integer $`t\le r\le\rho`$, take the same map with at most $r$ flips and call the image $`X_r`$. It is contained in $A$ by the definition of $`\rho`$. The originally specified $t$ is constructive. The enlargement uses an extremal parameter of the slice, with no claim that one can efficiently find it. The minimum distance between $`X_r`$ and $B$ is exactly $`\rho+1-r`$. The triangle inequality gives the lower bound. For equality take a closest center and rejecting column, and flip $r$ of the $`\rho+1`$ differing positions in the center. In particular $`X_\rho`$ includes a row at distance one from rejection.

This enlargement preserves the order of the edit budget. Write $`m=\min_{y\in B}|y|`$. Because zero is a center, $`\rho+1\le m`$. For $`a=\lceil 16n\log_2 n\rceil`$ the weight layer has size $`\binom Na\ge(N/a)^a\gt D`$ for large $n$. Indeed $`\log_2(N/a)\ge n/2`$ and $`\log_2 D=(4+o(1))n^2\log_2 n`$. Thus $`m\le a`$ and $`\rho=\Theta(n\log n)`$.

For the description $`(c,E)`$ fixed for each row $x$, the complete entry is

```math
\begin{aligned}
h(x,y)-\epsilon
&=\sum_a u_a(c)v_a(y) + (r-|E|)+(p_o(y)-r-\epsilon)\\[0pt]
&\quad+2\sum_{i=1}^N\sum_{z\in\{0,1\}}
 {\bf1}[i\in E,\ c_i=z]\,{\bf1}[y_i=z].
\end{aligned}
```

A flip reduces the distance by one if the old bit disagreed and increases it by one if it agreed. The last sum corrects the latter case. Both single-variable terms are nonnegative for every $`0\lt\epsilon\le\rho+1-r`$ and use one factor each, since $`p_o(y)\ge\rho+1`$. This covers even the extra shifts admissible only after restricting the rows. The last $2N$ terms are shared **across all trees, error sets and actions**. Any number of repeated indices in the row or column maps would only duplicate factor entries. In particular, this construction needs at most $`K+2N+2`$ factors at the endpoint and arbitrarily close to zero. Setting $`\epsilon=0`$ in the same identity is also valid.

This is an exact real factor count. Each row and column has all $N$ truth-table bits, with no padded inputs. A tree shape with split labels and leaves plus a list of edit positions needs $`O(s\log n+rn)`$ bits per row. An unrestricted column can just use its $N$ bits. A dense listing of the two factors would use up to $`(2N+K+2)(|X_r|+|B|)`$ real entries. The comparison concerns width, with no assumed bound on the circuit cost of computing all those entries.

## A sharp control and the remaining rows

The fixed-prefix construction includes $`\omega\mathbin\Vert 0^{N-L}`$ and all $N$ single-bit changes to that table. Use these $`N+1`$ rejecting columns. The corresponding $`N+1`$ rows $`0,e_1,\ldots,e_N`$ are in the sparse ball about zero. Both lists affinely span. In signs $`\sigma_i(x)=1-2x_i`$ the matrix is

```math
h(x,y)-\epsilon=(N/2-\epsilon)-\tfrac12\sum_i\sigma_i(x)\sigma_i(y).
```

On these lists it is a product of two invertible augmented sign matrices with a nonsingular diagonal between them, since $`\epsilon\le\rho+1-r\le m\lt N/2`$. Hence the ordinary rank is $`N+1`$ at every allowed shift. In particular

```math
N+1\le\mathrm{rank}_+(M_\epsilon(X_r))\le2N+K+2
\qquad(0\lt\epsilon\le\rho+1-r).
```

In fact on **all** rows $`|x|\le r`$ and columns $`y\in B`$ this lower bound is exact. For these rows alone the minimum distance is $`m-r`$, attained by taking $r$ ones from a lightest rejecting column. The same minor works for every $`0\lt\epsilon\le m-r\lt N/2`$. Since $`|y|\ge r+\epsilon`$ and $`r\ge1`$, the following $`N+1`$ products are nonnegative and sum to the shifted distance.

```math
\sum_i x_i\left[2(1-y_i)+\frac{|y|-r-\epsilon}{r}\right]
  +(r-|x|)\frac{|y|-\epsilon}{r}.
```

At each fixed shift, restriction cannot increase nonnegative rank, and stacking two row blocks costs at most the sum by padding row factors with zeros. Choose a minimizing shift for the residual block and use the uniform upper bound there for the removed rows. Consequently

```math
R(A\setminus X_r)\le R(A)\le R(A\setminus X_r)+2N+K+2.
```

The residual block also has $`2^{\Theta(n^2\log n)}`$ rows. Let $`\pi`$ be parity on all address bits. For $`c,c'\in C`$ the distance between $`\pi\oplus c`$ and $`c'`$ is exactly $`N/2`$. Intersect the two leaf partitions. Every nonempty cell leaves at least $`n-2d`$ bits free and both centers are constant there. Also $`\rho\lt N/4`$ for large $n$ by the edit bound. Thus $`\pi\oplus X_t`$ is disjoint from $`X_r`$. Its rows are accepted, since the construction with $t$ edits leaves at least $`n^2/8-n-6`$ spare gates and computing and adding parity costs at most $4n$. So both sides of the deletion have the same order of log cardinality as $A$. This counting comparison alone gives no constant fraction guarantee.

## What adding a shared choice would change

The same address test can have two children constrained to use the **same** constant output. If the state price enforces this constraint but the two child prices are minimized independently, the proposed split factor can be negative on an actual rejecting column. Start with the table of the tested bit and replace its first $L$ bits by the fixed prefix $`\omega`$ above. The resulting $`y\in B`$ differs from the tested bit on at most $L$ addresses. The independent child costs sum to at most $L$, whereas either shared constant costs at least $`N/2-L`$. The proposed split factor is at most $`2L-N/2\lt0`$. This example tests the composition step. It does not make the two constant tables hard.

One repair for such coupling is to fix the shared choice in the state. For example, suppose a row may first choose any of $F$ fixed binary tables $g$ of inner cost at most $`n^2/16`$, and then use $`g\oplus x`$ for $`x\in X_t`$. The gate slack above pays for this and the final XOR. Use separate actions for each $g$ with prices evaluated on $`y\oplus g`$. For each $g$ the new root price is at least $`t+1`$ on every $`y\in B`$, since the entire translated family with radius $t$ is accepted. Charge its root term once with the row indicator of choosing $g$. The row term remains shared, as do the $2N$ edit products using the **translated** center bits. For their union the width is at most

```math
2N+1+F(K+1)\qquad(0\lt\epsilon\le1).
```

In particular even $`F\le 2^{n/16}`$ such choices leave width $`2N+o(N)`$ since $`2^{1/16}8^{1/5}(5/4)\lt2`$. This includes the parity translation above. To get beyond this test, the availability or cost of representing the necessary shared choices matters. Enumerating them gives only an upper bound.

## Effect on the circuit question

[Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) give $`R(A)\le O(C(f_{n,2})+N)`$ and $`R(A)-2N-1\le\mathrm{sep}(f_{n,2})\le R(A)`$ for the full predicate. A smaller shift can be obtained by adding one nonnegative constant matrix to a larger-shift instance. Observation 3.8 gives existence of the right limit within one of the minimum. Our bounds apply directly at each shift, without extrapolating from one value. The sparse ball has nonnegative rank $`N+1`$ throughout that interval and at zero. For the larger witness the minimum and the right limit are both between $`N+1`$ and $`2N+K+2`$.

The [CSLib endpoint](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L727-L738) requires ordinary decision size exceeding $`cN(n+1)^c`$ for some length for each positive integer $c$, at the same fixed inner exponent. For the rank route, exceeding every such budget is equivalent on the full and residual matrices, since one can absorb a linear additive loss and any fixed finite initial segment by increasing $c$. The selected witness therefore cannot establish the desired superlinear rank. An upper bound of comparable scale for the residual block and an ordinary decision circuit lower bound both remain open.
