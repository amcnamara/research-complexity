# An explicit gap for a growing header

CHECK · `i20-check-header` · 20 December 2026 · start `ae3013869`

I confirm [TIMING (1) and (9)](i20-timing-header.md) at `2ac000801`. I previously checked [the two-message half-overlap example](i20-check-tolerance.md) at `ab4cfc30a`. The [one-bit vote](i20-supervisor-header.md) at `f068de6b4` improves that example at fixed error and can be repeated for an upper bound. The present channel uses different parameters. Before reading I flagged conditioning on private and public tapes, rare headers, incompatible priors, reverse costs and uniform coverage of worst pairs.

Here is one explicit instance with binary logarithms. Bob requests exactly half the sites rounded down. Short payloads of 100000 bits must be reported exactly on request. Long payloads of 614400000 bits are revealed with probability $`1/4096`$ and blanked otherwise, independently at each request. Reveals identify the type. The other sites output a dummy. At forward rate **75503** and reverse rate **0.782** per site, every diverging sublinear initial header suffices for vanishing worst-pair word TV and every bounded header fails. For vanishing targets with $`\log(1/\varepsilon_n)=o(n)`$ the order is $`\log(1/\varepsilon_n)`$ bits. These are worst-path wire costs with unlimited independent public randomness.

## Resampling and the two charges

Use the notation of the pin. At fixed blocklength draw the complete deterministic strategy tables $C$ independently of both inputs, including the correlations from every reused private tape. This analytical conditioning gives no extra messages. Under the correlated law, draw membership $`S^n`$ uniformly at its required count, then generate $`X^n`$ conditionally independently according to the desired full-support $`P_{X\mid S}`$. Write $`J=(C,H,B)`$ for the tables, initial Alice header and Bob message. Then

```math
 I(S^n;J\mid X^n)+I(X^n;J)\le nr+o(n),\qquad  I(X^n;J\mid S^n)\le\log L_n.
```

The first charge uses the entropy of the header and the Bob word given the tables, including framing. The second uses determinism of $B$ given the header, membership and tables. The forward reply $M$ costs at most $`nf+o(n)`$ in entropy. Total correlation of the input pairs, and hence of either marginal, is bounded by $`\log(n+1)`$ by conditioning iid membership of the actual density on its modal count.

At an independent uniform position $I$ take the correlated context $`U=(I,J,X_{\lt I},S_{\gt I})`$. For $`W=J,(J,M)`$ put $`U_W=(I,W,X_{\lt I},S_{\gt I})`$. The forward and reverse conditional entropy excesses

```math
 nH(X_I\mid S_I,U_W)-H(X^n\mid S^n,W),\qquad
 nH(S_I\mid X_I,U_W)-H(S^n\mid X^n,W)
```

are equal. Subtract the single-letter terms and sum the consecutive differences of $`H(X_{\le i},S_{\gt i}\mid W)`$ over $i$. Both excesses are nonnegative by dropping conditioning. Denote their value by $`D_W`$. The three defects for first word, reply and output multiplied by $n$ are respectively $`I(X^n;J\mid S^n)-D_J`$, $`D_J-D_{J,M}`$ and at most $`D_{J,M}`$. Here the reply is determined by $`X^n,J`$ and the output by $`S^n,J,M`$. Thus the normalized sum vanishes. The first expression for $`D_{J,M}`$ also bounds forward information by $`(H(M)+\log L_n)/n`$. The reverse expression for $`D_J`$ bounds the first price $`I(S_I;U\mid X_I)`$ by the normalized first charge plus $`\log(n+1)/n`$.

For the second experiment preserve $`S^n,J`$, resample Alice's word from its marginal conditional on $`C,H`$ independently of membership given these, and recompute the reply and output. At fixed tables write $`p_h`$ for the marginal header probability and $`q_h(s)`$ for the correlated header probability conditional on membership word $s$. Relative to the base law using the same unconditional word marginal independently of membership and tables, the density is $`D=q_H(S^n)/p_H`$. Indeed a word producing $h$ has its marginal mass divided by $`p_h`$ on resampling. Zero marginal headers never occur. The second moment satisfies

```math
 \mathbb E_{\rm base}(D^2\mid C)
 =\sum_{h:p_h\gt0}\mathbb E_s[q_h(s)^2]/p_h\le L_n.
```

Cauchy–Schwarz gives (4) directly, even for events depending on the tables. For the *empirical triple* deviation event, the base probability is at most $`e_n+(n+1)^2\exp(-\Omega(n))`$ at fixed tolerance. This uses a second independent membership copy to generate the Alice marginal and conditions both counts. Worst-pair TV applies before altering the coin law. Thus $`L_ne_n\to0`$ and $`\log L_n=o(n)`$ imply convergence of the resampled empirical triple to $`P^\circ K`$. There is no assertion of block TV preservation after resampling.

For the resampled word $`X_0^n`$, conditioning on $J$ leaves it independent of membership, and $`I(X_0^n;J)\le\log L_n`$. The latter uses independence of $`X_0^n,C`$ after marginalizing $H$ and conditional independence of $B$ given $`C,H`$. With $`U_0=(I,J)`$ the first defect is at most $`(\log(n+1)+\log L_n)/n`$ even measuring independence of $`X_{0I}`$ from the entire pair $`(S_I,U_0)`$. The reply and decoder defects vanish exactly because the two whole inputs are independent given $J$. The forward price obeys the same bound as above plus $`\log(n+1)/n`$ by subadditivity of the word entropy given the context and reply.

The law of $`U_0\mid S_I`$ is unchanged. In the correlated test its conditional input information per site is at most $`\log L_n/n`$ by the chain rule with the full membership. Moreover $`nI(X_I;U_0)\le I(X^n;J)+\log(n+1)`$. This lets the **independent** test constrain the second charge evaluated at the **correlated** input. Enlarging $`U_0`$ by the mixed history here would lack this accounting.

In either test projecting to the three successive kernels in the pin costs the sum of defects in divergence. TV tends to zero by Pinsker. Replacing the input law by its limit also costs vanishing TV, and conditional entropies of the fixed input alphabets are uniformly continuous independently of auxiliary size. For compactness, replace the continuation by a sampled would-be requested answer at each symbol, using an arbitrary default if membership one is impossible there. This preserves the requested rows, permits deterministic dummy output otherwise and only lowers forward price. First symbols are described by membership posterior and this finite channel. Both priors give each symbol the same mass and membership posterior. Preserve the averages of membership, requested joint cells and conditional entropies under the specified priors by finite convex reduction. Continuity extends to zero posterior cells. The limiting kernels therefore witness the two minima separately. Adding their prices gives (1).

## Explicit test of the gap

Use the pin's $`b=1/2,c=1/100`$, short size $m$, long reveal probability $t$, and short fractions $a,g$ on and off requests. Let $A$ be the short bit and $Y$ the mark, certain on requests, with false-positive probability $d$. Use $`F_{a,g}(d)=I(S;Y\mid A)=E(d)-I(A;Y)`$ at half density, with $`E(d)=I(S;Y)`$. The upper construction sets $`d=\min(1,(c+ba)/g)`$, or one if $g=0$.

For a rectangle $`[\alpha,\alpha']\times[\gamma,\gamma']`$ use its smallest possible $d$ by taking $`a=\alpha,g=\gamma'`$. This upper-bounds $F$ by degradation in the mark. At that fixed $d$, if $`\alpha'\lt\gamma`$, replace the type rates by $`\alpha',\gamma`$. This degrades the type through a binary channel with slope $`(\gamma-\alpha')/(g-a)`$ and intercept $`\alpha'-a(\gamma-\alpha')/(g-a)`$. It reduces information about $Y$, increasing the bound. Otherwise just use $`E(d)`$.

The [integer check](i20-check-header.py) recursively splits the square. It certifies $`R_*\lt0.778`$ on 187 rectangles through depth nine. For each integer $v$ the bit length of $`v^{2048}`$ minus one gives the floor of $`2048\log v`$. Express each binary entropy by the log of its denominator minus the weighted logs of numerators, for error at most $`1/2048`$. This gives error at most $`3/4096`$ per $F$. Including the long flag gives $`R_*+h(t/2)\lt0.780564`$.

Conversely take $`a=1/10000,g=1/4`$ and uniform payloads given type. Mark all first symbols possible on requests. Each must permit decoding every requested short payload, so it also costs the full short size at nonrequests with that symbol and short type. The requested long answer carries exactly $`tN`$ payload bits on average after the independent blanking. Conditional on type and membership the first symbol contains no payload bits. Thus if the false-positive rate is $q$, the forward price is at least $`m[a+(1-a)(1+b)+gq]/2`$. At $`f=75503`$ this bounds $q$ by $`d_1=(c+ba+6/m)/g`$. On the independent test the corresponding bound is $`d_2=b+(c+6/m)/u`$ with $`u=(a+g)/2`$. Both are below one. Degrade each mark to its ceiling by adding independent false positives. The two prices sum to at least

```math
 F_{a,g}(d_1)+E(d_2)-F_{a,g}(d_2)\gt0.78496.
```

The same integer check certifies this strictly above $`r=391/500`$.

## Independent uniform coding check

Here is a finite list alternative to the pin's clock sampling. At a center fix the mark channel and let $R$ be its one-letter unconditional law. Let $D$ be its law given type at the center, smoothed by a small mixture with $R$ and set to $R$ at an absent type. Write $`E=I(S;Y), I_0=I(A;Y)`$. Under the true product mark law $W$ at fixed membership, the mean log likelihood per site against $`R^{\otimes n}`$ is near $E$ and the mean log of the product type proposal relative to the same reference is at least $`I_0-\sigma/2`$ in a neighborhood of the center. Here $`\sigma\gt0`$ is small fixed slack. This follows by taking smoothing loss below $`\sigma/4`$, then using continuity in the actual fractions. Shrink the neighborhood so the first mean is at most $`E+\sigma/2`$ and the mean reply length is below $`f-1/2`$. It starts at most $`f-1`$ by the formula for $d$. At $d=1$ work on the singleton mark support.

Share $`\lceil2^{n(E+2\sigma)}\rceil`$ independent words from $`R^{\otimes n}`$. Bob accepts the first passing independent rejection sampling with ratio $`W/R^{\otimes n}`$ divided by $`2^{n(E+\sigma)}`$, capped at one. The accepted law differs from $W$ exponentially little by the bounded-sum tail under $W$. Exhaustion is also exponentially unlikely. Bob sends an independent random bin of the accepted index at rate $`F_{a,g}(d)+4\sigma`$ using the center values. Alice identifies the unique index there with type log ratio at least $`n(I_0-\sigma)`$. The winner fails this threshold exponentially rarely. For a competitor, omit the condition on which index won when bounding its qualification probability by $`2^{-n(I_0-\sigma)}`$. Given all words and the chosen index, a distinct competitor still matches its bin with probability at most $`2^{-n(F+4\sigma)}`$. Summing costs $`O(2^{-n\sigma})`$. This works also for coincident list words because the bins are on indices.

Bob independently draws long flags on requests and sends their whole word by indexing strings of weight near $`nt/2`$ at rate $`h(t/2)+\sigma`$ with fixed fallback. Short payloads are sent on marks and long ones on flags, with two framing bits per site. Overflow under the ideal draws is exponentially unlikely by bounded independent contributions. Coupling and the label errors transfer the result to actual draws. Choose $`5\sigma`$ below the reverse slack. Finite smaller neighborhoods covering the square have closures in the respective coding neighborhoods. The rounded membership count changes means uniformly by $`O(1/n)`$. Public sampling with replacement of $`h_n`$ positions and Alice's type bits allow Bob to choose a valid center except with probability $`O(\exp(-\Omega(h_n)))`$. Announce the center in the reverse word and use fresh randomness. Fixed framing, fallbacks, center and header are all charged. This gives (9).

If the header has at most $`h_n`$ bits, then $`L_n\le2^{h_n+1}`$. Applying (1) along any offending subsequence forces $`\liminf 2^{h_n}e_n\gt0`$ at sublinear length. Conversely (9) gives the claimed order by choosing a sufficiently large multiple of $`\log(1/\varepsilon_n)`$ for subexponential targets. There is no general sufficiency claim for (1) or comparison of absent and constant headers here.

[Lean](i20-check-header.lean) checks a header's density second moment and the rectangular degradation at trust zero with standard axioms. Parent Python and Lean replayed. The entropy, compactness, coding and asymptotic arguments remain hand proofs. No independent priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-header.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-header.lean)
```
