# Grouping estimates by the differentiated pair

**Larger positive shifts.** Use exactly the rows $X$, columns $B$ and parameters of [the deletion result](sparse.md). There is an absolute $`c\gt0`$ such that for all sufficiently large $n$

```math
\mathrm{rank}_+(H_X-\epsilon J)=O(Nb^3)
\qquad\left(0\lt\epsilon\le \frac{c}{nb}\right).
```

This trades a factor $`O(b^3)`$ in width for a polynomial range of shifts. It extends the [directional grouping proof for quadratic masks](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/uniform.md) in two ways. Wrong slopes are confined to triangles in a sparse graph. A gap of $n$ terms between the row bound and a column cutoff lets a single changed word pay for discarding an entire layer. The smaller-shift linear bound is independent of this construction.

## Estimates and their domain

Partition the coordinates into $`C=256`$ parts of sizes differing by at most one. Set $`h_0=\lceil n/C\rceil`$, $`L=\lfloor n/4\rfloor`$,

```math
M_0=\lfloor 2^{-30}N/n^2\rfloor,\qquad
m=\lfloor M_0/(CL)\rfloor,\qquad \eta=1/1024.
```

For each unordered pair $`e=\{i,j\}`$ and part $V$ use a fixed binary linear map from words on $`V\setminus e`$ to $L$ bits. Require nonzero coordinate functionals and distance at least $`L/4`$ between images of distinct words. As in the [parent estimates](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/uniform.md#the-estimates), independent uniform nonzero functionals suffice by the union bound $`2^{h_0}\exp(-L/8)\lt1`$. Each functional is given by a direction $v$ supported on $`V\setminus e`$.

Write $`f_e=\Delta_i\Delta_j u`$ on any table $u$. Use independent uniform $`z,w,a`$ as needed within each original trial law.

* For each pair, take $`M_0`$ flag trials of $`f_e(z)\oplus f_e(w)\oplus f_e(a)\oplus f_e(z+w+a)`$. Write $`p_e(u)`$ for the empirical fraction of ones. The pair is active when $`p_e(u)\lt\tau_e`$, for thresholds in $`[1/64,1/32]`$ fixed per row block.
* Take $`M_0`$ trials of $`f_e(z)\oplus f_e(w)\oplus f_e(z+w)`$ per pair for its quadratic bit. For each of the $L$ functionals per pair and part, take $m$ trials of $`f_e(z)\oplus f_e(z+v)`$. Take majorities with ties high. For each part take the word whose image is nearest the string of $L$ majorities, breaking ties in fixed order.
* For each single coordinate take $`M_0`$ trials of the [seven-edge estimate](sparse.md#estimating-all-three-layers-without-propagation). Set the linear bit high when its empirical fraction is at least $`\sigma_i\in[1/3,2/3]`$.

Fix disjoint samples approximating every original mean on every row within $`\eta`$. The same conditional argument as in the deletion proof applies. At most $`(16+12+8)\binom n2 M_0+14nM_0\le50n^2M_0`$ addresses are used. Each trial has at most sixteen addresses. Distinct ones have either uniform difference or fixed nonzero difference, including the trials with $`v\ne0`$ supported outside $e$. Thus conditioning excludes probability at most $`16\cdot50\cdot 2^{-30}+256/N\lt\eta/2`$. The smallest trial count $m$ is exponential in $n$ and the same union bound works. Columns need no accuracy guarantee.

Use the linear bits as given. Use a pair's quadratic bit only when active, and zero otherwise. For each triple take the bit for its third coordinate from the lexicographically first active pair in the triple. Use zero if there is none. These selections give a raw polynomial.

## Why an erroneous pair cannot corrupt an entire part

For a row described by $`T,P,E`$ use uniform addresses to define

```math
I_i=\Pr[\Delta_iT=1],\qquad I_e=\Pr[\Delta_i\Delta_jT=1].
```

The path argument gives $`\sum_i I_i=O(b)`$ and $`\sum_e I_e=O(b^2)`$. Mark a vertex or edge exceptional when the corresponding quantity exceeds $`1/1024`$. For unmarked vertices the empirical linear estimate has error fraction at most $`7(I_i+2t/N)+\eta\lt1/8`$. For unmarked edges $`f_e`$ differs from the affine function $`\Delta_eP`$ on at most $`I_e+4t/N`$ of addresses. Its empirical flag fraction is at most $`4(I_e+4t/N)+\eta\lt1/128`$, so every unmarked edge is active.

For **any** active edge, the original flag probability $p$ is at most $`1/32+\eta\lt1/24`$. For $`F=(-1)^{f_e}`$ the [fourth moment identity](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/uniform.md#why-the-correction-set-stays-small) gives

```math
1-2p=\sum_\alpha \widehat F(\alpha)^4\le\max_\alpha |\widehat F(\alpha)|^2 .
```

Hence some affine function differs from $`f_e`$ on a fraction at most $`(1-\sqrt{1-2p})/2\le p`$. It is unique by the distance between affine functions. Its slope vanishes on $e$ by invariance, and on unmarked edges it equals $`\Delta_eP`$. The empirical errors against its constant and each encoded slope bit are at most $`3p+\eta`$ and $`2p+\eta`$, respectively. Both are below $`1/4`$. The row's string of majorities is the exact image of the corresponding word and all its majorities have a quarter margin.

If an active edge reports a wrong slope at $k$, it is marked. Also $`\Delta_e T`$ is within $`p+4t/N`$ of an affine function that flips everywhere under translation by the $k$-th unit vector. Consequently

```math
1-2(p+4t/N)
\le\Pr[\Delta_i\Delta_j\Delta_k T=1]
\le 2\min\{I_{\{i,k\}},I_{\{j,k\}}\}.
```

Each upper bound follows by taking the remaining difference last. Thus both other edges are marked. A triple without any active edge also has all three edges marked.

A graph with $a$ edges has at most $`a\sqrt{2a}`$ triangles. Repeatedly remove a vertex of minimum degree, which is at most $`\sqrt{2a}`$ by counting edges. Charge each triangle to its first removed vertex and sum the squared remaining degrees, bounded by $`\sqrt{2a}`$ times their sum $a$. Therefore the raw polynomial has at most $`K=O(b^3)`$ coefficient errors, uniformly in the thresholds and the row. Include the possible linear errors at marked vertices and quadratic errors at marked edges in $K$.

## A single column cutoff

Let $`s_u`$ count the raw cubic ones and put $`B_0=r+K`$. If $`s_u\gt B_0+n`$ replace the cubic part by zero, keeping the lower two layers. Call the final polynomial $`g(u)`$. No row is changed by this rule. Its correction $`P\oplus g(x)`$ has at most $K$ coefficients. On every column, adding **any** correction from this list gives at most $`r+2K+n`$ cubic terms. Paying six gates per such term still costs at most $`(13/16+o(1))n^2`$ in total, including $`2t`$ edits. This is a paid enlargement of the translation allowance only. The original row cap is $r$.

With $`H'=h(x\oplus g(x),y\oplus g(y))`$, the [tree action argument](sparse.md#the-three-required-matrices) gives width $`2N+o(N)`$ for $`H'-(t+1)J`$ per block. Its correction count is at most $`2^{O(b^4)}`$.

## Vote factors

For fixed thresholds let $D$ count all flag disagreements, linear bit disagreements, and for each jointly active edge its quadratic bit disagreement and one disagreement per unequal word. Put

```math
\gamma=\frac{M_0}{2^{16}b^2}.
```

Assume every row in the block has empirical fractions at distance at least $`\gamma/M_0`$ from all flag and linear thresholds. There is no such assumption on columns. Then $`S=H-\gamma D`$ has width $`O(N)`$. In detail, after telescoping trial XORs at width at most $`6N`$, use the [threshold and nearest-word factors](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/uniform.md#vote-slack).

* Flag and linear trial words pay $`\gamma`$ per decision change with two oriented thresholds, at width $`6M_0+4`$ each. Partition the remaining votes for each edge by the two activity bits. Where either is inactive retain the raw distances.
* On a jointly active edge the quadratic majority has row margin at least $`M_0/4\ge\gamma`$. For a part, each encoded bit's vote word pays $`m/4`$ per majority change. When the two selected words differ, the column majority string is at distance at least $`L/8`$ from the row string by the nearest choice, separation and triangle inequality. Hence the paid sum dominates $`\gamma`$ since $`mL/32\ge\gamma`$ for large $n$. The nonnegative difference depends on at most $`2^{h_0}`$ row types for this word.

Summing the widths after padding gives $`O(N+n^2M_0+n^2CL(m+1)+n^2C2^{h_0})=O(N)`$.

## Paying for rerouting and overflow

Group the terms of the final polynomial by the nonempty set of coordinate parts they use. There are $`R_0=\sum_{j=1}^3\binom Cj`$ possible pieces. Write $`G_e`$ here for the distance of one piece on all $N$ addresses. A piece uses at most $`3h_0`$ variables, so local distances or agreements cost two products per local address with the common multiplicity.

**Claim.** $`ND-G_e`$ has width $`o(N)`$ for each piece. Partition by the row's full active edge pattern. There are at most $`2^{O(b^3)}`$ choices since only $`O(b^2)`$ edges can be inactive. For each such row class partition columns by whether their pattern equals this one and whether the cutoff fires. Every individual indicator in $D$ costs at most $`2^{h_0}`$ products by row type, including the restriction to joint activity.

1. With unequal patterns, the flag part of $D$ is a positive column function. Remove one from it, retain all remaining indicators, and pay $`N-G_e`$ by local agreements.
2. With equal patterns and no overflow, each word or bit contributes a fixed subset of terms to this piece. If its disagreement indicator is $l$ and its partial output distance is $g$, then $`Nl-g`$ is nonnegative and has at most $`2^{h_0}`$ row types. Include unused labels with $`g=0`$. XOR the partial outputs on the local addresses, paying the sum of their distances minus $`G_e`$ by four products per XOR per local address.
3. With equal patterns and overflow, a change in one word could trigger erasure of many other words. Index all active words by $w$, write $`l_w`$ for inequality, and let $`c_w(u)`$ count the raw cubic ones selected from this word across **all** pieces. The selection rule is common because the flags agree. Each count is between zero and $n$, unchanged for equal words, and they sum to $`s_u`$. Write $`D_{\rm bits}`$ for the other disagreements. Then

```math
D-1=D_{\rm bits}
+\sum_w\left(l_w-\frac{c_w(y)-c_w(x)}n\right)
+\frac{B_0-s_x}{n}+\frac{s_y-B_0-n}{n}.
```

All terms are nonnegative. The terms inside the sum have at most $`2^{h_0}`$ row types each. The last two are one-sided. This proves the required bound by adding $`N-G_e`$ to $`N(D-1)`$. The gap of $n$ in the cutoff makes the subtraction exact.

The padded total per piece is at most $`2^{O(b^3)}\mathrm{poly}(n)2^{3h_0}=o(N)`$. As in the [quadratic mask sum](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/uniform.md#mask-slack), sum over the constant number of pieces and telescope the XORs combining them on all $N$ addresses. One more such XOR with the input gives width $`O(N)`$ for $`Q=H+qD-H'`$ with $`q=R_0N`$.

## Threshold blocks and the shift limit

For each flag and linear threshold take a grid of $`b^2`$ equally spaced values in its specified interval including endpoints. Their spacing exceeds $`2\gamma/M_0`$. Only marked vertices and edges can violate the required margins, each forbidding at most one value. There are $`O(b^2)`$ such positions per row. An independent uniform vector avoids them all with probability $`\Omega(1)`$. The number of possible forbidden lists is at most $`(1+n^2b^2)^{O(b^2)}`$. A union bound gives $`O(b^3)`$ fixed threshold vectors covering the rows. Assign each row to its first successful block. Each block still uses all columns.

With $`U=1+q/\gamma=\Theta(n^2 b^2)`$ use

```math
U(H-\epsilon J)=(q/\gamma)S+Q+(H'-(t+1)J)+(t+1-U\epsilon)J .
```

Thus the block width is linear through $`(t+1)/U=\Theta(1/(nb))`$. Stack by zero padding for the claimed width.

There is still a gap to shift one. For the zero row all flags are active. Force exactly one high address per flag trial on the opposite side, with other sampled addresses zero. All column flags are then inactive for every threshold vector. A rejecting completion exists by the unused address count and the bound on $`|A|`$. Hence nonnegativity of $S$ requires $`\gamma\le N/\binom n2`$. With this $q$ and the tree subtraction $`t+1`$, the shift can be at most $`O(b/n)`$ even if the margins improve. This limits this choice of charge alone. It leaves open the actual rank at larger shifts.
