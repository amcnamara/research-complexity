# When noisy reports still permit bounded chains

**Alignment supplement, 28 December 2026. Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** This extends the [one-bit unit-weight argument](https://github.com/amcnamara/research-complexity/blob/b10f7e1269673ec0bfad7e0d18aaa7f2cc4cec0b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/proof.md). The changes are arbitrary fixed alphabet size, logarithmic cost in the inverse error gap, and two ways to handle overlapping rectangles at arbitrary fractional weight.

## Statement

Take a finite Boolean task with nonempty domain exactly $`P(x,z)\land Q(y,z)`$. The minimum fractional cover of $P$ by rectangles contained in $P$ has weight $w$. Each pair needs coverage at least one. There are separate public-coin procedures

* $`D_1(A_1(x),y,z)`$ using $`a\ge2`$ bits at pointwise error at most $`1/3`$,
* $`D_2(B_2(x,y),z)`$ using at most $`M\ge2`$ possible messages per tape at pointwise error at most $e$.

A chain $`D(B(A(x),y),z)`$ must have pointwise error at most $`1/3`$. Write $`p,q`$ for its fixed binary maximum lengths including padding and control. Descriptions and local work are free. All public tapes are independent of the input. Set

```math
b=\lceil\log_2 M\rceil,\quad
\lambda=\frac{2}{M+\sqrt M},\quad
u=\lambda/2,\quad
E_M=\frac{1}{M(1+\lambda)} .
\qquad (1)
```

For the full binary budget take $`M=2^b`$. For other $M$ the alphabet cap is an extra premise. For example $`E_2=(3+\sqrt2)/14`$ and $`E_4=3/16`$.

If $`\epsilon=E_M-e\gt0`$, put $`L=\log_2(1/\epsilon)`$. Either of the following pairs is achievable, with constants depending only on $M$.

```math
\begin{array}{ll}
p=O_M(w+aL), & q=b,\\[0pt]
p=O_M(a(\log_2(w+1)+L)), & q=O_M(w).
\end{array}
\qquad (2)
```

For $`w=1`$ and fixed $`a,M`$, the worst optimal larger length is $`\Theta_{a,M}(L)`$ as $`\epsilon`$ tends to zero. If $`e\ge E_M`$, that supremum is infinite already at $`w=1,a=2`$.

The proposed threshold concerns uniform boundedness. It leaves the sharp growth with $w$ open for general noisy reports. Neither pair in (2) aims to optimize the balanced cost in the exact case.

## A supporting line for equality

On $N$ symbols fix the tape of an arbitrary equality procedure with at most $M$ messages. Include empty classes in its list of message fractions $`s_i`$. Write $d$ for acceptance on a uniform diagonal pair and $v$ for acceptance on two independent uniform symbols. For each question, accepting its own class contributes $`(\lambda-s_i)/N`$ to $`\lambda d-v`$. Other accepted classes cannot increase it. Therefore

```math
\lambda d-v
\le \sum_i s_i(\lambda-s_i)_+
\le \lambda-1/M=(M-1)u^2 .
\qquad (3)
```

If all terms are positive, use $`\sum_i s_i^2\ge1/M`$. Otherwise each of at most $`M-1`$ positive terms is at most $`u^2`$ by completing the square. Averaging over tapes gives $`d\ge1-e`$ and $`v\le e+1/N`$ in expectation, hence

```math
(1+\lambda)e\ge 1/M-1/N .
\qquad (4)
```

Two types of public colorings attain the limiting obstruction. The sender sends its color. In the first mode color independently and uniformly with $M$ colors and accept equal colors. In the second mode give each symbol independently one of $`M-1`$ ordinary colors of probability $u$ each, or a reserved color of probability $`1-(M-1)u=1/\sqrt M`$. Accept only equal ordinary colors. Use mode two with probability $`\tau=\sqrt M E_M`$. This is in $`(0,1)`$ and the errors are

```math
\tau/\sqrt M=E_M,\qquad
(1-\tau)/M+\tau(M-1)u^2=E_M .
\qquad (5)
```

For a quantitative finite version pad $`N=h+1`$ symbols, $`h\ge M`$, to the next multiple $H$ of $M$, allowing $`H=N`$. Use a uniform balanced coloring in mode one. Its unequal-pair collision probability is $`(H/M-1)/(H-1)`$. This saves $`2s`$ in total unequal-pair error, where

```math
s=\frac{(1-\tau)(1-1/M)}{2(H-1)}.
```

Decrease the probability of mode two to $`\tau-s`$. Indeed $`s/\tau\le (\sqrt M(1+\lambda)-1)/(2M)\lt1`$ since $`H-1\ge M`$ and $`\lambda\lt1`$. Diagonal error drops by $`s/\sqrt M`$ and unequal-pair error increases by at most $s$ from its improved value. Approximate this finite distribution over maps by dyadic probabilities within $`s/(2\sqrt M)`$ in total variation. Both errors are now at most

```math
E_M-\frac{s}{2\sqrt M}
\le E_M-\frac{c_M}{h},\qquad
c_M=\frac{(1-\tau)(1-1/M)}{8\sqrt M},
\qquad (6)
```

using $`H-1\le2h`$. The mode is public. Fair tape length can grow with $h$.

## Why the gap costs bits even under redesign

Use the [total family and codebook bound](https://github.com/amcnamara/research-complexity/blob/e1e545f581145e712c90109aa4e81b89db55a0b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md#a-lower-bound-against-every-chain) with $`F(x,V,i)=[x=i]V_i`$, $`x,i\in[h]`$ and $V$ an arbitrary binary word of length $h$. Both predicates are full. Two public color bits for $x$ with acceptance gated by a match at $i$ and $`V_i=1`$ give first error at most $`1/4`$. The second cut tests equality of $i$ with $x$ if $`V_x=1`$, and with the extra symbol otherwise. Apply (6).

For any chain fix a tape good on average on independent uniform $`X,V`$ with $`i=X`$. For each nonempty first class $C$, at most $`2^q`$ reader answer words on $C$ are available. A given word scores a sum of $`|C|`$ independent fair signs against $V$, one for a match and minus one for a miss. Its exponential moment at $`t\gt0`$ is at most $`\exp(|C|t^2/2)`$. Bound the exponential of the maximum by the sum, take logarithms and use Jensen. Minimizing $`q\ln(2)/t+|C|t/2`$ bounds the expected maximum by $`\sqrt{2|C|q\ln 2}`$, also by a limit for $`q=0`$. The observer cannot depend on the index inside $C$. Summing and using Cauchy–Schwarz gives

```math
h/3\le\sum_C\sqrt{2|C|q\ln2}
\le\sqrt{2^{p+1}h q\ln 2},\qquad
2^p q \ge h/(18\ln 2).
\qquad (7)
```

Take $h$ arbitrarily large at the endpoint. Just below it take $`h=\lfloor c_M/\epsilon\rfloor`$ for sufficiently small $`\epsilon`$. Thus $`p+\log_2 q\ge L-O_M(1)`$ and the larger maximum costs at least order $L$.

## Total restrictions have polynomially many profiles

Consider a total Boolean matrix with the second protocol. A profile is a row of answers to all questions. We need an upper bound $K$ on the number of distinct profiles independent of the number of questions. For $`e\lt E_M`$ we claim

```math
K\le (1/\epsilon)^{O_M(1)} .
\qquad (8)
```

First exclude a square threshold $`[i\ge j]`$ of size $`2^k`$ with $`k=9M+1`$. Use a uniform $k$-bit input in binary order starting at zero. To predict bit $r$ ask the threshold with the true preceding bits followed by a one and trailing zeros. Its answer is bit $r$. For a fixed message $m$ and tape the score $`S_m`$ summed over these predictions has second moment $k$. Each signed correctness term has conditional mean zero given the preceding bits, so the cross terms vanish. Even selecting a message after seeing the entire input, the expected score is at most

```math
\mathbb E\sqrt{\sum_m S_m^2}\le\sqrt{Mk}.
```

Averaging over tapes, pointwise accuracy requires at least $`k(1-2e)\gt k/3\gt\sqrt{Mk}`$. Here $`E_M\lt1/3`$ for every $`M\ge2`$. Transpose of this threshold is obtained by reversing both orders. Complementing answers is free.

Now retain one copy of each profile and transpose the matrix so these profiles are distinct columns. Both shattering dimensions are less than $`2^k`$. Indeed, all prefixes on an ordered set of that size would give the excluded threshold in one of the two orientations. Apply [Tomáš Hons, A Polynomial Ramsey Statement for Bounded VC-dimension, Theorem 3](https://arxiv.org/pdf/2502.20461#page=2). With $K$ distinct columns this supplies a square of side at least order $`K^{c}`$ for some $`c\gt0`$ depending only on $M$, constant separately above, on and below the diagonal, with at least two different entries among the three constants. Undoing the transpose preserves this property. If the off-diagonal constants differ, reversing both orders or complementing outputs as needed gives a threshold. Otherwise we have equality or its complement, so its side is at most $`1/((1+\lambda)\epsilon)`$ by (4). This proves (8). For no questions allow a single empty profile. The external theorem supplies the polynomial dependence. The elementary extraction in the one-bit proof only needs minor changes for mere finiteness.

## Two protocols on the same sample

Write $`\gamma=1/3-E_M\gt0`$. Draw

```math
n=\lceil w\ln(4/\gamma)\rceil
```

public rectangles $`X_j\times Z_j`$ independently with replacement from an optimal fractional cover normalized by $w$. A fixed legal pair $`(x,z)`$ is missed with probability at most $`\exp(-n/w)\le\gamma/4`$. For fixed $y$ let $`T_j`$ be the part of $`Z_j`$ satisfying $`Q(y,z)`$. Each $`X_j\times T_j`$ is total for that observer. Fix all representative and testing choices deterministically given the indicated sets and $y$.

Send one block of $R$ independent first messages. For a list of at most $`J^2`$ questions fixed independently of this block, choose the least odd $`R\ge18\ln(4J^2/\gamma)`$. At each legal question a majority vote is wrong with probability at most $`\exp(-R/18)`$ by the independent bounded sum bound. With probability at least $`1-\gamma/4`$ **every legal vote on the list** is correct. No independence between questions is needed. Define any missing decoder values arbitrarily.

### One second label

The supplier includes $n$ additional bits for membership in the $`X_j`$. For the received mask all suppliers giving it are legal at every question in the union of the indicated $`T_j`$. Apply (8) to this total restriction with the original second procedure at the fixed $y$. Take one representative per profile and one separating question per distinct pair. Use $`J=K`$. On accurate votes the unique matching profile is the true one. Send the original second label for that representative and $y$ using a fresh public tape. The reader uses its original decoder without the mask. If selection fails use a fixed default. This costs $`p=n+aR`$ and $`q=b`$.

### No mask

For each tile separately form its at most $K$ profiles on $`T_j`$ and keep one representative per profile. Use $`J=nK`$. For **each pair** of listed profiles, including pairs within one tile, check whether they disagree somewhere on the intersection of their question sets. If so choose one such disagreement and put its question on the test list for both profiles. All lists together use at most $`J^2`$ questions. The observer discards a profile if it disagrees with any vote on its own list.

1. Whenever $`x\in X_j`$, the true profile for that tile survives on the event of correct legal votes. Every question testing it lies in $`T_j`$ and is legal.
2. All survivors agree everywhere on each common domain. Any conflicting pair would have received the same vote at a chosen disagreement, eliminating at least one. This holds even for votes on illegal questions.
3. Keep any one survivor per nonempty list of survivors. For each tile send a presence bit and a fresh second label for the retained representative and $y$, using fixed padding for an absent tile. The reader takes the first present tile with $`z\in Z_j`$. It needs no access to $y$. At a legal triple this implies $`z\in T_j`$. If the sample hits, a true profile was present at a covering tile and every possible selection at $z$ gives its correct answer before second-code noise.

Consequently $`p=aR`$ and $`q=n(1+b)`$. Choose a default for no hit. In both protocols selection is independent of the fresh second tapes. On the two good events the chosen representative is legal and agrees at the actual question, so total error is at most $`e+\gamma/2\lt1/3`$. Round finite distributions on deterministic chains to dyadics within the remaining slack if needed. Substitution of (8) gives (2).

**Failure control.** Two singleton left sides have respective right sides $`\{u,v,r\}`$ and $`\{u,v,s\}`$. Use one observer with all questions allowed. Only the first row at $v$ is one. Each private question requires its own unit of weight, and the two tiles attain weight two. With both tiles sampled in this order, choosing the first available row fails at the second supplier and $v$. Comparing the rows only at $u$ also fails. A disagreement at $v$ is essential.

## Verification and remaining checks

Run `python3 -B profile_threshold.py` from this directory. Exact integer comparisons test (3) on 65,754 ordered class counts with up to five labels and twenty symbols. Rational checks cover 1,161 finite mixtures for square alphabets. On a two-tile domain with one supplier on both tiles, all 1,024 Boolean tables and all votes off the legal domain give 5,120 cases. Every retained answer at a legal question agrees. Always choosing the first available untested representative makes 4,096 individual answer errors.

These are finite controls. The proof is written, with the polynomial extraction imported. Independent review should test (3) for decoders that accept multiple classes, the shattering orientation, and whether selection leaks the fresh tape. Priority remains open. No class consequence is claimed.
