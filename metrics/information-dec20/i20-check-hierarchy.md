# Preserving latent types at a header collision

CHECK · `i20-check-hierarchy` · start `cf212a380` · 20 December 2026

I confirm [TIMING](i20-timing-hierarchy.md) at `4e2158725` for worst-path wire budgets. For every fixed positive integer $L$ there is a fixed channel and rate pair at which a finite alphabet for Alice's initial header suffices but $L$ values fail for vanishing worst-pair TV. I knew the [same-marginal resampling proof](i20-check-header.md) at `717d2ea1e` and [common-record chain](i20-check-intersection.md) at `c43c15223`. Before reading I flagged collisions on rare strategy tables, changes in conditional laws, mark compatibility, wire costs and quantization near endpoints.

## An elementary proof of the exact redraw cost

Here is a separate proof of (4), bypassing the external semigroup estimate. It uses the independent refresh decomposition from [the rectangle check](i20-check-rectangle.md#a-different-product-proof) at `4e5ad77fd`. For a probability measure on a finite alphabet put $`T f=(1-\eta)f+\eta\mathbb E f`$ with $`0\lt\eta\lt1`$. Then for a positive function

```math
 \eta\mathbb E\ln T f\ \ge\ \ln\mathbb E f^\eta .
```

Normalize the mean to one by homogeneity. Put $`r=1-\eta`$, $`d=rx+\eta`$. For $`x\gt0`$,

```math
 \eta\ln d\ \ge\ x^\eta-1-\eta^2(x-1).
```

Indeed the derivative of the difference divided by $`\eta`$ is $`r/d+\eta-x^{-r}`$. The function $`x^r(r/d+\eta)`$ is one at one and has derivative $`r x^{r-1}\eta(d^2-d+1)/d^2\gt0`$. Thus the difference is minimized at one with value zero. Average at $`x=f`$ and use $`\ln z\le z-1`$.

For independent inputs $X,Y$ with the estimate established on each group, first apply it in $X$ to $`T_Y f`$. The result on the right is $`\mathbb E_Y\ln\mathbb E_X\exp(\eta\ln T_Y f)`$. Convexity of log-sum-exp bounds this below by $`\ln\mathbb E_X\exp(\eta\mathbb E_Y\ln T_Y f)`$. The estimate in $Y$ now gives $`\ln\mathbb E_X\mathbb E_Y f^\eta`$. This proves the tensor version. Add a positive constant and take a limit for nonnegative functions with positive mean.

At fixed membership and strategy tables in the collision event, let $D$ be the set of inputs producing the common header. Latent types are independent with laws $`\pi_i`$. For the pin's noisy type and uniform payload channel $W$ each row dominates $`\eta\mu_i`$ where $`\mu_i=\pi_i W`$, since the type probabilities are at least $`\eta`$. The residual kernel $`R_i=(W-\eta\mathbf1\mu_i)/(1-\eta)`$ satisfies $`\pi_iR_i=\mu_i`$. Thus $`p(v^n)=W^n(D\mid v^n)`$ is the product refresh applied to $`u=(\bigotimes_i R_i)1_D`$. Since $`0\le u\le1`$ and $`\mathbb E u\ge1/L`$, the preceding estimate gives

```math
 \mathbb E[-\log_2 p(V^n)]\le \log_2 L/\eta .
```

This bounds conditional divergence despite potentially tiny individual probabilities.

## Collision, marks and charges

Use the pin's fixed $`b\ge3`$, $`\eta=b^{-3}`$, $`c=1/2`$, $`m=b^3`$, $`N=b(1+b)m`$, $`t=1/b`$. Bob requests half the sites rounded down. Requested short payloads are always copied, long ones independently with probability $t$, otherwise blank. A reveal includes the type. The forward budget is $`f=3+(1+b+c)m/2`$ bits per site. At test $g$ latent short probabilities on and off requests are $`a_g=g/b^2,g`$ respectively. Flip each latent type at probability $`\eta`$ and draw a uniform payload of the resulting type.

At each fixed pair of membership and full deterministic strategy tables $C$, two of $`L+1`$ tests share a modal header value with probability at least $`1/L`$ under each test. Some triple of tests $`x\lt y`$ and value $h$ therefore covers a set of membership and tables of probability at least $`1/(L\binom{L+1}{2})`$. Relabel values into $L$ slots and pass to a subsequence with fixed triple. Selecting this event costs constant divergence including for private tapes. Only now draw the latent chain $`S^n\to V_y^n\to V_x^n`$, thinning with probability $`x/y`$. In each test redraw its actual input conditional on the latent word and header $h$. The preceding bound gives total divergence $`O_{b,L}(1)`$ to each original experiment. The shared record $`J=(C,h,B)`$ is determined by membership and tables.

Under the original protocol the empirical law of membership, latent type, input and report converges to the prescribed one by conditional independence for ideal reports and worst-pair TV after averaging the tapes. A bad event of probability $p$ originally has selected probability at most $`(1+D_{\rm KL})/\log_2(1/p)`$ by binary divergence. Hence the same sampled-letter limit holds after redraw. This step makes no block TV assertion for the selected law.

At uniform position $I$ set $`U=(I,J,V_{-I})`$ and $`T=(U,V_I)`$ in either test. Conditional on sampled membership the local latent pair is independent of $U$, since selection preceded all local draws. Given $`J,V^n`$ the input is independent of the membership word. With reply $M$, the sampled law therefore factors into input given $T$, reply given input and $T$, and report given membership letter, $T$ and reply. In particular conditioning on the reply preserves independence of the residual membership word from the input at fixed $T$. This follows because the reply is a function of the full input and the tables.

By the divergence chain rule the conditional input cost splits as

```math
 n\mathbb E D_{\rm KL}(Q_{X_I\mid T}\Vert W(\cdot\mid V_I))
 +nH(X_I\mid T)-H(X^n\mid J,V^n)=O_{b,L}(1).
```

Both terms are nonnegative. The entropy deficit, with conditional subadditivity after the reply, gives $`n I(X_I;M\mid T)\le H(M)+O_{b,L}(1)`$. Replace the sampled input by $W$ at the latent letter, retaining the other kernels. Pinsker and conditional entropy continuity for fixed alphabets cost $`o(1)`$ per site, even for arbitrary completions on unused contexts respecting the factorization.

The reply information in a hypothetical uniform short payload at latent type one, divided by $m$, is a mark probability depending only on $U$. Draw this mark independently given $U$. On requests the event that both types are short has limiting mass $`a_g(1-\eta)/2\gt0`$ and leaves the law of $U$ unchanged. Correct recovery there forces vanishing mark misses by data processing. On requested actual long letters at either latent type, the payload is uniform independently of $T$ and yields limiting report information $`tN`$. As in the chain check, observing reply and context suffices to simulate the sampled report on this cell. Retain the short contributions only where the latent type is also short. For any limiting off-request mark probability $`q_g`$ this gives

```math
 f\ge \tfrac m2[(1-\eta)(a_g+gq_g)+(1+b)(1-\bar a_g)],\qquad  \bar a_g=\eta+(1-2\eta)a_g .
```

This is (7), giving the ceiling $`w_g`$ with limit $`c/g`$.

For the reverse charge the selected dependence $`I(S^n;C)`$ costs at most the constant selection divergence. The common record's information therefore fits Bob's length plus a constant. Its chain splits into the two successive terms in (8) and a nonnegative initial term. The [telescoping correction](i20-check-intersection.md#a-single-entropy-correction) still works with $`T_j=nH(V_{jI})-H(V_j^n)`$, which also allows index dependence. The membership correction is at most $`\log_2(n+1)+O_{L}(1)`$ since membership has fixed count and lost at most constant entropy. Processing each context into its own mark and increasing false positives to $`w_g`$ gives (9). The agreement needed here is on the first record only.

## Gap and endpoint audit

With $`F_{a,g}(d)`$ the conditional mark price in the pin, $`P(g)=F_{0,g}(c/g)`$ is continuous, positive inside and zero at both endpoints. Near an interior maximizer its first-order loss vanishes. For the fixed finite set of $`L+1`$ points spaced by $`\delta`$, the price loss is uniformly $`o(\delta)`$ while the extra refinement has width at least $`c\delta`$ and a strictly positive uniform derivative magnitude there. This proves (3) without numerical maximization. Fix the reverse price in that gap, then take $b$ large enough for both bounds.

For actual short fractions $a,g$ on and off requests let $T$ now denote twice the overall short fraction. For $`n\ge b`$ we have $`|T-a-g|\le1/b`$. The header $`H=\lceil bT\rceil`$ lies between zero and $`2b`$. Before clamping, $`(H+1)/b`$ lies between $`a+g`$ and $`a+g+3/b`$. In the needed domain $`g\gt c+ba`$ we have $`g\gt c`$ and $`a\le1/b`$. Clamping to $`[c,1]`$ therefore gives $`g\le G\le g+4/b`$, including $`g=1`$. This suffices for $`g(c/G)\le c`$. Equality $`g=c+ba`$ already admits all short payloads with the one-bit-per-site margin. A header at zero needs no special decoding guarantee for refinement.

Uniform continuity gives the desired mark cost at most $`\max P+o_b(1)`$ in the needed region. The flag cost is at most $`h(t/2)`$. The [finite proposal argument](i20-check-intersection.md#uniform-service-on-the-covered-pairs) applies per header with one mark and the independent long flag. Smooth center proposals, cover the closed region, and mix whole-word proposals to bound comparison overhead by the log of cover size. Concentration uses ideal independent draws and fixed positive slack. The flag is required always. Where all shorts fit with margin, refinement is unnecessary except on the charged overflow event. Else the refined reply fits with margin. Both use the same flags, giving exponentially small whole-word TV. All lengths include the finite header, labels, two framing bits per site, padding and overflow fallback.

## Rare-table control

[Python](i20-check-hierarchy.py) takes $`b=16,n=16,L=2`$ and tests $`g=0.94,0.98`$. With probability $`2^{-16}`$ the table is active. Header one then requires eight initial short letters and a nonzero four-bit tag from the first payload. Otherwise it is zero. The common event for this value occurs only with all requests in the second half and the table active, of probability about $`1.19\cdot10^{-9}`$. Conditional header masses are about 0.570 and 0.796. Ordinary conditioning would shift the probability of eight latent short types by 0.390 and 0.149 respectively. Redrawing preserves it and costs about 5.86 and 2.02 bits. The example tests a rare common value, without requiring the pigeonhole choice to select it. Another 7,042 frequency pairs test the quantization.

[Lean](i20-check-hierarchy.lean) checks the derivative numerator and finite averaging step at trust zero with standard axioms. Parent Python and Lean replayed. The calculus, product argument and communication bounds are hand proofs. No assertion about adjacent alphabet sizes, receiver information or independent priority.

```sh
python3.13 -B metrics/information-dec20/i20-check-hierarchy.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-hierarchy.lean)
```
