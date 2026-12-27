# One length can represent a whole interval of source parameters

Keep the [forward and host conventions](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md#quantifiers) and [common oracle charges](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/oracles.md#model-and-implications-used). Set

```math
 L(t)=\lceil\log_2(t+2)\rceil,\qquad
 w(t)=\max(1,\lfloor L(t)^3/8\rfloor),\qquad N(t)=2tw(t).
```

A stream for $D$ at positive parameter $t$ has length $N(t)$ and consists of $t$ blocks. Each block interleaves the old and new rows of width $w(t)$, old bit first. Each new row is the next old row when there is a next block. Thus there are $`2^{(t+1)w(t)}`$ admissible words. Both tests reject untyped lengths. In $Y[h]$ at parameter $T$ only column $`i\bmod w(T)`$ of block $i$ may change, and only for $`0\le i\lt h(T)`$. The fixed integer cap $`0\le h(T)\le T`$ is computable in polynomial time and logarithmic work from unary $T$. It can decrease arbitrarily. The external guard covers the entire word, including any unread suffix.

## How far must one look?

Put $`H(X)=\max_{1\le T\le X}h(T)`$ with empty maximum zero. The criterion is

```math
 \exists\delta\gt0\quad H(X)=\Omega(X^\delta). \qquad (1)
```

For a particular $T$ write $W=w(T)$. Say $T$ can carry $t$ when

```math
 1\le t,\qquad (t+2)^8\le T,\qquad tW\le h(T). \qquad (2)
```

Let $B(T)$ be the largest such $t$ or zero, $`R(X)=\max_{1\le T\le X}B(T)`$ and $F(t)$ the **first** $T$ satisfying (2) when it exists. Use $R(0)=0$. The following are equivalent.

1. Condition (1).
2. For some integer $d$ and all sufficiently large $x$, some $`T\le x^d`$ has $`h(T)\ge x`$. Necessarily $`T\ge x`$.
3. All $F(t)$ exist and $`F(t)\le(t+2)^e`$ for a fixed positive integer $e$.

For the first implication take $`X=x^d`$ with $`d\delta\gt1`$. For the second use $`x=(t+2)^{16}`$. Then $`L(T)\le(16d+1)L(t)`$, so $`tw(T)\le x`$ for all large $t$. Every smaller $t$ fits at the same $T$ as a sufficiently large parameter, and a fixed increase in $e$ covers the finite exceptions. For the last implication put $`t=\lfloor X^{1/e}\rfloor-2`$ at large $X$. Then $`H(X)\ge h(F(t))\ge t`$. Equivalently there is a fixed positive power of $T$ reached by $h(T)$ somewhere in every sufficiently large interval $`[x,x^d]`$ for a fixed $d$. In one direction use $`x\ge T^{1/d}`$, in the other replace the left endpoint by a sufficiently high fixed power of $x$.

Eligibility at any one $T$ is an initial interval of positive $t$. Consequently

```math
 F(t)\le X\ \iff\ t\le R(X).
```

In particular $F$ is nondecreasing and may have long constant stretches. The encoder searches upward for $F(t)$ using just the fixed cap algorithm and (2). Under (1) this takes polynomial time in $t+1$ even without a supplied exponent. The decoder at $T$ only tests (2). It never needs to compute the next large value or verify a global growth hypothesis. All its searches range through $T$ at most. Unary inputs to the cap subroutine can be simulated by position counters. The clocks for the decoder use the fixed algorithm for the cap with its polynomial and space bounds. No claim of extracting them from arbitrary unclocked programs is needed.

## An exact tag inside the row

At any eligible $T$ reserve the first $L(T)$ columns for the ordinary binary representation of $t$ padded on the left to exactly $L(T)$ bits. Follow it by the $w(t)$ data columns, and make every remaining column zero. There is space. Since $`L(T)\ge4L(t)\ge8`$ we have $`W-L(T)\ge L(T)^3/16\ge w(t)`$. These margins are convenient, with no optimality claimed for the exponent eight.

A sweep is $W$ successive blocks starting at a multiple of $W$. Use the first $t$ sweeps, each to change one source row to the next. In each block set the designated column to its value in the next row. Keep all remaining blocks constant. This is allowed by (2). The forward decoder reads the first old tag before any source data are needed. Require the same tag throughout, zero spare columns, and equality in every pair beyond the $t$ sweeps. Reject invalid lengths, zero or oversized parameters and any violation of (2).

In a sweep, take the old and new bit at the designated column of each data block, in order. No earlier change within the sweep can affect that column and there is no later change to it. These pairs give exactly the initial and final data rows interleaved. The guard supplies agreement across successive sweeps. Conversely these endpoint pairs fix the entire sweep. This is the [endpoint calculation](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/pages.md#encoding-a-changing-row-by-adjacent-scans) with a frozen tag. Thus at one length exactly

```math
 \sum_{t=1}^{B(T)} 2^{(t+1)w(t)}
```

words survive the guard and format checks. Each decodes uniquely. Words for different $t$ are disjoint. The sum fits the $`2^{W+h(T)}`$ legal update logs by the explicit injection, without separate competitors, descriptions or advice for different tags.

The simulated tester gets the binary length $N(t)$ and both virtual markers. Buffer the exposed pair, retain symbols through stays, clip the right marker and finish any remaining marker steps. Delay the start until the header has been read. A saved accepting halt takes effect only after validation through the last physical bit. Check the virtual polynomial clock, initial halt, visits to the origins and final moves on every tape with the **original** coefficients. The actual simulation uses a polynomial clock in $N(T)+2$ and squared-logarithmic visited work per tape. Arithmetic for the header, inverse lengths, columns and blocks uses logarithmic counters. Reject excessive fields before using them as loop bounds. A virtual pending query is stored in charged work, copied bit by bit for the real call and cleared on reply, retaining its visited extent. The binary length track and any pending query heads can be simulated with the same charges. Fixed larger effective constants suffice, independent of $t,T$ and of the oracle.

## Clean horizons

Write $C(t)$ for absence of any error of the source through $N(t)$ and $C'(X)$ for the compiled test through $N(X)$. Set $N(0)=0$. Untyped words never support an error. The full decoding and encoding just proved give

```math
 C'(X)\ \iff\ C(R(X)).
```

A source first failing at parameter $v$ induces first failure at $F(v)$ under (1). If $`F(v-1)=F(v)`$ for $`v\ge2`$, querying the image of $v-1$ already sees the failure. This can happen even when **every** supplied input of parameter $v-1$ is good. For a general unary horizon use the largest parameter whose typed length fits, or zero. A positive answer at $F(t)$ always implies $C(t)$. The [recognition argument](answers.md) handles the opposite polarity without assuming an exact correspondence of all prefixes.
