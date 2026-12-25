# Fixed error can lower the price of a summary for sequential questions

TIMING · `i20-timing-fixed` · 20 December 2026 · starting revision `4a9b9f7ad`

For every fixed depth $`k\ge2`$ the fair ternary experiment has a **strictly lower physical wire rate at every positive error** than at vanishing error. This holds even when Bob must respond before learning the next question. By contrast, if he must sample a common report the wire rate on this experiment stays constant at every fixed error below one. A posterior list test also gives a class of experiments on which the full wire rate does survive for bounded lists.

## Matched comparison

Use [the online model](i20-timing-online.md) of `4a9b9f7ad` and its [announced-list counterpart](i20-timing-summary.md) of `563ad1246`. Alice knows a state word $`x^n`$. Bob alone observes $`Y^n`$ from independent rows of $A$. They have unrestricted independent shared coins and private randomness. Alice sends one fixed-slot classical message before any question. The desired answers are the membership bits of a **single** ideal word drawn from the independent rows of $B$. Test transcript TV averaged over observations and randomness, maximized over state words and question trees of depth $k$. The online decoder learns each event only when asked. No common latent report across different trees is required.

Write $W$ for log message size in bits and $J$ for the maximum over word priors of the conditional information received about the state given Bob's observation and the shared seed. Always $`J\le W`$. Upper rates below mean achievable limsup cost per site, lower rates bound the liminf. Use $`m=2^k`$ and pad trees to full depth.

In the ternary example each letter is revealed with probability one half and blank otherwise. The target is uniform on the other two letters. Let $`d=\log_2(3/2)`$. The vanishing-error rates for both prices are $`d/2`$ already at depth two, since two events can identify an arbitrary requested letter. The fixed-error comparison is

```math
\begin{aligned}
\text{common report wire rate}&=d/2 &&(0\lt\varepsilon\lt1),\\[0pt]
\text{online wire upper rate}&\le(1-\rho)d/2 &&(\rho=\rho(k,\varepsilon)\gt0),\\[0pt]
\text{announced receiver lower rate}&\ge\tfrac12 D_2(1-2\varepsilon\Vert 2/3)
&& (0\lt\varepsilon\lt1/6).
\end{aligned}
\qquad (1)
```

Here $`D_2`$ is binary relative entropy in bits. The first and third lines are [the fair controls and (7)](i20-timing-summary.md#common-controls). The last lower bound applies to both timings and both prices. The middle line is the new construction. At small error $\rho$ can be a fixed positive constant depending on $k$ times $\varepsilon$. Deliberately failing on a shared fraction of trials can lower the **information** price without reducing the number of slots. The construction below actually reduces the number of wire bits.

## Where the full wire bound survives

For finite $A,B$ define the single-letter information difference

```math
\Delta=\sup_{U\to X\to(Y,Z)} [I(U;Z)-I(U;Y)],
```

with finite $U$, all priors and the prescribed channels. The zero condition is the [less noisy preorder, Definition 2](https://arxiv.org/pdf/1609.06877#page=3). For every $`\varepsilon\lt1-1/m`$,

```math
\liminf W/n\ge\Delta,\qquad
\liminf J/n\ge (1-\varepsilon/(1-1/m))\Delta .
\qquad (2)
```

Use the [supervisor's random-color list argument](https://github.com/amcnamara/research-complexity/blob/a89005e4c/metrics/information-dec20/README.md#0846-utc--what-a-reusable-summary-must-decode). The critical point is that the posterior after the message is independent of a fresh coloring. The questions ask for the color of a codeword decoded from the ideal report. Outside the largest $n$ posterior atoms the expected excess over random color prediction is at most $`1/\sqrt n`$ by the second moment. Thus those atoms give a list with success at least $`1-\varepsilon/(1-1/m)-o(1)`$. The referenced proof constructs codes of rate approaching $`I(U;Z)`$ and cuts off exceptional side observations at likelihood ratio $`2^{n(I(U;Y)+o(1))}`$ before counting lists or applying data processing. This proves (2) for both timings.

Whenever $\Delta$ equals the vanishing-error wire rate, (2) gives equality for both optimal prices at positive fixed error in that range. Indeed use the vanishing-error code for wire cost. For information cost use a public switch to replace it by independent fair answers with probability approaching $`\varepsilon/(1-1/m)`$ from below. The padded transcript then has the uniform leaf law on the switched branch. Its distance from any target leaf law is at most $`1-1/m`$. At larger error this branch alone suffices.

For example, with deterministic target $`Z=f(X)`$, take $`U=f(X)`$ to lower bound $\Delta$ by the maximum conditional entropy of $Z$ given $Y$. Supplying $Z$ as auxiliary in [COINS (1)](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) gives the same upper bound. With constant $Y$ use $`U=X`$ and the report itself as the coding auxiliary. Thus the test is sharp in two families. In the ternary example every separate event is free, forcing $`\Delta=0`$ by the depth-one bound. The positive multi-question rate there comes from compatibility across queries.

## A cheaper auxiliary at fixed error

Fix a small $`0\lt\rho\le1/4`$. Generate a one-letter auxiliary at Alice that is a null marker with probability $\rho$ and otherwise an independent uniform other letter. Use the following intermediate target channel $C$.

* With probability $`1/2`$, reveal the true letter with a reveal tag.
* With probability $`(1-\rho)/2`$, reveal a uniform other letter with an auxiliary tag.
* With probability $`\rho/2`$, give a blank.

Bob can generate this channel from his observation and the auxiliary by keeping the reveal if present and asking for the auxiliary only at blanks. Here asking means using the local decoder, with no further communication. For every prior the conditional information of this auxiliary given the side observation is at most $`(1-\rho)d/2`$. On reveals it is zero. On blanks the independent marker carries no information, and the other-letter channel has capacity $d$. Hence [COINS (1)](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) gives a shared code for the **word of intermediate symbols** at that rate with vanishing worst-row TV. Only its marginal output law is needed.

We prove that a word of exact intermediate symbols suffices for online answers at error at most

```math
128 k^2\rho\ln m,
\qquad (3)
```

uniformly in word length for $\rho$ sufficiently small depending only on $k$. Taking (3) strictly below $\varepsilon$ leaves room for the vanishing coding error. We now use nats and natural logarithms.

## Causal replacement with an entropy budget

Suppose one ideal letter is an argument of a randomized response rule. Freeze the other arguments. The three possible values specify causal laws for the answers. Along any fixed adaptive question tree call their leaf distributions $`f_0,f_1,f_2`$. A causal law specifies the next-bit probabilities given the questions so far and previous answers. All operations below use only those histories, without knowing the rest of the tree.

Fix the true state $x$ for analysis. Denote the other letters by $j,l$. Define

```math
g=(f_j+f_l)/2,\qquad
D=H(g)-(H(f_j)+H(f_l))/2 .
```

On an auxiliary tag with value $z$ run the rule for $`f_z`$. On a blank use law $b$ taking the **median of the three conditional next-bit probabilities** at every history. Choose arbitrary conditionals at histories of zero probability for the respective laws. On a reveal the value of $x$ is known and the following correction is possible.

At a history let $g,b$ also denote the corresponding prefix masses and put $`s=(1+\rho)g-\rho b`$. These signed masses add under each next question but may be negative. A reveal law $r$ starts with mass one and keeps $`0\le r\le s_+`$. For child signed masses $`s_0,s_1`$, allocate $`\min(r,(s_0)_+)`$ to the first child and the remainder to the other. This works since positive parts are subadditive. Divide by the parent mass where positive. All ingredients use only the observed history and current question, so first answers agree across continuations.

### Tracking both valid laws

For root distance $`h(P,Q)=\|\sqrt P-\sqrt Q\|_2`$,

```math
h^2(b,g)\le4k^2h^2(f_j,f_l)\le16k^2D .
\qquad (4)
```

Compare prefix root vectors for $b$ and $`f_j`$ at consecutive levels. The old distance is preserved if both use the blank conditional. Replace this conditional on the second vector by the one for $`f_j`$. At a node with masses $`p,q`$ under $`f_j,f_l`$ and conditional laws $P,Q$, the change there satisfies

```math
\sqrt p\,h(P,\text{blank conditional})\le\sqrt p\,h(P,Q)
\le2\|\sqrt{pP}-\sqrt{qQ}\|_2 .
```

The median lies between the two bit probabilities. The last inequality uses the triangle inequality and the reverse triangle inequality for the norms. Sum squares over nodes and use contraction of root distance on merging leaves, by Cauchy–Schwarz. The increase at any level is at most twice the full leaf distance between the two laws. Start at zero and repeat $k$ times. Average squared distances over both choices of comparison law and use convexity of squared root distance in its second argument. Finally $`h^2(P,Q)\le D_{\mathrm{KL}}(P\Vert Q)`$ by the scalar log bound, and $D$ is the mean divergence to $g$. This gives (4) by the triangle inequality.

### Cost of clipping

At the leaves let

```math
t=(r+\rho b)/(1+\rho),\qquad N=\sum_i(-s_i)_+,\qquad
P_*=4\rho\, h^2(b,g).
```

Exactly the negative leaves gain mass on passing from $g$ to $t$. At a negative leaf $`g_i\le\rho b_i\le b_i/4`$, hence $`\rho b_i\le4\rho(\sqrt{b_i}-\sqrt{g_i})^2`$. Consequently

```math
N\le P_*,\qquad \tau=\mathrm{TV}(t,g)=N/(1+\rho),\qquad
t_i\le P_* \text{ on gaining leaves}.
```

The averaged answer law is $`(1-\rho)g/2+(1+\rho)t/2`$. Its TV from $g$ is $`N/2\le32 k^2\rho D`$.

For $`\tau\gt0`$ the losing leaves decrease entropy by at most $`\tau\ln(m/\tau)`$ by subadditivity of $`-x\ln x`$ and concavity. The gaining leaves increase it by at least $`\tau(-1-\ln P_*)`$ by the derivative bound. Thus

```math
H(g)-H(t)\le\tau(1+\ln(mP_*/\tau))\le(1+\ln m)P_* .
\qquad (5)
```

At zero movement this holds directly. A generic continuity estimate could introduce an unbounded factor $`\ln(1/D)`$.

### Entropy available for the next replacement

The weighted entropy difference satisfies

```math
(1+\rho)H(t)-H(r)-\rho H(b)
\le 9\rho\ln(2/\rho)\, h^2(r,b).
\qquad (6)
```

Indeed write the left side as the sum of divergences to $t$ from $r$ and $b$ with weights $`1,\rho`$. Where $`b_i\le4r_i`$ apply $`\ln x\le x-1`$ to bound the combined term by $`\rho(r_i-b_i)^2/(r_i+\rho b_i)\le9\rho(\sqrt{r_i}-\sqrt{b_i})^2`$, omitting joint zeroes. Where $`b_i\gt4r_i`$ the first term is nonpositive and the second at most $`\rho b_i\ln(2/\rho)`$, giving (6).

By convexity $`h(r,t)\le\sqrt\rho\, h(r,b)`$. Since $`h(t,g)\le\sqrt{2\tau}`$, the triangle inequality gives

```math
h(r,b)\le\frac{1+\sqrt{8\rho}}{1-\sqrt\rho} h(b,g),\qquad
h^2(r,b)\le32h^2(b,g).
```

Combining (4)–(6), the mean entropy after revealing the intermediate symbol, minus that before replacing the ideal letter, satisfies

```math
\begin{aligned}
&\tfrac12\left[H(r)+\rho H(b)-(1+\rho)(H(g)-D)\right]\\[0pt]
&\quad\ge\tfrac12 D\left[1-80k^2\rho(1+\ln m)-4608k^2\rho\ln(2/\rho)\right]
\ge D/4
\end{aligned}
```

for all sufficiently small $\rho$ at fixed $k$. This difference uses **conditional** entropies, averaging over the auxiliary tag's two valid values. The old entropy is $`H(g)-D`$.

## Iteration on a whole word

Start with ordinary membership on an ideal word. Replace the first ideal letter by the intermediate symbol using the rule above with every other letter fixed. The result is a new causal rule for one intermediate argument and the remaining ideal arguments. Keep this rule as a stochastic kernel. Sampling its private randomness and freezing the sample before the next step would invalidate the entropy accounting.

For a fixed state word and arbitrary adaptive tree, at step $i$ average over the first $i$ independent intermediate symbols and the remaining independent ideal letters. Let $`H_i`$ be the mean entropy of the leaf law conditioned on all these arguments. Let $`P_i`$ be the corresponding **unconditional** leaf law. Conditioning on the other arguments in each replacement and applying convexity of TV gives

```math
\mathrm{TV}(P_i,P_{i-1})\le128 k^2\rho (H_i-H_{i-1}).
```

Since $`0\le H_0\le H_n\le\ln m`$, the triangle inequality gives (3). One decoder works for every tree because all substitutions were causal. This proves the strict wire improvement in (1) for the same public input and transcript metric.

## Verification and scope

[Lean](i20-timing-fixed.lean) verifies the causal child allocation, the scalar estimate for a gaining leaf, the moderate-ratio step in (6) and the final logarithmic comparison in (5). All four report only propext, Classical.choice and Quot.sound at trust zero. The other entropy estimates, causal composition and coding arguments are mathematical derivations.

[Python](i20-timing-fixed.py) checks 180 triples of policy laws and modifications preserving the same first split at depths two through four. It then composes replacements on 32 small word trees and checks the entropy increment bound at every step on every state. At $`\rho=10^{-8}`$ the largest ratios of TV to $\rho$ were about 0.4375 for three letters at depth two and 0.9375 for two letters at depth three. These numerical controls use absolute tolerances and do not resolve arbitrarily small probabilities.

```sh
p="$PWD/metrics/information-dec20/i20-timing-fixed"
uv run --no-project --python 3.13 --with numpy python -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The exact fixed-error rate on the ternary example, a general classification beyond (2), independent replication and literature priority remain open. The reduction requires fixed depth. Its allowed fraction of omitted auxiliaries shrinks with depth, so it cannot decide whether diverging depth restores the common-report wire rate.
