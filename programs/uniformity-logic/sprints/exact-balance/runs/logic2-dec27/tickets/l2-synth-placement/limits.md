# Literal placement and the limits of conditional accuracy

SYNTH · [Transfer](transfer.md) · [Finite algebra](Limits.lean) · [Exact controls](rare.py)

## Where the literal rule loses accuracy

Assume the [same ceiling and input laws](pairs.md#the-available-positive-measure). In this section take $`bt\le n/4`$, so every visible pattern fits. Use [PRIOR's placement](https://github.com/amcnamara/research-complexity/blob/8470a4dc0a4550dfed4d1e6c201875eb7b4a9277/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-order/placement.md#returning-the-visible-names-to-prescribed-classes) unchanged, denoting its unnormalized tables by $`q^0`$. This is (4) of [the transfer](transfer.md) with weight one. The following calculations isolate the effect of conditioning on centre colours.

Let $c$ prescribe the $r$ nonisolate centres of $S$, with $a$ of the colour of a new nonisolate $x$, whose capacity is $A$. Use $`\sigma=-1`$ for winner, $`+1`$ for loser. Let $`m_c`$ be the total of $`q^0_S`$. By the placement average and the signed fresh-name calculation,

```math
 \begin{aligned}
 \overline{q^0}_S&=p_S,\qquad m_c=\frac{L[I_c]}{\pi(c)},\\[0pt]
 m_{c'}-m_c&=\frac{\sigma\,\Delta[I_c]}{2\pi(c)(A-a)},\\[0pt]
 \left\|\left.q^0_{S\cup\{x\}}\right|_S-q^0_S\right\|_1
 &=|m_{c'}-m_c|\le\frac{g}{2\pi(c)(A-a)} .
 \end{aligned}
 \qquad (1)
```

Indeed the mass recurrence follows by summing the colour of the extra name over all $`N-r`$ possibilities, fixing only the centre pattern. For the norm identity keep each named answer separately. Formula (7) of [the transfer](transfer.md#removing-one-name) with weight one has the same sign on every fresh case and gives zero difference on an already visible $x$. Adding the isolate costs zero. The reciprocal in (1) involves just the **centre** pattern despite using every rim name in the construction.

Average over a uniform prescribed partition. Equivalently use a uniform injection of the queried nonisolates into a fixed partition. Given $c$, the two possible extension probabilities are the residual capacities divided by $`N-r`$. They cancel their respective factors $`A-a`$ in (1). Averaging over $c$ cancels $`\pi(c)`$, so the expected absolute restriction sum is **exactly**

```math
 \frac{g}{N-r}.
 \qquad (2)
```

Along a fixed chain from the empty set the expected absolute normalization error is therefore at most $`u_r=g\sum_{i=0}^{r-1}1/(N-i)`$. The unnormalized re-average is exact. When each table is normalized, the re-average changes by at most $`u_r/2`$ in total variation. This follows by averaging the individual normalization costs even when all the errors point in different directions.

For clarity, the least $`m_c`$ occurs at all winners. For two patterns differing in one position, delete that position and apply the two signs in (1). Along the all-winner sequence the ratios $`\Delta[I_c]/\pi(c)`$ are nonincreasing. The same counting identity now inserts the extra factor $`n-2B`$ and subtracts

```math
 \frac{L[I_c(n-2B)^2]}{2\pi(c)(H-r)}\ge0
```

by the residual [centred inequality](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md). Hence each total is at least $`1-rg/(2(H-r+1))`$. When this is at least $`1/2`$ throughout, the mean normalized one-name total variation is at most $`2g/(N-r)`$ by [rescaling](transfer.md#normalization-computation-and-scope). These average estimates alone give no such worst-case conclusion for the literal rule.

## Exponential loss at an easy yes size

Take an [initial-acceptance square](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank) of size $n$, uniformly named off the isolate. Mix it with probability $`\lambda`$ of a uniformly named path on the $N$ nonisolates beside the same isolate. The path has no checked hub, hence empty order and no nonisolate winner. Both are actual graph laws satisfying every input constraint apart from a potential mean requirement. Thus $`g=\lambda(n-2)`$.

Prescribe $`r\ge1`$ losers and set $`\pi=(J)_r/(N)_r`$. Their table has total $`1-\lambda+\lambda/\pi`$. On adding a prescribed winner all path contributions vanish. The balanced part restricts exactly by PRIOR. Its parent support is disjoint from the path part since every centre of the square sees a degree-three hub within the fixed radius, and a path has none. Consequently

```math
 |m_c-1|=\lambda(1/\pi-1),\qquad
 |m_{c'}-m_c|=\lambda/\pi,\qquad
 {\rm TV}\big(\widehat q^0_S,\left.\widehat q^0_{S\cup\{x\}}\right|_S\big)
 =\frac{\lambda/\pi}{1-\lambda+\lambda/\pi}.
 \qquad (3)
```

With $`\lambda=\pi`$ the last quantity exceeds $`1/2`$. Since $`\pi\le2^{1-r}`$ by bounding every factor after the first by $`1/2`$, $r$ proportional to $`j+1`$ gives superpolynomial amplification in $`n=2c_0 S(j)^2`$, with $`c_0`$ the fixed compiler constant. This also shows the scale of (1) is attained. The paired rule of [the transfer](transfer.md) suppresses the path term on every nonempty nonisolate query, since it requires both colours. This example disproves a bound for the literal rule only.

## Conditioning can still lose one unit of total variation

The paired guarantee compares full tables. Given a parent event $E$ of positive mass in both parent and projected child, restriction TV $`\tau`$ gives conditional TV at most $`2\tau/p_{\rm parent}(E)`$ by restricting the measures to $E$ and rescaling. One cannot replace this by a bound tending to zero uniformly in $E$ for this construction, even at a fixed query count.

**A comparison on actual ordered squares.** Under each of the two base families below, add an invariant mixture of total mass $`\lambda=2^{-n}`$ of two further experiments. Both use two copies of a smaller true accepting square with both original isolates removed. Supply a single common isolate and fill the surplus with paths. Tie the roots across the copies by their actual row numbers. Within an experiment both copies have the same side. Every observed step, inverse, tie and wrap therefore passes the [joint preorder tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) on all names. The components are genuine induced pieces at the new size. The guard and one-isolate tests hold. Tail ballots in the copies are unchanged and no filler wins.

1. In experiment $s$ the order $`m_s`$ of one smaller square including its former isolate is a fixed large constant. Use edges and one three-vertex path for the filler. Its order $`n-1-2(m_s-1)`$ is odd and eventually large.
2. In experiment $l$ take a smaller accepted order $`m_l`$ with $`m_l/n`$ bounded away from zero and below $`1/4`$. Such orders come from the initial-acceptance progression. Consecutive orders have ratio tending to $`2^{2d}`$ for fixed schedule exponent $d$. For example take the largest order at most $`n/8`$. Use three-vertex paths for filler, replacing the last one by a four- or five-vertex path if needed.

In each experiment $i$ use uniform naming off the isolate. Then $`T_i=m_i-2`$ nonisolates win and $`U_i=N-T_i`$ lose. The number of winners is greater than four. Prescribe **three losing centres**. Let $E$ require the first two to be distinct checked first-column roots outside the first row, **tied in the observed order**. For the second base family add one local condition to $E$ as specified below. Let $D$ test whether the third centre lies in a component consisting of a single edge.

* On the easy accepting progression the base is the true uniformly named square. It cannot realize $E$, since only one first-column root occurs in each row. No further test in $E$ is needed.
* On the [rejected stream progression](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md#proof) use the exact laws claimed at that pin. Add to $E$ the condition that the third centre belongs to a component of two or three vertices. This kills both the original signed part and the entire correction on $E$ and all its refinements. Indeed each cell remains internally connected through its hubs, arms and tail even at the cut joins. The [correction's path](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/copies.md#a-probability-family-for-the-correction) has at least $`2c_0 S(j)`$ vertices. These statements concern the support before summing signed contributions. In particular the argument does not take a posterior under signed weights.

The added experiments have positive mass on $E$. The three-centre paired unnormalized mass $`w_i`$ of $E$ under experiment $i$ alone is positive. To compute it put $`s_i`$ for the side of a copy and $`f_i`$ for the number of eligible third slots after the first two. This is $`U_i-2`$ in the first case and the number of filler vertices in components of size two or three in the second case. Then

```math
 w_i=\frac{2(s_i-1)f_i}{(J)_3}\frac{(T_i)_3}{(H)_3}.
 \qquad (4)
```

There are two orientations of the tied pair per noninitial row. Average over the unprescribed rim as in (4) of [the transfer](transfer.md#placement-and-re-averaging), keeping the three centres fixed. A further prescribed loser multiplies this mass after projection by

```math
 \rho_i=\frac{(U_i-3)(T_i-3)}{(J-3)(H-3)}.
 \qquad (5)
```

Indeed conditional on the three slots the additional uniform name has $`U_i-3`$ losing slots available among $`N-3`$. Divide by the prescribed fraction $`(J-3)/(N-3)`$ and append the extra winner factor in the paired rule. This count averages over every occurrence of the fourth name, even when it is seen already in the three balls. It applies with $D$ also imposed, since that is a property of the third slot alone. All sets here have at most four centres and require no ball deletion.

Put $`R_0=\lfloor\sqrt n\rfloor`$ and use conditional mixture weight $`R_0 w_l/(w_s+R_0 w_l)`$ for experiment $s$ within the added mass. On $E$ the odds of $s$ against $l$ in the normalized parent are $`R_0`$. In the projected normalized child the odds are $`R_0\rho_s/\rho_l`$. The normalizers cancel within each conditional law. Since $`\rho_s=\Theta(1/n)`$ and $`\rho_l=\Theta(1)`$, these odds tend to infinity and zero respectively. Within $s$ the conditional probability of $D$ tends to one in both laws. Within $l$ it is zero. **The two laws conditioned on $E$ have total variation tending to one.** Their unconditional errors still vanish. The added contribution to the mean deficit is at most $`n\lambda`$ and to the square at most $`n^2\lambda`$. In the first case $`\lambda`$ can be made arbitrarily smaller without changing the odds.

The example concerns these output tables. An algorithm on the easy yes progression could return the balanced solution directly. Nor does the example constrain fixed queries chosen only on branches of large conditional probability.

## Finite calculations and scope

[rare.py](rare.py) tests 34,286 literal edges and 3,647 exact partition averages using actual urn counts, twenty path mixtures and 128 conditional odds comparisons. These are arithmetic controls with reduced constants. For the largest tested side ratio $`2^{22}`$ the separation seen by $D$ exceeded $`0.997`$ in every case. At ratio $`2^{16}`$ with small side 23 and cell constant 259 it was below $`0.89`$, so a uniform $`0.9`$ claim at that earlier scale fails. [Limits.lean](Limits.lean) checks the two-colour average after cancellation, the amplification inequality, the odds update and two domination facts used for the scalar transfer. The compiler, the rejected inputs and the asymptotics require the hand arguments.
