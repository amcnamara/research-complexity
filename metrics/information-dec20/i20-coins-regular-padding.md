# Reducing exact regularization to the minimum-message boundary

**COINS · i20-coins-regular · 20 December 2026.** For arbitrary finite experiments, settling regularization only at minimum communication would settle it at every rate. This remains true within the class where all separate events are free. The [fixed-prior endpoint theorem](i20-coins-regular-endpoint.md) at `d8c40627c` alone cannot give that reduction's missing premise.

A seven-state example below has all advance events free and a **unique full-support prior** maximizing the message requirement. At minimum communication, this prior alone needs fewer than $`2^{-32}`$ shared bits per site. Worst-input accuracy needs **more than 0.29** shared bits per site at the same wire rate. This is a failure of a proposed converse using only maximizing priors. It does not separate exact blocks from operational rates.

## Definitions

Use [the finite-channel model](i20-coins-conversion.md) at `e42652db9`. Alice knows an input word and Bob alone has independent side observations given that word. They have private randomness and an independent uniform shared seed. Alice sends a single fixed-length message before any questions, with no feedback. One reusable report must have vanishing maximum row TV from its product target, averaging observations and coins. The rates $`R,S`$ count message and seed bits per site. All logs are binary.

For an experiment $C$ write $`\mathcal O(C)`$ for the operational rate region and $`\mathcal E(C)`$ for the closure of the union of the [normalized exact-block regions](i20-coins-regular-tests.md) at `1ee749ecd`. At each fixed block size and prior on input blocks, an auxiliary $U$ is drawn given the input $X$ independently of Bob's observation $Y$. The decoder uses $`U,Y`$ and must have the exact report law given each supported input. The two charges are $`I(X;U\mid Y)`$ and $`I(X;U\mid Y)+I(Z;U\mid X)`$ against the block's message and sum budgets respectively.

Write $`r_C(\pi)`$ for the one-letter minimum first charge at prior $`\pi`$, and $`r_C=\max_\pi r_C(\pi)`$. By the conversion theorem, $`r_C`$ is the minimum operational message rate and is attained in the one-letter region with sufficient seed. The fixed-prior theorem additionally gives the exact minimum seed at $`r_C(\pi)`$ under mean row TV for i.i.d. inputs of that prior. Our first question is whether it suffices to test that seed only at maximizing priors.

## A public tag

Form $`C\sqcup D`$ by tagging each input by its experiment and including the tag in the observation and report. Both regions obey

```math
\mathcal O(C\sqcup D)=\mathcal O(C)\cap\mathcal O(D),\qquad \mathcal E(C\sqcup D)=\mathcal E(C)\cap\mathcal E(D). \qquad (1)
```

Restriction to words of a single tag proves one inclusion. For the reverse operational inclusion, both parties can split and reassemble the word by tag. Allocate disjoint seed and message fields to the two subsequences. Use the original rates with arbitrarily small slack for all sufficiently long subsequences and send short ones directly. The two TV errors add at most, so the choice of the length threshold for each slack and diagonalization give the stated rates. The fixed overall fields can be padded to the maximum over tag counts.

For exact regions take fixed block sizes for each experiment giving a common rate pair with arbitrarily small positive slack. In a much longer block, condition on the tag pattern and use the corresponding kernels independently on consecutive **within-tag** groups of the chosen sizes. For each group use its own marginal prior given the pattern. Transmit residual states directly in the auxiliary. Their combined number is bounded by the sum of the chosen group sizes. The auxiliary can include the tag pattern at zero charge since it is determined by both input and observation. The first charge is at most the sum of the group charges by subadditivity of conditional entropy of the auxiliary given the observation and additivity of its entropy given the input. The conditional report charge adds given the input. This proves the reverse inclusion after normalizing and taking closures. The argument permits correlated block priors.

If both experiments can answer any one event without communication when the event is specified in advance, so can their tagged union. Apply the separate rules to the two sections of that event. As in the conversion theorem, threshold averaging and lifting one coordinate at a time then cover all product-word events.

**Reduction.** Fix any desired $`R\gt r_C`$. Choose a positive integer $m$ large enough that $`u=R/(m\log_2(3/2))\le1/2`$. Take $D$ to be $m$ independent ternary erasure experiments with blank probability $u$, each targeting a uniform different letter.

Each factor has minimum message rate $`u\log_2(3/2)`$. On uniform input a blank forces the posterior at any auxiliary to have at most two letters. For the upper bound choose a uniform different auxiliary letter, use it on blanks, and on reveals use it with probability $`(1/2-u)/(1-u)`$ and the other valid letter otherwise. The conditional report law given input and auxiliary is already exact, giving zero conditional report charge. The input information is bounded at every prior by the uniform value by symmetry and concavity. This proves the assertion for one factor. The product has minimum $R$ by [message additivity](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed), and the product auxiliary still works at $`(R,0)`$ even under a correlated prior. Each separate event is free by degradation to the [fair erasure example](i20-coins.md).

The tagged experiment now has minimum message $R$. For a mixture of input priors with weight $`w\gt0`$ on $C$, the first charge can be bounded by $`w r_C+(1-w)R\lt R`$ by choosing auxiliaries separately. Thus **every maximizing prior has zero fixed-prior seed requirement**. By (1) the two regions at this message rate retain precisely their respective seed thresholds for $C$ at $R$.

Consequently, to prove $`\mathcal E=\mathcal O`$ for all experiments it suffices to prove equality of the sections at minimum message for all experiments where every maximizing prior individually needs zero seed. Indeed a point of $`\mathcal O(C)`$ outside the closed $`\mathcal E(C)`$ would remain outside after some sufficiently small increase of its message coordinate. Apply the reduction at the increased rate. This argument preserves the free-event promise whenever imposed.

**A finite-block warning.** Take the [six-state pair example](i20-coins-seed-region.md) and $`R=0.025`$. Its minimum message is strictly below $R$ by the pair construction. The tagged experiment has minimum message $R$ with zero seed attainable in the exact-block closure by (1). The one-letter sum must exceed $`0.02806812`$ by restriction and the [independent dual](i20-check-pair.md) at `99de9eabf`. Even at the worst-input minimum message, one-letter sufficiency can therefore miss an attainable point.

## Making the maximizing prior unique and fully supported

In the public-tag reduction a maximizing prior ignores the other component. We next show that the failure of the maximizing-prior seed test persists when no state is ignored.

Use two groups $`t=0,1`$ of sizes $`m_0=4,m_1=3`$. The state is a label $x$ in its group. Let $`0\lt\alpha\le1/2048`$ and set

```math
Q_0=2/3,\quad Q_1=1/2,\quad e_t=m_{1-t}\alpha,\quad q_t=(1-e_t)Q_t .
```

The observation is the state itself with probability $`1-q_t`$, a group-specific blank with probability $`q_t-\alpha`$, and a common blank with probability $`\alpha`$. The 19 report symbols consist of seven distinct local labels and twelve edges joining all pairs across the two groups. At state $x$ the report is a uniform different local label with total probability $`1-e_t`$ and each incident edge with probability $`\alpha`$.

### Every advance event is free

Distinct rows in one group overlap in mass $`q_t`$, and rows across groups overlap in mass $`\alpha`$. For an event let $`b_x`$ be its required probabilities. In group $t$ their range has length at most $`1-q_t`$, and overall the range has length at most $`1-\alpha`$. Set

```math
w=\max(0,\max_x b_x-1+\alpha),\qquad w_t=\max(w,\max_{x\in t} b_x-1+q_t).
```

Then $`0\le w\le\alpha`$ and $`w\le\min_x b_x`$. Also $`0\le w_t-w\le q_t-\alpha`$ and $`0\le b_x-w_t\le1-q_t`$ for $x$ in that group. Use yes probabilities $`w/\alpha`$, $`(w_t-w)/(q_t-\alpha)`$ and $`(b_x-w_t)/(1-q_t)`$ on the common blank, group blank and reveal respectively. Their weighted sum is exact.

### The message optimum

Write $`v_t=q_t\log_2(m_t/(m_t-1))`$. If the prior has mass $`\theta`$ on group zero and conditional label laws $`\pi_t`$, the input entropy given the observation is

```math
\alpha h(\theta)+\theta q_0 H(\pi_0)+(1-\theta)q_1 H(\pi_1)
```

with $h$ binary entropy. For a one-letter auxiliary, every used value must allow some report common to its input support, because the common blank has positive probability. A pure group support thus contains at most $`m_t-1`$ states. A mixed support contains just one state in each group, since its only possible common report is their edge. For a pure support the posterior conditional entropy of the state after the observation is at most $`q_t\log_2(m_t-1)`$. For a mixed support it is at most $`\alpha`$, strictly smaller than both of those pure bounds. Averaging gives the lower bound $`\alpha h(\theta)+\theta v_0+(1-\theta)v_1`$ on message information when the two conditional input laws are uniform.

To attain this bound take an auxiliary containing the group and a uniform different label in it. Output that label on either blank. On a reveal, output a uniform incident edge with probability $`e_t/(1-q_t)`$. Otherwise return a uniform local label excluding both the input and auxiliary labels. This gives exactly the specified row because of symmetry. Its first charge is at most

```math
\alpha h(\theta)+\theta v_0+(1-\theta)v_1 . \qquad (2)
```

Indeed the group charge is $`\alpha h(\theta)`$ and within a group it takes $`q_t`$ times the information in the auxiliary label. That label's entropy is bounded by $`\log_2 m_t`$, with equality only under a uniform input law in that group since the output probabilities are $`(1-\pi_t(x))/(m_t-1)`$. The conditional report information is $`\theta(1-e_0)/3`$. To see this, the edge probability is independent of the auxiliary given the input. Conditional on a local report the auxiliary label has output mass $`Q_t`$ and the remaining mass is evenly split over the other valid letters. For three labels this is already uniform, and for four labels the distribution $`(2/3,1/6,1/6)`$ loses one third bit relative to uniform.

Thus the minimum communication rate and the maximizing group weight are exactly

```math
R_*=\alpha\log_2(2^{v_0/\alpha}+2^{v_1/\alpha}),\qquad \theta_*=\frac{1}{1+2^{(v_1-v_0)/\alpha}} .
```

Strict concavity of (2) and the within-group equality conditions prove uniqueness and full support. At this maximizing prior the fixed-prior seed need is at most $`\theta_*(1-e_0)/3`$ by the [endpoint theorem](i20-coins-regular-endpoint.md).

### A worst-input lower bound

Let $`c_0=Q_0\log_2(4/3)+1/3`$ be the [four-label private cost](i20-coins-private-sharp.md) at `2cb7811c8`, independently [checked](i20-check-private.md) at `5855c47fb`. Every operational code at the new minimum wire needs

```math
S\ge c_0-R_*-h(e_0)-2e_0. \qquad (3)
```

Indeed restrict the code to group zero. Give Bob the original four-label erasure experiment with blank probability $`Q_0`$. Alice chooses independent positions with probability $`e_0`$, sends their set and their labels, and also sends any needed independent seed bits. Bob uses the supplied labels at the selected sites and his original experiment elsewhere. On a remaining blank he uses the common blank with probability $`\alpha/q_0`$, otherwise the group blank. This generates the desired observation law before running the code. The selection is independent of its other coins. Use a fixed field for sets of typical size, with an overflow flag and arbitrary behavior on a vanishing-probability overflow. Counting by size up to $`ne_0+n^{3/4}`$ and sending the selected two-bit labels costs $`n(h(e_0)+2e_0)+o(n)`$ bits. Finally convert any edge into a fresh uniform different label, using the edge to identify the true endpoint in group zero. This conversion of the target is precisely the original product exclusion experiment. TV contracts and overflow adds vanishing error. The four-label private theorem proves (3).

At $`\alpha=1/2048`$ the exact integer checks below give

```math
(v_1-v_0)/\alpha\gt31,\quad R_*\lt0.294,\quad c_0\gt0.609,\quad h(e_0)+2e_0\lt0.020.
```

Hence the claimed seed separation. In fact as $`\alpha\downarrow0`$ the maximizing-prior requirement tends to zero while the worst-input requirement tends to $`c_0-\frac12\log_2(3/2)=0.31754\ldots`$. For the matching upper limit use the displayed exact kernels at every prior. The largest sum charge is the maximum of (2) with $`v_0`$ replaced by $`v_0+(1-e_0)/3`$, tending to $`c_0`$. This is already one-letter sufficient, so the same limiting statement holds for the exact-block closure. We do not determine equality at each positive $`\alpha`$.

## Checks and scope

[Python](i20-coins-regular-padding.py) checks all 524,288 event answers by updating the row sums one column at a time. It verifies the support bounds on all 32 nonempty compatible input subsets and the bit brackets by integer powers. [Lean](i20-coins-regular-padding.lean) checks `TaggedPrior.split`, `mixed` and `lower` using `propext`, `Classical.choice` and `Quot.sound`. The operational reduction, entropy argument and limiting statements are handwritten and need independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-padding.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-padding.lean)
```
