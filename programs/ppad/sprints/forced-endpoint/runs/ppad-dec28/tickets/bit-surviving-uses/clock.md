# Colour changes at positions that actually move

The [general upper bound](face.md) applies even if a linear number of positions **change on the source path** well after the first logarithmically many steps and well before the last ones. Here is a shared family on which changing a single name at any of linearly many such positions changes the colour. Both endpoint colours have a unique answer. Even the [refined deletion](face.md#restrict-the-tables-as-well-as-the-names) leaves a linear number of positions on either side. The construction does not need dormant gates to sustain the count.

## A clock without a hidden triangle

Take $k$ a power of two at least eight, $L=2k+1$ and $`r_i=2i(L+1-i)`$ for $`0\le i\le L+1`$. Use **only the clock rows** of [bit-binary-uses](../bit-binary-uses/maps.md#clock-with-spare-occurrences) at `cf15e77f64cc51babab082a306d1ecd6664875d9`. There are

```math
C=\sum_{i=1}^L r_i=L(L+1)(L+2)/3
```

clock coordinates $`c_{i,j}`$, $`1\le j\le r_i`$. The first coordinate is $`c_{k+2,1}`$. The additional positions specified below are zero outputs in both maps. The first level has successor one, the last level predecessor zero.

For link $i$ from level $i$ to $i+1$, put $`p=\min(r_i,r_{i+1})`$. Use a cycle on $1,\ldots,p$ with successor $\pi$. For $`1\le j\le p`$ the successor output at $`c_{i+1,j}`$ copies $`c_{i,j}`$, and the predecessor output at $`c_{i,j}`$ copies $`c_{i+1,\pi(j)}`$. When one side has $e$ extra positions, each extra output at index $p+j$ on that side copies index $p-e+j$ of the other side in the same direction as the core outputs on its side. For $`i\ge2`$ change the first successor copy on link $i$ to the AND of its usual argument and a spare level $i-1$ argument.

For clarity on the use count, $`r_{i-1}+r_{i+1}=2r_i-4`$. Write $a,b$ for the two neighbouring widths, sorted. If both fit within $`r_i`$, each coordinate supplies at most one read to each side. If $`b\gt r_i`$, the double reads toward $b$ use the last $`b-r_i=r_i-a-4`$ positions, disjoint from the first $a$ used toward $a$. Thus the copies alone respect the joint cap with four spare uses per level. Use the first available slot for each AND request. Each level supplies at most one. There are $`2C-3L-2`$ named arguments altogether, including the $L-2$ AND requests.

Let $s$ be the smallest power of two at least $C$. Use $m=4s-1$ positions. Assign every clock coordinate except the first to a distinct physical name $2s+b$ for an offset $`0\le b\lt 2s`$ of even Hamming weight. Fix the assignment publicly. There are $s$ available offsets. In particular every odd-weight offset names a forced zero. All tables are public with sorted arguments.

## Which single changes are allowed

For any link with $`k/2\le i\le k`$ choose any $`2\le j\le r_i`$. This is a core position because the widths increase up to the two central levels. In the single copy record $`S_{c_{i+1,j}}`$ change just one of the $`q=\log_2(2s)`$ low digits of the original name. The new argument is at an odd offset. It was unused, so every named-use count stays within two. The arity and table do not change. One input has at most one changed digit in total.

On a mutual pair, write $X_j$ for its level $i$ tail bits and $Y_j$ for its level $i+1$ head bits in the core of any link. Then

```math
Y_j\le X_j=Y_{\pi(j)}.
```

This includes the AND and also the changed copy, whose new input vanishes on any edge. Chaining round the cycle forces all these bits equal. The extra positions are forced by their copies. Thus the intact link permits one only if the preceding tail level is one, except on the first link. On a changed link the entire common value is zero. In particular the original equality at the changed record also holds, so there are no new edges on inconsistent words.

Let $v_t$ be the word equal to one precisely on levels at most $t$. The preceding calculation forces the tail to be a prefix with its last level zero and the head to be the next prefix. Conversely every such consecutive pair satisfies every intact equation. At a changed link $i$ it satisfies that extra requirement exactly when $t\lt i$. The entire edge set is therefore

```math
v_t\longrightarrow v_{t+1}\quad(0\le t\lt T),\qquad
T=L\ \text{intact},\qquad T=i\ \text{changed}.
```

The source obeys $P(0)=0$, the first edge is present, the intact sink is red and every changed sink is blue. All other vertices are isolated. The [cycle lemma](Cut.lean) checks the weak inequalities even when the AND and changed copy are both present.

## Survivors, distribution and observations

There are $`n=\sum_{i=k/2}^{k}(r_i-1)=\Theta(k^3)=\Theta(m)`$ different possible changed records. On the intact path every selected input **and output** moves within the segment remaining after $d$ steps trimmed from each end, for any $`d\le k/8`$. Consequently all survive $d$ rounds by the [trimmed path lemma](face.md#restrict-the-tables-as-well-as-the-names). On every changed path, at least the positions on levels $k/4$ through $3k/8$ move in that interval, again $`\Theta(m)`$ positions since $`T\ge k/2`$. A changed output need no longer move after the cut. The original deletion retains at least the refined sets. This covers $`d=\Theta(\log m)`$ with any fixed constant, for sufficiently large widths.

Put probability $1/2$ on the intact description and otherwise choose uniformly from the $nq$ edits. On the intact branch of a deterministic tree, each printed probe touches at most one edit. A map-bit probe touches at most $q$ because the edit is invisible outside one output, even on arbitrary words. Every untouched edit gives the very same transcript by induction. Hence average error at depth $t$ is at least

```math
\frac12\max\{0,1-t/(nq)\}\quad\text{in print},\qquad
\frac12\max\{0,1-t/n\}\quad\text{by map bits}.
```

These estimates include the case of a wrong intact answer. They survive any mixture of deterministic trees since the input distribution is fixed in advance. Reading the whole print suffices. Alternatively set all clock positions to one and all others to zero. Every eligible copy returns one except exactly the changed record if present. This identifies the entire sink for $n$ map-bit probes or one whole observation. The latter is necessary because the public data are the same. The bounds for **both** tasks are therefore $`\Theta(m\log m)`$ printed bits, $`\Theta(m)`$ map bits and exactly one whole observation at success $2/3$.

Pad by unused zero outputs after the largest fitting scale for all larger widths. Doubling $k$ multiplies $C$ by a bounded factor, and $`C\le s\lt2C`$, so the counts and all lower bounds keep their orders. The initial width chosen for the aligned block is public. The cost of the print includes any extra high digits after padding.
