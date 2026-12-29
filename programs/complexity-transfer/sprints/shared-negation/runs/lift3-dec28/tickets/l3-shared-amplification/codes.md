# Sharing long vectors across different projections

**WINDOW · circuit · candidate.** The [arbitrary-nullity image construction](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md) stores the image itself for each short label in each trial. The idea here is to keep different pieces of each long vector at different projections. These pieces describe **different solutions** until a query translates the requested vector to each projection separately. This note proves the two tools for that translation. The probability calculations are for a fixed input, prior to choosing one circuit for all inputs.

## Parameters

Let $A$ be a fixed binary matrix with $n$ columns and $O(n)$ rows. Fix a vector $v$ of the column height. Let $X$ be the set of enabled columns, $`W_i=\mathrm{span}\{A_j:j\in X,\ j\le i\}`$ and $`\rho_i=\dim W_i`$. Use $`16\le g\le\log_2 n`$ consecutive weights. All estimates are uniform for sufficiently large $n$. Set
```math
\begin{aligned}
 u&=\lceil\log_2(n+2)\rceil,\qquad b=\lceil\sqrt u\rceil,\qquad
 h=\left\lfloor\log_b(n^{1/4})\right\rfloor,\\[0pt]
 s&=b^h,\qquad p=(16b)^h,\qquad
 \Lambda=8s,\qquad N=4s\left\lceil(n+\Lambda+1)/(4s)\right\rceil .
\end{aligned}
```
Then $`n^{1/4}/b\lt s\le n^{1/4}`$, $`p/s=16^h=2^{O(u/\log_2 u)}`$ and $`N=O(n)`$. Here $s$ measures surplus dimension, not the supplier size. One outer trial has a common ordered sequence of $N$ binary linear forms $C$ on the column space's ambient space. There are $p$ different ways to refine that sequence, called versions. One version stores a short boundary of $CY$ and just **one encoded bit per group of** $s$ coordinates of $CY$. A good outer trial may have as many as $`s-1`$ entirely defective versions.

## A positive decoder with missing flags

Use the two possible values of a bit as separate positive flags. Exact flags assert precisely its value. A subrecord of the exact flags can also have neither flag. At faulty positions both flags, no flags or either value are allowed.

Fix a binary linear code from $b$ bits to $`16b`$ bits with minimum distance at least $`2b`$. Such a code exists. For a uniform binary matrix the image of each prescribed nonzero input is uniform, and the union bound on a word of weight below $`2b`$ is at most
```math
 2^b\,2^{-16b}\sum_{j=0}^{2b}\binom{16b}{j}
 \le 2^{b-16b}(8e)^{2b}\lt1 .
```
Use any such fixed code. To assert a particular decoded bit value, OR over all messages with that bit value the test that at least $`15b+1`$ of their encoded positions have the matching flag. A direct positive threshold table and the ORs take $`2^{O(b)}`$ binary gates even for all decoded flags.

Suppose at most $`b-1`$ input pairs are faulty. On the rest assume only subrecords of the correct flags. Any wrong message misses at least $`2b-(b-1)=b+1`$ matches. Thus each output is a subrecord of the true value. If the nonfaulty inputs are exact, the correct message has at least $`15b+1`$ matches and all output flags are exact. In particular silence of any number of nonfaulty inputs cannot manufacture a wrong bit.

Encode an array of $`b^h`$ bits along each axis of an $h$-dimensional box of side $b$, using this same linear code. There are $p$ encoded bits. Decode along the axes in reverse. With fewer than $`b^h`$ faulty positions, after the first decoded axis fewer than $`b^{h-1}`$ lines can have $b$ or more faults. For each fixed output coordinate on that axis the remaining box has faults only at these lines. By induction each final decoded flag satisfies the same upper guarantee, and the exact guarantee under the stronger premise. This is the product distance calculation for the stated decoder, without a promise that all nonfaulty flags are present. The full cost is at most $`hp\,2^{O(b)}`$ gates. Every encoded bit is a fixed linear form.

Partition the $N$ positions into groups of $s$ consecutively. Apply this encoder to each group separately. Version $j$ stores encoded position $j$ of each group. If, for one requested vector $Y$ and one group, all but fewer than $s$ versions reply with subrecords of **their own encoded positions of that same vector**, the decoder returns safe flags for every coordinate of the group. It returns exact flags if the nonfaulty replies are exact. This last common-vector requirement is essential.

## One common sequence with surplus dimension

Draw $C$ with independent uniform binary entries. Require, simultaneously for every prefix, that

1. The first $`\max(0,\rho_i-s)`$ forms map $`W_i`$ onto all their coordinates.
2. The first $`\rho_i+s`$ forms are injective on $`W_i+\mathrm{span}\{v,A_{i+1}\}`$, omitting the nonexistent incoming column at the end.

Call this a good sequence. Failure on one prefix costs at most $`2^{-s}+2^{2-s}`$ by union over nonzero output functionals in the first case and nonzero input vectors in the second. Thus failure costs at most $`5(n+1)2^{-s}`$. In particular this is a slack condition. There can be a large rank deficit at the exact rank. For the rest of the proof condition on such a sequence for the fixed input.

## Nested projections that move only a short boundary

For each version independently draw an invertible change of row coordinates $`P_j`$ in two stages.

1. On consecutive blocks of $`4s`$ rows use independent uniform invertible matrices.
2. On blocks with endpoints $`0,2s,6s,10s,\ldots,N-2s,N`$ use new independent uniform invertible matrices. Thus the first and last blocks have length $`2s`$.

Each matrix $`P_j`$ and its inverse have bandwidth at most $\Lambda$, since each stage and its inverse have bandwidth below $`4s`$. For rank index $r$ use the first $r$ rows of $`P_j C`$. These are nested at every step, including across block ends. Two consequences for base row data $D$ are
```math
 (P_jD)_{[r]}=0\quad\Longrightarrow\quad D_{[\max(0,r-\Lambda)]}=0,
 \qquad
 D_{[r+\Lambda]}=0\quad\Longrightarrow\quad (P_jD)_{[r]}=0 .
```
Here $`[t]`$ means the first $t$ coordinates. In particular two projections can disagree about the vanishing test only within a moving boundary of $`2\Lambda`$ coordinates.

### Rank loss in one block

Suppose a subspace has ranks $l,U$ at the left and right ends of a block of length $L$, meaning the ranks on all coordinates up to each cut. At offset $x$ in the block, the best possible rank is $`\min(l+x,U)`$. A uniform invertible mixing of that block attains this up to loss at most $a$ except with probability at most $`16\cdot 2^{-a^2}`$ for each integer $`a\ge1`$. Indeed the block values on the kernel of the earlier projection form a subspace of dimension $`U-l`$. Before conditioning on invertibility, the extra rank is that of a uniform $`x\times(U-l)`$ rectangle. For a rectangle with smaller side $z$, bound loss greater than $a$ by union over $a$-spaces in the smaller kernel, transposing if needed. There are at most $`4\cdot 2^{a(z-a)}`$ such spaces and each costs at most $`2^{-az}`$. If $`a\gt z`$ loss is impossible. Conditioning on the full block being invertible costs a factor at most four. Both factors four follow from counting ordered bases and $`\prod_{k=1}^{L}(1-2^{-k})\ge1/4`$, separating the first factor and using the sum bound on the tail.

### Why two stages suffice

Put $`a_0=\lceil\sqrt{48u}\rceil`$, $`f=2a_0`$. Fix $W_i$ and write $\rho$ for its dimension. At every cut $t$ the initial rank is at least $`\min(t,\rho-s)`$ and equals $\rho$ at $`t\ge \rho+s`$. At the midpoint $`t=d+2s`$ of a first-stage block $`(d,d+4s]`$, its endpoint ranks therefore satisfy
```math
                l+2s\ge\min(t,\rho),\qquad U\ge\min(t,\rho).
```
For the second inequality, either the right end is at least $`\rho+s`$, or $`t\lt\rho-s`$ and the rank bound suffices. The first follows from $`l\ge\min(d,\rho-s)`$. Hence after the first stage all the interior **endpoints of the second stage** have rank at least $`\min(t,\rho)-a_0`$ except for the stated tails. The two exterior endpoints are exact. For any second-stage block and offset $x$ its attainable rank is now at least $`\min(t,\rho)-a_0`$ at the new cut $t$. Apply the block bound again. With probability at least $`1-32(n+1)(N+1)2^{-a_0^2}`$ the version satisfies
```math
     \mathrm{rank}\big((P_j C)_{[r]}\vert_{W_i}\big)
                    \ge\min(r,\rho_i)-f
```
for every $i$ and $`0\le r\le n`$. No separation among masks or independence across prefixes is needed. A single partition into disjoint blocks would leave its boundary ranks completely unchanged.
