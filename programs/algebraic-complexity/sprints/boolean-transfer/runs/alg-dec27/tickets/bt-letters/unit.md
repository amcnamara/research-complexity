# Full coefficient for arbitrary binary-linear letters

Let $x$ and $y$ run through all ordered pairs in $`\{0,1\}^N`$, $N\ge1$. Write $H_N$ for ordinary Hamming distance, $d_F=[F(x)\ne F(y)]$ for disagreement of any one value, and $\Delta$ for first value minus second over the reals. Fix $L\ge1$ arbitrary maps $`P_i:\mathbb F_2^N\to\mathbb F_2^{d_i}`$ linear over the binary field. Define

```math
 q_i=2^{d_i},\quad D=\sum_i q_i,\quad B=\sum_i(1+d_i),\quad
 b=\min(N,B),\qquad K=\sum_i\alpha_i d_{P_i},
 \quad \alpha_i\ge0,\quad \sum_i\alpha_i=1 .
```

**Candidate theorem.** There is a single exact product of nonnegative real factors on this whole square with

```math
 \mathrm{rank}_+(H_N-K)
 \le O\big(D+(N+B)\log_2(2b)\big). \qquad (1)
```

In particular $B\le D$. The equal-weight case $\alpha_i=1/L$ admits rational factor entries with $O(\log_2(2D))$ bits per numerator and denominator. No promise on the words, injectivity, independence of the letters, or common grouping of their input columns is required. Affine offsets do not affect disagreements. The coefficient one is best possible uniformly, since a bit flip changing every letter has $H_N=K=1$.

The main step is to work on pairs of the **same total parity** with integer scores that have **half-sized increments**. Changing the character in a two-bit alphabet changes the last bit of the score exactly as desired, up to a flip common to the four characters. On unequal total parity a single prefix suffices. An eight-point metric allows these two cases to be combined across input blocks.

## Short lists of two-bit projections

For each $i$ take $t_i$ to be the least power of two at least
$`\max(64(1+d_i),8192b\alpha_i)`$. Then $`M=\sum_i t_i\le128B+16384b`$.
There is a list of binary linear maps $`R_{ih}:\mathbb F_2^{d_i}\to\mathbb F_2^2`$, $1\le h\le t_i$, such that every nonzero vector is detected by at least $2t_i/3$ of them.

Indeed take random binary matrices with independent fair entries. At a fixed nonzero vector the number $Z$ of misses is a sum of $t_i$ independent indicators of mean $1/4$. Markov's inequality gives

```math
 \Pr[Z\ge t_i/3]\le (9/8)^{t_i}(3/2)^{-t_i/3}
                  =(243/256)^{t_i/3}.
```

Since $(243/256)^{16}\lt1/2$, the union bound over fewer than $2^{d_i}$ vectors is less than one. Choose lists separately. Repetitions are allowed. For letters already of size at most four, repeating an injective two-bit representation also works.

Index the resulting $M$ projected letters by $a=(i,h)$ and put $`A_a=R_{ih}P_i`$, $w_a=\alpha_i/t_i$. Then $`\sum_a w_a=1`$ and $`8192b\,w_a\le1`$. It is important that the original alphabet will be charged only **once**, after combining the blocks.

## A price on eight states

On $`\mathbb F_2\times\mathbb F_2^2`$ set

```math
 \rho(p,z)=
 \begin{cases}
  1 & p=1,\\[0pt]
  (3/2)[z\ne0] & p=0 .
 \end{cases}
```

This defines a translation-invariant distance since $\rho(s+t)\le\rho(s)+\rho(t)$. For two zero first bits this is the disagreement triangle inequality. With one first bit set the right side is at least one. With both set the right side is two.

On any block of $1\le n\le b$ inputs restrict every projected linear map to this block by setting all other coordinates to zero. Write $p(x)$ for the block parity and $Z_a(x)=(p(x),A_a x)$ using these restricted maps. We will pay for

```math
 H_n(x,y)-\sum_a w_a\rho(Z_a(x)+Z_a(y)). \qquad (2)
```

The addition inside $\rho$ is binary. If the two parities differ the charge subtracted from $H_n$ is exactly one. On that branch use $H_n-d_p$. Taking the parity by successive XORs costs $4(n-1)$ terms as in [the single-letter control](control.md#the-supervisors-disjoint-pairs). Multiplication by $[p(x)\ne p(y)]$ uses at most two copies of each term by splitting into the two ordered orientations. The equality branch has the analogous two-copy rule.

## Half-sized increments on equal parity

For each $a$ choose signs $`s_{aj}\in\{-1,1\}`$ on the block coordinates. Use the **same** signs across the four characters $`u\in\mathbb F_2^2`$. For a standard input basis vector $e_j$ put

```math
 v_{au,j}=s_{aj}(-1)^{u\cdot A_a e_j},\qquad
 L_{au}(x)=\frac{v_{au}^\top x-p(x)}2,\qquad
 f_a(x)= L_{a0}(x)\bmod 2 .
```

All scores are integers, including on odd words. Subtracting the score for the trivial character gives $`-\sum_{j:u\cdot A_a e_j=1}s_{aj}x_j`$. Hence the low bit is $`f_a(x)+u\cdot A_a x`$ modulo two. When $A_a x\ne A_a y$, two of the four low bits disagree with their partners regardless of the flip. When $A_a x=A_a y$, all four disagree or none do. Thus on **every** pair

```math
 \frac34\sum_u d_{L_{au}\bmod2}
      = \frac32 d_{A_a}+3\,d_{f_a}[A_a x=A_a y]. \qquad (3)
```

The excess is nonnegative and costs at most eight terms by specifying the row's two-bit label and flip. The factor $3/2$ is what lets the short projection lists cover the full letter price.

Only on $p(x)=p(y)$ do we use $`\Delta L_{au}=v_{au}^\top\Delta x/2`$. Form the real Gram matrix

```math
 G=\frac3{16}\sum_a w_a\sum_u v_{au}v_{au}^\top .
```

Its diagonal is $3/4$ independent of every letter and every coincidence between columns. By (3), on equal parity (2) equals

```math
 \begin{aligned}
 &(\Delta x)^\top(I-G)\Delta x\\[0pt]
 &+\frac34\sum_a w_a\sum_u
       \big((\Delta L_{au})^2-d_{L_{au}\bmod2}\big)\\[0pt]
 &+3\sum_a w_a d_{f_a}[A_a x=A_a y]. \qquad (4)
 \end{aligned}
```

The second line consists of nonnegative losses for integer scores, charged below. The first line needs signs and a completion that work for all words together. The signs used for one projected letter can be independent of those for the others, even if their binary maps are identical.

## Existence of the signs

We show $G\preceq(7/8)I$ is attainable. Take independent fair $s_{aj}$, fix a real unit vector $z$ and put
$`Y_a=\frac14\sum_u (v_{au}^\top z)^2`$. For each fixed $u$ the dot product $X$ is a sum with independent fair signs and unit sum of squared weights. Thus $`\mathbb E e^{rX}\le e^{r^2/2}`$ by $\cosh t\le e^{t^2/2}$. Integrate this inequality at $`r=\sqrt{2\lambda}\,g`$ with $g$ an independent standard normal. Completing the square gives $`\mathbb E e^{\lambda X^2}\le(1-2\lambda)^{-1/2}`$ for $0\lt\lambda\lt1/2$.

By convexity of the exponential the same bound holds for $`\mathbb E e^{\lambda Y_a}`$. No independence among the four characters is used. Put $R=8192b$. Concavity of the power $Rw_a\in(0,1]$ for positive weights and independence **between** projected letters give

```math
 \mathbb E\exp\left(\lambda R\sum_a w_aY_a\right)
 \le\prod_{a:w_a\gt0}(1-2\lambda)^{-Rw_a/2}
 =(1-2\lambda)^{-R/2}.
```

With $u_0=1/12$ and $\lambda=u_0/(2+2u_0)$ this gives, using natural logarithms,

```math
 \Pr\left[\sum_a w_aY_a\ge13/12\right]
 \le\exp\big(-R(u_0-\ln(1+u_0))/2\big)
 \le e^{-R/1152}.
```

For the last inequality integrate $t/(1+t)\ge t/2$ on $[0,u_0]$. A maximal $1/32$-separated set on the unit sphere has at most $65^n$ points by disjoint balls of radius $1/64$ and covers the sphere to distance $1/32$. Since $65^n e^{-R/1152}\lt1$, there is a single choice working on this net. There $`z^\top Gz=(3/4)\sum_a w_aY_a\le(3/4)(13/12)`$. Approximate a maximizing unit vector for $G^{1/2}$ by a net point and apply the triangle inequality to get

```math
 \|G\|\le (3/4)(13/12)(32/31)^2=832/961\lt7/8 .
```

Choose such signs once per block. This is an existence proof, with no randomness in evaluating an entry.

## Complete and factor the quadratic form

We give the details at the present unit normalization. Take an $n$ by $n$ real square root with $C^\top C=(15/16)I-G$. Every entry of $C$ has absolute value at most one by its column norm. For $Q=64b^2$ round each entry of $QC$ to the nearest integer, forming $U$. Write

```math
 F=I-G-Q^{-2}U^\top U=\frac1{16}I-Q^{-2}(U^\top U-Q^2 C^\top C).
```

For one product of two entries the absolute rounding error before dividing by $Q^2$ is at most $Q+1/4\le 2Q$ by expansion. Each absolute row sum of the matrix error after scaling is at most $2n^2/Q\le1/32$. Therefore $`F_{jj}\ge\sum_{k\ne j}|F_{jk}|`$. The error is included exactly.

Set $`c_j=\sum_{k\ne j}\max(0,F_{jk})`$ and $`m_j(x)=|(Fx)_j-c_j|`$. If $x_j=0$ the value $(Fx)_j$ is at most $c_j$, and if $x_j=1$ diagonal dominance forces it to be at least $c_j$. Then

```math
 (\Delta x)^\top(I-G)\Delta x
 =\sum_j[x_j\ne y_j](m_j(x)+m_j(y))
   +Q^{-2}\sum_j(\Delta (Ux)_j)^2 . \qquad (5)
```

This costs four terms per input for the first part, using the two orientations and two margins.

For an integer score of range length at most $k$, translate its interval to $[0,k]$, choose $c=\lfloor k/2\rfloor$ and fold each score to its absolute difference from $c$. For two values $r,s$ the squared difference drops by

```math
 4(r-c)_+(c-s)_+ + 4(c-r)_+(s-c)_+ .
```

This is two nonnegative products. The new range length is at most $\lceil k/2\rceil$ and the parity disagreement is unchanged. After at most $`\ell(k)=\lceil\log_2\max(1,k)\rceil`$ folds only the parity disagreement remains. This proves the cost $2\ell(k)$ for the loss in (4) and $2\ell(k)+2$ for each full square in (5). Here $k=2n$ suffices for every $L_{au}$ and $k=n(Q+1)$ for every row of $U$.

Before the two parity masks the same-parity product thus costs at most

```math
 4n+2n(\ell(n(Q+1))+1)+8M\ell(2n)+8M .
```

Add the opposite-parity price $4(n-1)$ and double for the masks. This proves (2) at cost $O((n+M)\log(2b))$. All the products in (4) are individually nonnegative on every pair. Their sum is used only on the parity branch where the identity holds.

## Merge, then correct each alphabet once

Partition the coordinates into $p=\lceil N/b\rceil$ nonempty blocks of size at most $b$. Use exactly the same projected maps on each block, restricted to its coordinates, and add the block products by selecting rows and columns. For each $a$ merge its states by binary addition. Two states with row values $s,t$ and column values $s',t'$ give nonnegative slack

```math
 \rho(s+s')+\rho(t+t')-\rho(s+t+s'+t').
```

It costs at most 64 terms by fixing the pair $(s,t)$ of row states. Weight it by $w_a$ at each merge. Summing cancels intermediate charges, leaving $H_N$ minus the average state price for the **full** inputs. The first bit of every final state is the full parity $`p_*(x)`$ and the other two bits are $A_a x$.

Now add one product per original letter $i$ for its weighted excess. If $`p_*(x)\ne p_*(y)`$ this excess is $\alpha_i[P_i x=P_i y]$. If $`p_*(x)=p_*(y)`$ it is

```math
 \alpha_i\left(\frac3{2t_i}\sum_h [R_{ih}P_i x\ne R_{ih}P_i y]
                -[P_i x\ne P_i y]\right).
```

This is nonnegative by coverage of every nonzero letter difference. Both expressions together depend only on $`(p_*,P_i)`$ on each side. Fixing the row state costs at most $2q_i$ terms, independent of $t_i$ and of the number of blocks. The sum is exactly $H_N-K$, including on the diagonal and on every edge.

There are at most $64M(p-1)$ merge terms. We have $pM=O(N+B)$ because $p=1$ for $N\le B$ and otherwise $b=B$. This proves (1). With equal weights all $w_a$ have common denominator $L\max_i t_i$ since the list lengths are powers of two. All score, margin, fold and scaling entries have polynomially bounded numerators and denominators in $D$ using also $16Q^2$, since $n\le b\le B\le D$. Long prefixes only select one of eight states. This proves the rational precision assertion even for $N\gg D$. No bit bound is assumed for arbitrary real weights.

## Provenance and verification

The proof uses the [supervisor's signed completion](https://github.com/amcnamara/research-complexity/blob/a8b471d86b8527d236973bc8715532ce6fef3693/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/transport.md), the [weighted affine comparison](https://github.com/amcnamara/research-complexity/blob/21b8aa3b209a019f99d1113290f03e2ad2b6d46b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/weighted.md#weighted-affine-comparison) and [integer-center folding](https://github.com/amcnamara/research-complexity/blob/5166a188f680c2e9bab9a9251c8bf4b05a683532/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/endpoint.md#two-elementary-products) based on [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6). New here are (3) with half-sized increments, the use of its spare quadratic budget to cover the two-bit projections, and the eight-state merge before the final correction. [The earlier review](https://github.com/amcnamara/research-complexity/blob/3c64f224105a661dbfc745cc855d43ea69c05743/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-nine/review.md) covers the uniform binary endpoint alone.

[Exact replay](joint.py) with [integer product routines](products.py) checks five whole squares, including the conflicts from [the control](control.md), unequal weights and a three-block comparison. [Letters.lean](Letters.lean) checks the score congruence, four-character identity, merge inequality and finite accounting steps. [Round.lean](Round.lean) checks the rounded diagonal dominance and scalar net and coverage constants. The probabilistic, combinatorial and overall width arguments are hand proofs. Independent review and priority remain open.
