# The critical error at unit cover weight

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** The answer to the uniform boundedness question is **no**. The boundary is

```math
E=\frac{3+\sqrt{2}}{14}=\frac{1}{2(3-\sqrt{2})}.
\qquad (1)
```

Take a finite Boolean task on a nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Assume the minimum fractional weight covering each pair of $P$ to at least one by complete rectangles inside $P$ is $w=1$. Suppose $`D_1(a(x),y,z)`$ uses at most two bits at pointwise error at most $1/3$, and $`D_2(b(x,y),z)`$ uses one bit at pointwise error at most $e$. For chains $`D(B(A(x),y),z)`$ at pointwise error at most $1/3$ the following hold.

* For each fixed $`0\le e\lt E`$ the first length is bounded in terms of $e$ alone and the report can be **one bit**.
* Already at $e=E$ a family of total functions has unbounded larger length. For a simple dyadic witness one can use $`e=81/256\lt1/3`$.

All lengths are fixed binary maxima including control. Only the displayed arguments and public randomness independent of each fixed input are available. Work and descriptions are free. All final protocols admit finite fair tapes.

## The cost of a star of profiles

Consider equality on $N$ symbols with one bit from the holder of the first symbol to the holder of the second. Its rows have one positive answer each. Write

```math
u=1-1/\sqrt{2},\qquad \lambda=2u=2-\sqrt{2},
\qquad u^2=\lambda-1/2,\qquad (1+\lambda)E=1/2 .
```

Fix a public tape. Let $a$ be acceptance on a uniform equal pair, $b$ acceptance on **independent** uniform symbols. If the two message classes have fractions $s$ and $1-s$, then

```math
\lambda a-b
\le s(\lambda-s)_+ +(1-s)(\lambda-(1-s))_+
\le u^2 .
\qquad (2)
```

Here $`v_+=\max(v,0)`$. For a question whose own symbol is in a class of fraction $s$, accepting that message contributes $`(\lambda-s)/N`$ to the objective. Accepting the other message contributes a nonpositive term. Rejecting both is allowed. This accounts for arbitrary decoder behavior, including constant columns. For the second inequality, if just one term is positive use $`s(\lambda-s)=u^2-(s-u)^2`$ or its reflection. If both are positive use $`s^2+(1-s)^2\ge1/2`$.

Average (2) over tapes. At pointwise error $e$, mean diagonal acceptance is at least $1-e$ and mean independent acceptance is at most $`e+1/N`$. Thus

```math
(1+\lambda)e\ge 1/2-1/N.
\qquad (3)
```

The two ways to attain equality in the tape bound suggest two public experiments. Each sends the color of the first symbol.

1. Color symbols by independent fair bits. Accept a color match.
2. Include symbols independently in a set with probability $u$ and use membership as color. Accept only when both symbols are in the set. Outside the set the decoder is constant zero.

With probability $`r=1-\sqrt{2}E`$ use experiment 1 and otherwise use experiment 2. No mode bit is transmitted. The errors at an equal and an unequal pair, respectively, are

```math
(1-r)(1-u)=E,\qquad r/2+(1-r)u^2=E .
\qquad (4)
```

To meet the endpoint on finite fair tapes, pad to an even alphabet of size $M\ge2$ and use a uniform balanced partition in experiment 1. This keeps equal-pair success one and gives collision probability $`(M-2)/(2(M-1))\lt1/2`$ on distinct symbols. Increase $r$ slightly. Both errors are now strictly below $E$. Approximate the finite distribution on deterministic maps by dyadic weights within this strict slack in total variation. The consumed public tape length may grow with the alphabet.

For the simpler witness keep independent colors, replace $u$ by $1/4$ and take $`r=37/64`$. The equal-pair error is $`81/256`$ and the unequal-pair error is $`323/1024`$. Allowing the decoder to ignore the bit at some questions matters. If each tape splits the input into two equal classes then $`b\ge a/2`$, so the limiting error is at least $1/3$ by the same averaging.

## Unbounded cost for arbitrary redesign at the endpoint

Use the [one-row total family and converse, equation (5)](https://github.com/amcnamara/research-complexity/blob/e1e545f581145e712c90109aa4e81b89db55a0b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md#a-lower-bound-against-every-chain) with $`h=2^n`$. Its high-error use was recalled in the [previous comparison](https://github.com/amcnamara/research-complexity/blob/0380bd2ecca484ca9454b06c61788e05461c4e34/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/comparison.md). The supplier has $`x\in[h]`$, observer $`V\in\{0,1\}^h`$ and reader $`i\in[h]`$. Both predicates are full, so $w=1$. The output is

```math
F(x,V,i)=[x=i]V_i .
```

On the first cut send a public independent uniform two-bit color of $x$, accepting only on a match at $i$ and $`V_i=1`$. The error is at most $1/4$. On the second cut use equality on $h+1$ symbols for the label $x$ if $`V_x=1`$ and an extra symbol otherwise, tested against $i$. This is where (4) improves the old guarantee.

For clarity, fix a chain tape good on average for independent uniform $X,V$ and $i=X$. Write $p,q$ for the maximum lengths. Given $A(X)$ the index is uniform on its message class $C$. For a fixed class the observer has at most $`2^q`$ possible reader answer strings on $C$. If $`d_j`$ is the answer at $j$ on one such string, its score on uniform $V$ is

```math
\sum_{j\in C}(2[V_j=d_j]-1).
```

The summands are independent fair signs. For any $s\gt0$ the exponential moment at $s$ is at most $`\exp(|C|s^2/2)`$ by $`\cosh s\le\exp(s^2/2)`$. Bounding the exponential of the maximum by the sum and applying Jensen gives expected maximum score at most $`q\ln(2)/s+|C|s/2`$. Taking the infimum gives $`\sqrt{2|C|q\ln2}`$, including $q=0$. Weighting the classes and using Cauchy–Schwarz,

```math
\frac13\le \frac1h\sum_C \sqrt{2|C|q\ln2}
\le\sqrt{\frac{2^{p+1}q\ln2}{h}}.
\qquad (5)
```

This lower bound allows every choice of partition and every reporting map. It forces $`\max(p,q)=\Omega(n)`$ and sending the full symbol then the exact label costs $n,n+1$. As a control keep only the all-ones table. The $h$ distinct profiles are still present for that observer, but forwarding a single public equality bit suffices on both links by (4). Many profiles alone establish no chain lower bound.

## Bounding profiles below the boundary

For a total Boolean matrix with $K$ distinct rows and a one-bit public-coin protocol of error $e\lt E$, we claim $K$ is bounded in terms of $e$ alone. We give the extraction explicitly. It is a version of the bipartite Ramsey theorem of Ding, Oporowski, Oxley and Vertigan.

First, the matrix $`[i\ge j]`$ on $`2^9`$ ordered symbols requires error at least $1/3$ with one bit. Number the symbols from zero, and let the input $U$ be a uniform nine-bit word in most-significant-first order. At position $k$ ask for the threshold whose word starts with the first $k-1$ input bits, then one, then zeros. The answer is the $k$-th bit. With a fixed tape, for each possible message $m$ let $`S_m`$ be the sum over positions of $+1$ for a correct prediction and $-1$ for a wrong one. For a fixed message the prediction at each position depends only on earlier bits. Each summand has mean zero given the past, so all cross terms have mean zero. Hence $`\mathbb E S_m=0`$ and $`\mathbb E S_m^2=9`$. The actual message may depend on all nine bits. Nevertheless,

```math
\mathbb E\max(S_0,S_1)=\tfrac12\mathbb E|S_0-S_1|\le3
```

by Cauchy–Schwarz and the triangle inequality in mean square. Pointwise correctness on each of the nine questions would require expected total score at least $`9(1-2e)`$ after mixing tapes. This proves the threshold obstruction. Transposing this triangular matrix is harmless because reversing both orders gives the original matrix.

Choose an integer $m\ge512$ with $`1/m\lt1/2-(1+\lambda)e`$, and let $`l=2^{2m}`$. If $`K\ge2^l`$, keep one copy of each distinct row. Repeat the following $l$ times.

1. Find a question nonconstant on the remaining rows. Complement its answers if needed to make zero at least as common as one.
2. Save one row answering one, record the question, and keep only the zero rows.

Each round retains at least half, so before even the last round at least two distinct rows remain. Saved questions cannot repeat. The resulting square matrix has ones on the diagonal and zeros below it. Color every pair of positions by the entry above the diagonal. There are $m$ positions with constant pair color. Indeed repeatedly choose a vertex and retain a largest color neighborhood among the other remaining vertices. Starting with $`2^{2m}`$ vertices permits $2m-1$ choices with a recorded color since a set of size at least $`2^j`$ leaves at least $`2^{j-1}`$ for $j\ge1$. At least $m$ choices recorded the same color and every pair of those choices has that color.

On those positions, in the original saved order, the matrix is equality or triangular. The former contradicts (3) and the latter contains the forbidden threshold. Question complementation and reordering can be performed by the decoder. Thus $`K\lt 2^l`$. The bound is deliberately coarse.

## One common report from boundedly many profiles

At $w=1$ every positive-weight rectangle of an optimal cover contains every pair of $P$, since dropping any positive weight would leave less than one at that pair. Finiteness ensures attainment, and nonemptiness gives $`P=X_0\times Z_0`$ for some nonempty sets. Fix any observer input $y$. All $`x\in X_0`$ are legal at exactly the same questions

```math
Z_y=\{z\in Z_0:Q(y,z)\}.
```

Restricting the second code to $y$ gives the one-bit matrix protocol above. Thus there are fewer than $`K_0=2^l`$ distinct profiles on $`Z_y`$ for every $y$. For each profile fix a representative supplier and for each pair of distinct profiles fix one separating question. Empty question sets have only one profile.

The supplier sends an odd number $R$ of independent first labels. The observer uses this **one block** to vote at every separating question for its own $y$. All are legal whenever a legal triple is being tested. Each vote errs with probability at most $`\exp(-R/18)`$ by the bounded independent sum estimate. Take $R$ depending only on $e$ such that

```math
K_0^2\exp(-R/18)\le (1/3-e)/2 .
```

On simultaneous accuracy the unique matching profile is the true one. Use an arbitrary profile if the tests are inconsistent. Now send the original second bit on the representative and $y$ with a **fresh** public tape. The reader runs the original second decoder on that bit and $z$. The representative is legal and has the same answer at every required question. Independence from the selection gives total error at most $`(1/3-e)/2+e\lt 1/3`$. The lengths are $`2R,1`$. No profile name, question or copy of $y$ is transmitted. If necessary round the finite mixture of deterministic chains to dyadics within the remaining error slack.

This proves the two sides of (1). The negative direction changes only a separate code on an existing obstruction. The positive direction uses the common question set at unit weight and leaves larger weights open.
