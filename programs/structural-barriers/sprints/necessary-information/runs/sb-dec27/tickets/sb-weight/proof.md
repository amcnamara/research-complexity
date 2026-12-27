# An exact chain from a fractional rectangle cover

**Candidate theorem for the [cover obligation](../../../../../../OBLIGATIONS.md).** The larger message length is at most $`a+76b\sqrt w`$. The [excluded-position family](../sb-cover/proof.md) attains order $`b\sqrt w`$ with $a=0$. The bound here holds for every finite choice of alphabets, including arbitrary supports and arbitrarily small positive rectangle weights.

The proof assigns each question to its first available supplier. This creates blocks of questions. Any set hitting several blocks consumes at least that many units of cover weight. If an observer input gives a partition that releases enough weight in each branch, split the suppliers and repeat. Where no split pays for itself, a small public set of answer tables suffices. The key difficulty is that a different question can rule out each possible label within one block.

## Model and statement

Take finite sets $X,Y,Z$, nonempty legal domain $`P(x,z)\land Q(y,z)`$ and Boolean output satisfying

```math
f(x,y,z)=D_1(\alpha(x),y,z)=D_2(\beta(x,y),z)
```

on every legal triple. The public maps use strings of fixed lengths $`a\ge0`$ and $`b\ge1`$ bits for $`\alpha`$ and $`\beta`$. Complete rectangles in $P$ receive nonnegative weights, covering every pair in $P$ to weight at least one. Let $w$ be the minimum total weight. It is attained by finiteness and $`w\ge1`$. Use base-two logs except for $`\ln`$. Put

```math
K=2^b,\qquad k=\lceil\sqrt w\rceil,\qquad [K]=\{1,\ldots,K\}.
```

Identify the second codewords with $`[K]`$. With free local work there are deterministic maps giving $`D(B(A(x),y),z)=f(x,y,z)`$ exactly on legal triples, with fixed lengths

```math
p=a+bk,\qquad q=a+38bk\le a+76b\sqrt w.
```

The reader receives only the second message and $z$. All choices of public tables below precede the inputs. We allow arbitrary values off the promise.

## A charge for touching distinct blocks

Work separately within each value $c$ of $`\alpha`$. At a node let $F$ be the current nonempty supplier class, $C$ the questions legal under $P$ for at least one member, and $M$ the remaining cover weight. Initially $`M\le w`$. Restrict the rectangles to the node and write $`\mu`$ for their weight measure on the **index set** of rectangles. Let $`T_z`$ be the indices containing $z$ on the right, $`L_x`$ those containing $x$ on the left. Completeness and coverage give

```math
\mu(L_x\cap T_z)\ge1\ \text{if }P(x,z),\qquad
L_x\cap T_z=\varnothing\ \text{otherwise}.
```

Choose a supplier $`x_1\in F`$ with some legal question, then repeatedly a supplier $`x_j\in F`$ with a question missed by all earlier choices, until all of $C$ is covered. Assign each question to the first choice that admits it. Denote these nonempty blocks by $`C_1,\ldots,C_m`$. All choices use public tie breaking. For any $`E\subseteq C`$,

```math
\#\{j:C_j\cap E\ne\varnothing\}
\ \le\ \mu\left(\bigcup_{z\in E}T_z\right). \qquad (1)
```

Indeed, pick one such $`z_j`$ per touched block. The sets $`L_{x_j}\cap T_{z_j}`$ each weigh at least one and are pairwise disjoint. A later question is illegal for every earlier representative. In particular $`m\le M\le k^2`$. Empty $C$ requires no answers and is terminal.

## A split paid for by lost weight

For a fixed $y$ and nonempty $`S\subseteq[K]`$, let

```math
\begin{aligned}
E_y(S)&=\{z\in C: Q(y,z),\ D_2(l,z)\ne D_1(c,y,z)\ \text{for every }l\in S\},\\[0pt]
d_y(S)&=\#\{j:C_j\cap E_y(S)\ne\varnothing\}.
\end{aligned}
```

Every $`x\in F`$ with $`\beta(x,y)\in S`$ misses every question in $`E_y(S)`$. Otherwise the two given answers would disagree on a legal triple. If we restrict to these suppliers, all indices in $`\bigcup_{z\in E_y(S)} T_z`$ can be deleted. Their left sides have no surviving supplier. By (1) the new weight is at most $`M-d_y(S)`$. This charge counts touched blocks even when other questions in them remain.

Split whenever some $y$ and some partition $`\mathcal S`$ of $`[K]`$ into at least two nonempty parts satisfy

```math
\sum_{S\in\mathcal S} 2^{-b d_y(S)/k}\le1. \qquad (2)
```

The child for $S$ takes the suppliers with $`\beta(x,y)\in S`$. Discard empty children. The test input $y$ is a public constant of the node, independent of the actual later observer input. Thus the supplier can follow the tree using $x$ alone. Rebuild the blocks in each child.

Every term in (2) is positive, so every part loses at least one unit of weight. The tree terminates. The sum of the potentials $`2^{bM'/k}`$ of children of weights $`M'`$ is at most the parent potential $`2^{bM/k}`$. Every leaf costs at least one in this accounting. Thus there are at most $`2^{bw/k}\le 2^{bk}`$ leaves per $c$. Send $c$ and the leaf number. This is the entire first message.

## Reports when no split is possible

Fix a nonempty question set at a leaf and the actual input $y$. A label $l$ works on a block if it answers every question in it satisfying $`Q(y,z)`$. Each block has at least one such label, namely $`\beta(x_j,y)`$. This uses the fixed $c$, the unchanged observer promise and the fact that the same supplier admits the whole block.

Write $`d_l=d_y(\{l\})`$ and set

```math
u_l=2^{-b d_l/k},\qquad U=\sum_l u_l,\qquad \pi_l=u_l/U.
```

The singleton partition gives $`U\gt1`$. Some $`d_l\le k`$, since otherwise each summand is smaller than $`1/K`$.

**Large labels, $`K\ge k`$.** Send this label and up to $k$ exceptions. For each failing block send its number and one working label. Use index zero for padding. The length beyond the repeated header is at most

```math
b+k\left(b+\lceil\log(m+1)\rceil\right)\le5bk,
```

since $`m\le k^2\le 2^{2b}`$. This includes $k=1$.

**Small labels, $`K\lt k`$.** Listing exceptions could cost too much. Instead the observer first sends the vector of counts $`(d_l)`$. This determines $`\pi`$ and costs at most $`K\lceil\log(m+1)\rceil\le6bk`$ bits. Indeed $`\log k=b+\log(k/K)\le b+k/K`$ and $`\lceil\log(m+1)\rceil\le2\log k+2`$.

For a permitted question $z$ in block $j$, let $`r(z)`$ be the $`\pi`$-mass of labels giving its required bit. Let $`r_j`$ be the minimum over these questions, with value one if there are none, and put $`e_j=1-r_j`$. Each $`r_j\gt0`$ by the working label. We need two estimates.

1. **Mean loss.** $`e_j`$ is bounded by the mass of labels failing somewhere on the block. Summing gives

```math
\sum_j e_j\le\sum_l \pi_l d_l
=\frac{k}{b}\left(\sum_l \pi_l\log(1/\pi_l)-\log U\right)
\le k. \qquad (3)
```

The last inequality uses concavity of the log on the weighted average of $`1/\pi_l`$, giving at most $`\log K=b`$ for the entropy.

2. **Rare correct labels.** For each integer $`h\ge1`$,

```math
\#\{j:r_j\le 2^{-2b-h}\}\le (4k/b)2^{-h}. \qquad (4)
```

Put $`s=2^{-2b-h}`$ and $`H=\{l:\pi_l\gt s\}`$. It is nonempty since $`Ks\lt1`$. A question of correct mass at most $s$ rules out every label of $H$. Thus all counted blocks touch $`E_y(H)`$. If $`H=[K]`$ there are none. Otherwise use the partition with one part $H$ and all remaining labels as singletons. Since it fails (2),

```math
2^{-b d_y(H)/k}\gt1-\sum_{l\notin H}u_l
\ge1-K^2s=1-2^{-h}.
```

Here $`U\le K`$ and each outside label has $`u_l\le Us`$. Taking logs proves (4), using $`-\log(1-t)\le 4t`$ for $`0\le t\le1/2`$.

## One small public set of answer tables

For a fixed leaf and count vector define a random table. Independently in each block draw a uniform threshold $`T\in(0,1/2)`$ and a uniform label $`L\in[K]`$, also mutually independent. To answer $z$ use the bit of $`\pi`$-mass at least $`1-T`$ under $`l\mapsto D_2(l,z)`$ if one exists. Otherwise use $`D_2(L,z)`$. The same two draws serve the entire block. This table uses no knowledge of which questions satisfy $Q$.

Let $`P_j`$ be the probability that the table is correct simultaneously on all required questions of block $j$ for the given $y$.

* If $`e_j\le1/4`$, then $`T\gt e_j`$ forces the correct bit everywhere it is required. Hence $`P_j\ge1-2e_j`$ and $`-\log P_j\le6e_j`$, by $`-\ln(1-t)\le2t`$ for $`t\le1/2`$.
* Otherwise, when $`T\lt r_j`$ no wrong bit can meet the threshold. Drawing a working $L$ then suffices. Hence $`P_j\ge\min(1,2r_j)/K\ge r_j/K`$. By (3) there are at most $4k$ such blocks.

For each positive $`r_j\le1`$,

```math
\log(1/r_j)\le 2b+1+\sum_{h\ge1}[r_j\le 2^{-2b-h}].
```

Summing over the second kind of block and using (3) and (4), the total negative log success probability satisfies

```math
-\log\prod_j P_j
\le 6k+4k(b+2b+1)+4k/b
\le 26bk. \qquad (5)
```

To fix tables for all $y$ at once, describe a question by its block number and its vector $`(D_2(l,z))_{l\in[K]}`$. There are at most $`m2^K`$ types. All permitted questions of the same type have the same required answer for a given $y$, by the block's working label. A profile specifies one of absent, zero or one per type. Thus there are at most $`3^{m2^K}`$ profiles, independent of domain sizes. Each drawn table is constant on a type.

For this count vector take $`N=2^{31bk}`$ independent tables. Each realized profile of an input with this vector is missed with probability at most $`\exp(-N2^{-26bk})`$ by (5). The union bound is strictly below one since

```math
m2^K\ln 3\lt 2^{5bk},
\qquad
\log(2m2^K)\le1+2\log k+K\le5bk.
```

Fix a successful list for each vector and leaf. Only finitely many possible table functions are involved. The thresholds are a device for proving existence. The observer sends the index of a table correct on the whole profile in $31bk$ bits. All codebooks are public and the protocol is deterministic.

Finally the observer repeats the $`a+bk`$ bit header and pads the remaining report to $37bk$ bits. Given the header and $z$, the reader knows the leaf, the blocks and which format applies. It uses the exceptional label if listed in the large case or looks up the answer in the chosen table in the small case. On any legal triple $z$ is present in the leaf and the answer is $`D_1(c,y,z)`$. This verifies the claimed single decoder and both lengths. The theorem concerns this observation order and exact fixed-length messages. It gives no cost guarantee for constructing or storing the public tables.
