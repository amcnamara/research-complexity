# Trading the successor summary for a shorter reply

Use the [pair test](pairs.md) with a different choice of letters. This gives a two-sided tradeoff over a wide range of first-message budgets. The [larger leading constant](pairs.md#a-finite-bound-and-a-constant-in-printed-length) for total communication was obtained separately on uncoded letters.

Take $k$ a large power of two, $`n=32k`$, $`s=n`$, $`p=\lfloor(\log_2 n)/256\rfloor`$ and $`K=kp`$. The permitted letters are the images of $k$-bit inputs under one fixed linear map to $n$ bits. The sender therefore has $K$ independent private bits. The print has $`m=\Theta(n)`$ and $`N=\Theta(K)`$. These are synthetic instances. The linear map is part of the public family and can be chosen separately at each size. For arbitrary sufficiently large $m$ take the largest fitting $k$ and pad by zero coordinates.

Let $`b^*(a)`$ be the minimum worst reply width, allowing at most $a$ fixed first bits. For $`0\le a\le K`$ write $`z=(K-a)/p`$. The following bounds use unrestricted local computation on the lower side and polynomial physical size on the upper side.

```math
\begin{aligned}
 a+b^*(a)&\ge K-pn^{1/4},\\[0pt]
 b^*(a)&=O\!\left((1+z)\log_2(2+z)+\log_2(p+1)\right),\\[0pt]
 b^*(a)&=\Theta(z\log_2 n)=\Theta(K-a)\qquad (z\ge n^{1/4}).
\end{aligned}
```

In particular a reply of sublinear length in $K$ requires a first message of at least $`K-o(K)`$ bits. A single answer bit suffices at $`a=K`$. We leave the finer behaviour for small $z$ open.

## A nested code

For every dyadic length $h$ construct a binary linear map $`C_h`$ into $`32h`$ bits of relative distance at least $`1/4`$. Take repetition at length one and use the recursion

```math
   C_{2h}(x,y)=T_h x\oplus(C_h(y),C_h(y))
```

with a $`64h\times h`$ binary matrix $`T_h`$. If $x$ is zero, a nonzero $y$ gives the required weight. For each fixed nonzero $x$ and any fixed $y$, independent fair entries of $`T_h`$ make the result uniform. For length $`l=64h`$ the number of vectors of weight at most $`l/4`$ is at most $`3^{l/4}(4/3)^l`$ by binomial weighting. Dividing by $`2^l`$ gives at most $`2^{-l/8}`$ since $`3^{1/4}(2/3)\lt2^{-1/8}`$. Even summed over $`2^{2h}`$ pairs this is less than one. Fix good matrices at all levels. The proof and the protocol need only their existence, and the map and a linear left inverse require polynomial-size circuits.

A special feature of this elementary construction is that, given all but the last $h$ input bits for dyadic $h$, the codeword is a known vector XOR repetitions of $`C_h`$ of the unknown suffix. Thus there are at most $`32h`$ different unknown expressions, regardless of $k$.

## Reply upper bound

Let $`d=\lfloor a/p\rfloor`$. The first speaker sends the first $d$ raw bits of every letter after applying the left inverse locally. If $`d=k`$, the replier returns the answer. Otherwise take the least power of two $`h\ge k-d`$, so $`h\le 2(1+z)`$. Treat any known bits within that suffix as unknown for compression. The replier knows $i$ and the necessary input prefix of that letter.

Each equality at $i$ becomes a constraint of the form $`w_j\oplus w_l=c`$ on two of $`32h`$ bits of the residual codeword, with a known right side. This includes repeated occurrences, duplicate edges and self-pairs. Process the constraints in printed order. Keep an edge only if it joins distinct current components. For an edge inside a component, compare its right side to the XOR along the current forest path. On inconsistency mark the whole system impossible. Otherwise the new equation is implied. Thus the final forest and one inconsistency bit suffice for every residual assignment. Send them along with $i$ at a total of $`O(h\log(2h)+\log(p+1))`$ bits using fixed slots. The first speaker evaluates the residual code on its actual suffix and checks the retained equations.

This is genuinely adaptive. The transmitted right sides depend on the summary and the pair names. Label scans and prefix decoding take polynomial size. One explicit cost allowance is $`O(N^6)`$ binary gates in total. Use direct table lookup by name, fixed matrix products by XOR and a connectivity and parity table updated by scanning all ordered pairs on each merge, keeping a deterministic representative in each component. A merge adds the fixed XOR offset forced at its endpoints to all affected relative labels. A scan over the retained edges per output slot suffices. Even charging one extra quadratic factor for direct addressing respects this bound. All calculations are total on arbitrary bit strings with irrelevant choices set to defaults.

## Reply lower bound

For fixed $a$, a largest first class contains at least $`2^{K-a}`$ sequences. Use the [conditional next-letter argument](pairs.md#what-a-first-message-leaves-open). Its set $V$ has $`R=\log_2|V|\ge z`$. We need a linear lower bound on its shattering dimension despite very small relative alphabet size. This is the constant-distance case of the packing principle. Here is a direct proof with explicit constants.

For $`R\ge1`$ sample $`l=\lceil8R\rceil`$ independent coordinates uniformly with replacement. The expected number of colliding pairs is at most $`2^{2R}(3/4)^l\lt1`$. Fix a collision-free sample. Its shattering dimension is at most that of $V$, since a shattered subset cannot have repeated copies of a coordinate. If the dimension were at most $`R/16`$, binomial weighting in the same shattering inequality would give

```math
   2^R\le 128^{R/16}(1+1/128)^{9R}\lt2^R .
```

So the dimension exceeds $`R/16`$. For $`R\ge n^{1/4}`$ take $`h=\lfloor R/(64\cdot 2^p)\rfloor`$ anchors per large history group in (3) of [the pair argument](pairs.md). This leaves at least $`R/32`$ test positions and

```math
  \log_2 h\ \ge\ (1/4-1/256)\log_2 n-7 .
```

For all sufficiently large $n$ the reply costs at least $`R\log_2 n/160`$, which exceeds $`pR`$. This proves the stated tradeoff at $`z\ge n^{1/4}`$. For smaller $z$, $`a\gt K-pn^{1/4}`$ already. For the first inequality one can even allow classes of different message lengths by applying the same calculation with $`z=(\log_2|C|)/p`$ to each class and summing its transcript requirement.
