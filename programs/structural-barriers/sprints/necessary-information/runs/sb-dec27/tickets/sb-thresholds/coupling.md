# A common local experiment and its report deficit

[Two-depth bound](bounds.md) · [Exact replay](nested.py) · [Original coupling](../sb-overlap/control.md)

One can use **one order and one final reconstruction** in the two local posterior tests. One can even implement the local sampling rule with physical reads, to vanishing error in the prescribed local law, if allowed a longer report. The implementation below spends $3n$ report bits. Its order comes from an independent tape. We prove a positive rate deficit for this way of choosing the order under the original question.

## A stochastic rule

Initially use an ideal experiment with exact values when a measurement is completed. Write $`x=(a,b)`$ and fix $c$. Write hats for reconstructions and set

```math
w=c\oplus\widehat c,\qquad J=(\widehat a\oplus w,\widehat b),\qquad s=x\oplus J.
```

Thus $`(J,w)`$ indexes the eight possible reconstructions for this $c$. Let $`Q_p(s,w)`$ be their target error law when the three answer errors are independent of probability $`0\lt p\le1/3`$. It equals $`g_w`$ for $`s=00`$, and $`h_w`$ otherwise, with

```math
(g_0,g_1)=((1-p)^3,p^3),\qquad (h_0,h_1)=(p^2(1-p),p(1-p)^2).
```

Read both pilots to a preliminary vote gap $`d_0`$, with majorities $o$. Use a fair first label $f$ independent of all data, represented by $10$ for $a$ and $01$ for $b$. Write $`\bar f`$ for the other singleton. Define

```math
\tau_f(t)=\mathbf 1_{\{t=f\}}-\mathbf 1_{\{t=\bar f\}},\qquad
\beta_0=p/(1-p),\quad\beta_1=1 .
```

For fixed $`x,c,o,f`$ take reconstruction probabilities

```math
K_f(J,w\mid x,o)=
Q_p(x\oplus J,w)\big(1+\beta_w\tau_f(o\oplus J)\big).
\qquad (6)
```

They are nonnegative. Summing the signed term over $J$ cancels its flat part. The exceptional part vanishes on summing over $w$ because

```math
\beta_0(g_0-h_0)+\beta_1(g_1-h_1)
=\frac{p}{1-p}(1-p)(1-2p)-p(1-2p)=0.
```

The two labels have opposite signs. Their average gives exactly $`Q_p`$ for every fixed truth and pilot. At $`p=1/3`$, averaging (6) with the fair label gives the joint weights of the [parent coupling](../sb-overlap/control.md#a-coupling-that-tries-to-hide-the-wrong-choices) in coordinates relative to the preliminary pilot.

## Which observations are needed?

Know $c$ and complete the measurement of the first bit. For a candidate reconstruction, test whether the component of $s$ at $f$ is one. Call such candidates skips. This test needs only $c$, the first true bit and the candidate. For each skip the weight $`Q_p`$ is $`h_w`$ for either value of the other bit. The factor multiplying it in (6) uses only $o$ and the candidate given $c$. Thus every skip probability is already available.

Draw from all the skip atoms and a residual symbol carrying the remaining probability. On a skip output the sampled reconstruction. On the residual symbol complete the other bit and sample the nonskips proportionally to (6). This needs no access to the unmeasured truth. The preliminary votes of the other bit still cost reads.

Under uniform input, the two pilot mistakes are independent with probability $`\delta_0=(1+3^{d_0})^{-1}`$. At $`p=1/3`$ the probability of a wrong first label on a relevant group is $`(1+10\delta_0)/27`$. Indeed for no error, one error and two errors in the pilot the corresponding probabilities from (6) are $`1/27,6/27,11/27`$. The skip probability is therefore

```math
1-P(s=00)-P(F)=(17-10\delta_0)/27.
\qquad (7)
```

This also holds for every fixed truth by binary translation.

## Nested posterior test

For the ideal calculation, pre-generate the whole stopped pilot paths through gaps $`d_0\lt d_l\lt d_h`$ for both bits, even when unused. Make the first completion before the other bit ever progresses beyond $`d_0`$. The order agrees at both depths. At either depth $d$, conditional on the paths through $d$ and on $c$, the uniform pair has product probabilities $`r_d(x)`$ with independent mistakes of probability $`1/(1+3^d)`$ relative to the current majorities. This is unchanged by also conditioning on the independent label.

Now condition additionally on the reconstruction. Keep the randomness of the categorical draws integrated out. The factor $`1+\beta_w\tau_f(o\oplus J)`$ in (6) is constant in $x$, including when the current majorities disagree with the preliminary ones. On every positive context Bayes' rule gives probabilities proportional to

```math
r_d(x)Q_p(x\oplus J,w).
\qquad (8)
```

This is exactly the local reweighting at both depths for $`p=1/3`$. At the higher depth one must keep the earlier pilot path in the history. The sign in (6) still uses the **first** pilot. Replacing it by the last majority would define a different experiment. The construction meets the two conditional tests. It does not assert that the full report and all tapes satisfy the global backward divergence budget. Conditioning on the random seeds used to sample the reconstruction is a stronger constraint.

## Maximum cost and individual errors with raw storage

For the actual implementation take $`p=1/3-\eta/4`$, $`d_0=\lfloor\sqrt[3]{L}\rfloor`$ and completion gap $`D=\lceil\log_3(128/\eta)\rceil`$. Use $L$ from [the contract](bounds.md#contract-and-notation). For small enough slack the two test thresholds are strictly between the preliminary and completion gaps. Continue the selected vote streams to $D$ and substitute their majorities for exact bits. Measure $c$ to $D$ as well. Complete the groups independently. The observer never looks at unused continuations. Pre-generating these continuations shows that all three completed estimates would be right except with probability at most $`3/(1+3^D)`$. Couple to the ideal implementation with the same first label and sampling randomness. This argument covers changes to the skip decision itself.

Use finite dyadic sampling of each categorical distribution to total variation error at most $`\eta/64`$ per group over both draws. Rounding all but the last atom down at a sufficiently large bit precision and giving the remainder to the last positive atom suffices. On a fixed input the ideal average over labels has error $p$ for **each** answer type. Thus each pre-timeout error is at most $`p+3/(1+3^D)+\eta/64`$. There is no averaging over the three questions in this guarantee.

By (7) and continuity of the finite table (6) near $1/3$, the real skip probability is at least $`17/27-o(1)`$ uniformly in the input. In detail, taking a derivative on a compact neighborhood of $1/3$ bounds the change by a constant times $`\eta`$, independently of $o$. Include the estimate and rounding errors above. For example take $`\theta=17/27-2\delta_0`$ as a lower bound for sufficiently small slack since $`\eta=o(\delta_0)`$. With probability at least $`1-\eta/64`$ the total skip count is at least $`s_*=\lfloor n(\theta-\delta_0)\rfloor`$ for sufficiently large $n$ by independence and Chebyshev at fixed slack.

Impose a global cap of

```math
T=2\left(3nD-(D-d_0)s_*+n\right)
```

reads, sending a fixed reconstruction on timeout. Generate the correctness signs in chronological order, continuing with unused fresh signs if finished. On timeout with at least $`s_*`$ skips in the untruncated run, the sum of the first $T$ signs is at most $`3nD-(D-d_0)s_*`$. Each stream is bounded above by its eventual absolute stopping gap even if its readings have not started. The sum has mean $`T/2`$ and variance $`3T/4`$, so this event has probability at most $`3T/(4n^2)`$, at most $`\eta/64`$ eventually. Together the error bounds stay below $1/3$ for every fixed word and question. The leading maximum reads per bit are at most $`2(3-17/27)/3=128/81`$ in the specified units. The reader receives the entire physical reconstruction and applies the answer map. This last step uses $3n$ bits.

## What fails at the required rate

Suppose any implementation keeps the label independent on a tape and realizes the limiting joint error and order law above. Put that tape into $W$. Write $b$ for the maximum report length here. The divergence in bits in the proof of [the entropy bound](bounds.md#why-sending-the-order-cannot-buy-the-saving) is now at most $`b+1-3n(1-H_2(1/3))`$. The independent label is available from $W$ even if private. For the law (6) at vanishing pilot error the relevant wrong probabilities conditional on $w$ approach $1/4$ and zero respectively. Consequently the same orientation argument forces

```math
\frac{b}{n}\ge 3(1-H_2(1/3))+
\frac8{27}+\frac4{27}(1-H_2(1/4))-o(1).
\qquad (9)
```

One may use the prechosen labels directly in that argument, so a negligible timeout probability has no effect. The extra term is a necessary excess over the baseline in bits per group. Thus compressing this independently selected order into the desired joint protocol fails by a positive rate even if the reader never asks for the label. An order derived from the hidden input through the replies could avoid this particular premise.
