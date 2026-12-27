# Which update comparisons hold for every charged oracle?

The answer has sharp cutoffs around the assigned growth rate. Fix any **nondecreasing** integer cap $`0\le h(t)\le t`$ computable from unary $t$ in polynomial time and logarithmic work. Write $Y[h]$ for the prescribed cyclic rule with this many initial opportunities. Use $Y$ at the assigned quartic cap, $`B_3`$ for the cubic immutable guard and $D$ for unrestricted short matching, with the [same widths](pages.md). A fixed cap comes with its code.

For each one of the assertions below write $`G\to H`$ for implication from that assertion with guard $G$ to the same assertion with guard $H$. The assertions are pointwise absence fast at clean bounds, joint absence, common proof length, and joint finite proof soundness. The table also holds separately for deterministic pointwise decision, deterministic inspection and deterministic writers.

| Implication | Necessary and sufficient condition for validity at **every** common charged oracle |
|---|---|
| $`B_3\to Y[h]`$ | $`h(t)=O(L(t)^3)`$ |
| $`Y\to Y[h]`$ | $`h(t)=O(L(t)^4)`$ |
| $`Y[h]\to Y`$ | $`h(t)=\Omega(L(t)^4)`$ |
| $`Y[h]\to D`$ | $`h(t)=\Omega(t^\delta)`$ for some constant $`\delta\gt0`$ |

Also $`Y[h]\to B_3`$ and $`D\to Y[h]`$ always hold. **All sufficient directions are ordinary reductions as well.** The necessary directions are counterexamples to oracle-uniform validity only. They leave open whether the corresponding implications can be proved for ordinary machines.

## Sufficient directions

To prove $`G\to H`$, realize each $H$ instance by a $G$ instance. Give the new tester or producer the original length, endmarkers, virtual clock and all original bounds. Verify the complete format even after a saved halt. Each in-budget legal record decodes to one source word, and every admissible source has a polynomial-time encoding. Rejected target words can never support an error. Off-image lengths are harmless. For producers, apply the source host, preserving late discard by a stationary timeout if needed, map failed source proofs to the empty proof and copy the common branch. An increasing image length gives the finite comparison, using the largest typed parameter under a supplied horizon. Use a fixed effective outer clock per description and expand work and query coefficients by constants. Buffer simulated pending queries on work tapes and issue them explicitly. These simulations neither read replies for free nor assume a selector of proof writers.

* For $`Y[h]\to B_3`$ insist on no changes at a polynomially enlarged parameter, embedding the repeated word and requiring spare zeros. There can be $t$ or more constant blocks and width at least $`L(t)^3`$ by taking $`T=(t+2)^8`$. For $`D\to Y[h]`$ check the extra rule in the matching stream.
* For $`B_3\to Y[h]`$ the log of [initial and replacement bits](pages.md#how-many-bits-and-how-many-inputs) fits one larger cubic row. Take $`T=(t+2)^e`$ large enough also for at least $N(t)$ copies. Check zero padding and supply each source bit by one addressed lookup during one copy, using counters for its owning update. This gives even exact proof maps.
**Move between two caps.** Suppose the source cap is at most $`C L(t)^4`$ and the destination cap is at least $`c L(T)^4`$ for all sufficiently large $T$, with $`C,c\gt0`$. Let the actual source cap be $b$ and $`q=\lceil b/w(t)\rceil\le 16C L(t)+1`$. Choose $`T=(t+2)^e`$ with $e$ fixed sufficiently large. Writing $W=w(T)$, we have

```math
 qW\le (16C L(t)+1)L(T)^3/8\le c L(T)^4,\qquad qW+t\le T.
```

Indeed $`L(T)\ge e L(t)/2`$ and $`L(T)\le(e+1)L(t)`$. Increasing $e$ covers all small lengths and the threshold for the assumed lower bound. This establishes the budget for both middle rows. Each source sweep uses a full destination sweep. Read only the first $w(t)$ columns of each active block. In sweep $i$ the active blocks have offsets $`0\le j\lt w(t)`$ with $`iw(t)+j\lt b`$. Force equality within every inactive pair and zeros in all spare columns. Inactive blocks carry the old row unchanged. After these sweeps take $t-b$ constant blocks to finish the source stream. Force equality through any extra tail. Every changing block is at the required coordinate and the guard gives the shared row. At $b=0$ the simulation starts in the tail.
**Simulate arbitrary matching.** For $`Y[h]\to D`$ replace one arbitrary source block by one destination sweep. Pad the two rows by zeros on the right. Replace the columns from left to right. Collect the old and new bits at the single designated column in each successive block, stopping at the original width. This recovers the two ends of the sweep by [the sweep calculation](pages.md#encoding-a-changing-row-by-adjacent-scans). Consecutive sweeps share their whole boundary. Require spare zeros and no changes after $t$ sweeps. With $`h(T)\ge c T^\delta`$ eventually, choose $`T=(t+2)^e`$ so $`tw(T)\le h(T)`$ at every size. The polynomial power beats the logarithmic factors uniformly by increasing the exponent even for small $t$.

Here constants witnessing a growth relation for the fixed caps may be hardwired. No computation of those constants from arbitrary function codes is claimed.

## Necessary directions for the oracle comparison

Use the [charged constructions](oracles.md), changing the positive guard, page counts and scales only as follows. At a stage keep $`P=2^r`$ and $`r=D_0 a`$ for fixed $`D_0`$. The condition to check for [recombination](recombination.md) is

```math
 m s k\gt R+3s+m(w_*+3s).
```

Here $`w_*`$ counts **state bits**, distinct from the physical row width. Use $k=a$, $`s=\lfloor a^2/64\rfloor`$ and $`H=3s`$ throughout this extension. At each stage $`w_*=O_{D_0}(a^2)`$ because the positive summaries use the fixed-input representation. Hence it suffices to make $`R/(ma^3)`$ arbitrarily small. The factor $m$ can be exponential. It is absent from the bad-event count because one step probes at most two endpoints. The row and vertex addresses have length $`O_i(a^2)`$ and the original reservation and short-proof argument still applies.

**Large caps.** If $h$ is not $`O(L^j)`$ for $j=3$ or $j=4$, grant summaries for $`B_3`$ or $Y$ respectively, so $`R=O_{D_0}(a^j)`$. Attack $Y[h]$ itself. Take

```math
 t=2^a-2,\quad W=w(t),\quad
 m=\min\left(a^2,\left\lfloor\frac{\lfloor h(t)/W\rfloor+1}{2}\right\rfloor\right).
```

Monotonicity makes the last parameter on each $L$ plateau at least as useful as any earlier one. Thus $`m/a^{j-3}`$ is unbounded along a subsequence. Along this subsequence $`R/(ma^3)`$ can be made arbitrarily small for the fixed exponent. With $`m\ge1`$ the $`(2m-1)W`$ blocks fit. For large $a$ even this smaller $W$ fits the row and proposed labels since $`(a+1)H\le W`$, and $`W\ge a^2`$. Compute $m$ from the parameter inside the fixed producer. Reject any scales with insufficient room. Increasing the scale as needed requires no new producer code.

**Small caps.** Grant summaries for $Y[h]$. Since any parameter in a summary through $P$ is at most $`P-2`$, we may use

```math
 R=r+r^3+h(2^r-2).
```

Suppose $h$ is not $`\Omega(L^4)`$. Take arbitrarily large $t$ with $`h(t)/L(t)^4`$ arbitrarily small. Put $A=L(t)$ and $`a=\lfloor(A-1)/D_0\rfloor`$. Then $`2^r-2\lt t`$ and $`A-D_0\le r\lt A`$. By monotonicity $`R/a^4`$ is arbitrarily small, so use the hard $Y$ layout at parameter $`2^{64a}-2`$ with $m=a$. Rounding **up** could miss a low ratio at a jump.

Finally if $h$ has no fixed positive power lower bound, use the same rounding with arbitrarily large $t$ satisfying $`h(t)\lt t^{1/(2D_0)}`$. Then $`h(2^r-2)\lt 2^{(a+1)/2}`$. Attack $D$ at parameter $`2^{64a}-2`$ with $`m=2^{a-1}`$ graphs. Their indices still fit $a$ bits, and $`(2m-1)w(2^{64a}-2)\lt 2^{64a}-2`$ for large $a$. In $D$ enforce the same stable and cyclic replacement schedule by scanning the pairs. Now $`R/(ma^3)`$ tends to zero on the chosen subsequence. The computed producer clock remains polynomial in the actual input length. All hard custom lengths including the tag stay below $`2^{C'a}`$ for an absolute $C'$ eventually.

In each case one can simply search increasing $a$ for the finite inequalities at the current stage. The growth assumptions prove termination. A high or low subsequence depending on the simulated target's clock is harmless because the competitor for a given target works at **all** its valid scales. All reserved stages use disjoint addresses.

[scales.py](scales.py) tested 3,444 padded sweep alignments, 29,997 stretch inequalities, 1,988 active budgets, 5,158 low-scale rounding cases and six exponential page counts. It checks a jump where the ceiling would reach a different scale.
