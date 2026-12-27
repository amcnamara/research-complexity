# From exact pairs to vanishing batch loss

**Candidate theorem.** A vanishing fraction of wrong rows always suffices. Write $`Q_P=h/2+\Delta`$ for the optimal exact deterministic pair and singleton report length. On every family in the question, $`\Delta=o(h)`$. For all sufficiently large $h$, one can use

```math
b=\left\lfloor 9\cdot 2^{18}(D-1)\frac{\Delta}{h}\right\rfloor,
\qquad q\le\frac{63}{128}h+O(\log h)\le\frac h2 .
\qquad (1)
```

The constant in the allowance is conservative. This gives $`b=o(D)`$. A simpler choice of allowance below gives $`q\le h/2+o(h)`$ with singletons exact on every draw.

There is also a sharp leading cost **when the vanishing allowance can be chosen**. Every $`b=o(D)`$ requires $`q\ge(2^{-3/2}-o(1))h`$. For any such integer sequence with

```math
\frac{(D-1)\Delta}{h(b+1)}\longrightarrow0,
\qquad (2)
```

the optimum is $`(2^{-3/2}+o(1))h`$. Condition (2) is sufficient. We do not claim it is necessary for that rate or that all sublinear allowances work.

## Model

There are $h$ rows, all singletons and $h$ distinct batches of common size $`D\to\infty`$. Each row occurs in $D$ batches and no pair occurs twice. The supplier privately sends $h$ bits about $`x\in[h]^h`$ before learning the request. The observer sees this message, the request $S$ and an arbitrary table $`V\in\{0,1\}^h`$. The reader sees $S$, the addressed entries $`(x_u)_{u\in S}`$ and one fixed-length report of $q$ bits including all control. Public maps and work are free. The maps may be optimized separately in each problem.

In the exact deterministic problem, every singleton and pair occurring together in some batch must be answered exactly for either late choice. In the batch problem, for **each** fixed word, table and request, compare all late answers to $`V_{x_u}`$ on the same draw of independent public coins seen by all parties. Require probability at least $2/3$ of at most $b$ wrong rows on a batch or none on a singleton. Repetitions count by row.

## The partition input

Join distinct co-occurring rows by an edge. Equal pair requests encode singletons, and the two orders of any edge can use its canonical order. Thus this graph has the contract of [sb-partitions](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md). The singleton lower bound gives $`\Delta\ge0`$. Indeed a largest supplier cell has at least $`(h/2)^h`$ words, and each row in that cell allows at most $`Q_P`$ possible indices by varying the table bits at those indices.

Set

```math
\tau=\ln(1+2\Delta/h)+7(1+\ln h)/h=o(1).
```

The [partition criterion](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#one-fixed-exceptional-set) gives a fixed set $Z$ of $z=o(h)$ exceptional rows and a public law on partitions of the remaining rows, with maximum block size $B=o(h)$ on every draw and separation probability at most $`\eta=o(1)`$ on each remaining edge.

We will also use its adjustable parameters. For any $`t\ge\sqrt{512\tau}`$ and $`\eta\gt0`$ we may take

```math
B\le th,\qquad z/h\le 16\tau/(t\eta).
\qquad (3)
```

To see this, take threshold $`T=th`$ and $`L=h\tau`$ in the [split construction, (3) and (4)](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#random-splits-with-a-cost-at-each-endpoint). Its nonnegative expected row charges have sum at most $`8h\tau/t`$ and upper bound each separation probability by the sum at the two endpoints. Set aside the rows with charge greater than $`\eta/2`$. Restricting the partition after the draw introduces no new separations. This is the only structural input about optimal pair codes.

## Finite transfer

Suppose such $`Z,B,\eta`$ are given, using $`B\ge1`$ when there are ordinary rows. Choose $`0\lt f,p\le1`$ satisfying

```math
(fh+B)\log_2(1/p)+\log_2\binom hz+\log_2(1+h\ln h)\le h .
\qquad (4)
```

There is a fixed-length protocol of report length at most

```math
q\le \lceil ph\rceil+B+z+c_h,\qquad
c_h=\lceil\log_2(1+h\ln3)\rceil .
\qquad (5)
```

For a request with $a$ ordinary rows, success is certain if $a=0$ and otherwise has probability at least

```math
f\left(1-\frac{\eta(a-1)}{b+1}\right).
\qquad (6)
```

Use $b=0$ in (6) for a singleton. These estimates need no regularity, linearity, or restriction on the number of requests.

**Activate whole blocks.** Sample the partition from the public tape. Lay out the ordinary blocks consecutively in any fixed public order on a circle of $h$ places, padding with $z$ unused places. Choose a uniform starting place and take $`r=\lceil fh\rceil`$ consecutive places. Activate each block whose **first** place lies in this interval. Conditional on the partition each block has activation probability $`r/h\ge f`$. All its rows lie in the interval extended forward by $`B-1`$ places. Consequently the total number of active rows is at most $`r+B-1\le fh+B`$ on every outcome, including wraparound. If there are no ordinary rows activate nothing. This draw precedes the request.

**Cover all words at each public outcome.** One candidate private message describes a random choice of the following lists, mutually independent.

* A single uniform $z$-subset of $`[h]`$ serves all exceptional rows.
* Each active block gets its own uniform $`\ell`$-subset of $`[h]`$, with $`\ell=\min\{h,\lceil ph\rceil+B\}`$. Inactive blocks have no requirements.

Fix a word. The exceptional list contains its required letters with probability at least $`1/\binom hz`$, since they fit in at least one such subset, including when $z=0$. If an active block needs $d$ distinct letters, $`d\le B`$, then its list contains them with probability one when $`\ell=h`$ and otherwise with probability

```math
\prod_{i=0}^{d-1}\frac{\ell-i}{h-i}\ge p^d .
```

Repeated letters within a block reduce $d$. Repeated letters in different blocks still use independent lists. The total number of required ordinary letters counted over blocks is at most the active row count. The chance of covering the word is therefore at least $`P=p^{fh+B}/\binom hz`$.

Among $`2^h`$ independent candidate messages, the probability of missing some word is at most $`h^h\exp(-2^hP)\le e^{-1}`$ by (4). Fix a successful collection for this public outcome. There are finitely many outcomes and public descriptions are free. The supplier sends the $h$-bit name of a covering choice before the request is revealed.

**One decoder.** Always preserve the whole exceptional list. If there are ordinary requested rows, fix the first in row order as pivot. Add its block list if active. The observer knows both lists from the public outcome and the private message. Their union has at most $`K=z+\ell`$ indices. As in the [common decoder argument](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#reverse-direction-and-one-common-decoder), fix $`2^{K+c_h}`$ binary tables containing an extension of every partial assignment on at most $K$ positions. Independent uniform tables fail with probability at most $`3^h\exp(-2^{c_h})\lt1`$. The observer sends the first name agreeing with $V$ on the union. The reader answers from that named table at its own addressed entries. No list, active set, pivot, exception flag or supplier identifier needs to be transmitted to the reader. This proves (5).

**One success event.** Every requested exceptional row is correct, even if the request lies entirely in $Z$. For $`a\ge1`$, let $Y$ count ordinary requested rows outside the pivot block. They all co-occur with the pivot, so $`\mathbb E Y\le\eta(a-1)`$ for the fixed request. The probability that $Y$ exceeds $b$ is at most $`\eta(a-1)/(b+1)`$. On each partition with $`Y\le b`$, activation of the pivot block suffices and has conditional probability at least $f$. Every possible mistake is then among those $Y$ rows. This proves (6) without assuming independence of mistakes at repeated entries.

## Three choices of parameters

**Basic transfer.** Use the partition criterion as stated, so $`z,B=o(h)`$ and $`\eta=o(1)`$. Set $f=1$ and

```math
b=\lfloor 3\eta(D-1)\rfloor,\qquad
p=2^{-(h-\log_2\binom hz-\log_2(1+h\ln h))/(fh+B)} .
\qquad (7)
```

For $`z=o(h)`$, $`\log_2\binom hz\le hH_2(z/h)=o(h)`$ by the binomial expansion, where $`H_2`$ is binary entropy. Thus $`p\to1/2`$ and (4) holds eventually. Equations (5) and (6) give $`q\le h/2+o(h)`$, $`b=o(D)`$ and success at least $2/3$. Every singleton is always correct. This alone answers the question.

**Linear dependence on pair excess.** Choose

```math
t=1/32,\qquad \eta=2^{16}\tau,\qquad f=3/4,\qquad p=29/64.
```

Eventually (3) gives $`B\le h/32`$ and $`z\le h/128`$. Since $`(64/29)^6\lt2^7`$ and $`H_2(1/128)\le 9/128`$, the first two terms of (4) divided by $h$ are at most

```math
\frac{25}{32}\frac76+\frac9{128}=\frac{377}{384}\lt1 .
```

Here $`H_2(u)\le u\log_2(1/u)+2u`$ follows from $`-(1-u)\ln(1-u)\le u`$. Equation (4) follows for large $h$. Equation (5) gives the cost in (1), since $`29/64+1/32+1/128=63/128`$.

It suffices that $`b+1\ge 9\eta(D-1)`$ because $`(3/4)(1-1/9)=2/3`$. No repeated pair gives $`D(D-1)\le h-1`$ by counting the other rows paired with any given row. Thus $`D(1+\ln h)/h=o(1)`$. Put $`u=9\cdot 2^{17}(D-1)\Delta/h`$. By $`\ln(1+x)\le x`$,

```math
9\eta(D-1)\le u+o(1).
```

The choice $`b=\lfloor2u\rfloor`$ satisfies $`b+1\ge\max\{1,2u\}\ge u+1/2`$, as needed. This proves (1) including the case of zero allowance when the excess is sufficiently small.

**Best leading rate.** Suppose $`b=o(D)`$ satisfies (2). Set

```math
t=\left(\frac{\tau(D-1)}{b+1}\right)^{1/3},
\qquad \eta=\frac{\tau}{t^2},\qquad
f=\frac{2}{3(1-t)} .
\qquad (8)
```

Then $`t\to0`$ by the same degree bound. Eventually $`t\ge\tau^{1/3}\ge\sqrt{512\tau}`$, $`0\lt f\le1`$, and (3) gives $`B/h\le t`$, $`z/h\le16t`$. Now $`\eta(D-1)/(b+1)=t`$, so (6) is at least $2/3$. Take $p$ from (7) with this $f$. We have $`f\to2/3`$, $`p\to2^{-3/2}`$ and (5) gives the desired upper bound. Such allowances always exist, for example $`b=\lfloor(D-1)\sqrt{\tau}\rfloor`$.

## Converse for every vanishing allowance

This part uses regularity alone. It specializes the [common-report test of sb-batch-loss](https://github.com/amcnamara/research-complexity/blob/fcc40e0e01ff9431ef93083d126b00e71a03c872/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md#converse-on-a-single-batch) to counting constant columns. Suppose along a subsequence $`q/h\le R\lt 2^{-3/2}`$. Fix $`R\lt\rho\lt 2^{-3/2}`$ and $`3/2\lt c\lt\min\{2,\log_2(1/\rho)\}`$. Take $`0\lt\epsilon\lt 2/3-1/c`$.

**Count tuples for one message and slot.** Fix a public tape, private message and batch. A tuple $`y\in[h]^D`$ is good if the fraction of uniform tables on which it gets at most $b$ wrong rows is at least $`\epsilon`$. The reader uses the tuple, request, tape and report. One may give it the private message too. Extend its rule to any tuple that cannot occur with this message.

Choose $`\lambda=(\rho-R)/2`$ and a fixed positive integer $K$ with $`K\lambda\ge 4`$. Sample a report class with its mass among all tables. Count failure on classes smaller than $`2^{h-q-\lambda h}`$, losing at most $`2^{-\lambda h}`$ in mass. In a retained class sample $K$ independent uniform tables. For each good tuple the chance that all pass is at least $`(\epsilon/2)^K`$ for large $h$ by convexity of the $K$th power applied to the conditional success fraction, set to zero on discarded classes.

Call a column constant when all $K$ tables agree there. In each retained class the chance of at least $`r=\lceil\rho h\rceil`$ constant columns is at most

```math
\frac{\binom hr 2^r 2^{K(h-r)}}{2^{K(h-q-\lambda h)}}
\le 2^{(2-K\lambda)h}\le2^{-2h}.
```

Indeed choose $r$ constant positions, their values and all other bits. For a fixed tuple the common report forces the same answer at each row across the $K$ tests. Each row addressing a nonconstant column contributes at least one error over those tests. Even repeated entries are charged separately. Hence joint success requires at most $Kb$ such rows.

For a uniform tuple of independent letters and fewer than $r$ constant columns, the chance of this necessary event is at most

```math
\sum_{j=0}^{Kb}\binom Dj\rho^{D-j}
\le 2^{D H_2(Kb/D)}\rho^{D-Kb}
=2^{-D(\log_2(1/\rho)-o(1))}.
```

Here $`Kb/D\to0`$, so eventually it is below $1/2$. The binomial bound follows by using a Bernoulli law of parameter $`Kb/D`$ on the indicator vector of the exceptional rows, with the zero case immediate. Averaging the two ways and dividing by $`(\epsilon/2)^K`$ shows that the good fraction is at most $`2^{-cD}`$ eventually. This uses $`D\le h`$, $`D\to\infty`$ and $`c\lt2`$. The bound is uniform over all fixed messages, batches and tapes. The table sampling above is only for counting.

**Charge the message once.** On this tape let $X$ consist of independent uniform letters, $A$ be its private message, and $`g_j`$ the probability of a good tuple at slot $`S_j`$ for the actual message. In bits,

```math
\sum_{j=1}^h H(X_{S_j}\mid A)\ge D H(X\mid A)\ge hD(\log_2 h-1).
```

Expose rows in a fixed order. Conditioning on all earlier rows only reduces entropy compared with conditioning on those earlier in this batch, and each row occurs $D$ times. The second inequality pays for the $h$ supplier bits. Conversely, recording goodness with one bit, then bounding conditional entropy by the logarithm of the corresponding support size, gives

```math
H(X_{S_j}\mid A)\le1+D\log_2 h-g_jcD .
```

Average success on independent uniform word, table and batch is therefore at most

```math
\epsilon+\frac1h\sum_j g_j
\le\epsilon+\frac{1+1/D}{c}\lt2/3
```

for all sufficiently large $h$, uniformly in the tape. Averaging over that tape contradicts the guarantee on fixed inputs. This proves the lower bound.

## Check against the growing batch obstruction

The [regular lift](https://github.com/amcnamara/research-complexity/blob/fcc40e0e01ff9431ef93083d126b00e71a03c872/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) has $`Q_P=h/2+o(h)`$ yet forces $`h-o(h)`$ bits with exact batches. Even with public coins the [multiplicity converse](https://github.com/amcnamara/research-complexity/blob/fcc40e0e01ff9431ef93083d126b00e71a03c872/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-loss/proof.md#report-lengths-and-success) forces $`h-o(h)`$ on the same family for $`b=o(e^m)`$, including $`b=m^2`$. Thus one cannot replace existence of an allowance by a universal assertion for every $`b=o(D)`$.

For an explicit sufficient allowance, use [the lift projection](https://github.com/amcnamara/research-complexity/blob/fcc40e0e01ff9431ef93083d126b00e71a03c872/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs) onto five random distinct coordinates, with the remainder one separate block. Eventually $`B\le h/32`$, $Z$ is empty, and $`\eta\le10/m`$ because the base distance between rows sharing a core slot is at most $`2m^2`$ in dimension $`m^3`$. With $`f=3/4`$, $`p=29/64`$, the transfer gives a report below half the table for $`b=\lfloor90(D-1)/m\rfloor`$. This is sublinear in $D$ and far above $`e^m`$ since $`D\ge\binom{m^3}{m^2}\ge m^{m^2}`$. The intermediate transition is not determined here.
