# Adaptive tests at locality two

**Claim.** The deterministic exact worst-case depth for the common endpoint bit on the full locality-two promise, without printed access, is $`\Theta(m\log m)`$ for adaptive trees and for fixed lists. Even a single path with the same public length in every instance suffices. Here $m$ is the vertex length. A test costs one for one bit at an arbitrary vertex of one chosen map. The upper bound allows arbitrary computation of the leaf labels. All logarithms in the potential below are natural.

Use the [binary construction and stronger test](binary.md) with $`n=2^{32(k+1)}`$, $k\ge 1$ an integer, $b=n/8$. Each test targets one row, supplies two unrestricted Boolean masks, and receives both XORs. We give a transcript through $kb$ tests with two legal completions of opposite colour. Only $k$ batches of $b$ probes will be needed. Within a batch the tree still adapts after **each** answer. The cost is $`\Omega(n\log n)`$ since $`\log_2 n=32(k+1)\le64k`$.

## Why a new time argument is needed

In the [locality-three adversary](../bit-semantic-depth/adaptive.md) at `26c4206ee9e6e3f2ef9e775d62817c18f2145c06`, the two time labels could both be chosen in a later window. In the binary construction they must straddle the previous label $p$ in the sense $d\le p\lt u$. A single comparison mask cutting at $p$ separates **every** such pair in a row. We have to choose $p$ before the next batch but after enough earlier probes to ensure there are still many possible later labels.

Let $`f_i(t)`$ be the entire time column of label $t$ in row $i$ up to now, namely the supplied mask bits at $t$ on every earlier test of that row. The signature is defined independently of the responses. A row untouched by the next batch retains every equality of columns. The data columns will be treated separately.

## A set of times that survives a cut

For a nonempty finite set $A$ of labels put $`M=\#A`$ and write $`C_i^A(t)=\#\{z\in A:f_i(z)=f_i(t)\}`$. Use the total information and score

```math
I_i(A)=\sum_{t\in A}\log\frac{M}{C_i^A(t)},\qquad
V(A)=nM\log M-64\sum_{i=1}^n I_i(A),\qquad
v(A)=V(A)/M.
```

Set empty-set totals to zero. The following split estimate works for every partition $`A=B\sqcup C`$ with $`a=\#B`$ and $`c=\#C`$. Write $`e_i(B)`$ for the number of times in $A$ whose signature in row $i$ has **no** occurrence in $B$. Then

```math
\begin{aligned}
 I_i(A)-I_i(B)-I_i(C)&\ge (a/M)e_i(B),\\[0pt]
 V(B)+V(C)&\ge V(A)-nM+64(a/M)\sum_i e_i(B).
\end{aligned}
```

Indeed for the part $B$ of the first difference, use $`-\log x\ge1-x`$. When $a\gt0$ this gives

```math
\sum_{t\in B}\log\frac{M C_i^B(t)}{a C_i^A(t)}
\ \ge\ a-\frac{a}{M}\sum_{t\in B}\frac{C_i^A(t)}{C_i^B(t)}
\ =\ \frac{a}{M}e_i(B).
```

Each represented class contributes its whole size in $A$ to the last sum. The other part is nonnegative by the same argument. For the second inequality the loss before the information term is bounded by $`a\log(M/a)+c\log(M/c)\le M`$, using $`\log x\le x-1`$ on positive parts.

Appending one mask bit to a single row costs at most $64$ in $v(A)$ on any fixed set $A$. In fact splitting $A$ by that bit does not change the within-part classes. The refined information equals the two old within-part totals plus $`a\log(M/a)+c\log(M/c)`$. The split estimate bounds its increase by $M$.

At any stage restrict the eligible set to a nonempty subset $A$ maximizing $v$ among its nonempty subsets. This never lowers the available score. Assume $M\ge2$. Split it into its first $`a=\lceil M/2\rceil`$ times $B$ and the rest $C$. Maximality and the split estimate imply

```math
\sum_i e_i(B)\le nM/32 .
```

Let $G$ be the times in $C$ whose signature occurs in $B$ in at least $`3n/4`$ rows. At most $M/8$ times are discarded. For even $M$ this gives $`\#G\ge3M/8`$. For odd $M\ge5$ it gives $`\#G\ge 3M/8-1/2\ge M/4`$. For $M=3$ the sole time in $C$ survives. Hence $`\#G\ge M/4`$ always. Apply the split estimate again to $G$ and its complement. The complement has average score at most $v(A)$ by maximality, so

```math
v(G)\ge v(A)-nM/\#G\ge v(A)-4n.
```

We can therefore use $`\max B`$ **now**, with every time in $G$ admitting earlier matches at or below this new label in many rows. Even after $b$ fresh tests the new score on $G$ is at least $`v(A)-4n-64b=v(A)-12n`$.

## The row choice and the transcript

After $j$ batches, use a chain of length $j$ with the recorded replies, treating every uncommitted row as inactive. Denote its last data index by $q$ (the seed if empty) and last time label by $p$ (two if empty). Keep a nonempty set $A$ of later labels in $`\{3,\ldots,n+2\}`$. Require the following two conditions.

* The average score is at least $`n\log n-12nj`$.
* For every $t\in A$ at least $b$ rows are eligible. Such a row $i$ is neither active nor reserved as a spare, has had at most $k$ tests, has some $`1\le d\le p`$ with $`f_i(d)=f_i(t)`$, and has more than $2k+3$ ordinary data indices matching the data column of $q$ in that row.

Initially take all $n$ labels and the empty log. All columns match. A maximizing restriction preserves both conditions. Since $`v(A)\le n\log M`$ and $`\log n\ge16(k+1)`$, we still have $M\ge2$ whenever $j\le k$.

Choose the label $`u=\max B`$ by the preceding split. For data we use the [small-class incidence argument](../bit-semantic-depth/adaptive.md#many-choices-of-the-next-parent). Call a row light if it has had at most $k$ probes. At most $b$ are heavy because the total is at most $kb$. Each light row has at most $`2^k`$ distinct data columns, so fewer than $b/8$ indices belong to classes of size at most $2k+3$. Here $`64(2k+3)2^k\lt n`$ by the choice of scale. Across all light rows there are fewer than $`nb/8=b^2`$ such incidences. Among the at least $b$ eligible indices at time $u$ choose one $i$ whose own data index is in a small class in fewer than $b$ light rows. Otherwise they alone give $`b^2`$ incidences.

Use its earlier matching label $d$. Choose a matching spare outside the $2j$ used positions and $i$ itself, possible by eligibility. Append $i$ with these choices and label $u$. The [two XOR observations](binary.md#single-coordinate-access-and-a-fixed-list-bound) preserve the entire log, including probes of all helpers. The condition $d\le p\lt u$ holds.

If $j\lt k$, answer the next $b$ adaptive probes according to this new completed graph. Retain $G$. For each $t\in G$ start with its at least $`3n/4=6b`$ rows having earlier matches in $B$. Exclude the at most $b$ previously heavy rows, fewer than $b$ light rows with a small class at $i$, at most $b$ rows touched in this batch and at most $`2(j+1)\le b`$ used positions. More than enough remain. Their own columns have not changed, $i$ is their new possible parent, and all their earlier time witnesses lie at or below $u$. The score bound was proved above. This restores the conditions for $j+1$.

At $j=k$ stop either before or after this last extension. These two complete graphs agree on all $kb$ addresses and replies along this branch, including all its prefixes. Their only other endpoints have opposite parities. Ignored tests after an early leaf leave the same conclusion. This proves depth **strictly greater** than $kb$. No assertion is made about other transcripts.

## Scaling and the upper bound

At each sufficiently large $m$ take the largest $k$ with $`13n+12\le m`$. The next $n$ is $`2^{32}`$ times as large, so $`n=\Theta(m)`$. Set extra outputs of both maps to zero. A mutual edge forces zero padding at both ends. Padded probes give public zeros or old coordinates even on vertices with arbitrary padding. The [fixed-list argument](binary.md#single-coordinate-access-and-a-fixed-list-bound) already works for every $n\ge4$.

Two different functions each using at most two bits differ on some assignment to at most four bits. The probability that $q$ independent uniform vertices miss a specified such assignment is at most $`(15/16)^q`$. Union bounding over at most $`\sum_{i=0}^4 2^i\binom mi`$ assignments proves existence of a fixed list of $`O(\log(m+1))`$ vertices distinguishing all such functions. This is the [universal-set argument of Bshouty and Costa, v1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6). Query all $2m$ outputs there. A leaf determines both maps, hence the required bit on promise. This deterministic nonadaptive ceiling matches the adaptive lower bound and is linear in the printed length.

## Formal scope of the adversary

[Score.lean](Score.lean) proves the split estimates and cost per probe over real logarithms. [Cut.lean](Cut.lean) proves the ordered cut and the bound on missing witnesses. [Adversary.lean](Adversary.lean) proves `BinaryDepth.depth` on the stated scales with the additional earlier-time inequality at every move. It imports [Adaptive.lean](../bit-semantic-depth/Adaptive.lean) at `26c4206ee9e6e3f2ef9e775d62817c18f2145c06` for the old row incidence, logging and size bounds. It uses a reserve of $`(12r+1)n`$ with $r$ batches remaining, implied by the displayed invariant. The inherited reply even permits the first XOR to be gated by a supplied Boolean mask of the later label. The binary simulation sets this mask identically true.
