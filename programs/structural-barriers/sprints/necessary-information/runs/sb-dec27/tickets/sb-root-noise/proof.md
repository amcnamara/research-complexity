# A square-root bound up to one logarithm

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** Take finite alphabets and a partial Boolean function with nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Let $w$ be the minimum fractional weight covering $P$ by complete rectangles inside $P$. Suppose $`D_1(\alpha(x),y,z)`$ uses at most two bits with pointwise error at most $1/3$, and $`D_2(\beta(x,y),z)`$ uses at most one bit exactly. Then a chain

```math
D(B(A(x),y),z)
```

achieves pointwise error at most $1/3$ with **both lengths** $`O(\sqrt w\log(w+2))`$. Public randomness is independent of each fixed input. Descriptions and local computation are free. Costs are fixed binary maxima including flags and padding. Only the displayed arguments and the public tape are available.

The [power saving](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/proof.md) charged a table with a growing number of branches and had to tolerate weak tiles and conflicting true pairs. The [return lemma](returns.md) gives a constant number of branches and eliminates both types of exception on a common large set. I use the [four-label sign test](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md) and retain a simpler version of the [graph and overlap argument](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/proof.md#communicating-the-exceptions). The new conversion awaits independent review.

## Scores from the two separate codes

Fix $`n\ge1`$ tiles $`L_i\times R_i\subseteq P`$, possibly repeated. First restrict the guarantee to legal triples with $`(x,z)`$ in their union. Pad the codes, complete the maps by defaults and fix one exact tape throughout by finiteness. The questions

```math
E=\{z:D_2(0,z)\ne D_2(1,z)\}
```

admit inversion of the exact decoder. On $E$ the target after inversion is the sign $`b(x,y)\in\{-1,1\}`$ of its transmitted bit, common to all legal such questions for the pair. The reader can undo the inversion. Off $E$ the reader already knows the answer.

Write $`S(x)=\{i:x\in L_i\}`$ for true indices and $`I(y)=\{i:R_i\cap E\cap Q_y\ne\varnothing\}`$ for active ones, where $`Q_y=\{z:Q(y,z)\}`$. Choose one question in this intersection for every active index and observer. Write $`d_i(y)`$ for the four first-decoder predictions at that question after inversion, in signs, as functions of the first tape. Use arbitrary signs if inactive. Let $`f(x)`$ be the four indicators of the first label on the same tape. The inner product sums over labels and averages over tapes, which can be identified by their induced finite maps. Then $`\|f(x)\|=1`$, $`\|d_i(y)\|=2`$, and

```math
i\in S(x)\cap I(y)\ \Longrightarrow\space
 b(x,y)\langle f(x),d_i(y)\rangle\ge1/3 .
\qquad (1)
```

Indeed the chosen question is legal by completeness. This holds at every pair, including pairs of probability zero in what follows.

Fix an arbitrary test distribution on the covered legal triples with $`z\in E`$. If the restriction is empty use defaults. Use only the $`X,Y`$ marginal in the following construction. We will obtain a uniform length bound and advantage at least $1/100$ under this law.

## A common set of reliable scores

Apply [the two precisions and stopping rule](returns.md#different-precisions-in-the-two-directions) with the designated forward block below. At each transcript $C$, let $`U=(X,C)`$, $`V=(Y,C)`$, let $`P_0`$ take conditional means of functions of $U$ given $V$, and set

```math
T=P_0^*P_0,\quad h_k=T^k f=F_{2k},\quad H=h_K,\quad g=P_0 H,
\qquad K=10^{10}.
```

The supplier knows the $`h_k`$ at its input and branch, the observer knows $g$ at its input and branch. The transcript is an auxiliary construction. We account for its full simulation below.

At stopping take the family of $`n^2`$ events $`A_{ij}=\{u=(x,c): i,j\in S(x)\}`$, including repeats. The [return conclusion](returns.md#returning-through-the-same-set-at-every-step) gives a set $D$ with complement mass below $`10^{-9}`$. For every $`u=(x,c)\in D`$, any $`i,j\in S(x)`$, any $`y'`$ activating both and any $`1\le k\le K`$, the two scores

```math
\langle h_k(u),d_i(y')\rangle,\qquad \langle h_k(u),d_j(y')\rangle
\qquad (2)
```

have the same sign and magnitude at least $13/40$ each. Indeed take directions $`d_i(y')/2,d_j(y')/2`$. A common endpoint returns to $`A_{ij}`$, so (1) applies there with a common sign. Each score changes by at most $`4K\tau=0.0004`$, leaving $`1/3-4K\tau\gt13/40`$. Taking $`j=i`$ handles singles. At step zero (1) suffices. The sign in (2) can depend on $k$. We next ensure persistence for the actual observer.

## When to use a predicted sign

Here are the details of the [sign test](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#enforcing-both-properties-together). At each proposed stage the designated supplier block consists of a flag for

```math
D_0=\{u:\|h_k(u)-h_{k+1}(u)\|\lt3/10\text{ for every }1\le k\lt K\}
```

and $`O(\log(n+1))`$ hyperplane bits on $`f,h_1`$ as in the lemma. Fix the planes for the old distribution at that stage so that except on mass at most $`10^{-5}`$, the observer estimates **all** the scores $`s_i^k=\langle h_k(U),d_i(Y)\rangle`$, $`k=0,1`$, within $`10^{-3}`$. This uses $n$ unit directions $`d_i(Y)/2`$ and half that tolerance before rescaling.

Use the stopping stage. Select the first index whose two estimates have opposite signs and magnitudes at least $8/25$ each. Proceed precisely on the flag with **no** selection. The following probability calculation precedes the restriction to $D$.

* The self-adjoint contraction $T$ has spectrum in $`[0,1]`$. Subtracting the constant vector with entries $1/4$ from $f$ leaves squared norm $3/4$ and preserves the successive differences. At eigenvalue $`0\le t\lt1`$ the sum of $`t^{2k}(1-t)^2`$ over $`k\ge1`$ is $`t^2(1-t)/(1+t)\le t(1-t^2)/4\lt1/10`$. At one all differences vanish. Hence the expected sum of squared differences is at most $3/40$. Markov gives $`\Pr[D_0]\ge1/6`$.
* Extend the observer by the designated block alone. The supplier already knows it. Write $`P'_0,T'`$ for the corresponding operators. By the small projection gain in the lemma and contraction on returning to $U$, $`\|(T'-T)f\|_2^2\le10^{-100}`$. Except on mass at most $`4\cdot10^{-94}`$, all step-one scores thus change by at most $`10^{-3}`$. Both sides now know the flag, so the extended kernel restricted to $`D_0`$ is exactly the one for the conditioned law.
* Conditional on $`D_0`$, test whether a fresh first label, decoded using the selected index and the same fresh tape, gives the estimated step-zero sign. Reject on no selection. Write $p,r$ for the probabilities of acceptance with $f$ and $`T'f`$, respectively, using the extended observer. The [resampling inequality](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#a-bound-for-an-observer-selected-test) gives $`p-4r/3\le1/6`$. Indeed on each fresh tape the four coordinates of $`P'_0(I-4T'/3)f`$ sum to $-1/3$ and have total mean squared norm at most $1/9$ by $`1-9t(1-4t/3)^2=(1-t)(1-4t)^2`$. Cauchy–Schwarz gives expected sum of absolute values at most $2/3$, hence expected sum of positive parts at most $1/6$. This bounds any such observer-selected test.
* On accurate selections both opposing margins, with the second taken at $`T'f`$, reach at least $0.318$. The contribution at this start and observer, averaged over the fresh tape, is at least $`(1+0.318)/2-4(1-0.318)/6=613/3000`$. On no selection it is zero and in any case at least $-4/3$. Conditional on the flag, the combined probability of inaccuracy is below $`10^{-4}`$. Selection on $5/6$ or more of the flagged mass would therefore violate the inequality.

Consequently the probability of proceeding is at least $1/36$. On proceeding with accurate original estimates and $`U\in D`$, every true active index retains the sign $`b(X,Y)`$ from step zero to step $K$. Indeed a change at the first step would cause selection since $`13/40-10^{-3}\gt8/25`$. Later consecutive scores differ by less than $`2(3/10)\lt 2(13/40)`$ on the flag. We use the original $`h_k`$ throughout this deduction.

## Sending a short answer for every question

For distinct indices define the conflict at vector $a$ by

```math
c_{ij}(a)=\max\left(\{0\}\cup
\{\min(s\langle a,d_i(y')\rangle,-s\langle a,d_j(y')\rangle):
 i,j\in I(y'),\ s\in\{-1,1\}\}\right).
```

Set $`c_{ii}=0`$. These functions are symmetric and $2$-Lipschitz. Both parties use all possible $`y'`$ in this public definition. On $D$ every true pair has zero conflict at $H$, by (2). Also

```math
\mathbb E\|H-g\|^2=\langle H,(I-T)H\rangle
\le\max_{0\le t\le1} t^{2K}(1-t)\le1/(2K+1),
```

by the first $`2K+1`$ terms of the geometric sum. Except with probability at most $`2\cdot10^{-6}`$ the distance is at most $0.005$, so **all** conflicts differ by at most $0.01$ between the two sides.

Fix any integer $`1\le t\le n`$. The supplier flags failure off $D$. On the remaining starts use the following lists.

1. Starting with all indices, while a true index has more than $t$ remaining neighbors with conflict at least $0.20$ at $H$, name it as an anchor and remove those neighbors. No true index is removed. Each step removes more than $t$ indices, so the supplier sends at most $`\lfloor n/t\rfloor`$ anchor names.
2. The observer removes neighbors of these anchors at conflict at least $0.18$ at $g$. Among the remaining indices, simultaneously delete those having more than $t$ remaining neighbors at conflict at least $0.24$ at $g$. On the distance event the first deletions include all supplier deletions and miss every true index. Any true index removed in the simultaneous step would still have had more than $t$ neighbors at the supplier threshold at termination. This is impossible.
3. Of the survivors keep active indices with $`|\langle g,d_i(y)\rangle|\ge0.30`$. Label each by the sign of this score. On proceeding with accurate estimates and the distance event, all true active indices are kept with the correct sign, since $`13/40-0.01\gt0.30`$. Opposite labels give conflict at least $0.30$ at $g$, using the current observer. If both signs occur each class has size at most $t$.
4. Compare each kept pair with $`R_i\cap R_j\cap E\cap Q_y\ne\varnothing`$ at one fixed question in the intersection, by a majority of fresh first-code predictions after inversion. The supplier sends one block of $`O(\log(n+1))`$ bits for all these comparisons. For a fixed input the union bound over at most $`n^2`$ pairs and independent repetitions put the probability of any error on legal comparisons below $`10^{-5}`$. Simultaneously discard each index disagreeing with any incident comparison. Every comparison incident to a true index is legal with the common target, so all true active indices survive on success. Any survivor covering the actual question agrees with a true covering index, since they were compared if distinct.

The report gives one default sign and the indices of the opposite sign, at most $t$ names. Use the sole sign when unanimous. The reader reverses the default if a listed right side contains its question, then undoes the inversion. A true covering index exists for every required triple. Thus the reader is correct under the stated good events. Use an independent fair guess on abstention, a failure flag or an empty final list. Define unused cases arbitrarily within budget.

## From the auxiliary transcript to a chain

At the stopping stage send the designated block and use the original forecasts. All previous stages were deterministic, with a fixed schedule and lengths for the law. For **each** reverse string the supplier tabulates the entire forward transcript, the stopping block, membership flag and anchor list, using $x$ and the hypothesized earlier reverse bits. Fill impossible branches by defaults. The observer with $y$ follows its own choices through the table. The overlap block uses fresh coins and goes in the first message once. The number of reverse bits $R$ is an absolute constant by the lemma, however large. No reverse message is sent.

With $`\lceil\log_2(n+1)\rceil`$ bits per name including a blank, padding and all control, the two lengths are bounded respectively by

```math
O\big(2^R(1+n/t)\log(n+1)\big),\qquad
O\big((1+t)\log(n+1)\big).
\qquad (3)
```

Take $`t=\lceil\sqrt n\rceil`$. Before the extra failure flag, proceeding has probability at least $1/36$. Inaccurate estimates, missing $D$, excessive distance and erroneous legal comparisons together cost less than $`10^{-4}`$. The average success, including the fair guesses, is at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$.

At fixed maxima the inputs and deterministic chains are finite. Fix remaining coins by averaging separately for each law. Finite minimax gives a mixture with the advantage pointwise. Approximate the mixture by dyadic weights retaining advantage $1/200$ and take a constant odd number of independent repetitions to reach error at most $1/8$. Concatenate the first messages, then the reports, with majority at the reader. This preserves (3) up to absolute factors.

Finally sample $`n=\lceil8w\rceil`$ tiles independently using public coins. Use dyadic probabilities at least half the normalized optimal cover weights, by rounding up from half with sufficiently fine precision and allocating leftover mass. Each fixed legal pair is missed with probability at most $`(1-1/(2w))^n\le e^{-4}`$. Use the appropriate mixture for the sampled list with fresh coins. The total error is at most $`e^{-4}+1/8\lt1/3`$. Since $`w\ge1`$, (3) gives the claimed lengths. Neither the sampling cost in public randomness nor the descriptions enter either message.
