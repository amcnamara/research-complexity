# Estimating a word on a line for a late reader

Fix $`0\lt\eta\le 1/20`$. Write $`L=\log_3(1/\eta)`$ and $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$, with binary entropy in bits. The $m$ bits are arbitrary and their order is fixed. A unit read names one bit or the parity of adjacent bits. Each reply is independently correct with probability $3/4$. The observer may choose every read and when to stop based on previous replies. Work and coins are free. Only public coins and one fixed report of at most $q$ bits including control reach the reader before a single requested position is disclosed. The error bound $1/3$ must hold for each input and index fixed before coins.

Let $`T_m(\eta)`$ be the minimum maximum number of reads over all paths. Then $`t(\eta)=\lim_{m\to\infty}T_m(\eta)/m`$ exists and

```math
L-O(1)\ \le\ t(\eta)\ \le\ L+2\log_3 L+O(1). \qquad (1)
```

In particular the requested leading constant is **one**, the same as for [arbitrary pairs](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/return.md). The extra read types of the complete graph are unnecessary to first order. The construction uses only a vanishing fraction of positions as singleton locations.

## First test on three positions

With bits $`x_1,x_2,x_3`$ take the four measurements

```math
x_1,\quad x_1\oplus x_2,\quad x_2\oplus x_3,\quad x_3 .
```

The noiseless answers have even parity. Any single incorrect vote makes the check fail. Flipping any nonempty interval of bits changes just two answers, even for the whole interval. Missing the left singleton would let a prefix flip change only one answer. With neither singleton the global orientation is invisible. For a longer path the same identity holds by cancellation, and the prefix XOR through the $i$th measurement recovers bit $i$. This is a single parity check on the **measurements**. No edge joining the two physical endpoints is used.

This test suggests collecting about half of $L$ in log likelihood units on each measurement and retrying a block when its check fails. The [exact control](verification.md) also shows why an average error bound across positions needs care on a line.

## Lower bound for correlated decisions

Use a uniform input $X$ only for the converse. Sample all algorithm and reader tapes $W$ independently of the word and of the read noise. Couple the possible reader calls with the right marginals. Let $Z$ comprise $W$ and the full adaptive transcript, and let $`Y=Y(Z)`$ be the vector of answers obtained by evaluating the reader on **one** report at all positions. With $`d=d(X,Y)`$ the Hamming distance, $`\mathbb E d\le m/3`$. This does not require that any party know the entire word accurately.

We give the argument specialized from the [pair converse](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/converse.md). At a leaf $z$ let $`P_z`$ be the actual posterior of the truth. Multiply its probabilities by $`2^{-d(x,Y)}`$ and normalize by $`A_z=\mathbb E_{P_z}2^{-d(X,Y)}`$ to get $`Q_z`$. For fixed tapes there are at most $`2^q`$ possible answer words. Dropping the event selecting each one yields $`\mathbb E A_Z\le 2^q(3/4)^m`$ since the input is uniform. Jensen gives the following budget in nats.

```math
\mathbb E D(P_Z\Vert Q_Z)=\mathbb E\ln A_Z+(\ln 2)\mathbb E d\le q\ln 2+m\ln(3/4)+(m/3)\ln2\le m\eta\ln2 . \qquad (2)
```

Use the $`s=\lceil m/2\rceil`$ odd positions. Given the leaf and all even truths, the odd bits are independent under either law. In fact at the fixed leaf, the read choices and stopping decisions are prescribed by the observed prefixes. The likelihood is the product of the noise factors of the replies, each involving at most one remaining unknown. The extra tilt is also a product for the now fixed $Y$. These facts survive arbitrary interleaving and adaptation. We do not factor the decisions, the report errors or the unconditional posterior.

For odd $i$ write $`V_i`$ for the number of correct minus incorrect replies involving it. Flipping that bit reverses every involved noiseless reply, so the conditional odds of its true value against the opposite are $`3^{V_i}`$. In particular $`v_i=|V_i|`$ is fixed by the leaf and the even truths. If the conditional probability of error relative to $`Y_i`$ under $`P_z`$ is $p$, the tilt changes it to $`p/(2-p)`$. Its divergence cost is

```math
\ln(1-p/2)+p\ln2\ \ge\ p(1-p)/8\ \ge\ 3^{-v_i}/32 .
```

For the first inequality subtract the quadratic. The difference vanishes at both ends and has second derivative $`1/4-1/(2-p)^2\le0`$. The second uses $`p(1-p)=3^{-v_i}/(1+3^{-v_i})^2`$. Discard the nonnegative divergence on the even truths in (2) and add the conditional odd-coordinate costs. Jensen for a uniform odd position now gives

```math
\mathbb E\sum_{i\ \mathrm{odd}}3^{-v_i}\le32m\eta\ln2,\qquad \frac1s\mathbb E\sum_{i\ \mathrm{odd}}v_i\ge L-\log_3(32(m/s)\ln2).
```

The conditional mean signed score is $`v_i-2v_i/(1+3^{v_i})\ge v_i-1`$ by $`3^v\ge1+2v`$ for integer $`v\ge0`$. Every query touches at most one odd site, and a fresh correctness sign has mean $1/2$ conditional on the truth and the past. Summing with zeros after stopping gives, for a hard cap $T$,

```math
T\ \ge\ 2\mathbb E\sum_{i\ \mathrm{odd}}V_i\ \ge\ 2s\bigl(L-\log_3(64\ln2)-1\bigr). \qquad (3)
```

This proves the lower side of (1). For repeated disjoint paths of a fixed odd size $b$ the same proof selects $`(b+1)/2`$ sites per path. It forces the coefficient $`1+1/b`$ there.

## One block attempt

Choose $`b=\lceil L\rceil`$, $`k=b+1`$ and

```math
h=\left\lceil L/2+\log_3(4k)\right\rceil,\qquad \delta=3^{-h},\qquad k\delta\le\sqrt{\eta}/4 . \qquad (4)
```

Split the line into consecutive blocks of size $b$ and one shorter block if necessary. On a block of size $a$ use the $`a+1`$ measurements from the three-position test generalized to the two endpoint singletons and every adjacent parity inside. If $a=1$ take two separate votes on its singleton.

For each measurement start a new vote at zero. Read until the difference between counts of replies zero and one first reaches $`+h`$ or $`-h`$ and choose the winner. Each duration has a finite second moment. From any unfinished count, $`2h`$ consecutive correct replies suffice to finish and have probability $`(3/4)^{2h}`$ independently of the past. Under either truth, each wrong terminal prefix has likelihood $`3^{-h}`$ times its likelihood for the opposite truth. Summing over the disjoint prefixes bounds the error by $`\delta`$. The mean duration is at most $`2h`$ since the mean signed score is half the mean duration and the terminal score is at most $h$. This drift identity follows by summing each fresh sign times the indicator that another read is needed, using integrability.

Complete all votes. If their XOR is one, discard the attempt and retry this block from scratch. Otherwise decode the block by prefix XOR. All bounds on individual votes hold conditional on any previous finished votes and the fixed word, by fresh read noise. Therefore a union bound gives rejection probability at most $`k\delta`$. Any accepted error needs at least two wrong votes. For each ordered-in-time pair of specified votes the probability both are wrong is at most $`\delta^2`$ by conditioning on the past of the later vote. Summing over these pairs and the possible numbers of retries gives

```math
\Pr(\text{wrong block on acceptance})\le \frac{\binom{k}{2}\delta^2}{1-k\delta}\le \eta/24 . \qquad (5)
```

Even the two endpoints satisfy this error bound. There is no assumption that accepted votes are independent.

## Charging a single cap

Write $R$ for the read count of an attempt and $I$ for its rejection indicator. The uncapped block duration has the recursion $`S=R+IS'`$ with an independent fresh copy $`S'`$ for a fixed block word. Its mean is at most

```math
U=\frac{2hk}{1-k\delta}.
```

Its second moment is finite for fixed slack. Truncating to finitely many attempts gives a second moment bounded inductively by $`(\mathbb E R^2+2U\mathbb E R)/(1-k\delta)`$, then use monotone convergence. This allows dependence of $R$ on the check outcome.

Use independent fresh noise for each block, which one can realize by assigning independent infinite reply streams to the blocks. For each fixed word the uncapped total has mean at most $`\lceil m/b\rceil U`$ and variance $`O_\eta(m)`$, uniformly since there are finitely many block inputs at fixed slack. Stop before exceeding

```math
T=\left\lceil\lceil m/b\rceil U+m\right\rceil .
```

On timeout send a fixed valid index of the ordinary report length. By Chebyshev the timeout probability is at most $`\eta/16`$ for all sufficiently large $m$, uniformly over words. The implementation always respects $T$, even on an infinite sequence of rejected attempts in the uncapped experiment.

## Protecting each endpoint in compression

Relabellings that preserve adjacency cannot move endpoints to interior positions. To protect each fixed position, randomize **after** all physical measurements. Let $`\widehat X`$ be the private estimate. For $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$ fix a covering of the binary cube by radius-$`j`$ balls with at most

```math
K=\left\lceil (m+1)2^m/\binom{m}{j}\right\rceil
```

centers. Uniform independent random centers miss each point with probability at most $`e^{-(m+1)}`$, proving existence. The binomial estimate gives $`\log_2 K\le m(1-H_2(p))+O(\log m)`$. The derivative of $`H_2`$ is at most two on $`[p,1/3]`$, leaving $`m\eta/2`$ bits for rounding and overhead. Thus $`\lceil\log_2 K\rceil\le q`$ for sufficiently large $m$ at fixed slack.

On success, apply a fresh public uniform cyclic shift and then an independent public uniform XOR mask to the estimate. Send just the fixed-width index of a covering center using a fixed selection rule on the transformed estimate. The reader undoes the mask and shift for its position. Conditional on the entire acquisition and any fixed index, the transformed estimate is uniform and independent of the shifted index, which is also uniform. The probability of a compression error at that index is therefore at most $p$. A shift of a stored vector needs no physical wraparound read.

For each fixed word and index, union bound the error of the uncapped estimate, timeout and compression. By (5) this costs at most $`\eta/24+\eta/16+p\lt1/3`$. If a bounded fair tape is required, approximate the uniform shift law by a dyadic one within total variation $`\eta/16`$ and the bound still holds. All control fits the same report. No durations, chosen edges or failure flags reach the reader.

## Taking limits

Concatenation on subpaths adds maximum read budgets. The two report floors fit in the combined floor and the position selects a predetermined substring. Since all sufficiently large lengths are feasible, the per-bit optimum has a limit. For any fixed feasible length tile the line with copies and leave a remainder in a fixed finite interval of feasible lengths. Taking the upper limit and then the infimum over tile lengths gives the lower limit as well.

The construction gives $`t(\eta)\le U/b+1`$. By (4),

```math
U/b\le \frac{(1+1/b)(L+2\log_3(4k)+2)}{1-\sqrt{\eta}/4}=L+2\log_3 L+O(1).
```

Together with (3) this proves (1). For a fixed odd block size instead, use the same construction with that fixed $b$ and take lengths divisible by $b$. It meets the coefficient $`1+1/b`$ from (3), including $`4/3`$ on triples. Finally, with the index known before acquisition, a single read of the requested bit and one report bit give error $1/4$ whenever $`q\ge1`$. With zero reads the two answers are indistinguishable.
