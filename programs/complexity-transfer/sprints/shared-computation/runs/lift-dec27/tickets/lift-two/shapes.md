# Asymmetric forbidden sets and the cost of changing masks

Use the [same two-address model](balls.md). For $`h=\lfloor\gamma n\rfloor`$, $`0\lt\gamma\lt1/4`$, take disjoint sets $`U,V\subseteq\{0,1\}^n`$ meeting every face with fewer than $h$ fixed coordinates. Answer zero is permitted off $U$, answer one off $V$. We study the number $L$ of valid labelled rectangles covering the entire input product. The lower bounds apply to the number of distinct sinks of every physical binary rectangle DAG, even with arbitrary reuse, because the sinks form a cover.

The general bounds obtained here and in the [mask argument](../lift-masks/proof.md) are

```math
\frac{4h^3}{27n^2}\ \le\ \min_{U,V}\ln L
\ \le\ (8/7+O(\gamma))\gamma^2 n+o(n). \qquad (8)
```

For $`h\ge1`$ the first bound follows because validity throughout any face requires at least $h$ pins. The second uses the full-table cover for opposite balls. We first take large $n$ at fixed $`\gamma`$ and then small $`\gamma`$. The minimum over pairs of the log graph size has the same lower bound and an upper bound with coefficient $`2+O(\gamma^2)`$ from the explicit tree. Whether the left side of (8) can always be raised to a quadratic rate remains open. Here are restrictions on what a cheaper example could look like.

## Two balls anywhere

Suppose $U$ and $V$ contain balls of radius $`h-1`$ around **any** centers. Their optimal cover and graph sizes are at least the respective sizes for opposite balls on $n$ bits, even before taking logs. Indeed, from an input for opposite balls keep just the positions where the centers differ, complementing both entries of each table as needed to send zero to the first center bit. At the common positions supply constant tables equal to the common bit. The row map can be the identity. Inputs of the first ball go to $U$, and inputs of the second ball go to $V$. On other inputs both answers are allowed by the original problem. Thus every valid answer pulls back, as do products, child covers and the root. Empty nodes can be pruned and unary steps bypassed.

In particular the minimum over pairs of independently unate sets is exactly the opposite-ball cost. For this statement each set may use its own choice of coordinate complements to become downward closed. A downward closed set meeting every face with fewer than $h$ pins contains the ball of radius $`h-1`$ about zero, by prescribing the ones of any word in the ball and lowering all other bits in a witness. The opposite balls themselves satisfy the conditions.

## One complete sphere suffices for a quadratic lower bound

Suppose just $U$ contains a sphere about a center $b$ of integer radius $R$ with

```math
H\le R\le n-H,\qquad 2\le H\le n/2 .
```

Here $H$ is an integer. There is no shape assumption on $V$ beyond nonemptiness and disjointness. Interchanging the two sets also works. We prove

```math
\ln L\ge\frac{H^2}{64\cdot58^2 n}-\ln(12(n+1)). \qquad (9)
```

Thus if either set is invariant under permutations after coordinate complements, (9) gives a quadratic lower rate with an absolute constant. After the complements, prescribe $`\lfloor(h-1)/2\rfloor`$ zeros and that many ones on distinct positions. A witness exists, and its entire layer is present by symmetry. Take $`H=\lfloor(h-1)/2\rfloor`$ for large $n$.

**External input.** We use [Dodos and Karamanlis, Forbidden sparse intersections, Forum of Mathematics, Sigma 13 (2025), Theorem 1.1](https://doi.org/10.1017/fms.2025.10067), also [arXiv v4, June 26, 2025, p. 2](https://arxiv.org/pdf/2303.16015v4#page=2). At both biases $`1/2`$, if two families on $m$ positions forbid cross intersection of size $`j\in[0,m/2]`$ integral, their product of uniform densities is at most

```math
2\exp\left(-\frac{2\min\{j,m/2-j\}^2}{58^2m}\right).
```

This is a published theorem used here without independent proof review. It is needed only for this sphere argument.

### Force one answer

Fix **one** $`v\in V`$. Choose a uniform row $x$ and independently a uniform mask $C$ of $`k=\lfloor H/2\rfloor`$ constants. Give each constant its bit of $v$, and at every other position take the unique mixed table producing $`v_i`$ at $`x_i`$. All pairs thus generated require answer zero. A rectangle meeting this law must avoid $U$ throughout if it is a valid terminal.

Take any such rectangle $`A\times B`$ with row density $`\alpha\gt0`$. For each mask write $`I=[n]\setminus C`$, $`m=n-k`$. Let $`B_C`$ be the words of mixed orientations on $I$ allowed by $B$ with those constants. The orientation is the entry at address zero. Translate this set by $`b_I`$ using bitwise XOR to get $`Y_C`$, of uniform density $`\beta_C`$ on $m$ bits. On the chosen law the orientation on $I$ is $`v_I\oplus x_I`$, uniform even though it depends on the row. Thus conditional rectangle probability is at most $`\min\{\alpha,\beta_C\}`$.

Because the full rectangle is valid, $`X_C=\pi_I A`$ and $`Y_C`$ forbid cross Hamming distance

```math
r=R-\mathrm{dist}(v_C,b_C),\qquad H/2\le r\le m-H/2 . \qquad (10)
```

This uses all cross pairs of the rectangle, including pairs outside the sampling law.

### Vary the mask to handle parity

For the indicator $`f=\mathbf1_A`$, write $`\widehat f(I)=\mathbb E_x f(x)(-1)^{\sum_{i\in I}x_i}`$. Distinct masks give distinct characters. By Parseval at most $`4/\alpha`$ masks have $`|\widehat f(I)|\gt\alpha/2`$. On every other mask the even and odd parts of $`X_C`$ each have density at least $`\alpha/4`$ relative to the entire $m$-cube. Indeed each part of the preimage has at least that density by the character bound, and projection cannot decrease density.

Put $`D=H^2/(64\cdot58^2 n)`$. We can assume $`\alpha\ge e^{-D}`$, else the rectangle is already small enough. The exceptional mask probability is at most

```math
4e^D/\binom nk\le4e^{-D},
```

since $`\binom nk\ge(n/k)^k\ge2^k`$, $`k\ge H/3`$ and $`2D\le k\ln2`$.

### Hit the distance exactly

Take a nonexceptional mask. In the $m$-cube the total density of weights outside $`m/2\pm H/8`$ is at most $`2e^{-H^2/(32m)}`$ by the bounded differences estimate. Write this last bound as $`e_0`$. If $`\alpha\lt 8e_0`$ or $`\beta_C\lt2e_0`$, the conditional probability is at most $`8e_0`$. Otherwise take the heaviest central weight slice of $`Y_C`$, of weight $q$ and density at least $`\beta_C/(2(m+1))`$ in the full cube. Take a central weight slice of $`X_C`$ of weight $p$ of the parity making $`p+q-r`$ even, with density at least $`\alpha/(8(m+1))`$. Both choices are possible by the preceding bounds.

These two slices forbid intersection size $`j=(p+q-r)/2`$. The central ranges and (10) put $`j\in[H/8,m/2-H/8]`$. The published inequality therefore gives

```math
\alpha\beta_C
\le 32(m+1)^2\exp\left(-\frac{H^2}{32\cdot58^2m}\right).
```

Thus $`\min\{\alpha,\beta_C\}\le\sqrt{\alpha\beta_C}\le6(m+1)e^{-D}`$ in this case. Including the small-density cases and averaging over masks gives probability at most $`12(n+1)e^{-D}`$. Summing over all covering rectangles proves (9). The use of a forced word in $V$ is important for unequal shapes. Rectangles of the other label carry no mass under this law.

## Matching small projections

A different sufficient condition allows very sparse and nonsymmetric sets. Let $`1\le r\le n`$. Suppose $U$ and $V$ support probability laws $`\pi_U,\pi_V`$ with identical marginal distributions on every set of at most $r$ coordinates. Uniformity of those marginals is unnecessary. Then

```math
\ln L\ge\frac{t(r-t+1)}{2n}-\ln2,\qquad
t=\lceil r/2\rceil. \qquad (11)
```

In particular the main term is at least $`r^2/(8n)`$. Equivalently the hypothesis says no real polynomial of degree at most $r$ is strictly positive on one set and strictly negative on the other. Indeed map each word to its vector of squarefree monomials through degree $r$. The two convex hulls meet exactly when the required distributions exist, since these moments determine all the stated marginals by inclusion-exclusion. If they are disjoint a strictly separating affine functional gives the polynomial, and conversely. Thus a partial threshold degree of order at least $h$ suffices. Merely meeting every small face is weaker, as witnessed by the two balls with their linear separator.

There is also a **one-sided** version. If $U$ alone supports an $r$-wise uniform law, (11) holds even for an arbitrary nonempty disjoint $V$, and one can drop $`-\ln2`$. The two statements use the same estimate.

### Uniform polynomial approximation for every rectangle

In fact the mask argument gives more than a discrepancy estimate on two laws. Use a uniform mask $C$ of size $t$, put $`I=[n]\setminus C`$, and plant **any fixed word** $z$. Draw the fair row $x$ independently of the mask, give the constants the pattern $`w=z_C`$ and take mixed orientations $`b=x_I\oplus z_I`$. Write $`g_R(z)`$ for the probability of hitting a rectangle $`R=A\times B`$ by this experiment. For $`f=\mathbf1_A`$ of density $`\alpha`$ there is a real polynomial $`p_R`$ of degree at most $r$ satisfying

```math
\max_z|g_R(z)-p_R(z)|\le\sqrt\alpha\,\epsilon,\qquad
\epsilon=\exp(-t(r-t+1)/(2n)). \qquad (12)
```

To see this, for each $`C,w`$ write $`b_{C,w}`$ for the indicator on mixed orientations of the allowed columns. Write $`\chi_S(z)=(-1)^{\sum_{i\in S}z_i}`$ and take all Fourier coefficients with respect to uniform inputs on the corresponding cube. At fixed $C$ the probability is

```math
\mathbb E_x f(x)b_{C,z_C}(x_I\oplus z_I)
=\sum_{S\subseteq I}\widehat f(S)\widehat b_{C,z_C}(S)\chi_S(z).
```

Retain just $`|S|\le r-t`$ and average over $C$ to obtain $`p_R`$. Each retained coefficient can depend on only the $t$ bits $`z_C`$, so the degree is at most $r$. By Cauchy-Schwarz and Parseval for the column indicator, the squared discarded sum at fixed $`C,z`$ is at most

```math
\sum_{\substack{S\subseteq I\\[0pt]|S|\gt r-t}}\widehat f(S)^2.
```

For each such $S$ the probability a random mask misses it is at most $`(1-|S|/n)^t\le\epsilon^2`$. Averaging, using the square of a mean at most the mean square, and using Parseval for $f$ proves (12). In particular this estimate is uniform even when the columns are very nonuniform over the possible constant patterns.

### What a cheap cover must approximate

For each $`F=U,V`$, sum $`p_R`$ over terminals required to avoid $F$, calling the sum $`P_F`$. Each sum has degree at most $r$. It is bounded in absolute value by $`L\epsilon`$ on $F$ and is at least $`1-L\epsilon`$ on the other forbidden set. More strongly,

```math
-L\epsilon\le P_F(z)\le L(1+\epsilon),\qquad
P_U(z)+P_V(z)\ge1-L\epsilon
```

on the whole cube. These follow by summing (12), since every input is covered and only one type of label is possible on the forced words. Matching laws have equal expectations for every polynomial of degree at most $r$. Taking expectations of $`P_U`$ on the two laws gives $`1-L\epsilon\le L\epsilon`$, which proves (11).

The same argument allows a **signed** measure supported on $U$ matching all those moments of a probability law on $V$. If its sum of absolute masses is $W$, then $`L\ge1/((1+W)\epsilon)`$. Also, if both sets support signed measures of variation at most $W$, each matching the moments of a **common probability law anywhere on the cube**, the same conclusion follows by taking expectation of $`P_U+P_V`$ and using the individual numbers of rectangles of each type in the errors on the forbidden sets. Indeed each such error is at most that number times $`\epsilon`$. In particular an example with subquadratic log cost would have to exclude such witnesses with $`r=\Omega(h)`$ and $`\ln(1+W)=o(h^2/n)`$.

### One-sided uniformity

Suppose now that $U$ supports an $r$-wise uniform law, meaning that every choice of at most $r$ bits has the uniform marginal. Plant any fixed $`v\in V`$. For each mask use $`w=v_C`$. Under the law on $U$ this pattern occurs with probability $`2^{-t}`$ and, conditional on it, characters on $I$ of weights from one through $`r-t`$ have mean zero. Take a rectangle avoiding $U$. To bound its planted mass we use the row average at each allowed orientation separately.

Define $`T_C(b)`$ by drawing $z$ from the conditional law on $U$, taking $`x_I=b\oplus z_I`$ and fair independent $`x_C`$, then averaging $`f(x)`$. The coefficient of $`T_C`$ at $`S\subseteq I`$ is $`\widehat f(S)\mathbb E[\chi_S(z)\mid z_C=w]`$. Thus $`T_C-\alpha`$ has only weights above $`r-t`$ and

```math
\mathbb E_{C,b}(T_C(b)-\alpha)^2\le\alpha\epsilon^2
```

by the same mask calculation. On allowed orientations $`T_C=0`$. For $`\alpha\gt0`$ this gives $`\alpha\beta\le\epsilon^2`$ with $`\beta=\mathbb E_{C,b} b_{C,v_C}(b)`$. The probability of the rectangle on the planting of $v$ is at most $`\min\{\alpha,\beta\}\le\epsilon`$. Summing proves the stronger statement.

The high-degree argument is related to [Sherstov's pattern matrix method, Definition 4.1](https://arxiv.org/pdf/0906.4291#page=16). In that construction the selector also has an independent XOR string. Here the selector has only its address bits. The decay in (12) comes from the probability a random constant mask misses the character. We use the calculation directly.

## Opposite parities

Take $U$ even and $V$ odd on all $n$ bits. With only mixed tables the output parity is the sum of the two input parities modulo two. Four rectangles suffice and are necessary, since each side of a nonempty rectangle must fix its parity. Three internal binary splits and four sinks suffice.

On full tables allow Bob to use $`y_i[a]=u_i a\oplus b_i`$ with arbitrary coefficient bits $`u_i`$ and with all $`b_i`$ zero except a free bit $`b_1=c`$. Thus the output parity ranges over **all affine functionals** $`u\cdot x\oplus c`$ over the field of two elements. In a nonempty monochromatic rectangle let $d$ be the dimension of the span of differences of its rows. There are at most $`2^d`$ rows. The coefficient vector must be orthogonal to that span, so there are at most $`2^{n-d}`$ choices, and the offset is determined by the label and one row. At most $`2^n`$ of the $`2^{2n+1}`$ restricted pairs are covered. Thus $`L\ge2^{n+1}`$. Sending the row and then splitting by output gives exactly this sink count on all tables.

In any reachable rooted binary DAG with $i$ internal nodes and $l$ sinks, counting edges gives $`2i\ge i+l-1`$. Hence $`G\ge2L-1`$ for every instance. The parity pair has exact graph size $`2^{n+2}-1`$ by the row protocol, compared with seven on mixed tables alone.

## The exact optimization after exploiting row symmetries

There is a finite reduction of the arbitrary-shape question to a distribution over decoded words and masks. It also distinguishes laws forcing a single answer from those supported where both answers work. Write $`I=[n]\setminus C`$. For a row set $A$ and a forbidden set $`F\in\{U,V\}`$, define

```math
p_{A,F}(z,C)=
2^{-n}|\{x\in A:\ \forall x'\in A,\ z\oplus((x\oplus x')\mathbf1_I)\notin F\}|.
```

The product with the indicator means zeroing the masked coordinates. At fixed $`z,C,x`$ there is a unique column realizing them. For a fixed row set $A$ take **every** column avoiding $F$ against all rows in $A$. This gives a valid rectangle, and the displayed quantity is its mass when $x$ is uniform at the given $`z,C`$.

For any nonempty collection $W$ of word and mask pairs, let $`L_W`$ be the least number of globally valid rectangles needed to cover the inputs with $`(z,C)\in W`$. Let

```math
\Lambda_W=\min_{\nu\ \mathrm{on}\ W}\max_{A,F}\mathbb E_{(z,C)\sim\nu}p_{A,F}(z,C).
```

Then

```math
1/\Lambda_W\le L_W\le\left\lceil(3n\ln2+1)/\Lambda_W\right\rceil . \qquad (13)
```

The value $`\Lambda_W`$ is positive by considering singleton row sets and both labels. For the lower bound use the minimizing law followed by the uniform row, and enlarge each rectangle on the column side as above. For the upper bound the finite minimax theorem gives a distribution on $`A,F`$ with expected $`p_{A,F}`$ at least $`\Lambda_W`$ for every pair in $W$. Equivalently, the convex hull of the probability vectors intersects the orthant of vectors at least $`\Lambda_W`$ coordinatewise. A strict separating functional would have nonnegative coefficients and would give a contrary law upon normalization.

Sample a rectangle by that distribution, then translate each row by a common independent uniform XOR string, swapping the two entries of each column table on the translated positions. This is a product bijection preserving $`z,C`$ and validity. For every fixed input in question the coverage probability is at least $`\Lambda_W`$. Independent sampling and the union bound over at most $`2^{3n}`$ inputs prove (13). In particular the reciprocal is the fractional cover value. Scaling the distribution on translated rectangles by $`1/\Lambda_W`$ gives a fractional cover, and the same lower-bound law charges every fractional cover at least this much.

### A strict cost for covering the ambiguous words as well

Return to opposite balls and take $W$ to consist only of $`z\in U\cup V`$, with every mask allowed. Continue to insist that each rectangle be valid everywhere. In this variant the leading coefficient in (1) of [the cover calculation](balls.md) drops from $`8/7`$ to $`9/8`$.

Indeed, on a forced input write $s$ for the bit with at most $`h-1`$ exceptions. Every active rectangle has to certify $s$. For the lower bound use $`k_{1-s}=h-1`$, $`k_s=0`$, $`d_s=n-h+1`$, $`d_{1-s}=0`$. Then $`m_s=n`$, the minimizing fraction in (6) is one, and $`A_s\to9/4`$. The conditional rectangle bound preceding (6) holds at these counts.

For the upper bound, either $`k_s\ge h`$ or $`k\lt2h`$ and $`d_s\ge n-2h`$. In the latter case $`Q_s(1)\le9/4`$. The lower estimate on the walk probability using the full prefix gives $`-\ln P_s\le(9/8+O(\gamma))\gamma^2n+o(n)`$. Sample rectangles as in (2) with just the forced inputs in the union bound. This proves the coefficient, with the same limit convention as (1). Thus even allowing a choice of which forced word to plant cannot by itself attain the sharp full-cover lower coefficient by a probability bound on individual terminals.

## Remaining question

The sphere proof and the Fourier proof use an entire collection of masks under one law per lower bound. A remaining case for (8) is a pair without a substantial sphere or a matching-moment witness through a linear fraction of $h$, allowing unbounded list sizes in the row test of [the main calculation](balls.md#binary-graphs-and-the-one-way-comparison). These arguments supply no such pair with a subquadratic rate.
