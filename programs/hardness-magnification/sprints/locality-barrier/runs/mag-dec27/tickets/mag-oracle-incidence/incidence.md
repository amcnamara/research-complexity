# Exact projection messages with fewer packed oracle answers

**Locality candidate.** Put $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$, $`L=N/B`$, $`t=\lfloor n^2/32\rfloor`$, $`T=tL`$ and $`H=T\log(B/t)`$. Logs are binary. The inner circuit pays for each binary AND, binary OR, NOT and constant, with free input references, fan-out and output designation. Let $Y$ be the exact set of tables of size at most $s$. A fixed set of $`n-m`$ prefix positions defines the blocks. For block $i$ let $`P_i`$ be the set of projections of $Y$ there, and call its members live.

Take any integer $`D=D(n)`$ with $`D\to\infty`$ and $`D\le\sqrt n`$. There exists one outer DAG of binary gates and arbitrary one-bit oracle gates with the following properties for all sufficiently large $n$.

* The output is $`\mathbf 1_Y`$ on **all** tables. At each block a fixed list of actual wires depends only on that block. Its values determine the exact index in $`P_i`$ or absence. The sum of the list widths is $`d=O(N/\sqrt n)`$.
* With free references and fan-out, the number $S$ of ordinary gates, the number $Q$ of oracle answers, the maximum query arity $A$, the maximum number $J$ of queries on a path and the total number $W$ of query pins including repeated pins satisfy

```math
 \begin{aligned}
 S&\le 2N+O(N/D),& Q&=O(T\log D),\\[0pt]
 A&=O(B),& J&=O(n/\log n),\qquad W=O(QB).
 \end{aligned}
 \qquad (1)
```

In particular $`D=n^{o(1)}`$ with $`D\to\infty`$ gives $`Q=o(H)`$. In fact the factor above $T$ can grow arbitrarily slowly. The ordinary gate price here uses one gate per XOR. The inner basis stays paid De Morgan.

The supervisor proposed incidence parities, a live ordinal inside each parity class, and a first merge of order $D$ blocks. Two points require care. Positive projections need not be sparse, and a direct merge into full projection indices costs $`O(H/D)`$ additional answers. We prove a bound on the maximum class of **all live projections** and compress the parity wires with ordinary gates to avoid that extra term.

## A probability bound for any fixed difference

A padded gate list with an output index gives

```math
 \log |P_i|\le\log |Y|\le (s+1)(2\lceil\log(n+s+1)\rceil+3)
 \lt 6n^2\log n .
 \qquad (2)
```

For $v$ bins write $`Z_j`$ for the sum over $`\mathbb F_2`$ of $j$ independent uniform coordinate vectors in $v$ dimensions. For every integer $`a\ge1`$ and $`j\ge 2a`$,

```math
 \max_z\Pr[Z_j=z]\le\Pr[Z_{2a}=0]\le (2a/v)^a .
 \qquad (3)
```

Indeed split $`2a`$ draws into two equal parts. Their common mass function $p$ gives probability $`\sum_x p(x)p(x+z)\le\sum_x p(x)^2`$ at $z$ by Cauchy–Schwarz. Adding further independent draws takes averages of translates. A zero sum means the draws can be paired by equal bin, so a union bound over at most $`(2a)^a`$ pairings gives (3).

## Incidence on each block

Use $`v=\lceil B/D\rceil`$ vertices. Give each of the $B$ labeled input bits two independently uniform endpoints, with replacement. A loop contributes zero, and parallel edges keep their labels. Write $R$ for the incidence map returning vertex parities. Two words at distance $j$ collide exactly when their difference edge set is even at every vertex. The probability is $`\Pr[Z_{2j}=0]`$.

Set $`k=512t`$. Eventually $`k\ge15n^2`$ and $`2k/v\le 1/n`$. By (2)–(3), the probability of any collision between live words at distance at least $k$ is at most

```math
 |P_i|^2(2k/v)^k \le n^{12n^2-k}=o(1).
 \qquad (4)
```

The cutoff is applied to the number of random **endpoint draws**. It does not require that every longer edge set have small size relative to $v$.

Let $U$ count all even subsets with fewer than $k$ edges, including the empty set. For each positive $`j\lt k`$, the expected count of size $j$ is at most $`\binom Bj(2j/v)^j\le(2eD)^j`$. Hence $`\mathbb E U\le (8D)^k`$. With probability at least $`3/4`$ we have $`U\le4(8D)^k`$. Fix a graph satisfying this and avoiding (4). In any residue class containing a live word $x$, every other live word differs from $x$ by one of the counted sets. The map to these differences is injective. In particular

```math
 \max_z |P_i\cap R^{-1}(z)|\le 4(8D)^k .
 \qquad (5)
```

We may fix the graph separately at each block. There is no union bound over $L$ required. A fixed ordering of each class now gives a zero-based ordinal. A local membership bit and $`b=\lceil k\log(8D)\rceil+2`$ ordinal bits suffice given the residue. On absence set the ordinal to zero. Obtain each of these $`b+1`$ bits by a separate arbitrary query on the original block. No decoder has been asked to verify membership for free.

## Compress the residue before merging

Take $`a=\lceil B/\sqrt n\rceil`$. Form a second linear map $F$ by sending each of the $v$ parity wires to four independent uniform bins among $a$, XORing within each bin. We need $F$ to be injective only on the distinct values of $`R(P_i)`$.

For $`1\le j\lt k`$ the probability of losing **some** difference of weight $j$ anywhere in the parity space is at most

```math
 \binom vj(4j/a)^{2j}\le(16evj/a^2)^j.
 \qquad (6)
```

This sums to $`o(1)`$ since $`vk/a^2=O(nk/B)=o(1)`$. For weights at least $k$ use (3) at $`4k`$ draws and count only live image pairs. The failure probability is at most $`|P_i|^2(4k/a)^{2k}=o(1)`$ since $`4k/a\le 1/n`$ eventually. Thus a fixed $F$ as required exists. In particular the class sizes on the live words are unchanged.

The actual local list consists of $`FRx`$, the membership bit and the ordinal. A live residue is uniquely recoverable from its image under $F$. The ordinal recovers the live word. The membership bit handles every other word, even one with that same compressed value. Extra information on absent words is allowed. At most $`2B`$ ordinary XORs give the first parities, and $`4v`$ more give the second layer. Use a shared zero for empty bins, reference a singleton directly and cancel repeated pins in pairs if necessary. This gives $`S\le 2N+4Lv+2`$ including both header constants. The list width per block is $`a+b+1=O(B/\sqrt n)`$.

## Exact decision and query accounting

Use the [projection tree of MERGE](../mag-merge/decision.md#smaller-oracle-interface) at `17cd902514466798689f3623a3d6b2ea475cf952` with a different first level. Group $`g=2^{\lfloor(\log n)/2\rfloor}`$ blocks per first parent. Each digit of its output reads the actual lists of the children, with $`g(a+b+1)=O(B)`$ input pins. Inside the query, propagate absence or recover the children and return that digit of the index of the concatenation among projections of $Y$ on the union, using a reserved failure word for absence. The parent code width $`w=\lceil6n^2\log n\rceil+2`$ works at every higher node by (2). Group $`2^{\lfloor 2\log n\rfloor}`$ such codes per subsequent node, shortening the last group if needed. Each query still reads $`O(B)`$ pins. Return just validity at the root.

For every actual input, an absent child forces absence at its parent by restriction of a hypothetical witness. Otherwise the query checks the actual concatenation, so incompatible but individually live children cause no error. Induction identifies the root bit with exact decision. A single Boolean language suffices. A header naming $`n,m,D`$, the node, mode and digit uses $`O(n+\log w)`$ pins with two shared constants. Canonically choose the first graph and second map in fixed orders satisfying the proved finite conditions for that block and use those same choices in the ordinary wiring and the language. There is no per-query graph description or efficiency assumption on this external language.

There are $`O(L/g)`$ nonleaf nodes, and thus

```math
 Q\le L(b+1)+O(wL/g)=O(T\log D)+O(H/\sqrt n)=O(T\log D).
 \qquad (7)
```

Each query has $`O(B)`$ pins with headers, and at most $`2+\lceil\log L/\lfloor 2\log n\rfloor\rceil`$ queries occur along a path. This proves (1). For comparison, if only the first parities and ordinals are exposed and the first group is of order $D$, the same count gives $`O(T\log D+H/D)`$ answers at $`S\le 2N+2`$. Taking $`D=\lceil\log n\rceil`$ already gives $`o(H)`$ with that simpler variant.

## What changes in the comparison

[SYNTH's query count](../mag-synth-switch/oracle.md) at `0cb90ec227992e1216126c6cfc5903a43d3a5377` charges **every** gate as an answer in its pure counting bound. Its ordinary interpolation with query advice is consistent with (1). [CHARGE's control](../mag-charge-monotone/oracle.md) at `585c9bfd025500feb349bab56011342729926efd` uses the forcing values of ordinary gates in the De Morgan estimate below $`(2-\delta)N`$ for fixed $`\delta\gt0`$. XOR has no forcing pin. The [ordinary capped cut](../mag-charge-semantic/cost.md#one-batch-on-a-specified-set-of-eligible-inputs) uses at most two incoming pins per ordinary gate. Our membership, ordinal and merge queries consume up to order $B$ pins each. After disconnecting queries their answer string is additional information. The cost of that information is central to (7).

The construction uses the incidence idea of [Zhang v1, Sections 5–6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=7). There high girth rules out short even sets for sparse injection. Here the permitted small classes, the uniform bound for distant live pairs and a second map preserving distinct live residues make the smaller ordinary price possible with paid oracle answers. The argument gives a hybrid upper bound. It gives no ordinary upper or lower bound at the stated price for unrestricted exact decision.
