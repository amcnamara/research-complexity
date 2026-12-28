# One successful receiver as a change of measure

Use the [spanning fractions and notation](rank.md). For a nonnegative density $q$ of mean one supported on the full-rank event $G$, put $`\mathbb E_q H=\mathbb E[qH]`$, defining the integrand to be zero off $G$. The key estimate, uniform for $4\le K\le N-4$ and $K\le a\le b\lt N$, is

```math
\mathbb E_{f_a}\log f_b \ \ge\ (1/2-o(1)) C_{ab}. \qquad (1)
```

It is essential here that the error is **relative to the pair covariance**, which can be exponentially small. Both counts can vary with $N$. No repetitions are assumed.

## Counts near the full set

Suppose $`d=N-b\le N^{1/5}`$. On $G$ expand the log at $1+\delta=1/\nu$. For any such density bounded by 16,

```math
\mathbb E_q\log f_b
\ge \log(1+\delta)+\frac{\mathbb E_q f_b-1-\delta}{1+\delta}-o(\delta). \qquad (2)
```

Indeed for $0\lt x\le4$ with $-\log x\le r_b$ the remainder at a point between one and two is bounded in absolute value by $O(r_b)$ times the squared deviation. This follows from the second derivative for $x\ge1/2$ and the log bound for smaller $x$. We have $`\mathbb E[\mathbf1_G(f_b-1-\delta)^2]=V_b-\delta`$, so (2) follows from (2) of [the count estimates](rank.md#a-count-missing-few-positions).

At $q=f_a$, (2) bounds the left side of (1) below by $`C_{ab}/(1+\delta)-o(\delta)`$, since $\log(1+\delta)\ge\delta/(1+\delta)$. Recall $\delta\le1/15$ and $`C_{ab}\ge\delta`$. Thus this proves (1), with factor $1-o(1)$ when $D=N-K\to\infty$.

## The second moment after weighting

For the rest of this note take $`d\gt N^{1/5}`$. In the decomposition $f_b-1=H_b-W_b$ of [the rank estimates](rank.md#the-other-counts), the rank-one part satisfies

```math
\mathbb E f_a W_b^2
\le V_b^{(1)}+\frac{F(a)}{F(a-1)} C_{ab}^2 . \qquad (3)
```

To see this, multiply the two rank-one expansions. The constant term is $`V_b^{(1)}`$. Terms of rank one in the product have nonnegative coefficients and pair with nonpositive coefficients of $f_a$. The only possible positive correction has rank two. For nonempty row sets $B,C$ and two distinct directions, the combined matrix has row support $B\cup C$ since the directions are linearly independent. Upper bound the correction by

```math
\frac{S^2}{D_a(2)F(b)^2}
\sum_{B,C\ne\varnothing} P_b(B) P_b(C)P_a(B\cup C).
```

This overcounts by allowing equal supports and using $S^2$ for the count of direction pairs. Condition on a uniform $a$-set $A$. The sum is the mean of the square of $`\sum_{\varnothing\ne B\subseteq A}P_b(B)`$, which depends only on $a$. That inner sum is $\mathbb E F(I)$ for independent sets of sizes $a,b$. Substitution gives (3) with only the rank-one contribution to $`C_{ab}`$, proving the stated inequality.

By Cauchy, $`C_{ab}^2\le V_a V_b=o(V_b)`$ from (3) of [the rank estimates](rank.md). The density $f_a$ is bounded by four and $\mathbb E H_b^2=o(V_b)$. The triangle inequality in the weighted second moment now gives

```math
\mathbb E_{f_a}(f_b-1)^2\le(1+o(1))V_b . \qquad (4)
```

## Fourth moment on the spanning event

We prove

```math
r_b\,\mathbb E[\mathbf1_G W_b^4]=o(V_b). \qquad (5)
```

For any centered function $Z$ of a uniform $N$-bit word with character coefficients $z_A$, put $v=\mathbb E Z^2=\sum_A z_A^2$. For the sum over the nonzero directions $u$ in dimension $K$,

```math
\mathbb E\left(\sum_{u\ne0} Z(Xu)\right)^4
\le S\mathbb E Z^4+O(S^2v^2)+S^3\sum_A z_A^4 . \qquad (6)
```

Here are the cases. Equal directions give the first term, and two pairs of distinct directions cost at most $3S^2v^2$ by independence. A singleton direction outside the span of the others gives zero. With three distinct directions the only remaining possibility is $u,u,w,u+w$. There are at most $12S^2$ such ordered terms. Their absolute expectations are bounded by

```math
\sum_B z_B^2 \sum_A |z_A z_{A\mathbin{\triangle}B}|\le v^2 ,
```

by orthogonality followed by Cauchy. For four distinct directions the only remaining possibility is a single relation summing all four to zero. Indeed at most three distinct nonzero vectors lie in a plane, and a three-term relation would leave a singleton outside. The first three determine the fourth and orthogonality forces all four row supports equal. This proves (6).

### The term with four distinct directions

First use $Z=Z_b$ and write $`v_b=\mathbb E Z_b^2=V_b^{(1)}/S`$. If $I_2,I_4$ denote the intersection sizes of respectively two and four independent uniform $b$-sets, the last term of (6) divided by $S v_b$ equals

```math
\frac{S^2}{F(b)^2}\frac{\mathbb E F(I_4)}{\mathbb E F(I_2)} .
```

For $`b\le N^{14/25}`$ the ratio of expectations is at most $(b/N)^2$, by summing $P_b(A)^4$ and $P_b(A)^2$ over nonempty sets. Its product with $r_b\le1+b\log N$ tends to zero.

For larger $b$, tilt the law of $I_2$ by $F(I_2)$. Since $\mathbb E I_2=b^2/N$, Jensen bounds the tilted probability of $I_2\lt b^2/(2N)$ by $`2^{b^2/(2N)}/(2^{b^2/N}-1)`$. At $I_2=j\ge1$ applying even one more independent mask gives

```math
\frac{\mathbb E[F(I_4)\mid I_2=j]}{F(j)}
\le\frac{(1+b/N)^j-1}{2^j-1}
\le \exp(-jd/(2N)).
```

Use the inclusion probabilities of specified subsets. On $j\ge b^2/(2N)$ this is at most $\exp(-b^2d/(4N^2))$. Both error bounds vanish even after multiplication by $r_b$, since $`b^2/N\ge N^{3/25}`$ and either $d\ge N/2$ or $b\ge N/2$ and $`d\gt N^{1/5}`$. The middle term of (6) is also negligible by $r_b S v_b\le r_b V_b=o(1)$.

### The term with one direction

For $`b\le N^{1/10}`$ let $t$ be the number of ones of a uniform word. Except on an event of probability at most $`2e^{-2 N^{1/3}}`$, $`|t-N/2|\le N^{2/3}`$ by the elementary binomial tail bound. On this event of concentration each factor $(N-t-l)/(N-l)$ for $0\le l\lt b$ equals $`(1+O(N^{-1/3}))/2`$. Thus $`|Z_b|=O(2^{-b}b N^{-1/3})`$ there. Bound the fourth power by the square times this squared bound. On the exceptional set use $`|Z_b|\le1`$ and $`v_b\ge2^{-2b} b^2/N`$. It follows that $r_b\mathbb E Z_b^4=o(v_b)$.

Next suppose $`b\gt N^{1/10}`$ and $`d\gt N^{14/25}`$. When $t\ge 10(N/b)\log N$ the fraction of $b$-subsets supported on zeros is at most $`(1-t/N)^b\le N^{-10}`$. Again use the small supremum to bound the fourth moment by a small multiple of the second. The exceptional probability is at most $`2^{-N+O((N/b)\log^2 N)}`$ by counting words. On the other hand

```math
v_b\ge 2^{-2b}(2^{b^2/N}-1)
=2^{-N+d^2/N}(1-2^{-b^2/N}).
```

For $b\le N/2$ the exponent gain $d^2/N$ is at least $N/4$ and $(N/b)\log^2 N=o(N)$. For $b\gt N/2$ the gain is at least $`N^{3/25}`$ and the error is $O(\log^2 N)$. The last factor in the lower bound is bounded below by a constant times $1/N$. This proves the same fourth moment estimate.

Finally let $`N^{1/5}\lt d\le N^{14/25}`$. A zero word may dominate the unconditional fourth moment. Replace $Z_b$ by the centered function

```math
Z'_b(z)=Z_b(z)-\frac{2^b}{F(b)}(\mathbf1_{\{z=0\}}-2^{-N}).
```

Its absolute value is $`O(d/N+2^{-b})`$, since for a nonzero word the random $b$-set must miss at least one prescribed one. Its second moment is $O(v_b)$ by the preceding lower bound $`v_b\gg2^{-N}`$. Thus $r_b\mathbb E (Z'_b)^4=o(v_b)$, using $d^3\log N/N^2=o(1)$. The middle term in (6) remains negligible. Each nonconstant coefficient changes by $`O(2^{-N})`$, so the last term is at most eight times the former one plus $`O(S^3 2^{-3N})`$ by the fourth-power inequality. Relative to $S v_b$ this additional error is $`O(2^{-2D})`$. On $G$, $Xu\ne0$ for every nonzero $u$, so replacing all summands only shifts the sum by $`O(S2^{-N})`$. The fourth power of that shift divided by $S v_b$ is $`O(2^{-3D})`$. Both errors remain negligible since $`D\ge d\gt N^{1/5}`$. Another fourth-power inequality proves (5).

## Finish the log bound

Write $Y=f_b-1$. For every fixed $0\lt\eta\lt1/2$,

```math
r_b\,\mathbb E[\mathbf1_G Y^2\mathbf1_{\{|Y|\gt\eta\}}]
\le 4 r_b\mathbb E H_b^2 + 16\eta^{-2}r_b\mathbb E[\mathbf1_G W_b^4]=o(V_b).
```

Indeed either $`|H_b|\ge|Y|/2`$ or $`|W_b|\ge|Y|/2`$. The same little-oh estimate holds under the density $f_a$. On $`|Y|\le\eta`$ the cost $Y-\log(1+Y)$ is at most $Y^2/(2(1-\eta)^2)$ by Taylor's formula. Elsewhere on $G$ it is $O(r_b Y^2)$. Apply (4) and then let $\eta$ decrease to zero. This gives

```math
\mathbb E_{f_a}\log f_b
\ge C_{ab}-(1/2+o(1))V_b
\ge (1/2-o(1))C_{ab}.
```

This proves (1). It is an averaged estimate for a complete matrix. No condition on a previously exposed prefix or an arbitrary fixed pattern enters the argument.
## A consequence with any number of receivers

Order the nonfull counts $K\le m_1\le\cdots\le m_L\lt N$. Conditional on $X$ the masks are independent, so if $T$ is the actual simultaneous spanning probability, put

```math
U=\frac{T}{\prod_i s_{m_i}}-1
=\mathbb E_{f_{m_1}}\prod_{j=2}^L f_{m_j}-1
\ \ge\ \sum_{j=2}^L\mathbb E_{f_{m_1}}\log f_{m_j}
\ \ge\ (1/2-o(1))\sum_{j=2}^L C_{m_1 m_j} .
```

Use $x-1\ge\log x$ on the common positive support. The error factor is independent of $L$ because it was uniform for each pair before summation.

## Controls

[Log.lean](Log.lean) verifies the squared tail implication, a Cauchy bound for translation by symmetric difference expressed for any permutation, and the aggregation of individual log gains on a finite support. It leaves the moment and probability calculations to the hand proof.

[moments.py](moments.py) tests (3) and a lower bound on the ratio in (1) for every ordered choice $K\le a\le b\le N$ in four small examples. This includes dimensions outside the range needed in the proof. The program enumerates the image of each full column rank matrix by its unique reduced basis, with equal conditional probability. A subset fails precisely when it misses the support of at least one nonzero image word. Counting those words with multiplicity gives the rank-one statistic independently of the character calculation. The program uses rational arithmetic including a lower bound for the log by its odd series in $(x-1)/(x+1)$ through degree nineteen with a geometric remainder.

| $N$ | $K$ | Subspaces | Pairs | Minimum certified log gain divided by covariance, rounded down to millionths |
|---|---|---|---|---|
| 5 | 2 | 155 | 10 | 597066 |
| 6 | 3 | 1395 | 10 | 602459 |
| 7 | 4 | 11811 | 10 | 614304 |
| 8 | 4 | 200787 | 15 | 590774 |

These are finite controls only. No threshold for (1) is inferred from them.
