# Private order and private matching in the same print

Use [these conventions](batch.md#observations). Here the predecessor holder speaks first and last. The successor holder decides from the two received messages and its full print. We need one family on which sending an order at the outset is unavailable and sending it in the middle leaves too little information about the matching.

## Inputs

Fix $`p,s\ge1`$. A letter has a datum $d$, a second vector $e$ and a guard $g$, each of $s$ bits, plus one reserved bit set to zero. Write $`d\circ\pi`$ for the vector with coordinate $r$ equal to $`d_{\pi(r)}`$.

* The predecessor holder chooses a permutation $`\pi`$ of $`[s]`$ and $p$ letters $`Y_k=(d_k,d_k\circ\pi,g_k,0)`$. The data and guards are arbitrary and independent. There are $`2^{2sp}`$ choices per permutation.
* The successor holder chooses a subset $`I\subseteq[p]`$ and puts its indices first in increasing order, followed by the complement in increasing order. Write this order as $`\sigma`$ and $`q=|I|`$. It has $q$ arbitrary letters $`X_j`$ in this order and appends $`p-q`$ copies of the reserved letter $`(0,0,0,1)`$. The successor holder supplies both vectors in each letter and need not know $`\pi`$.

Each comparison has two halves. Let $`X_j=(d,e,g,h)`$. The entry test and exit test are

```math
 E_j=[(g,h)=(g_{\sigma(j)},0)]\,[e=d\circ\pi],
 \qquad F_j=[X_j=Y_{\sigma(j)}].
```

An exit implies entry. The only mutual edges have consecutive times, with indicators in order

```math
                1,E_1,F_1,\ldots,E_p,F_p. \qquad (2)
```

Whenever two consecutive edges occur, they meet. The first vertex is the source. Set the first physical bit to one at positive even times and zero otherwise. If (2) is an initial run of ones followed by zeros, the sole other endpoint is the last head. At the first comparison $i$ with a false exit, its colour is **exactly** $`E_i`$. When all exits pass, the colour is zero. The [lower bound](lower.md) uses only initial runs. No value is imposed by that proof on any other cells.

## All mutual edges at locality two

Here are the rows, using the [public clock, rotations and literal slots](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/prints.md) and [two-bit test](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/pairs.md#realization-by-mutual-edges) with the following choices. A prime always denotes the head.

**Clock and patterns.** Put $`L=2p+1`$. A time $k$ has clock $`t_a=[a\le k]`$ for $`1\le a\le L`$. The successor writes one, then $`t_1`$, then $`t_{a-1}\land t_{a-2}`$. The predecessor shifts left and appends zero. Composing forces the tail to end in zero with no one after a zero, and each such tail gives the next clock. Add a bit $`r_H`$ per subset of positive times, recording membership. The empty pattern is zero. For the singleton $`\{a\}`$ the successor uses $`\neg t_1`$ at $a=1$, otherwise $`t_{a-1}\land\neg t_a`$. The predecessor uses $`t_{a+1}\land\neg t_{a+2}`$ with missing clock bits zero. For a larger set, separate its least time from the rest and OR the two patterns shifted down one for the successor and up one for the predecessor. Drop times beyond $L$, using $`\neg t_1`$ directly for a singleton shifted to zero. Each dependency is on a clock bit or a smaller pattern, so the patterns at **both** ends are forced even on a disconnected edge. Use the pattern of positive even times as colour.

**Order.** For each $`J\subseteq[p]`$, $`a\in\{0,1\}`$ and shift $`0\le l\lt L`$ reserve $`v_{J,a,l}`$. Let $`A=\{2j+a:\sigma(j)\in J\}`$ and $`\langle z\rangle=1+((z-1)\bmod L)`$. The successor copies $`r_H`$ with $`H=\{k:1\le k\lt L,\ \langle k+1+l\rangle\in A\}`$. The predecessor writes $`t_3\land v_{J,a,(l-1)\bmod L}`$. At times zero and one this bank vanishes. At every time $`k\ge2`$ it records $`[\langle k+l\rangle\in A]`$. On each edge the successor forces the head, the predecessor the tail. Only the successor needs the order. In particular $`v_{J,a,0}`$ lets a predecessor row select a pattern at the reordered times without exposing an order to the first speaker.

**Letters.** Put $`n=3s+1`$. Use both literals of each bit, writing $`\lambda(x)_{r,b}=[x_r=b]`$. Give each of the $`2n`$ literal positions two bits $`z,w`$ with rows

```math
 S:\quad (z',w')=(D\land w,\ A\land\neg z),\qquad
 P:\quad (z,w)=(B\land w',\ F\land\neg z').
```

These four mask names are local to this display. All unspecified mask times are zero.

* At tail times $`2j-1,2j`$ respectively the successor reads $`A=\lambda(X_j)`$ and $`D=\neg\lambda(X_j)`$ from public pattern names.
* At head time $`2j+1`$ the predecessor reads $`F=\lambda(Y_{\sigma(j)})`$ for **every** literal. At head time $`2j`$ it reads $`B=\neg\lambda(Y_{\sigma(j)})`$ only for guards and the reserved bit. Otherwise $B=0$. Use rotation-zero names with the indicated even or odd choice and the private subset of original positions. Empty subsets are allowed.

Substitution gives $`z=(A\land B)\land\neg z`$ and $`z'=(D\land F)\land\neg z'`$. A conflict eliminates the edge. Otherwise $`z=z'=0`$, $`w=F`$ and $`w'=A`$ uniquely. Both literals together detect either direction of disagreement. On entry these rows therefore check just the guard and reserved bit, writing the successor letter in the head. On exit they check the entire letter and place the predecessor letter in the tail.

**Matching.** For each $r$ add two bits $`u,v`$. Let $Q$ be the XOR of the positive literal bits $`w'`$ for positions $`e_r`$ and $`d_{\pi(r)}`$ in the head. Use

```math
 S:\quad(u',v')=(u\land\neg v,0),\qquad
 P:\quad(u,v)=(Q,u').
```

Now $`v=Q\land\neg v`$, forcing $Q=0$ and zero test bits at both ends. On entry this is precisely the matching constraint. On exit and at the initial head the two literal bits are both zero. Only the predecessor print depends on the permutation.

All rows have arity at most two. The first edge is forced with a zero tail and a different head, and $P(0)=0$ by the rows. Positive odd times have zero payload. If both halves exist they meet at the same even-time state because $`X_j=Y_{\sigma(j)}`$. No free coordinates remain in a mutual pair. This proves (2) on **all** input combinations and classifies every component. Add constant zero rows at both holders for any unused width.

## Cost and controls

The exact width before padding is

```math
     m_0=4(3s+1)+2s+L+2^L+2L2^p.
```

The masks, rotation patterns and tests require only private names with public arities and tables. For $`p=\lfloor(\log s)/6\rfloor`$ the overhead beyond $`14s`$ is $`o(s)`$. For each sufficiently large $m$, take $`s=\lfloor(m-\sqrt m)/14\rfloor`$ and pad. Generation is local. Name comparisons recover the first and last literal masks and the pair tests, and the even rotation-zero singleton patterns recover $`\sigma`$. The reserved bit reveals where padding starts. A central circuit can compare each letter and evaluate (2) with polynomially many gates, for instance $`O(N^4)`$ with separate name scans and multiplexers per test. On any agreement input the first break still gives a forced colour. A linear lower bound below concerns the crossing order with arbitrary local work.

**Countertests.** With $`s=2,p=1`$, let $Y$ be zero and choose $`X=(10,10,00,0)`$. The identity matching gives entry without exit and the transposition gives no entry. Neither needs a witness choice. For $p=2$ append a zero comparison with both halves present. The first case now has endpoints at times two, three and five, so it is mixed. Treating the first disagreement as sufficient without controlling the tail would have used a free answer. In the second case both extra endpoints are blue, but uniqueness is also lost.

If the order and active length were public before the first message, the predecessor holder could send every $`\lceil\sqrt p\rceil`$-th sampled predecessor letter. The successor can test exits by full equality, find the short interval containing the first failed exit on the unique domain and send back its letters and position. The predecessor evaluates both tests there and returns the bit. The cost is $`O(s\sqrt p+\log(p+1))`$. A leading disclosure by the successor also permits a sublinear schedule. These controls explain why the proof uses both the unknown order and the matching.
