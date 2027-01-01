# The shift infimum is the unshifted asymptotic rank

**Author candidate.** For every nonconstant Boolean predicate on $`N\ge3`$ bits, take its full accepting-by-rejecting Hamming table $L$. Write $`X_e=L-eJ`$, $`r=\mathrm{rank}_+`$ and $`\rho(M)=\lim_{p\to\infty}r(M^{\otimes p})^{1/p}`$. Then

```math
 \inf_{0\lt e\le1}\rho(X_e)=\lim_{e\downarrow0}\rho(X_e)=\rho(L)\le 2N.\qquad (2)
```

In fact $`r(X_e^{\otimes p})`$ is nondecreasing in $e$ on $`(-\infty,1]`$ for every fixed positive integer $p$. The upper comparison uses a common factorization across many summands. The reverse comparison uses a pair of nonnegative maps depending on the two shifts. The [first block proof](blocks.md) already gives a universal linear ceiling including smaller input lengths, independently of this strengthening.

## Combining maps before paying for their labels

Let $M$ be any finite nonnegative matrix and let $A=UM,B=VM$ with $`U,V\ge0`$ and $`A\ge B`$ entrywise. Write $`r_j=r(M^{\otimes j})`$, with $`r_0=1`$. For $`b\ge1`$ and $`0\le b\delta\le1`$,

```math
 r((A-\delta B)^{\otimes b})\le r_b+b\,r(A-B)r_{b-1}.\qquad (3)
```

Use the [even parents and their odd children](blocks.md#one-expensive-factor-per-product). Each parent, without its child replacements, is the image of $`M^{\otimes b}`$ under a nonnegative row map obtained by tensoring $U$ and $V$. Add these maps, with the nonnegative parent coefficients, before applying them to the left factors of **one** decomposition. The total uses at most $`r_b`$ labels. Group the replacements by their position $i$. After a common permutation for that position, each is $A-B$ tensored with a row image of $`M^{\otimes(b-1)}`$. Again sum the weighted maps first. This uses at most $`r(A-B)r_{b-1}`$ labels per position. There is no charge for writing a complicated row function in this model. All the right factors within each group are shared. The transposed statement also holds.

## The geometry of the two word sets

Write words as sign vectors, so $`2L(x,y)=N-x\cdot y`$. Transposition and simultaneous sign changes preserve the quantities in question. We will show, after transposition if needed, that

```math
 J=DL,\qquad D=D_+-D_-,\qquad D_\pm\ge0,\qquad D_+ L\le 3J.\qquad (4)
```

We will also compare $`X_e`$ to $`X_{e'}`$ for $`e'\lt e\le1`$. Whenever one is obtained from the other by multiplying on either side by nonnegative matrices, the same is true for each tensor power and the product count cannot increase.

**A centered side.** If one side has zero in its convex hull, take it as the row side. Let $P$ have each row equal to a probability vector giving mean zero. Then $`PL=(N/2)J`$, giving (4) with $`D=2P/N`$. As $`N/2-e\gt0`$,

```math
 X_{e'}=\left(I+\frac{e-e'}{N/2-e}P\right)X_e.
```

**No centered side.** There is no antipodal pair on either side. Every rejecting word is therefore the negative of an accepting word and conversely. Let $W$ be the accepting words. Strictly separate their convex hull from zero, for example by the vector from zero to its closest point. Its dot product is positive on $W$ and negative on $-W$. Average the weights over sign flips of irrelevant coordinates to set those weights to zero. Flip coordinate conventions and normalize to obtain

```math
 W=\{x:v\cdot x\gt0\},\qquad v_i\ge0,\quad \sum_i v_i=1,\quad v\cdot x\ne0\ \text{on the cube}.
```

A coordinate is relevant if flipping it can change the answer. All relevant coordinates must have nonzero weight. If a single coordinate decides the answer, the uniform row law has constant average distance $`(N+1)/2`$ to every column. This gives (4) and the preceding map with that constant in place of $`N/2`$.

Otherwise $`\beta=\max_i v_i\lt1/2`$, since a larger weight decides the answer and equality creates a tie. The set $K$ of relevant coordinates thus has size $`k\ge3`$. For each $`i\in K`$, a winning word that loses upon flipping $i$ has sign $+1$ there. Negating the losing neighbor gives another winner. Their mean is the unit vector $`u_i`$. The vector $`z=\sum_{i\in K}u_i`$ is also a mean of winners, by setting all relevant signs positive and averaging the others. Thus

```math
 \frac{1}{k-1}\sum_{i\in K} u_i - \frac{1}{k-1}z=0
```

is an affine combination of winning words, with positive mass at most $`k/(k-1)`$. Multiply this signed law by $`2/N`$ and repeat it on every row of $D$. It gives (4) since the original law has mass one and mean zero, and $`2k/(k-1)\le3`$ bounds the positive contribution using $`L\le NJ`$.

## The upper comparison near zero

Set $`A=(I+eD_-)L`$, $`B=D_+L/3`$. Both are nonnegative row images of $L$, and $`B\le J\le L\le A`$. Now $`X_e=A-3eB`$. With $m$ the smaller side length, (3) gives, for **each** $`0\lt e\le1/(3b)`$,

```math
 \rho(X_e)\le r(X_e^{\otimes b})^{1/b}
 \le \left(r(L^{\otimes b})+bm\,r(L^{\otimes(b-1)})\right)^{1/b}.\qquad (5)
```

The last expression tends to $`\rho(L)`$ as $b$ grows, since $m$ is fixed and both rank sequences have that exponential rate. For any tolerance choose one finite $b$ and then any shift in this interval. All subsequent powers use that shift. This proves the upper limit at zero. No small entry was discarded.

## The reverse comparison for the remaining thresholds

Index columns by the negatives of rejecting words, so both axes are $W$. We have $`2X_e=H_c`$ with $`H_c(x,y)=c+x\cdot y`$, $`c=N-2e`$.

For $N=3$ the remaining case has three relevant weights below $`1/2`$. The winners are the four sign words with at most one minus sign. The rows $`(1,x)`$ are linearly independent by subtracting the all-positive row. Thus $`H_c`$ has rank four for $`c\ge1`$, being their Gram matrix with diagonal form $`(c,1,1,1)`$. Every power has equal ordinary and nonnegative rank $`4^p`$ by the dimension bound.

For $`N\ge4`$ we have $`c\ge2`$. We will realize $`H_{c+h}=U H_c V^\top`$ with nonnegative $U,V$ for every $`0\lt h\le1/\beta-2`$. This interval has positive length independent of $c$, so finite composition permits any increase.

First, $`v=\sum_{i\in K}v_i u_i`$ is a mean of winners. Every vector $w$ with $`v\le w\le\mathbf1`$ is also such a mean. Starting with the law for $v$, set each sign $i$ to $+1$ with probability $`(w_i-v_i)/(1-v_i)`$, leaving it unchanged otherwise. Winners remain winners because all weights are nonnegative. In particular, an added row of mass $d$ and first moment $`\lambda v`$ exists whenever $`\lambda\gt0`$ and $`\beta\le d/\lambda\le1`$. This just specifies finite nonnegative coefficients.

Choose $`a\gt0`$ solving $`h=2ca+a^2\lVert v\rVert^2`$. For each word take the following unit atom plus an added row. Moments in the table are for the **entire** row.

| Row | Total mass | First moment |
|---|---|---|
| $`U_x`$ starting at $x$ | $`1+a(1-v\cdot x/c)`$ | $`x+a v`$ |
| $`V_y`$ starting at $y$ | $`t_y=(c+h-a v\cdot y)/(c(1+a)+a^2\lVert v\rVert^2)`$ | $`y+a t_y v`$ |

For $U$ the ratio of added mass to moment coefficient is $`1-v\cdot x/c\in[1/2,1]`$. For $V$, write $`s=v\cdot y\in(0,1]`$. Then $`t_y\gt1`$ since the numerator exceeds the denominator by $`a(c-s)`$. The ratio satisfies

```math
 \beta\le\frac{1}{2+h}\le\frac{c-1}{c+h}
 \le\frac{t_y-1}{a t_y}=\frac{c-s}{c+h-a s}\le1.
```

Here $`c\ge2`$, and the last inequality uses $`h\ge2ca\ge a s`$. Hence both rows exist. Multiplying by their masses and moments gives exactly

```math
\begin{aligned}
 (U H_c V^\top)_{xy}
 &= c(1+a-a v\cdot x/c)t_y+(x+a v)\cdot(y+a t_y v)\\[0pt]
 &= (c(1+a)+a^2\lVert v\rVert^2)t_y + a v\cdot y+x\cdot y\\[0pt]
 &= c+h+x\cdot y.
\end{aligned}
```

This proves monotonicity in the stated direction at every power. Together with (5) it proves (2). The length condition is real. At $N=2$ parity has $L=J$ and $`X_1=0`$, as does the one-bit nonconstant case.

## Strictly positive factors

The same grouping explains why requiring positivity of **every factor entry** does not restore the one-copy distinction under powers. For any strictly positive matrix $M$ with smaller side $m$, let $`r_{++}`$ count strictly positive products. Then

```math
 r_b\le r_{++}(M^{\otimes b})\le r_b+bm r_{b-1}.
```

Take $P$ the uniform row averaging projection. Choose $`0\lt t\lt1`$ so small that $`B=tPM\le M`$, possible by strict positivity. Use (3) with $A=M$ and $`\delta=1/b`$. Applying the tensor power of $`(I-\delta tP)^{-1}=I+\delta t P/(1-\delta t)`$ restores $`M^{\otimes b}`$ and makes every nonzero left factor strictly positive. Drop zero terms. For a resulting product $FG$ with $F$ strictly positive, replace it by $`(F(I+\eta J)^{-1})((I+\eta J)G)`$ for sufficiently small $`\eta\gt0`$, using a square all-ones matrix on the labels. The first factor remains positive by continuity and every column of $G$ is nonzero. This last mixing is [Hrubeš, Lemma 3.12](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) up to transposition. Taking roots gives exactly $`\rho(M)`$ for strict rank too.

## Boundaries and checks

The comparison uses the full partition of the cube, crucial for the threshold case. It does not assert monotonicity for arbitrary partial rectangles or all matrix perturbations. [Hrubeš, p. 7 and Open Problem 2](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=34) gives a possible decrease by one and asks about general positive matrices and positive rank-one directions. Here there are **no decreases** along this Hamming family for $`N\ge3`$. The unshifted rank still need not be the one-copy cost at a positive shift.

[maps.py](maps.py) constructs rational measures and checks 1,408 entries of the two-sided product at the endpoint shift and an interior shift, including irrelevant bits and a largest weight of $`50/101`$. It also checks the signed-law sums and the two small-length cautions. Run `python3 -B maps.py` from this directory. This note is a hand proof. The [Lean coverage](verification.md) concerns the separate linear ceiling only. The finite checks and external comparison do not imply independent review or priority.
