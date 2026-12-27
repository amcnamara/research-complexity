# Affine observations when every block has fixed weight

**Candidate for exact MCSP.** Let $`s=n^2`$, $`N=2^n`$, $`B=2^m=\Theta(n^4\log n)`$, $`h=n-m`$ and $`L=2^h`$. Logs have base two. Let $Y$ be the set of truth tables with inner circuits of size at most $s$. Constants, NOT, binary AND and binary OR cost one each. Inputs, fan-out and output designation are free. Fix any $h$ prefix coordinates, and call a prefix $p$ typical if $`\min(|p|,h-|p|)\ge h/4`$.

Write $x$ for the pattern on block $p$, $y$ for the exterior and $`w(y)`$ for the ordered list of exterior block weights. Take two arbitrary binary affine forms $`z(y)`$. Assume that for each fixed $y$ the following holds.

```math
 M(x,w(y),z(y))=M(x',w(y),z(y))
 \ \Longrightarrow\ \mathbf{1}_Y(x,y)=\mathbf{1}_Y(x',y).
 \qquad (1)
```

In fact we only use (1) for tables in which every block has weight $`B/2`$. Write $`w_*`$ for the corresponding exterior list. For every typical $p$, every $u$ attained by $z$ **on that exterior slice**, and every literal $`\lambda`$ of a suffix coordinate, the function $`M(\cdot,w_*,u)`$ is injective on

```math
 \mathcal A_\lambda=\{a\in\{0,1\}^B: |a|=B/2,\ \mathrm{dist}(a,\lambda)\le T\},
 \qquad T=\lfloor n^2/16\rfloor .
 \qquad (2)
```

Here and below $n$ is sufficiently large. The larger radius in (2) allows a subsequent face argument with $`\lfloor n^2/32\rfloor`$ free positions per block. No circuit assumption on the message is needed for (2).

This combines the [balanced exterior](../mag-charge-weight/balanced.md) of CHARGE at `7b2cbf9854271d1232fcd9d66137f87698d3d3b1` with the [affine walk](../mag-oracle-two/branches.md) and [cheap starting distribution](../mag-oracle-two/range.md) at `99bd581b7e04babdd915afc102d954994301ec46`. The latter results alone do not give (2). Exact block weights impose nonlinear constraints on the starting vector. The construction below enforces all weights identically and keeps the full attainable affine image at **every** copy.

## Choose and transport disjoint pairs

Assume that distinct $`a,b\in\mathcal A_\lambda`$ have equal messages at $`(w_*,u)`$. Write the affine response as $`z_0+\sum_{q\ne p,s'}c_{q,s'}y_{q,s'}`$ over $`\mathbb F_2`$, with $q$ a prefix and $`s'`$ a suffix. Put

```math
 V=\mathop{\mathrm{span}}\nolimits\{c_{q,s'}+c_{q,t'}: q\ne p,\ s',t'\in\{0,1\}^m\},
 \qquad r=\dim V\le 2 .
 \qquad (3)
```

Every balanced exterior has image in $`u+V`$. Indeed its difference from an exterior attaining $u$ has even weight in each block, so its support there can be paired. This uses the rank **after** removing the directions fixed by block parity.

In each block take a most frequent column as anchor. Differences to the anchor span all pair differences there. Select a basis of $r$ such differences, giving each non-anchor endpoint a distinct anchor position in the same block. This is possible because each anchor occurs at least $`B/4`$ times and independent differences cannot repeat an endpoint on the non-anchor side. Write the disjoint pairs as $`(q_j,s_j),(q_j,t_j)`$, with $`1\le j\le r`$. Two pairs can lie in the same block.

Reserve at most $r$ prefix coordinates that distinguish $p$ and all **distinct** pivot prefixes $`q_j`$ from one another. Indeed, while two different prefixes still agree on the reserved coordinates, one more distinguishing coordinate increases the number of classes by at least one. Call the restriction to the reserved coordinates a signature. On unreserved coordinates of $p$ choose $`\ell=\lfloor n/5\rfloor`$ disjoint pairs of opposite bits. There are enough since $`h/4-r\ge\ell`$. Swapping arbitrary subsets of these pairs gives a family $F$ of $`d=2^\ell`$ copies of $p$. For $`i\in F`$ let $`\pi_i`$ be the involution of address coordinates sending $p$ to $i$ by these swaps. It preserves $F$, every signature and each suffix. In particular $`\pi_i q_j`$ always lies off $F$ and retains the signature identifying the pairs of $`q_j`$. The permutations preserve $Y$ exactly by relabeling free input references.

## A balanced table for every parameter vector

Index the bits of $`X\in\{0,1\}^N`$ by addresses. Form a table $`D(X)`$ as follows.

* In each family block $i$ use the representative $`X_i^*=X(i,0^m)`$ to choose $a$ at zero and $b$ at one.
* In every block $v$ with a pivot signature, start from $`\lambda`$. For each pair assigned to this signature put $`X(v,s_j)`$ at $`s_j`$ and its complement at $`t_j`$. If the $`2e`$ endpoints in this block originally contained $c$ ones, they now contain $e$ ones. On unused suffixes change $`|c-e|\le e`$ literal values in the compensating direction once and for all. There are enough since $`e\le B/2`$. Use the same fixed edits throughout that signature.
* Use $`\lambda`$ in all other blocks.

Every position of $`D(X)`$ is affine in $X$ and all blocks are balanced for every $X$. At copy $i$, move $`D(X)`$ back by $`\pi_i`$ and evaluate the original $z$ on the resulting exterior of $p$. Denote this affine response by $`z_i(X)`$. It ignores $`X_i^*`$. The $r$ bits $`X(\pi_i q_j,s_j)`$ are distinct and each toggles exactly the two transported endpoints, changing $`z_i`$ by the corresponding basis vector in (3). Fix all other parameter bits arbitrarily. Varying these $r$ bits bijects onto $`u+V`$. This proves that the coset is exact and that, for uniform $X$,

```math
 E_i(X)=[z_i(X)=u],\qquad \Pr[E_i(X)]=\alpha=2^{-r}.
 \qquad (4)
```

For rank zero the unique attainable response is automatic. For positive rank one may give the tests in coordinates of $V$, hence as $r$ affine equations. No distribution on the full balanced slice is assumed. Orientations may be shared between different tests.

Whenever (4) holds, toggling the representative at $i$ changes only that block and preserves membership in $Y$ by (1) on the actual transported exterior. Its own test is unchanged. Other tests must be evaluated anew after each toggle.

## Count and realize the starting tables

Use the graph of legal representative toggles on the full parameter cube. It is undirected with average degree $`d\alpha`$ and maximum degree at most $d$. Set $`k=\lceil64n\log n\rceil`$ and $`Q=\max(n,rk)`$. The [walk count (7)–(8)](../mag-oracle-two/branches.md#count-walks-before-changing-the-starting-distribution) applies. Deleting vertices of current degree below $`d\alpha/4`$ leaves at least an $`\alpha/2`$ fraction, by counting remaining edges. Any such start permits at least $`(d\alpha/8)^k`$ ordered walks with distinct labels since $`k\le d\alpha/8`$. For a fixed list the legality event is precisely

```math
 \bigcap_{j=1}^k E_{i_j}\left(X+\sum_{v\lt j} e^*_{i_v}\right),
 \qquad (5)
```

where $`e^*_i`$ is the unit vector of the representative. Each successful prefix translates by the indicated fixed vector. Thus (5) costs at most $Q$ affine equations on the start, regardless of the nonlinearity of conditional moves.

Use [the cheaper law (12)](../mag-oracle-two/range.md#a-cheaper-distribution), valid for $`n\le Q\le n^2`$. Each sample is an address function of paid size at most $`C(Q+n\log^2 n)`$ for an absolute $C$. Every event of at most $Q$ affine equations has probability at least $`2^{-5Q-3}`$ times its uniform probability. Summing over lists gives one such start with at least

```math
 2^{-5Q-3}\,\frac{\alpha}{2}\,(d\alpha/8)^k
 \qquad (6)
```

legal walks. The law is applied to $X$, after the template and the permutations have been fixed.

For each such sample the table $`D(X)`$ is in $Y$. The cost checks are as follows.

1. Recognize $F$ by checking the fixed coordinates and opposite values on paired coordinates, using $`O(n)`$ gates. Test the pivot signatures by conjunctions on the reserved coordinates. Detect the designated endpoints and compensating edits by suffix equalities and signature tests.
2. Supply **one** circuit for $X$ with the original prefix. Supply suffix zero in $F$, suffix $`s_j`$ at either endpoint of an assigned pair, and the original suffix elsewhere. Use its answer or its complement at endpoints, and the answer as the pattern selector on $F$. Elsewhere use the literal with the fixed edits. All these tests, address choices and output selections together cost $`O(n+r^2+rm)`$, using disjoint endpoint tests and shared signature indicators.
3. For $a$ and $b$ compute their two sets of changes from $`\lambda`$. Split the suffix into $`g=\lceil m/\lfloor\log n\rfloor\rceil\le6`$ chunks. All value indicators of a chunk of length $j$ cost at most $`j+\sum_{v=2}^j 2^v\le4n`$ by sharing negations and partial conjunctions. Conjoin the chunk indicators for each changed suffix and disjoin the terms. Including empty sets and the XOR with the literal, both patterns cost at most $`4gn+2gT+O(1)\le3n^2/4+O(n)`$.

The remaining $X$ circuit costs $`o(n^2)`$, so the stated gate budget holds eventually. No witness is constructed for intermediate points. Every endpoint from (6) is accepted by repeated application of (1). From the table and the starting table one can read the set of changed family blocks because $`a\ne b`$. At most $`k!`$ orders have the same endpoint. Hence

```math
 \log |Y|\ge k(\ell-r-3-\log k)-5Q-r-4
 = (64/5+o(1))n^2\log n .
 \qquad (7)
```

Listing padded gates with two references and an output index gives $`\log |Y|\le(s+1)(2\lceil\log(n+s+1)\rceil+3)\lt 6n^2\log n`$ eventually. This contradicts (7).

## Extension in the rank

The same argument permits any vector of affine observations of effective rank $`r=o(n/\log n)`$ in (3). Now $`Q=o(n^2)`$, the signature and endpoint costs still fit and (7) is unchanged asymptotically. Use coordinates of the affine image in (4). The only additional point is to find a disjoint basis without a frequent anchor.

For $`B\ge 2r+1`$, take a maximum-size matching of within-block pairs with independent differences. Suppose it has size $`j\lt r`$ and span $W$. At least three positions in each block remain free. All free columns in a given block lie in one coset of $W$, since otherwise a free pair extends the matching. The two columns of each chosen pair lie in the same coset of $W$ as each other. If every pair used its block's free coset, all within-block differences would lie in $W$, impossible.

Choose a pair in a different coset from its block's free columns. Remove it and let $`W'`$ be the span of the remaining differences. Two of the three free columns agree modulo $`W'`$ since $`W/W'`$ has two elements. Match these two positions separately to the old endpoints. The two new differences lie outside $W$ while their sum equals the removed difference modulo $`W'`$. They are independent modulo $`W'`$, contradicting maximum size. This proves the extension. The small-block issue is genuine. With four distinct columns of $`\mathbb F_2^2`$ in a single block, opposite pairs always have equal difference.
