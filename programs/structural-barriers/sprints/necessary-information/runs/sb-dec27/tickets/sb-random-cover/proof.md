# Fractional covers and the order of the two errors

**Decision on `chain`.** With exact separate codes the proposed bound holds. It still holds when only the second code has pointwise error. Allow that error in the first code and there are total functions with $w=1$ that violate the bound even with an exact second code. With both codes noisy the optimal separate lengths and the cover weight can all equal one while the optimal larger chain length tends to infinity.

## Contract

Fix finite nonempty $X,Y,Z$ and a Boolean answer on precisely $`P(x,z)\land Q(y,z)`$. A fractional cover consists of complete rectangles $`L_j\times R_j\subseteq P`$ with nonnegative weights of sum $`w\ge1`$. Each pair in $P$ has incident weight at least one. There are finitely many distinct rectangles. Separate protocols predict by

```math
D_{1,R}(\alpha_R(x),y,z),\qquad D_{2,S}(\beta_S(x,y),z)
```

with fixed lengths $`a\ge0`$ and $`b\ge1`$ respectively. The chain predicts by $`D_T(B_T(A_T(x),y),z)`$ with fixed lengths $p,q$. Only the observer sees the first message and only the reader sees the second. Maps and coins are public. Work and descriptions are free. All transmitted bits including padding are charged. No feedback, hidden state or other channels are available. The **same** protocol must attain success at least $2/3$ on **each fixed legal triple**, chosen before the coins. An exact code with probability one can be frozen, since there are finitely many triples. The public tape can supply independent copies of a given coin law.

## Exact first code

First take both codes exact and put $B=b$. Draw $`r=\lceil6w\rceil\le7w`$ rectangles independently with probabilities proportional to the weights. Even half these probabilities as lower bounds suffice. To use a finite fair tape, round each positive probability down to a multiple of a sufficiently small common dyadic step and give any spare mass to one rectangle. Each rounded probability can be kept at least half its original value. Write $`P_T`$ for the union of the sampled rectangles. For each fixed pair in $P$,

```math
\Pr[(x,z)\notin P_T]\le (1-1/(2w))^r\le e^{-3}\lt 1/10.
\qquad (1)
```

There is no simultaneous covering requirement. The empty domain is trivial.

### The charged header

Use the [counting argument from the deterministic check](https://github.com/amcnamara/research-complexity/blob/0d5193e125c12d110d43b73d3ddba2d9802d3a28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check/review.md) on this sample, allowing repeated tiles. In each class $`c=\alpha(x)`$ take the distinct masks of left incidences among the $r$ draws. Put

```math
k=\lceil\sqrt{r/B}\rceil,\qquad d=\lceil\sqrt{rB}\rceil.
```

Among $N$ residual masks, some union of a $k$-tuple with repetitions has at least $`N^k/2^r`$ preimages. If it contains $m$ residual masks, all entries of every such preimage come from these $m$, so $`m\ge N2^{-r/k}\ge N2^{-d}`$. Remove all contained masks together with all their suppliers as one group. Keep one supplier for each of the $k$ entries of the tuple as the group's representatives. Break all ties publicly. Each block of $`2^d`$ steps leaves less than half a positive starting count, by $`(1-2^{-d})^{2^d}\le e^{-1}`$. At most $`2^r`$ masks were present. Thus $`r2^d`$ group names suffice per class. Their fixed length $`\ell=d+\lceil\log_2 r\rceil\le 4\sqrt{rB}`$ follows from $`r\le d^2`$ and $`d\le2^{d-1}`$.

The supplier sends $c$ and the group name. The observer repeats this header and appends the $k$ second reports on the representatives and $y$. Given the sample, header and $z$, take the first representative $`x'`$ satisfying $`P_T(x',z)`$. Use fixed defaults for missing choices and unused names. On a covered pair, a witnessing tile belongs to the union of the tuple, so a choice exists. It satisfies $`P(x',z)`$ and the unchanged $`Q(y,z)`$. Exactness of the first code gives

```math
f(x',y,z)=D_1(c,y,z)=f(x,y,z).
```

The selected exact report therefore succeeds whenever the pair is covered. Counting the repeated header gives

```math
p=a+\ell\le a+4\sqrt{rB},\qquad
q=a+\ell+kB\le a+B+5\sqrt{rB}.
\qquad (2)
```

### Allow pointwise error in the second code

Now put $B=3b$. Use the same construction, appending three independent repetitions per representative. These three tapes may be reused across the entire list. They are independent of the sample. On a fixed input, conditional on any covering sample, the identity of the chosen representative is fixed **before** those tapes. If its individual success is $`v\ge2/3`$, majority succeeds with probability $`3v^2-2v^3\ge20/27`$. Total success is at least $`(9/10)(20/27)=2/3`$. Only the chosen report needs to be correct. Equation (2) gives the requested $`O(a+b+\sqrt{wb})`$ lengths in both cases.

### What happens to the former examples?

The [exact obstruction](https://github.com/amcnamara/research-complexity/blob/334664b7673381040ed5daff4fd39aa21c23e341/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover/proof.md) and its [review](https://github.com/amcnamara/research-complexity/blob/9b3630686248637309c4b7ec8ae30140dc18d9b1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-cover/review.md) use answer $`[V=G]`$. Ignore the supplier and send the public independent uniform two-bit color of $V$. Comparing to the color of $G$ succeeds with probability at least $3/4$. This leaves the deterministic result intact.

The square-root term is still needed for other tasks. On the [opening table](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md), take $`h\ge2`$, $`t=bh`$. Legality imposes $`x_{u'}=i`$ and $`u=u'`$, the question is $`(u',i,j)`$ and the answer is $`V_i[j]`$. The exact separate costs are $0,b$. The first relation has $th$ obvious tiles, one per row and symbol. Its **fractional** optimum is also $th$. Draw a uniform word, independent uniform row and bit, then use the required symbol. A nonempty rectangle mentioning $s$ distinct rows fixes one symbol on each, hence has mass at most $`s/(t h^s)\le1/(th)`$. Integrating the covering condition proves the lower bound. By the [public-coin table check](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/review.md), $`q\ge bh\,2^{-3p/t}/(54\ln 2)`$. Either $`p\ge t`$ or $`q\ge bh/(432\ln 2)`$. Thus $`\max(p,q)=\Omega(\sqrt{wb})`$ even allowing pointwise error in the chain.

## A total counterexample with a noisy first code

For $`h=2^n`$, $`n,t\ge1`$, write $`[h]=\{1,\ldots,h\}`$. Give the supplier $`x\in[h]^t`$, the observer $`(u,V)\in[t]\times\{0,1\}^h`$ and the reader $`i\in[h]`$. Both relations are full. The optimum cover weight is one. Define

```math
f(x,(u,V),i)=[x_u=i]\,V_i.
\qquad (3)
```

**Separate protocols.** For the first cut send one public random color bit per component. The receiver tests equality of $`x_u`$ and $i$ using that bit as described below and gates the answer by $`V_i`$. For the second cut the sender forms the label $`x_u`$ if $`V_{x_u}=1`$, and $`\bot`$ otherwise. Equality of this label to $i$ is the desired answer. All $h+1$ profiles occur, so the least exact second length is $`b=\lceil\log_2(h+1)\rceil=n+1`$. With pointwise error it suffices to send one color bit of the label.

Here is a one-bit equality test even with a finite fair tape. Pad the alphabet to size $`m\ge3`$ if necessary, color all its elements by independent fair bits, and let $`c=2^{1-m}`$ be the probability of a constant coloring. Accept only on a nonconstant coloring, a color match and a successful independent gate of dyadic probability $`\theta`$. Choose

```math
\frac{2}{3(1-c)}\lt\theta\lt
\min\left(1,\frac{1}{3(1/2-c)}\right).
```

The interval is nonempty since $`0\lt c\le1/4`$. Equal elements pass with probability $`\theta(1-c)\gt2/3`$ and unequal ones with $`\theta(1/2-c)\lt1/3`$. Unbounded public randomness is free here. For $t=1$ neither separate protocol can use zero bits, since the hidden input can change the answer at fixed visible arguments. For general $t$ the first cost is of order $t$. Restrict to two symbols, $i=1$ and all ones in $V$. The first cut now predicts any selected bit of a uniform $t$-bit word. For example, fix a seed with mean success at least $2/3$ and apply the squared-bias estimate below to obtain $`t\le18a\ln 2`$.

**Why substitution can fail.** Use instead the simpler two-bit uniform coloring and accept every color match. At $t=1$, $x=i=h$, $V$ all ones, the actual first decoder always succeeds. Replace $x$ by the least supplier with its color. On this triple even an exact second report for the replacement yields the right answer only if no earlier supplier collided, an event of probability $`(3/4)^{h-1}`$. With $k$ independent colors and equality of their tuples the probability is $`(1-4^{-k})^{h-1}`$, vanishing for each fixed $k$. Independent second tapes would still have the correct law for the chosen input. The failure is assuming that a random first transcript certifies equality of answers with an input selected from that transcript.

### A lower bound against every chain

Sample $X,U,V$ independently uniformly and set $`i=X_U`$. This correlation is solely a test of the total function. Averaging the pointwise guarantee, fix a tape with mean success at least $2/3$. For each possible first message $m$ and row $u$ let

```math
g_{mu}(i)=\mathbb E_V\big[2[D(B(m,(u,V)),i)=V_i]-1\big].
```

We have $`\mathbb E_X\sum_u g_{A(X)u}(X_u)\ge t/3`$. For each $m,u$ the squared-bias estimate is

```math
\sum_i g_{mu}(i)^2\le 2q\ln 2.
\qquad (4)
```

Indeed, give prediction $i$ for report $w'$ sign $`\sigma_i(w',V)`$ equal to $+1$ on agreement and $-1$ on disagreement. Write $`g_i=g_{mu}(i)`$. For fixed $w'$ the signs are independent and fair. The exponential moment of $`\sum_i g_i\sigma_i(w',V)`$ at one is at most $`\exp(\sum_i g_i^2/2)`$ by $`\cosh v\le e^{v^2/2}`$. The actual report may depend on all of $V$, so bound its exponential by the sum over $`2^q`$ reports. The actual mean score is $`\sum_i g_i^2`$. Jensen's inequality and logs give (4).

At **one row** the mean diagonal score is at least $1/3$. Squaring and summing over all first messages gives

```math
h/9\le\sum_i g_{A(i),1}(i)^2\le\sum_{m,i}g_{m1}(i)^2\le 2^p\,2q\ln 2,
\qquad q\ge \frac{h}{18\ln 2}\,2^{-p}.
\qquad (5)
```

At **arbitrary row count** the [checked table lemma](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) applies directly with a singleton bit dimension. Its formal statement allows arbitrary $t$, even though the earlier published curve takes $t=bh$. The reader here can ignore any extra copy of the row in that lemma. For completeness, take $`s=3((p/t)\ln 2+\ln 3)`$. For $`-1\le v\le1`$,

```math
e^{sv}\le (3/2)(1+e^s v^2).
```

For nonpositive $v$ this is immediate. Otherwise the terms of degree at least two sum to at most $`e^s v^2`$ and $`sv\le(1+e^s v^2)/2`$ since $`s e^{-s/2}\le 2/e`$. Jensen, summing over the menu of first messages, independence of the word coordinates for each fixed message, and (4) give

```math
e^{st/3}
\le \sum_m\prod_u \mathbb E_{i}\exp(sg_{mu}(i))
\le 2^p\left[\frac32\left(1+e^s\,\frac{2q\ln 2}{h}\right)\right]^t.
```

The left side is $`2^p3^t`$, so

```math
q\ge\frac{h}{54\ln 2}\,2^{-3p/t}.
\qquad (6)
```

No amplification or conditioning on a correctly decoded first message enters this converse.

### Two different failures of the proposed bound

* **Both noisy.** Take $t=1$. Then $a=b=w=1$, while (5) forces $`\max(p,q)=\Omega(n)`$. For example $`p\lt n/2`$ forces $`q\ge2^{n/2}/(18\ln 2)`$. Sending the full symbol then the exact label costs $n,n+1$. Thus the larger length is optimally $`\Theta(n)`$. No finite bound in the three parameters alone survives.
* **Exact second.** Take $t=n$ and use $a=n$, $b=n+1$, $w=1$. The proposed bound is linear in $n$. If $`p\lt n^2/6`$, (6) gives $`q\ge2^{n/2}/(54\ln 2)`$. Otherwise $`p\ge n^2/6`$. The full word and then the exact label attain $n^2,n+1$. The optimal larger length is $`\Theta(n^2)`$.

### Comparison with the table exponent

For $t=1$, (5) is tight up to absolute constants for each $`p\ge1`$. At one bit forward the one-bit color and all of $V$ to the reader. For $`p\ge2`$ send a two-bit color and $`d=\min(n,p-2)`$ leading bits of the zero-based symbol. The observer forwards the color and the $`2^{n-d}`$ entries of $V$ with that prefix. The reader rejects a color mismatch and otherwise looks up the suffix of $i$. Equality is always handled correctly and inequality errs at most $1/4$. At $p=0$ even the two choices of supplier at an all-ones table with a fixed question are indistinguishable. At any feasible budget $`q\ge1`$ since the answer can vary at fixed $i$.

For $t=n$, (6) also gives the right exponent for $`p\ge2t`$. Pay two bits per row for independent uniform colors of the supplier symbols. Activate $`J=\lfloor t/3\rfloor+1`$ rows by a public random cyclic shift. Each inclusion probability can exceed $1/3$, even after sufficiently fine dyadic rounding of the uniform shift since $`J/t\gt1/3`$. Send the $d$ leading bits of every active symbol in the public row order, where

```math
d=\min(n,\lfloor(p-2t)/J\rfloor).
```

At row $u$ the observer forwards the color, **one activity flag** and the corresponding $`2^{n-d}`$-bit block, padded with zeros on inactivity. The reader has no row input. It rejects a color mismatch, otherwise uses the suffix on activity and a fresh fair guess on inactivity. On the diagonal this succeeds with probability at least $`1/2+(1/3)/2=2/3`$. Off the diagonal even a completely wrong response on color match costs at most $1/4$. For $`p\le nt/3`$, the difference $`3p/t-(p-2t)/J`$ is at most $`(3J-t)n/(3J)+2t/J\le9`$ since $t=n$. Above that point use monotonicity of the available prefix length. Including the floor, $`d\ge\min(n,3p/t)-10`$. Therefore $`q=3+2^{n-d}=O(1+h2^{-3p/t})`$. This explains the different coefficients in (5) and (6) without extrapolating the earlier table's row convention.

## What amplification can recover with an exact second code

There is a general upper bound $`p\le\lceil 6w\rceil+(72b+1)a`$, $q=b$. At $w=1$ the first summand can be omitted. For a nonempty relation at that weight every positive rectangle contains every legal pair, so $P$ itself is a rectangle.

In general sample as in (1). Send the entire $r$-bit left incidence mask of $x$. The observer now knows the set $C$ of questions covered for this $x$, by taking the union of the specified right sides. At weight one use the right side of the single rectangle on participating suppliers. For fixed $y$ restrict each of the $`2^b`$ possible second decoder profiles to questions in $C$ satisfying $`Q(y,z)`$. Pick one distinguishing question for each pair of different restricted profiles. These choices depend only on the sample, mask, maps and $y$.

Send also $`k=72b+1`$ independent first messages, with tapes independent of the sample. At each distinguishing question the observer uses majority to predict the true bit. These are all legal queries at a participating $x$. For one such question, if $E$ is the number of errors, $`\mathbb E 2^E\le(4/3)^k`$. Thus the chance of a majority error is at most $`(8/9)^{k/2}\le e^{-k/18}`$. Conditional on the sample and actual input, a union bound puts any failure below $`2^{2b}e^{-4b}\lt1/10`$. On success, the true second label is consistent, and **every** consistent label agrees with it throughout the restricted domain. Send any consistent label, with a default if none exists. The usual second decoder works with probability at least $`(9/10)^2\gt2/3`$ on the fixed triple.

Hence the cost of order $ab$ at weight one is sufficient and necessary in the balanced growing regime above. This prices the worst communication loss, without asserting that every protocol uses repetitions. The mask term need not be sharp for larger weights. The entire result concerns the prescribed access order. Giving the observer the question in (3) before it reports, for example, allows it to send the predicted answer from the first cut.

## Verification scope

Run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/verify.sh` from the checkout root with the pinned Lean 4.19.0 toolchain and a built Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [script](verify.sh) extracts the prior `Choice.lean` from commit `558727e7d40f1b3c4dd4248b03ce48a6d1459e49`. [Sampling.lean](Sampling.lean) checks the majority polynomial bound and the actual header and report composition given coverage mass, representative legality and class preservation, exact first decoding and amplified correctness on independent finite uniform tapes. [Counter.lean](Counter.lean) checks the arbitrary-row reduction and the single-row inequality after fixing a good average seed. With `--trust=0` and warnings as errors, all four new theorems report only `propext`, `Classical.choice` and `Quot.sound`. The combinatorial constructions, sampling law, majority interpretation, public-coin averaging, bit accounting and parameter consequences are mathematical arguments here. Independent review and priority remain separate.
