# Finite local records suffice for arbitrary joint answer rules

**VALUE · j20-value-plain · 20 December 2026 · reduction.** The shared support problem without observations reduces, on every bounded wire range, to lotteries whose local channel has a uniformly bounded alphabet and whose decoder is a deterministic table. This allows arbitrary joint decisions and does not presume a consistent word. The bound is on the size of each record, **not** on how many tables are mixed. In particular an obstruction at bounded rate must persist when local record alphabets are bounded in terms of the rate bound and TV margin.

## Statement

Use [announced pairs (1)](../information-dec20/i20-value-subsets.md) at `028c60768`, checked at [`445f7a961`](../information-dec20/i20-check-subsets.md). Observation and baseline are constant. Alice sends one fixed-length message before Bob learns two distinct positions. At the positions compare the joint answers to independent target rows $`C_x,C_y`$ in TV after randomization, worst over words and ordered pairs. Shared and private random bits are unlimited. For each full-support prior $`\pi`$ the one-site formula allows a finite shared lottery with branches independent of states. In branch $b$ use independent records given the two states via $`P_{b,x}`$ and $`P_{b,y}`$, then an arbitrary joint decoder. Charge the largest branch mutual information between a state and its record. Test TV after mixing. Use binary logs unless marked otherwise.

Suppose this criterion holds at rate $R$ and limiting tolerance $e$, with arbitrarily small slacks as in that formula. For any $`0\lt\delta\lt1`$, at **the same cap** $R$ and tolerance $`e+\delta`$ we can require at each prior that

- the records lie in $`[m]`$ for $`\log m=O((R+1)/\delta^2)`$,
- each branch uses a deterministic $`m\times m`$ table of pairs of letters.

For $`R\lt(\delta/16)^2`$ even a single constant record and a single stochastic answer table suffice. With deterministic tables that distribution can instead be drawn by the lottery. At larger rates we use proposal lists. The [strong functional representation lemma of Li and El Gamal, Theorem 1](https://arxiv.org/pdf/1701.02827#page=2) bounds a conditional entropy averaged over a seed. We need the cap in **each** retained branch, including the chosen list, while keeping the answer law under two independent selections from that very list. No full input-output coupling with public randomness is imposed.

## Small rates

Set $`t=\delta/16`$. If $`R\lt t^2`$, for any test prior $`\lambda`$ choose a nearby full-support prior with a small uniform admixture. Use the formula there at sufficiently small slacks. By prior concavity each branch has cost less than $`t^2`$ at $`\lambda`$, by taking the admixture and rate slack small enough. Take error at most $`e+t`$. Replacing every branch row by its record marginal at $`\lambda`$ costs less than $t$ in mean one-site TV across states and branches by Pinsker and Jensen. This bound remains strict in a neighborhood if the strategy and replacement are held fixed. A finite subcover and finite minimax against states give a mixture of such strategies at mean one-site loss at most $t$ **on every state**. The pair loss is at most $`2t`$. After replacement the answer distribution is independent of both states, so one joint decoder can draw it directly.

## Prepare bounded likelihoods

Assume $`R\ge t^2`$. Fix a work prior $`\pi`$ of full support. Apply [mixed-prior dilution](../information-dec20/i20-value-slack-capacity.md#uniform-row-control-by-changing-the-prior) at `254092d4d` with formula slacks at most $`t^4`$. We obtain a lottery $`w_b`$ with cost at most $`R+t^4`$ in each branch at $`\pi`$, error at most $`e+t^4+2t`$ and reference record laws $`r_b`$ with

```math
\sum_b w_b D(P_{b,x}\Vert r_b)\le(R+1)/t\qquad\text{for every }x .
```

Indeed against any test prior $`\lambda`$ start at $`(1-t)\pi+t\lambda`$ and erase each record independently with probability $t$. Concavity gives the cost bound at $`\pi`$. Use the thinned marginal at the starting prior as reference. The resulting mean divergence at $`\lambda`$ is strictly below the displayed right side. Use the preceding finite subcover and minimax step with these fixed references. This retains the component strategies as branches.

Put $`\gamma=t^4`$. In each branch use the proposal

```math
\mu_b=(1-\gamma)\sum_x\pi(x)P_{b,x}+\gamma r_b,\qquad
\log B=\frac{(R+1)/t+\log(1/\gamma)+1}{t}.
```

The mean row divergence to this proposal at $`\pi`$ is at most $`R+3t^4`$ **within every branch**, by the divergence chain rule and $`-\log(1-\gamma)\le2\gamma`$. At each state the mean divergence over branches is at most $`(R+1)/t+\log(1/\gamma)`$. Write $`W_x=P_{b,x}/\mu_b`$ suppressing the branch, and $`V_x=\min(W_x,B)`$ on positive proposal atoms. All record rows are supported there. The average over branches of omitted mass $`1-\mathbb E_{\mu_b}V_x`$ is at most $t$ for each state. Indeed $`W_x\gt B`$ has proposal probability at most $`1/B`$, so binary divergence bounds its actual probability by the row divergence plus one, divided by $`\log B`$.

## Normalization with a per-list cap

Use the convex charge

```math
f(s)=(s\ln s-s+1)/\ln2,\qquad s\ge0,
```

with the continuous value at zero. It is nonnegative, minimized at one and decreases weakly under any move toward one, including the clipping above. On $`[0,B]`$ it is bounded by $`M=2+B\log B`$.

Choose $`m=\lceil M^2/t^{10}\rceil`$. Add to the branch a list of $m$ independent records $`u_i`$ sampled from $`\mu_b`$. For each state $x$, start with weights $`v_i=V_x(u_i)`$ and move **only toward one** to give weights $`v'_i`$ summing to $m$. If the sum is above $m$, use a common fraction of the excesses $`(v_i-1)_+`$ to reduce it to $m$. If below, use a common fraction of $`(1-v_i)_+`$ to increase it. The local record is the index with probabilities $`v'_i/m`$. Comparing to the uniform index, the branch mutual information is at most

```math
\frac1m\sum_i\sum_x\pi(x) f(v'_i)
\le \frac1m\sum_i\sum_x\pi(x) f(V_x(u_i)).
```

On the right the independent terms indexed by $i$ are in $`[0,M]`$ and have mean at most $`R+3t^4`$ by the proposal calculation. Chebyshev at slack $`t^3/2`$ gives probability at most $`4t^4\le t`$ of a larger value than $`R+t^3`$. Replace such lists by a zero-cost branch. On each remaining list replace the selected index independently by index one with probability $t$. By revealing that flag for the cost estimate the rate is at most $`(1-t)(R+t^3)\le R`$. These last two modifications cost at most $`3t`$ pair TV.

## Two uses of the same list

Before those last modifications put $`S_x=m^{-1}\sum_i V_x(u_i)`$. In each branch $`\mathbb E S_x\le1`$, $`\mathrm{Var}(S_x)\le B^2/m\le t^2`$. The raw index weights, divided by $m$ but uncorrected, give a product subtable on distinct indices whose expectation, mapped back to the proposed records, equals

```math
(1-1/m)\,(\mu_b V_x)\otimes(\mu_b V_y) .
```

The names in the list may coincide. Independence applies to **different indices**. This expected table is dominated by the required original record law. Its mass deficit after mixing is at most $`1/m+2t`$ at any state pair.

Moving to normalized probabilities can lose at most

```math
(S_x-1)_+ S_y+(S_y-1)_+
```

of the raw subtable on a list. Indeed replace the first factor, then the second. All changes within each factor have one sign, and after the first step the first factor has mass one. The expected loss is at most $`t\sqrt{1+t^2}+t\le3t`$ by Cauchy and the moment bounds. This comparison keeps a common submeasure and needs no assumptions on the untested diagonal of the table. Applying the original joint decoder on the recovered records preserves the TV bound. Thus total error is at most

```math
e+t^4+2t+1/m+2t+3t+3t\le e+\delta .
```

Sample a deterministic table by pre-drawing the decoder responses at every ordered index pair, as part of the shared lottery. Its cap is unchanged. The chosen $m$ has the asserted log size.

## What remains

With bounded rates, fixed extra TV and no observation, it therefore suffices to consider finite record alphabets of uniformly bounded size. The labels in the tables, the number of states and the mixing support may still be unbounded. [The direct result](j20-value-plain-local.md) at `9d08202d4` covers a record whose answer is independent of its partner. Here each index can supply different letters in different columns. A redraw that preserves the distribution of each column separately need not preserve what a record can do in all columns at the original price. A support result for bounded record size with arbitrarily small fixed extra TV would settle every bounded-rate range by splitting the allowance between the two steps. The separate unbounded-rate regime would remain.

[Python](j20-value-plain-records.py) via `python3.13 -B metrics/information-dec20b/j20-value-plain-records.py` checks 1,404 list rows and 144 pair comparisons with zeros and repeated proposal names. Mass corrections and pair inequalities use rational arithmetic. The scalar log check is numerical. [Lean](j20-value-plain-records.lean) proves nonnegativity and the move toward one in nats using `Real.convexOn_mul_log` in project Mathlib, `--trust=0 -DwarningAsError=true`. Both declarations print only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic argument is by hand. Author checks only, priority and independent review open.
