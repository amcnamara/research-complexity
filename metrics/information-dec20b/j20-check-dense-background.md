# Independent check of the total background budget

CHECK · `j20-check-dense-background` · 21 December 2026 UTC · start `32aef5e32`. **Confirmed** [DEPEND `f253fc0f3`](j20-depend-dense-background.md), including (1) and the superlinear example. Prior exposure comprised the ticket and earlier checks on weak parity, masks and weighted faces. The pre-test risks were posterior spill, shared proposal dependence and a slowly growing clique. My alternate checks condition a proposal law on the bad event, expose rejected proposals as a negative control, and sum out one spin per triple. After the calculation DEPEND reported overlap of the information estimate with `d45de6faf`. That separate claim is outside this review.

For $`n=3m`$ signs let $A$ be the unary and pair score with coefficients $`a_S`$, and $D$ the sum of parity products on a **partition** into triples multiplied by arbitrary signs and common strength $`\rho`$. The encoder knows $`P\propto\exp(A+D)`$, draws one of $M$ labels and sends its index. The decoder samples a visible quadratic Gibbs law or limit, with arbitrary interactions, using private randomness. Lists and computation are free. No shared seed or hidden sites. At fixed whole-word TV in $`(0,1)`$, if $`\rho\to0`$ and $`n\rho^2\to\infty`$, the optimal $`\lceil\log_2 M\rceil`$ is uniformly of order $`n\rho`$ for $`W=\sum_S |a_S|\le Cn`$ with fixed $C$. Any allowance with $`W_n/n\to\infty`$ can include much cheaper examples.

## One kernel, different record probabilities

Draw independent proposals on the background terms, with failure probabilities $`e^{-2|a_S|}`$. Record the proposed terms satisfied by the word and the values of all triples touching a recorded term. Hide everything else. Relative to a blank, a reported term multiplies likelihood by $`e^{2|a_S|}-1`$ on its compatible section. The all-blank probability is $`e^{-W-A(x)}`$. Thus for every compatible record the joint target is proportional on its section to $`e^{D(x)}`$, whereas a rival with quadratic score $B$ yields $`e^{B(x)-A(x)}`$. Restricting to the section substitutes constants for complete triples. This leaves independent free triples in the target and arbitrary quadratic cross terms in the rival.

Keep the original word when adjoining the record. This preserves overlap exactly since the observation kernel is common. Given a record the prior label weights are multiplied by their respective record probabilities and renormalized. Labels of zero joint mass drop out. Positive-mass conditioning is continuous on this finite table, so closure is harmless. Conditional independence is required only under the target. Arbitrary rival spill is allowed.

For an adverse check take two triples linked by one bond with $`e^{2a}=7`$. The marginal weights on the incident spins favor agreement by seven to one. On the blank record they cancel to equal values. A rival concentrated on an aligned word assigns blank probability $`1/7`$ versus the target's $`1/4`$. Disclosing a rejected proposal instead forces disagreement, breaking independence.

## Survival by charging the conditioned proposal law

Let $`Y_e`$ be one if no proposal touches triple $e$, with mean $`p_e=e^{-2w_e}`$ where $`w_e`$ sums incident absolute weights. Let $`H=\sum_e p_e`$. Free count $R$ dominates $`\sum_e Y_e`$. Under the product proposal law $`\mu`$, condition on $`\sum_e Y_e\lt H/2`$ to obtain $`\nu`$, omitting null events. Write $`q_e=\mathbb E_\nu Y_e`$. In a single order of proposal coordinates, each chain-rule divergence of an incident marginal to its product reference is bounded by the sum of full-history charges on its coordinates. Indeed the shorter history averages the conditional law while the reference stays fixed. Each coordinate occurs at most twice. Projecting further onto $`Y_e`$ gives
```math
 2D(\nu\Vert\mu)\ge\sum_e D(\mathrm{Ber}(q_e)\Vert\mathrm{Ber}(p_e))\ge\sum_e[-q_e\ln2-\ln(1-p_e/2)]\ge H/8.
```
For the middle bound tilt the reference by $`2^{-Y_e}`$. The last step uses $`\ln2\le3/4`$. Divergence is minus the log event probability, hence $`\Pr(R\lt H/2)\le e^{-H/16}`$. This argument concerns the unseen proposals alone.

Set $`b=\tanh\rho\le1/8`$. On good records $`\ln M\le Hb/32`$ implies $`\ln M\le Rb/16`$. The product bound [`f318767b7` (3)](j20-depend-sparse-weak.md#from-one-component-to-a-product-target) applies after flipping one coordinate of each negative triple. I checked the entropy step using the earlier [two-sector check](../information-dec20/i20-check-positive.md). Two iid copies of an overlap law conditional on a label have agreement and disagreement sectors with mutual information given the mask bounded by twice their one-copy divergence to the component. This follows by the quadratic cancellation in the doubled reference. The conditional entropy deficits of successive triples sum to at most twice the divergence to uniform. Odd disagreements cancel by exchange. Two disagreements charge the product of the sector means to the conditional deficit by Pinsker and the covariance to the square root of twice conditional mutual information. Zero disagreements in a triple of marginal $u$ contribute at most one quarter of its absolute mean parity plus $`s-1/8`$, where $`s=\sum u^2`$, by expanding around uniform. On this disjoint event the deficit pays at least $`s\ln(8s)\ge s-1/8`$ by the entropy bound for $`u^2/s`$ from Jensen.

Thus the cited (2) survives dependence across triples. With $d$ minus log conditional overlap, normalizing the minimum costs divergence at most $d$ to either law. Assigning its rival posterior label costs at most $`\ln M`$ extra divergence to uniform on average and at most $d$ mean divergence to components. Mean parity sum differs from $`Rb`$ by at most $`\sqrt{2Rd}`$ by product marginal divergence. Using the log target density relative to uniform gives the cited lower bound $`\ln M\ge R(3b/8-b^2)-4\sqrt{Rd}-d`$. Substitution forces $`d\ge Rb^2/1024`$.

Each good record costs at most its larger marginal probability times conditional overlap. These maxima sum to at most two. Bad records cost only target probability. This gives
```math
 1-\mathrm{TV}(P,Q)\le e^{-H/16}+2e^{-Hb^2/2048}.
```
Since $`\sum_e w_e\le2W`$, Jensen gives $`H\ge m e^{-4W/m}`$. No restriction on the rival graph was used.

## List costs and a slowly diverging allowance

For any background, mark satisfied cubic terms with probability $`1-e^{-2\rho}`$ and report each marked triple's values. The posterior is pinned quadratic. For an iid list of $M$ such posteriors, writing $J$ for the marking kernel, the expected chi-square divergence of their uniform average to $P$ is
```math
 M^{-1}\left(\sum_{z,x} P(x\mid z)J(z\mid x)-1\right)\le M^{-1}((1+4(1-e^{-2\rho}))^m-1).
```
Expand the variance per word and apply Bayes, then sum record likelihood suprema, with four satisfying values per triple. Pins are limits of fields. Thus $`M=\lceil e^{10m\rho}\rceil`$ allows TV at most $`e^{-m\rho}/2`$ for a deterministic list.

For the other direction choose $`k=\min(\lfloor m/2\rfloor,\lfloor W_n/(4m)\rfloor)`$ and distribute triples into groups of sizes $`d\in[k,2k]`$. In each group place a unit ferromagnetic clique on the $`2d`$ variables $`x_i,-y_i`$. This uses no fields and at most $`4mk`$ total weight. Set each cubic sign negative. **Sum out every third spin** $`z_i`$ under the target. Each contributes $`2\cosh\rho`$, leaving the exact signed clique law. The corner $`I_i=\mathbf1\{x_i=y_i=z_i=-1\}`$ requires nonalignment, hence loss at least $`2(2d-1)`$ in the background score. Against one aligned configuration,
```math
 \alpha_i=P(I_i=1)\le 2^{2d}e^{-4d+2}\le e^{-k}
```
eventually. Mark each such corner independently given the word with probability $`p=1-e^{-8\rho}`$. The posterior given the marked set $K$ has score $`A+D-8\rho\sum_i I_i`$ and the marked pins. The cubic coefficients cancel because the corner indicator has coefficient $`-1/8`$.

For binary entropy $h$ in nats and word $X$, conditional independence and entropy subadditivity give
```math
 I(K;X)\le\sum_i [h(p\alpha_i)-\alpha_i h(p)]\le p\sum_i\alpha_i(1+\ln(1/\alpha_i))\le8m\rho e^{-k}(1+k).
```
The blank term of $`h(t)`$ is at most $t$. The negative part of information density has expectation at most $`1/e`$ by integrating $`-u\ln u`$ for likelihood ratios $`u\le1`$ against the product law. For fixed TV tolerance $`\delta`$, truncate at $`t=2(I(K;X)+1/e)/\delta`$. Markov bounds the upper tail by $`\delta/2`$. [Cuff, Corollary VII.2 (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16) in natural logs gives remaining expected TV at most $`\sqrt{e^t/M}/2`$ for iid records and uniform index. Taking $`M=\lceil e^t/\delta^2\rceil`$ gives $`\ln M=o(n\rho)`$ even if $k$ diverges arbitrarily slowly. This disproves a **uniform** guarantee under a superlinear allowance. A single huge field, for example, still leaves $`H\ge m-1`$.

## External scope and verification

[De Candia et al., following (3)](https://arxiv.org/pdf/cond-mat/9812107#page=2) use satisfied bonds for signed Ising interactions of common magnitude. [Gavinsky et al., Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2) supplies the read-two concentration principle. Neither alone compares rival posteriors. The relevant operation here is applying one kernel to both word laws, keeping enough independent target triples while preserving the competitor family. This yields an exponential label requirement with a linear-in-strength bit price. The check concerns total absolute weight, with no individual classification, priority or implementation claim. Archive terms included weak triple, signed Ising couplings and read-two.

[Python](j20-check-dense-background.py) uses exact finite masses for the disclosure control and groups of two through five triples with $`e^{2J}=7`$ and $`e^{2\rho}=9/8`$. Logarithms and information comparisons are floating point. [Lean](j20-check-dense-background.lean) checks the tilt and tail arithmetic, blank entropy term and spin marginal at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The general reasoning is handwritten. Parent Python and Lean replayed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-dense-background.py
p="$PWD/metrics/information-dec20b/j20-check-dense-background.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
