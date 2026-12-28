# What exactly is in the direct label?

In the direct control the observer learns the prescribed edges, with the partner ranks merely a way of representing them. [The lower bound](converse.md#fix-only-the-first-label-to-be-direct) even permits redesigning the second channel. The next two tests check the effect of using spare first-label values to send extra information. They are deductions after the [forecast](prediction.md). Both use the original two alphabet caps.

## Sublinear extra information in the first description

Require the first label to determine the direct first $`h=n/8`$ edges $E$. For each possible $E$ allow up to $`2^{\ell_n}`$ distinct first values with that content, where $`\ell_n=o(n)`$ at each fixed slack. They can depend on the residual matching. Keep the total first alphabet at most $C$ and let the late channel be arbitrary within $C$. The optimum over these channels still has the direct coefficient.

To prove this, condition initially on $E$ and the independent tape, leaving the residual matching uniform on $`q=3n/4`$ vertices. Apply the refinement to the **joint** channel of the extra first information and the late label. The log range bound (8) increases by at most $`\ell_n\ln2=o(q)`$. Thus both bounds (9) continue to hold in expectation conditional on $E$ and the tape. Sample the early value before first design and retain that same value within the refined cell. At fixed cell it determines the first design with the tape. The conditional replay and global charge (10) require no further independence. The one remaining issue is that the level sets of the weights in (11) can now depend on the residual matching.

For any fixed subset $H$ of the residual vertices let $X_H$ count its incident pairs. Pair consecutive entries of a uniform permutation. A transposition changes $X_H$ by at most two. In the martingale revealing the permutation one entry at a time, completions under two different next entries correspond by swapping those entries. Thus each centered increment has absolute value at most two. By the chord bound on the exponential its conditional exponential moment at $`\lambda`$ is at most $`\cosh(2\lambda)\le\exp(2\lambda^2)`$, the latter by series comparison. Iteration and exponential Markov with $`\lambda=-\epsilon/4`$ give

```math
\Pr(X_H\lt\mathbb E X_H-\epsilon q)\le\exp(-\epsilon^2 q/8). \qquad (19)
```

At fixed $E$ and tape there are at most $`(q+1)2^{\ell_n}`$ possible level sets, counting **all** early values and all thresholds. Union bound in (19) with $`\epsilon=\eta^2=\xi`$. For sufficiently large $q$ the exception has probability at most $`\xi`$. Off this event, for every selected set of fraction $s$ and every outcome of the refinement the actual missed fraction satisfies

```math
\frac{|H\cap R|}{q}
\ge\max(0,s-s^2/2-1/6,s-1/3)-\xi-2(K/q-1/6)_+ . \qquad (20)
```

This follows from $`|H\cap R|\ge X_H-K`$ and $`|H\cap R|\ge sq-2K`$. Apply the polynomial comparison (12) pointwise with this loss. Integrate over levels and then average. The excess mark term has expectation bounded by (9), and on the exceptional event the saving is at most one. The residual saving is at most $`\gamma+O(\xi)`$. Thus (13) and the direct lower price hold with only a change to an absolute error constant. Direct disclosure gives the upper bound. The proof uses a bound on the conditional **number** of first labels.

## Linear extra information can strictly improve the price

Even while revealing $E$ and then the next $h$ pairs exactly, there is room to describe some of the latter endpoints early. Fix any positive extra rate $`\rho`$ in bits per original ladder. Choose a constant $`0\lt\delta\le1/1024`$ so small that $`(3/4)\delta\log_2({\rm e}/\delta)\lt\min(\rho,1/100)`$. Put $`l=\lfloor\delta q\rfloor`$. Among the $`q/3`$ endpoints of the second half, name the first $l$ outside the [designated residual prefix](construction.md#designation-before-paid-reads) in the first message, in addition to $E$. They always exist since $`1/3-\gamma\gt1/1024`$. A fixed ordering of subsets suffices. From (2),

```math
\log_2\binom ql\le q\delta\log_2({\rm e}/\delta)\lt n\min(\rho,1/100),
\qquad A\binom ql\le n^h\exp(-n/64)2^{n/100}\lt C \qquad (21)
```

for all sufficiently large $n$. The first inequality uses monotonicity of $`x\ln({\rm e}/x)`$ up to one. The late index still needs only $`B_*`$ values. The two labels together still give exactly $D$.

Add these $l$ vertices to the cheaper design. The coverage failure event is unchanged. The same universal menu, hard caps, padded report and pointwise bound in (14)–(18) apply with $`s_n`$ larger by $`l/n`$. The leading upper price is now $`c_{\rm dir}-(3/4)\delta(i-v)\lt c_{\rm dir}`$. Thus for every fixed positive permitted extra rate there is a strict gain with the same two floors. This is an example in the arbitrary-channel class. It explains why interpreting direct disclosure as merely a requirement to include certain edges, with arbitrary informative padding, changes the comparison. We do not optimize that intermediate class.

## Giving the reader's site to the observer first

In this separate timing test the observer knows the requested site before any read. For either label rule the optimal leading total is $`B\log_3 B`$. Use [the prior early-site control](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/timing.md#if-the-site-arrives-before-all-reads) with $`s=\lfloor(B-1)/2\rfloor+2`$ noisy signs and [the two-list parity bound](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md). The shorter top route, anchor, optional rung and exact late top parity give the upper bound. The tape can include all $`m2^s`$ list possibilities for sufficiently large $n$ at fixed slack. One bit suffices in the report. For the lower test on a farthest bottom site use constant bits on equal distance levels from the two top endpoints, with fair independent successive differences and initial bit. Other ladders are zero. Exact endpoint parities are constant and the matching, both labels and the early flips together are independent of the signs. They can be treated as extra randomness in the parity lower bound even when used before first design.
