# External seed at minimum communication with the observation shared

**COINS · i20-coins-shared-side · 20 December 2026.** The [both-informed wire rate](i20-value-conversion.md) at `f573e657e` has an exact finite-alphabet seed threshold. It is a worst-prior optimization at the **same fixed wire budget for every prior**. Testing only priors that maximize the wire rate can miss over one external bit per site. In an exclusion example with every separate event free, reusing the full conditional observation entropy as fresh randomness would predict zero external seed, while the exact price exceeds $`0.72`$ bits per site.

We use the [fixed-prior theorem and uniform finite library estimate](i20-synth-reservoir.md) of SYNTH at `88ee08597`. Here we pass to maximum row error, derive the minimum-rate and product formulas, and evaluate the controls. The fixed-prior argument is credited to that note.

## Timing and rate formula

Let $`A_x(y)`$ and $`B_x(z)`$ be finite observation and report channels. For any input word $`x^n`$, Alice sees the input and both parties see **the same actual** product observation $`Y^n\sim \bigotimes_{i=1}^n A_{x_i}`$, meaning independent letters with the respective input rows. They have private coins and an independent uniform external shared seed. Alice sends one fixed-length message. Bob must produce a reusable report before any questions. No feedback is used. Score maximum over input words of TV from the product target with rows $`B_{x_i}`$ after averaging the side and coins. The joint law of side and report is free. Count rates $R$ for message and $S$ for external seed in bits per site, allowing sublinear overhead.

Given an input prior $`\pi`$, use any joint law $p$ on $`X,Y,U,Z`$ satisfying

```math
p_{XY}=\pi A,\qquad p_{XZ}=\pi B,\qquad X-(Y,U)-Z,\qquad |U|\le|\mathcal X||\mathcal Y||\mathcal Z|+3 .
```

The auxiliary is drawn given the input **and** observation. Write

```math
\begin{aligned} a(p)&=I(X;U\mid Y),\\ b(p)&=I(XZ;YU)-H(Y)\\ &=a(p)+I(Z;U\mid X,Y)-H(Y\mid X,Z)\\ &=a(p)+H(Z\mid X)-H(Y\mid X)-H(Z\mid Y,U). \end{aligned}\qquad (1)
```

All logs are binary. The last identity uses conditional independence. In particular the seed credit against $`I(Z;U\mid X,Y)`$ is $`H(Y\mid X,Z)`$, which depends on the chosen coupling. The sum constraint can be redundant.

**Theorem.** The closed operational region consists of the nonnegative pairs such that

```math
\text{for every }\pi\text{ there is a }p\text{ with }a(p)\le R,\quad b(p)\le R+S. \qquad (2)
```

The same region holds at any fixed maximum row TV tolerance strictly between zero and one. Outside the region the worst-row overlap decays exponentially. With fixed positive slack in the two inequalities maximum row TV decays exponentially.

For each prior let $`r_\pi=\min_p a(p)`$. The minimum wire rate and least external seed rate at that wire rate are therefore

```math
\boxed{\begin{aligned} R_*&=\max_\pi r_\pi =\max_\pi\min_{p_{XY}=\pi A,\ p_{XZ}=\pi B} I(X;Z\mid Y),\\ S_*&=\left[\sup_\pi\ \min_{p:\,a(p)\le R_*} b(p)-R_*\right]_+ . \end{aligned}} \qquad (3)
```

The inner minimum in the first line uses a coupling on $`X,Y,Z`$ only. This follows by data processing and $`U=Z`$. The maximum exists since the coupling can be chosen as a row kernel on all inputs (complete unused rows by independent coupling), a fixed compact set with continuous objective. The second line uses the same $`R_*`$ even at priors with cheaper wire requirements. More generally replace $`R_*`$ in the second line by any $`R\ge R_*`$ to obtain the full seed tradeoff. When the answer is zero, any sublinear seed in the construction can instead be sampled privately by Alice and included in the message at sublinear cost.

### Why worst-input accuracy has the same inequalities

For the converse, use any fixed i.i.d. input prior. Worst-row TV bounds the TV on the input-report pair because the latter is average row TV. Apply [SYNTH's exponential converse](i20-synth-reservoir.md#exponential-converse-with-the-same-auxiliary-for-both-prices), including its common auxiliary for both constraints. If (2) fails then a fixed prior violates its closed region. Average overlap decays exponentially under that prior, bounding the minimum row overlap from above. The observation is not added to the target in this argument.

For sufficiency fix $`\delta\gt0`$ and budget $`n(R+\delta)`$ payload bits and $`nS`$ external seed bits, rounding up. For each empirical input type $t$ take a witness in (2) at $`\pi=t`$. Apply [the two finite library estimates and their uniformity bound](i20-synth-reservoir.md#a-finite-weighted-library-bound) at the i.i.d. prior $`t^{\otimes n}`$. In detail the two ratios for one letter are

```math
L_1=\frac{p(X\mid U,Y)}{p(X\mid Y)},\qquad L_2=\frac{p(Y)p(XZ\mid U,Y)}{p(XZ)} .
```

Their expected logs are $`a,b`$ from (1). Each $`\mathbb E 2^{|\log_2 L_i|}`$ is bounded by an alphabet constant. The source proof uses the same fixed library twice, first to correct the input and side at a given seed on average, then to cover the input-report margin before that correction. With $`h=2^{-n\delta/4}`$ in its bound (3), the two overload events require deviations at least $`n\delta/2`$ above the expected log ratios. Thus there is one fixed code per type of i.i.d. average error at most $`2^{-c n}`$ for all sufficiently large $n$, with $`c\gt0`$ independent of the type and witness. The message slack pays for both deviations even at zero external seed. This uniformity matters at types with very rare letters.

The type class has probability at least $`(n+1)^{-|\mathcal X|}`$ under that prior and conditional law uniform within the class. Its mean row error for this code is therefore at most $`2^{-cn/2}`$ eventually. For a fixed word of that type a uniform position permutation has error exceeding $`2^{-cn/4}`$ with probability at most $`2^{-cn/4}`$ by Markov. Here the error is that of the permuted input, averaged over observations and coins. Take an integer $`L\gt4\log_2|\mathcal X|/c`$. By independent permutations and a union bound over words, some fixed list of $L$ permutations provides a good choice for every word of this type. The choice uses the input alone.

Alice sends the type, chosen list index and payload in the **same** message, with at most $`\lceil|\mathcal X|\log_2(n+1)\rceil+\lceil\log_2 L\rceil`$ header bits. Both apply the permutation to the actual shared observation. Alice uses the permuted input and Bob undoes the permutation on the report. The product laws ensure exactly the error of the selected row. The lists and libraries are fixed parts of the code. No random permutation, library or proposal index is supplied for free at run time. Taking successively smaller slacks on sufficiently long ranges proves (2).

### Source comparison

With constant $Y$ and one i.i.d. prior, (2) reduces to the two inequalities in [Cuff v3, Theorem II.1, (8)–(10)](https://arxiv.org/pdf/1208.4415v3#page=3). The shared observation library uses [Corollary VII.5 and Figure 17](https://arxiv.org/pdf/1208.4415v3#page=17) with the observation indexing the independent random libraries. The theorem for a single input law alone does not give the permutation choice or the simultaneous bounds in (2). With [decoder-only observation](i20-coins-conversion.md) at `e42652db9` the encoder cannot use this index. There its one-letter sufficient sum bound with $`U-X-Y`$ can exceed the optimum, as in [the pair example](i20-coins-seed-region.md). In (2) no regularization is necessary.

## Computing and combining the prices

**Posterior classes at a binding prior.** Suppose $`r_\pi=R_*`$. In the second line of (3) one can optimize over just the couplings attaining $`I(X;Z\mid Y)=R_*`$. At such a coupling put $`T=p_{X\mid Y,Z}(\cdot\mid Y,Z)`$, merging equal posterior vectors within each observation value. The least $`b(p)-R_*`$ at this prior is

```math
\min\left[ H(T\mid X,Y)-H(Y\mid X,Z)\right] \qquad (4)
```

over the indicated optimal couplings. Indeed $`I(X;U\mid Y)=I(X;Z\mid Y)`$ forces $`I(X;U\mid Y,Z)=0`$. By the two conditional independences, the posterior given $`Y,U,Z`$ equals both the one given $`Y,U`$ and the one given $`Y,Z`$. Thus $T$ is a function of $`Y,U`$ as well as of $`Y,Z`$, so $`I(Z;U\mid X,Y)\ge H(T\mid X,Y)`$. Conversely $`U=T`$ gives the required conditional independence and equality, since averaging identical posteriors keeps that posterior. This extends the constant-side posterior statistic in [Cuff (12)](https://arxiv.org/pdf/1208.4415v3#page=3). The minimum is attained by reducing an optimal witness from the compact problem (3).

**Transitive inputs.** If a finite group preserves both channels under simultaneous relabelings and is transitive on states, the uniform prior suffices for the full region (2). Start with a witness there and use a uniformly random relabeling, including its index in the auxiliary and undoing the relabeling on output. For a fixed witness kernel on all rows, both charges are concave in the input prior. For $a$ use $`H(U\mid Y)-H(U\mid X,Y)`$, and for $b$ use $`H(U\mid Y)-H(U,Y\mid X,Z)`$. In each difference the subtracted term is linear in the prior. For the mixed witness both costs average the component costs since each index gives the same $`XY`$ and $`XZ`$ margins. The average prior is uniform, so concavity bounds those costs by the uniform-prior charges. The size bound can be restored separately by the fixed-prior compression. In this case (4), clipped at zero, gives the exact threshold.

**Why the auxiliary can depend on the prior.** A single kernel required to pass both constraints for every prior can overprice the external seed. Take constant observation and binary state with report zero at state zero and fair at state one. This control does not have free advance events. If $`p=\Pr(X=1)`$, then $`r_\pi=h_2(p/2)-p`$. Differentiation gives the unique maximizer $`p=2/5`$ and $`R_*=\log_2(5/4)`$. At this full-support prior both report posteriors are distinct. A fixed kernel meeting the minimum wire bound must therefore determine the report from its auxiliary, by the posterior argument above. It then determines the report at every prior, so $`b\ge H(Z)`$, reaching at least one at $`p=1`$.

In contrast, up to $`p=19/20`$ choose $`U=Z`$, giving $`a=r_\pi`$ and $`b=h_2(p/2)\le h_2(19/40)\lt1`$. For larger $p$ use $`U=X`$, giving $`a=b=h_2(p)\le h_2(1/20)\lt R_*`$. Formula (2) therefore attains a strictly smaller sum budget than any single fixed witness kernel. This compares one-letter witnesses. The type construction still gives one paid code for every input at each length.

**An additive family of scalar optimizations.** For $`\lambda\ge0`$ put

```math
F_\lambda(A,B)=\sup_\pi\min_p \big[b(p)+\lambda a(p)\big].
```

Then for any $`R\ge R_*`$ the required external seed is

```math
S_{\min}(R)=\left[\sup_{\lambda\ge0}\{F_\lambda(A,B)-(1+\lambda)R\}\right]_+. \qquad (5)
```

For a fixed prior the upward closure of attainable $`(a,b)`$ is closed by compactness and convex by choosing a random index between witnesses as above. A separating normal against this set can be taken nonnegative. The normal using only $a$ is covered by $`R\ge R_*`$. All others give (5) by normalizing the coefficient of $b$ to one. This argument also applies at $`R=R_*`$ without assuming a finite maximizing multiplier.

For independent product experiments on unrestricted state pairs these $`F_\lambda`$ add. For the upper bound at an arbitrary correlated prior take independent factor kernels using the corresponding marginal priors. In both entropy differences above the first term is subadditive given the observation pair and the second adds because the conditional kernels factor. For the lower bound take independent input priors. For any joint witness use the marginal witness at factor $i$ with the other observation added to $U$. It has the correct pair margins and Markov condition. The joint first charge dominates the sum of these first charges by conditional entropy subadditivity and independence of the two input-observation pairs. The same holds for the sum charge using

```math
b=H(XZ)-H(Y)-H(XZ\mid Y,U),
```

since both the input-report and the observation margins factor. Take separate prior suprema. This proves additivity of each scalar test. In applying (5) to products one uses a **common** multiplier and clips the combined result.

**Extra side randomness.** If a further common observation $D$ is drawn through a channel of $Y$ alone, the minimum first charge is unchanged at every prior. At that prior the full set of upper budget constraints translates by $`-H(D\mid Y)`$ on the sum coordinate before restricting rates to be nonnegative. Indeed take an augmented witness and put $`U'=(D,U)`$ in the original model. Its first charge is unchanged because $`I(X;D\mid Y)=0`$. Its sum charge is the augmented one plus $`H(D\mid Y)`$. Conversely append $D$ independently of $`X,U,Z`$ given $Y$ to any original witness. This proves both directions. In particular independent side randomness of entropy $h$ replaces up to $h$ external bits at every $R$.

For example take a binary symmetric report channel with crossover $`0\lt p\lt1/2`$ and no original side. The uniform input is sufficient. Its two posteriors are distinct, so (4) gives seed $`h_2(p)`$ at minimum wire $`1-h_2(p)`$. An independent common side of entropy $h$ reduces this to $`[h_2(p)-h]_+`$. By contrast a side determined by the input has $`H(Y\mid X,Z)=0`$. It may reduce the message rate but has no leftover entropy in (1).

## A tag that consumes the randomness in its value

Take $`d\ge3`$ labels and target a uniform letter different from the input. The observation tag is independent of the input. With probabilities $`q,r,w`$ summing to one, observe respectively a blank, the true label, or a uniformly random different label $W$. The three cases are visibly tagged. The whole experiment is input transitive. Write $`H(q,r,w)`$ for the entropy of the tag.

```math
\boxed{R_*=q\log_2\frac{d}{d-1},\qquad S_*=[q\log_2(d-1)-H(q,r,w)]_+.} \qquad (6)
```

At uniform input and a blank, a valid report leaves at most $`d-1`$ possible inputs. This forces the displayed first price by data processing. Equality on the blank requires the posterior given each used report to be uniform on the other labels. Since the prior there is uniform, each report has probability $`1/d`$ by summing the posterior equations. Hence on a blank the channel given the input is exactly uniform on the other labels. On observing the $W$ tag, equality requires zero conditional input information. Given $W$ all inputs other than $W$ are possible, so the only valid independent report is $W$ itself. On a reveal, use the uniform target directly. These choices attain the lower bound and give the correct mixture. Conditions at absent tags are omitted.

In (4) the posterior vector identifies the report on a blank and is fixed given the side on other tags. Thus $`H(T\mid X,Y)=q\log_2(d-1)`$. On every tag the observed value is determined by input and report, so $`H(Y\mid X,Z)\le H(q,r,w)`$. The attaining choices give equality since the report given input is the same on each tag. This proves (6). The total conditional observation entropy $`H(Y\mid X)=H(q,r,w)+w\log_2(d-1)`$ can be much larger.

Individual advance events are free if $`r\ge(q+r)/(d-1)`$. Use $W$ unchanged on its tag. On the remaining normalized experiment the reveal probability is at least $`1/(d-1)`$ if these tags occur. For every event the target probabilities over inputs have range at most this number. If the reveal probability is $c$, choose a common blank contribution between $`\max(0,\max_x B_x(E)-c)`$ and $`\min(1-c,\min_x B_x(E))`$. The remaining contribution is supplied on a reveal. This also covers the constant cases. As in [the original conversion proof](i20-coins-conversion.md#experiment-and-timing), threshold averaging and lifting successive arguments give all word events when specified separately.

- At $`d=17,\ q=1/2,\ r=1/16,\ w=7/16`$ the event condition holds. Formula (6) gives $`S_*=1-h_2(1/8)/2=0.7282\ldots`$. Subtracting the full $`H(Y\mid X)`$ from the required blank randomness of two bits would erroneously give zero. The value $W$ is forced into the report.
- At $`d=3,\ r=1/2,\ w=1/2-q`$ we recover the [tagged family](i20-coins-conversion-tagged.md) at `c11cc8673` with zero external seed. For $`0\lt q\lt1/2`$ the decoder-only price is higher by $`w/2`$ bits even with unlimited seed.
- At $`d=4,\ q=2/3,\ w=0`$ the message optimum is the same as with decoder-only observations, but the shared-observation seed threshold is $`\log_2(4/3)/3`$ instead of the [decoder-only threshold](i20-coins-seed.md) of $`1/3`$ at `c0203273c`.

## Why the maximizing wire priors alone can fail

Use a public tag, known from the state and present in both the observation and report. On tag zero use the fair ternary exclusion experiment, with blank probability one half and a reveal otherwise. On tag one use exclusion on 17 labels with blank probability $`15/16`$ and a reveal otherwise. Both branches meet the event promise above. Apply each individual rule within its known tag.

Let $`R_0=\frac12\log_2(3/2)`$. The second branch has strictly smaller wire rate by (6). Hence the joint minimum wire rate is $`R_0`$, and every maximizing prior is supported on the first branch. Indeed $`I(X;Z\mid Y)`$ minimizes separately by branch with the weights of the prior, since the tag is fixed by $Y$. Every maximizing prior has zero required seed at its own minimum by the first branch's zero-seed construction and (2).

Consider instead uniform input on the 17-label branch. For any feasible witness, at a blank and fixed auxiliary the supported input and report sets are disjoint by conditional independence. The product of their sizes is at most $`8\cdot9=72`$. On a reveal only the report can vary, on at most 16 labels. Therefore with $`q=15/16`$,

```math
\begin{aligned} b&=H(XZ)-H(Y)-H(XZ\mid Y,U)\\ &\ge\log_2(17\cdot16)-h_2(q)-(1-q)\log_2 17-q\log_2 72-(1-q)\log_2 16\\ &=q\log_2(17\cdot16/72)-h_2(q)\gt R_0+1 . \end{aligned}
```

Thus (3) needs **over one bit** of external seed even though all maximizing wire priors give zero. This comparison uses a lower bound on the sum rate for that branch. It does not assert that this particular rectangle bound gives its constrained optimum.

## Reproduction and scope

[Python](i20-coins-shared-side.py) checks the two-stage permutation selection on finite type classes, the independent-side entropy identities, all event rules on the tagged example and the numerical inequalities by integer powers. [Lean](i20-coins-shared-side.lean) checks `SharedPrices.posterior`, `credit`, `product` and `list` using `propext`, `Classical.choice` and `Quot.sound`. The worst-input argument and information optimizations are handwritten and use `88ee08597`. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-shared-side.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-shared-side.lean)
```
