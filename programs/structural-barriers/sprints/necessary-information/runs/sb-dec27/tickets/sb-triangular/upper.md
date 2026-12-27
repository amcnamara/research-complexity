# Spending a fixed supplier budget on a triangular relation

For finite $X,Y,Z$ require a Boolean answer exactly on a nonempty domain $`P(x,z)\land Q(y,z)`$. There it is given by both $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$, with $`\beta`$ padded to $b$ bits. All maps are public. A chain computes $`D(B(A(x),y),z)`$ exactly, with deterministic fixed lengths, free local work and free public codebooks. Only the observer sees the supplier's message. Only the observer's report reaches the reader.

For $`F\subseteq X`$, let $`M(F)`$ be the largest length of an ordered list of pairs with $`x_i\in F`$ and

```math
P(x_i,z_i),\qquad \neg P(x_i,z_j)\quad(i\lt j).
```

The first condition holds on every diagonal, including the last. The empty list is allowed. Write $`\tau(P)=M(X)`$. For integer $`R,b\ge1`$ and integer $`0\le p\le b\sqrt R`$, let $`W(R,b,p)`$ be the supremum over these tasks with $`\tau(P)\le R`$ of the minimum report length when $A$ has at most $p$ bits. Then

```math
W(R,b,p)\le 150\,\frac{b^2R}{p+b}. \qquad (1)
```

Here and below logs are base two. This upper argument uses the terminal coding calculation in [the weighted proof](https://github.com/amcnamara/research-complexity/blob/ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-weight/proof.md). The progress measure, split budget and header accounting change.

## Why discarding questions releases triangular length

At a nonempty node $F$ take the union $C$ of the questions admitted by its suppliers under $P$. Greedily choose suppliers $`x_1,\ldots,x_m`$ in $F$, each admitting some new question, until all of $C$ is covered. Assign each question to the first representative admitting it to obtain blocks $`C_1,\ldots,C_m`$. One pair per block in increasing order is a triangular list. In particular $`m\le M(F)`$.

Suppose every supplier of a child $`F'\subseteq F`$ misses every question in $`E\subseteq C`$. If $E$ touches $d$ blocks then

```math
M(F')+d\le M(F). \qquad (2)
```

Take a longest list on the child **first**. Append the representatives of the touched blocks, in increasing order, each paired with one question of $E$ in that block. Every old supplier misses every appended question. Within the extension each earlier representative misses the later questions by the first assignment rule. All diagonals hold. This proves (2) even if a touched block retains other questions in the child. Reversing the two pieces would require a different cross condition.

One immediate protocol sends no supplier bits. The observer reports $`\beta(x_j,y)`$ for every block of the root in public order. On a legal input the reader locates $z$ in a block, and the representative there gives the right answer by both decoder identities with the same $`Q(y,z)`$. Thus $`W(R,b,p)\le bR`$. For $`p\lt b`$ this is within a factor two of the expression in (1) without its constant.

## Setting the threshold for the available bits

Assume $`p\ge b`$. Put $`K=2^b`$ and $`k=\lceil bR/p\rceil`$. Then $`k\ge\sqrt R`$, so $`m\le R\le k^2`$ throughout the tree. Denote the labels by $`[K]=\{1,\ldots,K\}`$. For any test value $y$ define

```math
\begin{aligned}
E_y(S)&=\{z\in C: Q(y,z),\ D_2(l,z)\ne D_1(y,z)\ \text{for every }l\in S\},\\[0pt]
d_y(S)&=\#\{j:C_j\cap E_y(S)\ne\varnothing\}.
\end{aligned}
```

Whenever there is a $y$ and a partition $`\mathcal S`$ of $`[K]`$ into at least two nonempty parts with

```math
\sum_{S\in\mathcal S}2^{-b d_y(S)/k}\le1, \qquad (3)
```

split $F$ by the part containing $`\beta(x,y)`$. Use public tie breaking. This test $y$ is a fixed constant of the node. The supplier can follow the path before the actual observer input arrives. Every supplier in child $`F_S`$ misses all questions in $`E_y(S)`$ by the two separate identities. Using (2) gives

```math
\sum_{S:F_S\ne\varnothing}2^{b M(F_S)/k}
\le 2^{b M(F)/k}.
```

Every part has $`d_y(S)\ge1`$ since the sum in (3) has at least two positive terms. Rebuild the blocks in each nonempty child. The process terminates and each leaf has potential at least one. There are at most $`2^{bR/k}\le2^p`$ leaves. The supplier sends the leaf number padded to $p$ bits. In particular the ceiling in $k$ never requires an extra header bit.

## What the terminal argument uses

Here are the dependencies of [the terminal proof, equations (3)–(5)](../sb-weight/proof.md#reports-when-no-split-is-possible) at the revision linked above. Each block admits a common working label $`\beta(x_j,y)`$ for the actual $y$. The number of blocks is at most $`k^2`$. Every partition in (3) fails for every $y$. These are all the conditions needed there. They give a report of at most $37bk$ bits beyond the header. For clarity, the calculation is as follows.

Write $`d_l=d_y(\{l\})`$, $`u_l=2^{-bd_l/k}`$, $`U=\sum_l u_l\gt1`$, $`\pi_l=u_l/U`$. There is a default label failing in at most $k$ blocks. For $`K\ge k`$ list that label and $k$ padded pairs of exceptional block numbers and working labels. This costs at most $5bk$ bits since $`m\le k^2\le K^2`$.

For $`K\lt k`$ send the vector $`(d_l)`$ in at most $6bk$ bits. For each block let $`r_j`$ be the minimum correct $`\pi`$-mass on its permitted questions, or one if none. Double counting failures and bounding entropy by $b$ gives $`\sum_j(1-r_j)\le\sum_l\pi_l d_l\le k`$. For $`s=2^{-2b-h}`$, integer $`h\ge1`$, take the labels with $`\pi_l\gt s`$ as one part and the rest as singletons. Every block with $`r_j\le s`$ has a question failing on the whole first part. The other terms sum to at most $`K^2s`$. Failure of (3) bounds the number of such blocks by $`(4k/b)2^{-h}`$. If all labels are in the first part there are no such blocks.

Draw independently per block a uniform threshold in $`(0,1/2)`$ and a uniform label. For each question choose a bit whose $`\pi`$-mass reaches one minus the threshold, falling back to that label's answer if needed. A block with $`r_j\ge3/4`$ succeeds on all its permitted questions with probability at least $`1-2(1-r_j)`$. In every other block a threshold below $`r_j`$ and a working fallback suffice, giving probability at least $`r_j/K`$. The mean and tail estimates bound the total negative log success probability by $`6k+4k(3b+1)+4k/b\le26bk`$.

Group the questions by block and their vectors of $K$ decoder bits. Each actual $y$ gives one of at most $`3^{m2^K}`$ profiles of absent or required bits, since the working label agrees throughout a type. For each count vector a union bound over these profiles fixes a list of $`2^{31bk}`$ tables that works for every relevant $y$. The inequality used here is $`m2^K\ln 3\lt2^{5bk}`$. The observer sends a successful index. The table draws are only an existence proof. An empty question set can use a constant report.

Repeat the $p$-bit leaf number in the observer's message. This gives one decoder knowing the blocks, format and chosen answers, and costs

```math
q\le p+37bk\le 75\,\frac{b^2R}{p}
\le 150\,\frac{b^2R}{p+b}.
```

Indeed $`p^2\le b^2 R`$, $`bR/p\ge1`$ and $`p\ge b`$. Together with the zero-message case this proves (1). No bound on the number or weights of rectangles was assumed.
