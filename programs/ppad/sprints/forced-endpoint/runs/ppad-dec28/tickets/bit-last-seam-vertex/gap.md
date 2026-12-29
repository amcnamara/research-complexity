# A common continuation after five unread columns

Use the [collar construction](collar.md), including the single-positive promise, the deterministic adaptive reader, $`H=4a=2W`$, $`F=3a`$, $I$, $J$ and the profiles $`B,P_i,C_{ij}`$. This result lets the reader query arbitrarily near **both** exteriors.

* If some **specified** five consecutive columns $`X+1,\ldots,X+5`$ are unavailable, with $`W+1\le X\le F-2`$, the exact cost is $`H-1`$. All other positions are allowed.
* With no specified gap, fix any $`[L,U]\subseteq[W+1,F-2]`$ of integers. If at most $q$ probes are made in $`[L+1,U+5]`$ and
```math
5\cdot 2^q\le U-L+5,
```
  the same exact cost holds. This includes any prescribed five-column gap at $`q=0`$. The square brackets here specify column indices, at all heights.
* The proof below allows linearly many probes in that interval when few of the replies distinguish its two ends. Giving every probe in the interval a binary split is too costly in that case.

In each claim the restriction can hold just on the constructed transcript. Choosing a gap after seeing **arbitrary** answers would have the wrong quantifiers. An unrestricted reader might hit the evolving gap.

## Six horizontal steps

At column $X$ the word is in
```math
\mathcal A=\{B\}\cup\{C_{ij}:i\in I,\ j\in J\}.
```
Use $`M=C_{F,1}`$. This is the pointwise maximum over the family. Moving the positive switch later and the negative switch earlier can only raise the lift, and $`M\ge B`$. The spread at any height is at most six. All the words are one-Lipschitz with zero endpoints and absolute value at most $`a+2`$.

For $`d\ge0`$ the grid distance from $`(X,z)`$ to $`(X+d,y)`$ is
```math
D(d,z,y)=\max(d,z-y,d+y-z).
```
Each of the three terms increases by at most one on any step. Use as many down-right diagonals as possible for a descent, and straight steps for the rest. The distance sum through a point $d$ columns to the right is at least $`d+|z-z'|`$. Hence at $`d=6`$ for any $`h,k\in\mathcal A`$ and any $`z,z',y`$,

```math
h(z)-D(6,z,y)\le k(z')+D(6,z',y).
```

This is the `sandwich` calculation in [Gap.lean](Gap.lean). Therefore a single word $V$, independent even of $X$, is compatible with **all** possible starting words. Take

```math
V(y)=\max(-\min(y,H-y,a-4),\ \max_{0\le z\le H}(M(z)-D(6,z,y))).
```

This is one-Lipschitz, with endpoints zero and $`|V|\le a-4`$. The extra lower clamp also stays below every upper constraint. Indeed $`k(z')+D(6,z',y)\ge -a-2+6`$ and the zero endpoints give the bounds from the horizontal edges of the square. Conversely every distance term in the definition is at most $`a+2-6`$ and at most $`\min(y,H-y)`$.

For each individual $`h\in\mathcal A`$, fill the five intermediate columns by taking at each point the largest of the following lower bounds. Use the negative distance to the exterior, and every value in the two prescribed columns at $X$ and $`X+6`$ minus its distance to the point. Pairwise compatibility makes this equal to the required values on the two prescribed columns. The exterior constraint holds because $`H-X\ge a+2`$ and $`H-X-6\ge a-4`$. The result is one-Lipschitz. From $`X+6`$ to the right use $V$ clamped between $`\pm(H-x)`$. There is no full face in these strips. As in the [original argument](collar.md), use actual colours after adding two and reducing modulo three.

**Why the width arises.** The common lift at distance $`d\lt6`$ would have to be compatible with $`C_{F,1}`$ at height $`W+d`$ and $`C_{a+1,H-1}`$ at height $W$. The two values differ by $`d+6`$. Both points are at distance $d$ from the proposed common site at height $W$. This is impossible and is checked by `sharp` in [Gap.lean](Gap.lean). A full common column of colours would also have a unique lift from the bottom with unit steps. This obstruction is for the given family with every profile retained and a full common column.

## Choosing a gap during the replies

For a specified $X$ run the collar rule through $X$ and respond with the fixed continuation from $`X+6`$ onwards. At the end, connect the chosen profile to that continuation as above. The collar proof gives identical readings on two grids differing at a single seam site with their sole positive on opposite sides. Each grid uses $`O(HP)`$ bounded fan-in gates with $`P=\lceil\log_2(H+1)\rceil`$, and $`O(HP\log(HP+1))`$ printed bits. In addition to the earlier records, storing the six new columns by height costs at most that much. The ordinary seam test is the matching upper bound.

Now maintain a nonempty set of possible $X$ initially equal to all of $`[L,U]`$. Use the collar answers through $L$ and the common continuation from $`U+6`$. For a probe at $`x\in[L+1,U+5]`$, process its height as a seam query in the collar game. That tentative answer is valid for every $`X\ge x`$ because columns to the right of the seam through $X$ copy the answers of the seam. In the completed pair they may differ from the seam at the unread terminal site, which no such tentative query could have inspected. The fixed far answer is valid for every $`X\le x-6`$. Discard at most five candidate positions between these sets. Keep both sets if the two answers coincide. Otherwise use an answer retaining the larger set. Even when using the far answer, keep the tentative seam call in the internal game. It only restricts the eventual pair further, and there is at most one internal call per real probe.

Write $n$ for the current number of candidates. After a split at least $`\lceil(n-5)/2\rceil`$ survive. In particular $`n\ge2s+4`$ suffices to retain $s$ by `choose` in [Gap.lean](Gap.lean). After equal answers at least $`n-5`$ survive. Backwards from one required position, the worst order with $b$ unequal and $m$ equal replies uses the unequal ones first. It suffices that

```math
5\cdot 2^b(m+1)\le U-L+5 .
```

This bound works on every prefix and $`2^b(m+1)\le2^{b+m}`$. At the end use any retained position. This proves the adaptive statement.

Here is a way to bound $b$ by probe addresses. Inside the interval in question the far word is still $V$ without clipping. Away from

```math
[a-6,a+1]\cup[F-6,F+1]\cup[H-6,H]
```
the difference $`V-B`$ is divisible by three. To check this, the maximum in $V$ need only consider $`y\le z\le \min(H,y+6)`$ by the unit steps of $M$. Below the listed ranges one has $`V=B`$ in the lower band. Between the first and second ranges $`V=B+3`$, and between the second and third $`V=B-6`$. A tentative answer outside those ranges can differ from the reference only at the one committed positive height $i$. Therefore $b$ is at most the number of probes in the three listed ranges plus the largest number of probes at any **one** height of $I$ outside them, counting only columns in $`[L+1,U+5]`$. This upper bound can be substituted for $b$ with $`m=q-b`$ when $q$ counts probes in the interval, since $`2^b(q-b+1)`$ is nondecreasing for $`0\le b\le q`$.

## Checks

[Replay](gap.py) tests fixed gaps at both extremes and in the middle, bisection of candidate positions, a return before gap probes, and linear sequences of equal replies. The 18 transcripts at $`H=1152,2304`$ use $`H-2`$ calls each. They include 24,191 off-seam calls and 6,890 calls to the right of the chosen gap. Eight commit to returns. The 36 full scans inspect 238,878,720 triangle positions with multiplicity and check every answer. The construction, the lift extension and the online argument are hand proofs supported by the local Lean results.
