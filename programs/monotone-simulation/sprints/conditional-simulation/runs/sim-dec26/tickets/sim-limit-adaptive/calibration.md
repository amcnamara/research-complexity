# Matching the prefix count with a pointwise law

## Statement

Write $W$ for input weight, $N$ for the number of bits and $f$ for the target. Assume one polynomial-size positive answer on every interval of $D$ consecutive weights, with one degree for all intervals and lengths. Subintervals can reuse a circuit. In particular $D=1$ follows from ordinary polynomial size by computing both polarities and replacing the complement at position $i$ on weight $j$ by the positive test for at least $j$ ones elsewhere.

Take $`q\ge1`$, $`K=2^q-1\le(\log N)^C`$ with any fixed $`C\gt0`$, and put

```math
b=64K,\qquad m=bK,\qquad 64m(D+1)\le N. \qquad (7)
```

There is a finite input-independent law satisfying the [adaptive guard model](reached.md), even with worst-case polynomial binary size and a guarantee on the **whole cube**. At every word, for $y$ the output of a random draw,

```math
2\Pr(y=f)-1\ \ge\ KD/(8N). \qquad (8)
```

On the middle third the left side is at most $`KD/N`$. Moreover for every pair of central words $`x,x+e`$ differing by an increase of one bit,

```math
\Pr\big(y(x)=1,\ y(x+e)=0\big)\ \ge\ K/(8N). \qquad (9)
```

The **same draw** is used at both words. This is an obstruction to increasing additive corrections of the output. The result applies in particular to native HC subject to the stated band premise. The construction below uses no structural property of the target beyond that premise.

## Comparison with a synthetic count

Independently draw the following finite data before seeing the input.

* Sample $m$ positions from the $N$ inputs uniformly **with replacement**. Let $X$ count ones in the sample, including multiplicity.
* Draw $m$ independent uniform integer marks in $`[1,N]`$. Sort them, breaking ties by slot number, and write $`Y(W)`$ for the number at most $W$.
* Take a uniform offset $`a\in[1,b]`$. For $`0\le z\le m`$ let $`Q(z)`$ count the ranks $`a+kb\le z`$ with $`0\le k\lt K`$. Use the same offset for both counts.
* Choose inclusive or strict comparison by a fair coin. A second fair coin chooses which side of the resulting cut to modify.

Start from the answer $`[Q(Y(W))\ge Q(X)]`$ in inclusive mode and $`[Q(Y(W))\gt Q(X)]`$ in strict mode. For any **fixed word**, $X$ and $`Y(W)`$ are independent with identical distribution $`\mathrm{Bin}(m,W/N)`$. Swapping them and reversing the mode complements the answer. Its mean is exactly $1/2$, ties included.

For a fixed sample bucket $`t=Q(X)`$, this answer is $`[W\ge L]`$ with $L$ determined by the marks and the mode. In inclusive mode use the mark of rank $`a+(t-1)b`$, with $L=0$ for $t=0$. In strict mode use rank $`a+tb`$, with $L=N+1$ for $t=K$. These are weights of cuts in the original input.

The second coin chooses $`[L-D,L-1]`$ or $`[L,L+D-1]`$, intersected with $`[0,N]`$. Use the exact positive answer in the chosen interval, zero below and one above. For an interval starting at $l$ before intersection, combine the band circuit $A$ with weight tests as

```math
[W\ge l+D]\ \lor\ ([W\ge l]\land A).
```

For empty intersection the displayed expression is constant. In particular both sentinels are allowed. If $f=1$ only the first choice can change the answer, always in the right direction. If $f=0$ only the second can help, and there is again no cost. Consequently twice the success probability minus one is exactly

```math
\begin{cases}
\Pr(W\lt L\le W+D), & f=1,\\[0pt]
\Pr(W-D\lt L\le W), & f=0 .
\end{cases} \qquad (10)
```

Here the probability averages over the sample, marks, offset and comparison mode.

## Gate realization

Use $q$ actual NOTs. With $i$ earlier guard inputs $`\tau_1,\ldots,\tau_i`$, feed the next NOT the positive test

```math
\left[X+b\sum_{j=1}^i 2^{q-j}(1-\tau_j)
\ge a+b(K-2^{q-i-1})\right],
\qquad 0\le i\lt q . \qquad (11)
```

Subtracting the earlier contributions in the inequality gives the rank for the already fixed high bits plus the next half. Thus (11) successively recovers the binary digits of $`Q(X)`$, as in [the weight control](reached.md#a-sharp-check-on-counting-changes). Only the complements of earlier answers are used inside later tests. Select bucket $t$ by the AND of

```math
[X\ge a+(t-1)b]\quad\text{and}\quad
\left[\sum_{j=1}^q 2^{q-j}(1-\tau_j)\ge K-t\right],
```

taking the first test true for $t=0$. They say $`Q(X)\ge t`$ and $`Q(X)\le t`$, respectively. Gate the positive modified cut for each bucket and OR all contributions. The only nonpositive gates are the specified NOTs.

Repeated wires into binary positive counting tables suffice for all tests. With a band size bound $S$, one crude binary bound is $`O(qm^2+(K+1)(S+N^2+m^2))`$. All random choices are external. Repeated input positions cause no independence assumption within a fixed draw.

For each frozen prefix (11) is a threshold on $m$ raw slots. Here $`m=O((\log N)^{2C})`$. Group the slots in a tree of arity at most $`\lceil\sqrt{\log N}\rceil`$, using at most $`\lceil4C\rceil+2`$ levels eventually. At each node form every threshold by an OR over vectors of child lower bounds whose sum meets it, each term an AND of the respective child tests. Exactness follows by taking the actual child counts in one direction and summing lower bounds in the other. The number of vectors per threshold is at most

```math
(m+1)^{\lceil\sqrt{\log N}\rceil}=N^{o(1)}.
```

This gives a common constant depth depending on $C$ and polynomial total frozen description cost even counting all $K$ prefixes and binary expansions. This depth claim concerns the frozen tests only.

## Why a useful rank occurs

In (10) first suppose the desired interval of $D$ integer marks lies in $`[1,N]`$. Exactly one synthetic mark lands there with probability

```math
(mD/N)(1-D/N)^{m-1}\ge mD/(2N).
```

Given this event, its rank is $Z+1$ where $Z$ is binomial with $m-1$ trials and bias $`W/(N-D)`$ or $`(W-D)/(N-D)`$, according to the side chosen. It is independent of $X$. The bias differs from $W/N$ by at most $`2D/N`$. The difference $X-Z$ has mean of absolute value at most $`1+2mD/N\le2`$ and variance at most $m/2$. Hence

```math
\Pr(|X-Z|\gt b-2)\le \frac{m}{2(b-4)^2}\lt 1/4. \qquad (12)
```

Exactly one offset selects this rank among the $K$ distinguished ranks. If $`Z+1=a+kb`$ is selected and $`|X-Z|\le b-2`$, the only possible buckets for $X$ are $k$ and $k+1$. If it is $k$, strict comparison uses the desired rank. If it is $k+1$, inclusive comparison uses it. Thus (10) is at least

```math
\frac{mD}{2N}\cdot\frac12\cdot\frac1b\cdot\frac12
=\frac{KD}{8N}.
```

For $`f=1`$ and $`W\gt N-D`$, all sampled slots equal one with probability at least $`1-mD/N`$. Strict mode selects $L=N+1$ then. For $`f=0`$ and $`W\lt D`$, all sampled slots are zero with the same lower bound and inclusive mode selects $L=0$. These events suffice for (8). For any interval avoiding the sentinels the expected number of distinguished ranks in it is $`mD/(bN)`$, by averaging the offset after exposing the marks. This proves the stated upper bound on the middle third.

## Actual drops

Fix $x$ of weight $W$ and a zero position $e$ with both $x$ and $x+e$ central. With probability at least $`m/(2N)`$ exactly one sample slot is $e$. Given this, the two counts are $Z$ and $Z+1$ with $`Z\sim\mathrm{Bin}(m-1,W/(N-1))`$. Independently $`Y(W)\sim\mathrm{Bin}(m,W/N)`$. As in (12), the mean difference has absolute value at most two and the variance is at most $m/2$. Thus with conditional probability at least $1/2$ both of the following hold.

* $`|Y(W)-Z|\le b-2`$.
* No synthetic mark lies in $`[W-D,W+D+1]`$. The excluded probability is at most $`2m(D+1)/N`$, by a union bound. No independence of these two events is invoked.

Choose the unique offset making $Z+1$ a distinguished rank, an event of probability $1/b$. Write that rank as $`a+kb`$. The sample bucket goes from $k$ to $k+1$. The synthetic bucket remains either $k$ or $k+1$. In the former case inclusive mode drops, in the latter strict mode drops. Every candidate cut, including the two sentinels, is too far away for the band modification to affect either answer. The product of the lower bounds is $`m/(8bN)=K/(8N)`$, proving (9).

The pool at [equation (2)](reached.md#reached-transitions-only) lies entirely in the middle third. Denote its edge count by $`L_{\mathrm{pool}}`$. Integrating (9) gives

```math
K \ \ge\ J \ \ge\ R\ \ge\ \frac{L_{\mathrm{pool}}K}{64N}=\Omega(K).
```

This time the lower bound counts **actual** drops in accurate laws.

## Which repairs this limits

Allow any independent distribution over common injective edge restrictions into the middle third, so that adding a data edge adds exactly one source edge. For each draw and restriction allow any real increasing function $H$ on the data cube with $y+H$ increasing. On each step, $H$ must rise by at least one if $y$ drops, and otherwise by at least zero. Conditional on the restriction, (9) bounds the expected increase from below. Thus the oscillation of the mean correction on any band of span $s$ is at least $`sK/(8N)`$ by following one chain. Even if outputs may be changed on a joint mass $`\delta`$ of draws and restrictions, this bound survives with $`s(K/(8N)-\delta)`$ by subtracting the lost mass at each edge. This covers the rare discards in (4) of the reached proof.

A requirement to keep the oscillation within a constant times the supplied margin $`KD/(8N)`$ therefore permits only $`s=O(D)`$, even with no gate limit on $H$. This applies to methods that keep the sampled outputs and control the full oscillation of an increasing additive correction. Changing the averaging rule, exploiting label order without an oscillation bound, coupling the restriction to the draw, or redesigning the circuit requires separate analysis.

## Checks

[Calibration.lean](Calibration.lean) proves the comparison pairing, the adjacent-bin implication, the two-mode drop identity, both clipping identities and the local price of a drop. Use the [same Lean environment](reached.md#verification). The six printed axiom sets are contained in propext, Classical.choice and Quot.sound. The probability estimates, gate counts and distributional claims are hand proofs.

Run `python3 calibration.py`. The [exact integer tests](calibration.py) check 460,096 selector comparisons and 248,184 weighted cases with repeated positions, ties and endpoints. A further 54 tests sum the sufficient events in (8) and (9) on the stated parameter scale for $q=1,2$. No independence or asymptotic statement is inferred from these finite checks.
