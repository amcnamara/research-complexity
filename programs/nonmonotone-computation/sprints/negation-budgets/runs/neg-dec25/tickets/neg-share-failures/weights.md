# A matching success rate using only conjunctions

There is a finite input-independent law of circuits attempting one-hot selection on all tournaments using $`O(n^4)`$ total gates per draw and **zero ORs and zero nonliteral NOTs** in every cone. Every asserted label is valid. With probability $`\Omega(1/\log\log n)`$ exactly one label is asserted on each fixed input. Together with [the upper bound (8)](result.md), this determines the order of the optimal worst-input success at logarithmic cone cost.

## Loss counts without counting gates

Write $`N_v`$ for the set of vertices beating $v$, and $`d_v=|N_v|`$. To probe $v$, draw a uniform permutation of all labels, use $v$ as the stopping point, and require $v$ to beat every label preceding it. This is a fixed conjunction of at most $`n-1`$ literals on each draw. On a given tournament the probe passes with probability $`1/(d_v+1)`$ since $v$ must precede all members of $`N_v`$.

Take all bare winner tests. For every oriented triangle label, choose uniformly one of its three rotations $`u\to v\to w\to u`$. Require the cycle itself and **three fresh probes**, two of $v$ and one of $u$. All probe permutations and choices of rotation are independent across and within labels. In a fixed DAG all choices are hardwired. A contradiction merely makes a flag zero. The permutations are never conditioned on the tournament. In particular different probes can be independent even at the same vertex.

Let $`\mu`$ be the expected number of asserted flags before thinning, on the fixed input. For $`u\in N_v`$ define

```math
c(v,u)=\#\{w:v\to w\to u\},\qquad
S_v=\sum_{u\in N_v}\frac{c(v,u)}{d_u+1}.
```

By summing over the three rotations, if $b$ denotes the number of winners then

```math
\mu=b+\frac13\sum_v\frac{S_v}{(d_v+1)^2},\qquad
\frac1{216}\le\mu\le 1+\frac23 H_n. \qquad (10)
```

For the upper bound $`b\le1`$ and $`S_v\le d_v`$. Index vertices in order of increasing losses, breaking ties arbitrarily, and write $`d_i`$ for the loss count at position $i$. Among the first $i$ vertices the number of internal losses is $`\binom i2`$. Hence $`d_i\ge(i-1)/2`$ and $`\sum_i 1/(d_i+1)\le2H_n`$.

For the lower bound assume there is no winner, so every loss count is positive. For the vertex $v$ at position $i$, write $`d=d_i`$. For $`u\in N_v`$ let $`e_u`$ count its losses within $`N_v`$. Then

```math
c(v,u)=d_u-e_u,\qquad \sum_{u\in N_v}e_u=\binom d2.
```

Indeed $u$ beats $v$, and every loss of $u$ to a vertex outside $`N_v`$ comes from some $w$ beaten by $v$. All but at most $`i-1`$ of the $u$ have $`d_u\ge d`$. Keep just these terms and bound the subtracted sum by using all $d$ vertices. This gives

```math
S_v\ge d-(i-1)-\frac{\binom d2+d}{d+1}
=\frac d2-(i-1). \qquad (11)
```

Let $j$ be the first position with $`d_j\le4j`$, which exists since $`d_n\le n-1`$. If $`j=1`$, (11) gives $`S_v\ge d/2`$ at the first position, so $`S_v/(d+1)^2\ge1/20`$ there. Otherwise for each $`i\lt j`$, $`4i\lt d_i\le4j`$. Then (11) gives $`S_v\ge d_i/4`$, whence

```math
\sum_{i\lt j}\frac{S_{v_i}}{(d_i+1)^2}
\ge\frac{j-1}{8(4j+1)}\ge\frac1{72}.
```

Here $`v_i`$ is the vertex at position $i$. This proves (10) after the factor of three. Thus a board with a rare top cycle, one with a high-loss vertex on every cycle, and a typical dense tournament are all covered by the same law.

## A shared thinning rate

Put $`B=\lceil\log_2(4(1+2H_n/3))\rceil`$. Choose a single uniform integer $a$ from $1$ through $B$. Independently keep each flag with probability $`2^{-a}`$ given $a$. Set every discarded flag to zero. All the other choices are as above. This is still a finite input-independent law.

On any given board there is an $a$ in range giving expected count $`\lambda=2^{-a}\mu`$ between $`1/432`$ and $`1/2`$. Take $`a=1`$ if $`\mu\le1`$ and otherwise $`\lceil\log_2(2\mu)\rceil`$. Given the rate, the count $Z$ is a sum of independent indicators. Hence

```math
\Pr[Z=1\mid a]\ge \mathbb E[Z-Z(Z-1)\mid a]
\ge\lambda-\lambda^2\ge1/864
```

at this choice. The uniform mixture gives at least $`1/(864B)`$ on **every** input. The rate achieving the estimate depends on the input only in the analysis. The circuit law draws the rate without seeing that input.

There are $`O(n^3)`$ labels. On each draw their individual conjunctions have length $`O(n)`$, so even using separate binary ANDs and charging every direct input complement costs $`O(n^4)`$ gates. Repeated comparisons may be deduplicated. No randomness is supplied as a free circuit coordinate, and the model does not bound the description length of the finite mixing law.

## Many flags really occur

The mean in (10) can grow as $`\Theta(\log n)`$. Stack blocks of sizes $`s=3,6,12,\ldots`$ as far as they fit, pointing all earlier blocks to all later ones and adding a transitive tail. Split each block into three equal parts oriented cyclically, using arbitrary tournaments inside each part. The blocks before a block of size $s$ contain $`s-3`$ labels, so every vertex in that block satisfies $`d_v+1\le2s`$. Its $`(s/3)^3`$ cyclic triples meeting all three parts have unthinned assertion probability at least $`(2s)^{-3}`$ each. Every block therefore contributes at least $`1/216`$.

After the shared thinning, the mean on this family is $`\Theta(\log n/\log\log n)`$ since the average of $`2^{-a}`$ is $`(1-2^{-B})/B`$. A singleton success contributes at most one to that mean. Thus an input-independent polynomial-size conjunction construction can exploit unbounded failure multiplicities while falling well short of constant success.
