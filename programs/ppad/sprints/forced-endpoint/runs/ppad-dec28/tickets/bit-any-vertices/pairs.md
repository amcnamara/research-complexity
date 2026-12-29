# Arbitrary vertex reads and paired signed faces

Keep the square and exact threshold of [the seam problem at 9c794f62e](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md#observations-and-quantifiers). Allow a read of **any vertex** at the price of one seam read. Put

```math
f=2n-1-t,\qquad U=\max(0,H-1-r),\qquad B=\min(f,\lceil 2U/3\rceil).
```

Let $d$ be the minimum worst-case residual degree. The following comparison holds even on a family with small label circuits.

```math
\boxed{\min\left\{\max(0,\lfloor f/2\rfloor-1),\ \lceil U/2\rceil\right\}
\ \le\ d\ \le\ B.}
```

In particular $`B/5\le d\le B`$ for **every** $`f\ge4`$. This includes fixed $`U=1`$, where the answer is exactly one. It gives the same order throughout the transition from $`\Theta(f)`$ to $`\Theta(U)`$ to zero. The lower bound here alone says nothing for $`1\le f\le3`$. It sacrifices up to one pair to handle the sign of the remaining switches.

## Model and upper bound

The vertices are the integer points of $`[0,H]^2`$ with $`H=9L`$, $`8\mid L`$, $`L\ge128n`$, $`n\ge1`$ and $`W=H/2`$. The diagonal in each unit square goes from upper left to lower right. On the exterior the colour is two except at $`x=0`$, where it is one through height three and zero above. A full triangle uses the three colours $`0,1,2`$. Its sign is positive for this cyclic order counterclockwise and negative for the reverse. Each triangle belongs to the half containing its interior, with the seam at $`x=W`$. At most $n$ triangles are positive. The task requires $`[D\gt0]`$, with $`D=R_+-R_-`$ the right signed count, even in the presence of cancellation.

Before the reads supply any $t$ distinct full faces with their signs, $`0\le t\le 2n-1`$. Take the worst legal list. A deterministic reader may choose addresses using the list, parameters and all previous answers. It pays for every label, including preprocessing, with total budget $`r\ge0`$. At each resulting transcript it may choose any real polynomial in the remaining Boolean face indicators, two per address, one per sign. The cost is maximum multilinear degree for exact correctness. Computation between reads, polynomial support and real coefficients are free. There is no access to the encoding of the input circuit. A size bound below describes how succinct the hard instances can be.

Cyclic increments on oriented edges take values in $`\{-1,0,1\}`$ congruent to the colour difference modulo three. The three increments around a counterclockwise triangle sum to three times the sign, using zero for a nonfull face. Interior edges cancel and the exterior contributes three. Thus there is one more positive than negative. After the list, the remaining positive and negative caps sum to $f$, giving an interval of width $f$ for $D$. On the right the exterior contributes zero, so $D$ is minus the upward seam sum divided by three. Reading consecutive interior seam sites from the bottom leaves $`U+1`$ steps of known total residue. Their possible sums lie between $`-(U+1)`$ and $`U+1`$ in one class modulo three, giving width at most $`\lfloor 2(U+1)/3\rfloor=\lceil 2U/3\rceil`$ in winding units. Intersect the intervals and interpolate the bit on those integers. Substitution of the affine right sum gives degree at most $B$.

## A fixed exterior with local switches

Start with all interior labels two. This leaves one positive at the lower left triangle of the cell $`(0,3)`$, with colours $`1,2,0`$. For $`i=0,\ldots,\lfloor t/2\rfloor-1`$, put colours zero and one on column three at heights $`7+3i`$ and $`8+3i`$ respectively. Each middle edge against the neighbouring blank columns gives a positive and a negative in the left half. These are the only additional full faces there. Supply any fixed $t$ from these $`1+2\lfloor t/2\rfloor`$ faces. All these addresses and signs, even those withheld, may be known in advance. There is room for exactly

```math
m=n-1-\lfloor t/2\rfloor=\lfloor f/2\rfloor
```

further pairs under the cap. The right sum is zero.

On the three columns $`W-1,W,W+1`$ put the periodic word $`2,0,0,2`$ starting at height zero. This respects the top and bottom. Outside the fixed faces only two colours occur. Partition heights below $H$ into blocks $`(e,e+1)`$ for even $e$. In any block we may set **one** interior vertex of the seam to colour one. The sign $`s_e`$ is $`+1`$ for $`e\equiv0\bmod4`$ and $`-1`$ otherwise. A switched block adds just one face on each side, of signs $`-s_e`$ on the left and $`s_e`$ on the right.

To verify this, let $a,b$ be the two background colours on an upward edge and $p,q$ the seam colours. The four counterclockwise triples in the adjacent strips, in left lower, left upper, right lower, right upper order, are

```math
(a,p,b),\qquad(q,b,p),\qquad(p,a,q),\qquad(b,q,a).
```

For $`a=b`$ none is full, even if both ends are switched. Such an edge separates consecutive blocks, including the final edge up to $H$. Within a block the two lower triangles are the signed pair for a switch at the bottom and the two upper triangles for a switch at the top. [Pairs.lean](Pairs.lean) checks both orientations and all flat edges. Boundary rows are never switched.

## One transcript, including the biased case

Suppose $`m\ge 2`$ and $`U\ge1`$. Call a site positive if its block has positive right sign. Reply everywhere with the background except on the **first** read that would exhaust all interior positive seam sites. There reply one, fixing a switch. Remember that answer on repetitions. This rule includes off-seam reads of the same heights, which reveal only the background.

There are at least $U$ untouched interior seam sites at the end. At least $`\lceil U/2\rceil`$ distinct blocks contain one. Set $`b=\min(m-1,\lceil U/2\rceil)`$.

* If any positive site remains, no switch was fixed. Select $b$ available blocks including one positive.
* Otherwise the fixed switch contributes one to $D$ and every available block is negative. Its block is different from every selected one. Select any $b$ available blocks.

Choose one unread site per selected block. Make its switch an independent bit. No possible setting changes the transcript. This reasoning also covers early termination, requests on fixed witnesses and any address choices based on those witnesses. The number of switched blocks is at most $`1+b\le m`$.

Let $a$ indicate the fixed switch and let $h$ count selected negative blocks. Complement the negative bits so each of the resulting $b$ votes increases the right count by one. Then $`D=a-h+\sum v_i`$. The target is a threshold at $`h+1-a`$, which lies between one and $b$ by the two cases. Every face indicator is constant or a literal of just one vote. This remains true when switches in adjacent blocks touch across a flat edge. In particular a leaf cannot substitute an indicator that already encodes the threshold.

The full coefficient of a threshold at $`1\le j\le b`$ is $`(-1)^{b-j}\binom{b-1}{j-1}`$ by alternating binomial summation. See [the earlier checked coefficient](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/Signed.lean). Literal substitution cannot raise degree. Thus the leaf needs degree at least $b$. For $`f\ge4`$, $`5(\lfloor f/2\rfloor-1)\ge f`$, giving the factor-five assertion. The exact optimum at $`U=0`$ or $`f=0`$ is zero.

## Representation

For $`p=\lceil\log_2(H+1)\rceil`$ store the selected switch heights of a completed input, at most $m$ words. Test equality, the three columns, the two low height bits and the fixed exterior. Even listing all left pulses gives $`O(np)`$ bounded fan-in gates including constants, or $`O(np\log(np+1))`$ printed bits including wire names. The dimensions and list take $`O((t+1)p)`$ more bits. Unused entries can be padded. This bound has no dependence on transcript length. For $`L=\Theta(n^2)`$ it gives $`O(n\log(n+1))`$ gates. For $`L=4\cdot 2^k`$, $`n=\lfloor k/2\rfloor`$ it gives $`O(k^2)`$ gates. Even exponentially many reads are covered. The printout of these particular switches would itself disclose them.

[Reproducible grid tests](pairs.py) · [Local formal checks](Pairs.lean)
