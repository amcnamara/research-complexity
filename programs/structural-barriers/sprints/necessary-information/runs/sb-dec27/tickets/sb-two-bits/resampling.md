# Confident reversals under conditional resampling

This is an intermediate test for the [chain obligation](../../../../../../OBLIGATIONS.md). It extends the [erased-symbol test](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md#at-least-six-messages) to an arbitrary joint law and a choice among many tests. In particular it applies beyond the restriction examples. It does not by itself simulate a chain.

## A bound for an observer-selected test

Use any joint law of finite variables $U,V$. On functions of $U$ let $P$ take conditional expectation given $V$, and let $`P^*`$ take conditional expectation in the reverse direction. Work in the real spaces with the respective probability inner products, dropping null atoms. Thus $`T=P^*P`$ is a positive semidefinite self-adjoint contraction. It resamples the supplier by first drawing a new observer conditional on the supplier, then a supplier conditional on that observer.

For each value of an independent public tape take message probabilities $`f_a(U)`$, $`a\in[M]`$, summing to one, and tests $`g_a(V)\in[0,1]`$. Let $p$ be mean acceptance, and $r$ mean acceptance when we replace $f$ by $Tf$ componentwise. Then

```math
p-\frac43 r\le\frac{\sqrt M-1}{6}.
\qquad (1)
```

Indeed fix the tape and put $`Z_a=P(I-4T/3)f_a`$. The score on this tape is $`\mathbb E\sum_a g_a Z_a`$. For $`0\le t\le1`$ we have

```math
1-9t(1-4t/3)^2=(1-t)(1-4t)^2\ge0.
```

Consequently $`\sum_a\|Z_a\|_2^2\le\sum_a\|f_a\|_2^2/9\le1/9`$ by diagonalization. The sum of the $`Z_a`$ is $`-1/3`$ pointwise. Taking positive parts and Cauchy–Schwarz gives (1), also after averaging tapes. The original observer in this comparison stays fixed when evaluating $Tf$. The new observer used in resampling comes from an independent draw given $U$.

## Few reversals after a short forward message

Take $M=4$, $`f(U)`$ the four indicators of an arbitrary first code on the public tape, and up to $n$ sign tests $`d_i(V)`$ chosen for each observer. Each is a vector of four signs on every tape. Write $`\langle\cdot,\cdot\rangle`$ for the ordinary four-coordinate inner product averaged over tapes. The resulting Hilbert norm of $d_i$ is two. A test can be the sign output of a decoder at a question chosen from a tile of a cover, including on illegal combinations using fixed defaults. There is no promise here.

For **any** law there exists a deterministic supplier message $L$ of $`O(\log(n+1))`$ bits, with an absolute constant, giving the following property. Condition on each message in defining $P,T$, or equivalently use the pair $`U=X,\ V=(Y,L(X))`$ starting from the input law $`(X,Y)`$. Keep the original tests $`d_i(Y)`$. With probability at least $1/6$ over the original law there is **no** index at which the two scores

```math
s_i=\langle f(X),d_i(Y)\rangle,\qquad
t_i=\langle Tf(X),d_i(Y)\rangle
```

have opposite signs and both absolute values at least $`13/40`$. This conclusion concerns the resampling kernel **after** sending $L$.

Here are the message and the constants. At any stage write $T$ for the current operator. The supplier can estimate both lists at the observer by sending labels at $`O(\log(n+1))`$ public probes. For $s_i$ send the first label on a sampled tape. For $t_i$ independently sample a tape and draw a label with probabilities given by $Tf(X)$ on it. The latter sampling uses a public uniform variable and the supplier's own input and known law. Fix the probes and random choices to obtain a deterministic message $B$ for which the probability over inputs of any estimation error exceeding $`1/1000`$ is at most $`10^{-5}`$. Existence follows from the bounded independent sample estimate $`2\exp(-m/(2\cdot10^6))`$ per mean with $m$ probes and a union bound over $2n$ means. These choices can equivalently be made from a finite table of outcomes since the alphabets are finite.

Let primes denote the operators after appending $B$. Projection on nested information gives

```math
\|P'f\|_2^2-\|Pf\|_2^2
=\|P'f-Pf\|_2^2\ge\|T'f-Tf\|_2^2,
```

where outer norms include the input law. The last inequality uses conditioning on the same $X$, which already determines all forward messages. Append blocks until the first step with gain at most $`10^{-12}`$, retaining that block. There are at most $`10^{12}+1`$ blocks since the potential lies in $[0,1]$. With probability at least $`1-10^{-5}-4\cdot10^{-6}`$, the final estimates are within $`1/500`$ of both actual lists for the **updated** kernel. Indeed the change of every second score is at most twice the Hilbert norm of the change in $Tf$ at that input.

The observer selects any index with opposite estimated signs and both estimated magnitudes at least $`8/25`$, breaking ties publicly. Accept when the selected test returns its estimated first sign, always rejecting if no index was selected. This is an observer test for (1), because the estimates are determined by the observer and final message. Use a fresh tape in (1). On accurate estimates a selection has conditional acceptance at least $`(1+159/500)/2`$ originally and at most $`(1-159/500)/2`$ after resampling. Its score is therefore at least $`613/3000`$. A missed selection on accurate estimates implies there was no reversal at threshold $`13/40`$. An inaccurate input scores at least $`-4/3`$. If $a$ denotes the probability of a reversal and $e$ the probability of inaccuracy, then

```math
\frac{613}{3000}(a-e)-\frac43 e\le\frac16,\qquad
e\le\frac{14}{10^6}.
```

Hence $`a\lt5/6`$. The use of the observer's choice is essential. Choosing an adverse test using private supplier information after fixing the kernel would not justify (1).

## Later steps

For **any** joint law, the following bound is independent of the number of steps. Let $`f_0=f-(1/4,1/4,1/4,1/4)`$. By the spectral theorem and summing a geometric series,

```math
\sum_{k\ge1}\mathbb E\|T^k f(X)-T^{k+1}f(X)\|^2
\le \frac1{10}\mathbb E\|f_0(X)\|^2=\frac3{40}.
\qquad (2)
```

Indeed $`t^2(1-t)/(1+t)\le t(1-t^2)/4\le1/(6\sqrt3)\lt1/10`$ for $`0\le t\le1`$, and eigenvalue one contributes zero. Thus on at least $1/6$ of suppliers, every consecutive difference from step one on has norm strictly below $`3/10`$. No test of norm at most two can reverse between consecutive scores both of magnitude at least $`3/10`$ there. The two positive fractions in this note need not overlap. When a set of suppliers is selected, a fresh application of (1) must account for the change of conditional law.

These inequalities involve a single four-message code across all tests. They say nothing about the number of positions that still have a confident score, or the cost of describing them to the next player.

## Enforcing both properties together

In fact there exists a forward message of $`O(\log(n+1))`$ bits for which both properties hold on the **same** event of probability at least $1/36$, using that message's kernel.

At **each** step above include in $B$ a flag for the set $D$ of suppliers satisfying the conclusion of (2) for the current kernel, computed before appending $B$. Test for small potential gain as before. At the first small gain, use the message **before** that step as the promised forward message. Keep the temporary extension by $B$ only for the argument. Conditional on $D$, the extended kernel is exactly the kernel of the extended variables under the conditioned law. The observer already sees the flag, and given the supplier the event is fixed. Therefore (1) holds with the extended kernel conditional on $D$.

The estimate error probability conditional on $D$ is at most $`84/10^6`$, since $`\Pr[D]\ge1/6`$. Outside this error event the estimates are within $`1/1000`$ of the old scores and within $`1/500`$ of the extended scores. An old reversal at threshold $`13/40`$ still forces a selection. The same score argument with $a$ the conditional probability of an **old** reversal gives $`a\lt5/6`$ again. Thus at least $1/36$ of the original law lies in $D$ without a first reversal at the old kernel. On these inputs any sequence of scores for the same test that stays above $`13/40`$ in absolute value from step zero through a given step keeps its original sign throughout.

[Lean](Reversal.lean) checks the scalar score bound, the polynomial in (1) and the finite series bound used in (2), including the last conditional error allowance. Run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/verify.sh` at the checkout root. With Lean 4.19 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero, the four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The spectral representation, message construction, conditioning and probabilistic estimates are hand arguments. Independent review and priority remain open.
