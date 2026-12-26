# All the light comes from measured sites

SYNTH · cr-sensor-prior · candidate for partition

A passive binary mask can move the **mean before thresholding**. No additional source or knowledge of the selected sites' intensities is necessary if enough independently selectable sites contribute. Here is a two-batch result and a converse for preset masks. All probabilities below are uniform guarantees for each fixed input. The random seed is independent of that input.

## External measurement rule and the change in protocol

Use the positive Poisson observation row of [Scotté, Galland and Rigneault (1)](https://arxiv.org/pdf/2210.01915v1#page=2). With fixed illumination and a unit gate, a binary row $S$ gives a fresh count of mean $`q(S)=\sum_{i\in S}x_i`$. [Duarte et al., pp. 84–85](https://mdav.ece.gatech.edu/publications/ddtlskb-spm-2008.pdf#page=2) describe routing light by programmable binary micromirrors to a single detector. Use ideal additive **incoherent** intensities, unit throughput and known gain. Ignore leaks, reset losses, dead time, read noise and dark counts. For the bit experiment retain only the event that the count reaches a fixed positive integer $h$. This coarsening is available to a count user. A lower bound for the retained bit alone need not hold for that user.

The papers do not grant arbitrary repeated adaptive rows for the price of one image. In particular, Scotté et al. compare square invertible designs with one exposure per row. We give a consequence for that budget below. For the positive result allow **each** new row, including a repeat or a pilot, at the price of another full gate. A programmable mask can be set independently before each gate. The two-batch protocol additionally requires one intervening readout and mask selection. There is no threshold change, fractional transmission, external reference or clock change.

## Tasks and rates

Let $A$ be a growing integer. Fix the following task before measurements.

1. **Two groups.** One individually selectable target of unknown mean $`0\le u\le A`$ and $`8A`$ other sites of unknown means $`0\le v_i\le1`$ with $`3A\le V=\sum_i v_i\le8A`$. Estimate $u$, $V$ and $`u+V`$.
2. **Balanced cells.** There are $`8A`$ sites with $`0\le x_i\le1`$ and total in $`[4A,8A]`$. A known balanced partition into ten cells, sizes differing by at most one, is given before any masks. Estimate the total of **every union** of cells. This task needs no separate target site. For each cell its total is at most $A$ and the complement has total at least $`3A`$.

For either task all reported sums must be within $`1/A`$ simultaneously with probability at least $`2/3`$ on every allowed input. For a single deterministic threshold selected in advance, optimizing over that choice, the minimax worst expected number of unit gates satisfies

```math
\begin{array}{c|cc}
 & \text{adaptive masks} & \text{preset ordered masks}\\[2pt]
 \text{threshold bit} & \Theta(A^3) & \Theta(A^{7/2}) \\[2pt]
 \text{full count} & \Theta(A^3) & \Theta(A^3)
\end{array}
\qquad (6)
```

Stopping may depend on observed values in **both** columns. In the second, the entire order including repeats must be generated independently of the observations. The bit upper bounds both use $`h=2A`$, only two batches in the first column and a fixed total budget in either column. The count upper bounds follow by measuring each group separately $`\lceil C A^3\rceil`$ times and adding the sample averages. Each average has variance at most $`9/(C A^2)`$. Use Chebyshev with error $`1/(10A)`$ and a union bound. We will account for light separately.

## Reference from cyclic windows

It suffices to handle a target of total $u$ and its complement of total $V$ as in the two-group bounds. A cell can be routed as a whole. Pad the complement by formal zeros up to $`8A`$ labels if necessary. For ten cells, repeat the procedure with error $`1/(10A)`$ and failure at most $`1/40`$ per cell, combining the pilots for all cells in the first batch. Summing the estimates gives the simultaneous guarantee.

Assign each complement site independently to one of $`L=\lceil\sqrt A\rceil`$ bins uniformly. For $`0\le k\le L`$ let $`R_{j,k}`$ be the sites in the $k$ consecutive bins starting at $j$ modulo $L$. Use $`Q_{j,k}=q(R_{j,k})`$ and a bar for the average over all $L$ starting positions. For **every** labeling, every site enters exactly $k$ times. Thus if $`k\gt0`$ and $`0\le l\le L`$,

```math
 \overline{Q}_{k}=(k/L)V,\qquad
 V=(L/k)\overline{Q}_{k},\qquad
 u=\overline{(u+Q)}_{l}-(l/k)\overline{Q}_{k}. \qquad (7)
```

In particular the pilot may select different widths for the two averages. [Shift.lean](Shift.lean) checks the identities via translation in a finite group. This is cancellation **of intensities** after separate inversions. Subtracting binary outputs would give a difference of nonlinear probabilities.

### One event controls all widths

With probability at least $`1-\delta`$, for any fixed small positive constant $`\delta`$,

```math
 \max_{j,k}|Q_{j,k}-(k/L)V|\le C_\delta\sqrt A. \qquad (8)
```

For clarity, let $`D_b=\sum_i v_i(1\{J_i\lt b\}-b/L)`$ for bin labels $`J_i\in\{0,\ldots,L-1\}`$. Replacing the expectation in this centered process by an independent copy inside the expected maximum increases it by Jensen. Swap each pair of original and copy labels independently with probability half. The difference retains its law and is now signed by independent fair signs. By the triangle inequality,

```math
 \mathbb E\max_b|D_b|
 \le2\,\mathbb E\max_b\left|\sum_i\epsilon_i v_i1\{J_i\lt b\}\right|
 \le4\sqrt{\sum_i v_i^2}.
```

Indeed conditional on the labels these are a subset of the partial sums in sorted order, so the second step follows from the squared martingale maximal inequality. The sum of squares is at most $`8A`$. Each cyclic discrepancy is a difference of two prefix discrepancies, also for wraparound since $`D_L=0`$. Markov proves (8) without a growing logarithmic loss.

### Paying for localization

For each $`a\in\{0,u\}`$ (the target excluded or included, even if dark) and each width $`0,\ldots,L`$ spend $`\lceil C_\delta\log A\rceil`$ gates at starting position zero. All observations use $`h=2A`$. With failure probability at most $`\delta`$, by Hoeffding and a union bound, all empirical bit frequencies are within $`1/8`$ of their probabilities. Choose the first width with frequency at least one half, calling the two widths $k,l$ respectively.

At means at most $`h-D\sqrt A`$ the bit probability is at most $`1/4`$, and at means at least $`h+D\sqrt A`$ it is at least $`3/4`$, by Chebyshev since all means are at most $`9A`$ (take $`D=8`$). Width zero and width $L$ are on opposite sides for large $A$. The chosen mean is above the lower boundary and the preceding mean below the upper one. Each jump costs at most $`V/L+2C_\delta\sqrt A`$ in intensity by (8). Changing the start adds at most $`2C_\delta\sqrt A`$ more. Thus **every** selected translate for its own target choice has mean in
$`[h-K\sqrt A,h+K\sqrt A]`$ for one constant $K$, and $`k/L\ge 1/8`$ for large $A$ by (7). If no usable crossing exists or the denominator check fails, use arbitrary outputs within the budget. The constants from this worst-case argument can be large.

### Estimating the translated means

For each of the two selected families, use $`m=\lceil C A^3/L\rceil`$ **fresh** independent repetitions per translate. Invert its empirical bit probability using $`f_h(z)=\Pr\{\mathrm{Pois}(z)\ge h\}`$, clipping to the image of the enlarged interval $`h\pm(K+1)\sqrt A`$. On that interval, for large $A$,

```math
 f_h'(z)=e^{-z}z^{h-1}/(h-1)!\asymp_K A^{-1/2},
 \quad
 f_h''(z)=f_h'(z)((h-1)/z-1)=O_K(A^{-1}).
```

The first estimate follows at the mode by Stirling and throughout by integrating the log derivative. The inverse has first and second derivatives $`O_K(\sqrt A)`$. Each true probability on the good event has a constant margin from the two clipping boundaries by the derivative lower bound. Conditional on the pilots and labeling, every estimate has variance $`O_K(A/m)`$ by the Lipschitz bound. Its absolute bias is $`O_K(\sqrt A/m)`$ by Taylor expansion at the true probability. The centered linear term has expectation zero before clipping, and leaving the interval costs $`O_K(\sqrt A)`$ times an exponentially small probability by Hoeffding.

The two averages in (7) therefore have variances $`O_K(A/(mL))`$ and absolute biases $`O_K(\sqrt A/m)`$. Disjoint gates give conditional independence even when masks coincide. The coefficients are bounded by eight. With $`\delta=1/200`$ and then large fixed $C$, the biases are $`O_K(A^{-2}/C)`$ and Chebyshev gives joint error at most $`1/(10A)`$ on $u,V$ with failure below $`1/40`$ including (8) and localization. This suffices for both tasks.

The first batch costs $`O(L\log A)`$ gates per target, the second $`2Lm=O(A^3)`$. For preset masks measure **every** width for both families at every translate with the same $m$, plus the same separate pilot bank. Use the pilots only in decoding. This costs $`O(A^3 L)`$ and gives the same conditional argument. Masks of zero width are charged too. To specify a new row one can write $`O(A)`$ mirror states. The rates count optical gates and reads, with no assumption that reconfiguration or storing a schedule takes zero computation.

## Lower bounds

Write $`a=3/A`$. Accuracy separates any two inputs differing by $a$ in one required sum. The output laws must have total variation at least $`1/3`$.

**Even full counts.** In the two-group task fix all other sites at one half. Test $`u=A`$ against $`A-a`$. Only target-containing masks contribute, with per-gate relative entropy at most $`a^2/(A-a)=O(A^{-3})`$. For balanced cells take $`x_i=\lambda/(8A)`$ and test totals $`\lambda=6A,6A-a`$. Each mask sees $`s\lambda`$ for fraction $`s=|S|/(8A)`$ and contributes at most $`s a^2/(6A-a)`$. Empty masks contribute zero. [The capped chain argument](exposure.md) gives the order $`A^3`$ lower bound, including under feedback. In particular **one square acquisition** at unit gates, with only $`8A`$ rows, fails even at full precision. Its distance on the latter pair is $`O(1/A)`$ by Pinsker. This applies also to rows with entries in $`[0,1]`$ via their average entry. Increasing irradiance or exposure changes the bound.

**Information in a preset comparison.** Here is the needed version of the [steered scalar estimate](../cr-steered-threshold/sensor.md). For $`z\gt0`$ write $`I_h(z)=f_h'(z)^2/(f_h(z)(1-f_h(z)))`$. Uniformly in $h$,

```math
 I_h(z)\le1/z,\qquad
 I_h(z)\le (C/z)\exp[-c(\sqrt z-\sqrt h)^2]\quad(z\ge1).
 \qquad (9)
```

Indeed for $`X\sim\mathrm{Pois}(z)`$ the score $`W=(X-z)/z`$ has mean zero, second moment $`1/z`$ and fourth moment $`3/z^2+1/z^3`$. The derivative of the bit probability is the covariance of the bit with $W$. Cauchy–Schwarz gives the first bound. Use instead the rarer output event $E$ of probability $p$, writing the absolute derivative as $`|\mathbb E[W1_E]|`$. Applying Cauchy–Schwarz twice gives $`I_h\le 2\mathbb E[W^2 1_E]\le 2(\mathbb E W^4)^{1/2}\sqrt p`$. The smaller tail is at most $`\exp[-(\sqrt z-\sqrt h)^2]`$ by the Chernoff bound on the side away from the mean. Indeed $`h\log(h/z)-h+z\ge(\sqrt h-\sqrt z)^2`$. This proves (9).

Condition on the independent tape specifying the ordered list. First cap its length at $`\lfloor12M\rfloor`$ for worst expected reads $M$, padding if necessary. As in [the stationary test](range.md), the stopped policy can be generated from this list up to a timeout losing at most $`1/12`$ in success. For a one-parameter path $`\lambda`$ of inputs let $`z_j(\lambda)`$ be the mean in row $j$ and $`G_j(\lambda)=\arcsin\sqrt{f_h(z_j(\lambda))}`$. For every pair a distance $a$ apart in the required total, the full-list affinity bound and convexity give

```math
  1/36\le\mathbb E_{\mathrm{tape}}\sum_j
   (G_j(\lambda+a)-G_j(\lambda))^2 .
```

In detail, squared total variation conditional on the tape is bounded by one minus the product of squared cosines, hence by the sum. Unconditional distance is bounded by the mean distance, then use Jensen. Integrate over allowed starts in a path interval $J$ of length comparable to $A$. By Cauchy–Schwarz on each increment and integration in the other order, each row contributes at most

```math
 (a^2/4)\int_J z_j'(\lambda)^2 I_h(z_j(\lambda))\,d\lambda . \qquad (10)
```

A constant row contributes zero. On an interval $`[\alpha A,\beta A]`$ with positive fixed endpoints scaled by $A$, (9) integrates to $`O(A^{-1/2})`$ by substituting $`y=\sqrt z`$.

* For two groups fix $`v_i=1/2`$ and take $`\lambda=u\in[A/2,A]`$. A target row has $`z_j=\lambda+\text{offset}\in[A/2,9A]`$. Thus (10) is $`O(A^{-5/2})`$.
* For balanced cells take the same constant-site family with $`\lambda\in[4A,8A]`$. The integral without the prefactor is $`s\int_{4As}^{8As} I_h(z)\,dz`$. If $`4As\ge1`$ this is $`O(\sqrt{s/A})`$ by the same substitution. Otherwise it is at most $`s\log 2=O(1/A)`$. Again (10) is $`O(A^{-5/2})`$.

The left side integrated over starts is order $A$. This proves $`M=\Omega(A^{7/2})`$ for both preset problems. In fact this lower bound allows preset changes of threshold. Applying it to a list chosen using outcomes would lose independence of the tape and the parameter.

## Which photons are charged

If the entire field stays lit during each unit gate, each gate uses order $A$ photons in expectation before the mask. Multiply (6) by $A$ for that price. This includes light deliberately rejected. After the mask, expected incident photons at the detector equal the expected sum of the selected means, by conditioning before each gate. They include arrivals beyond the threshold, even though only the bit is retained. The following distinctions apply under that price alone.

* The full-count pair proof forces $`\Omega(A^4)`$ detected photons in either task even adaptively. Indeed on the first input the informative rows cost at least $A$ each in the two-group test, or $`6As`$ each for balanced cells. The count and adaptive bit upper bounds attain this order.
* For preset bits in the two-group task the sharp price is $`\Theta(A^{9/2})`$. If worst expected detected photons are $P$, cap the list at $`\lfloor24P/A\rfloor`$ **target rows** on the hard path. Each costs at least $`A/2`$, so timeout loses at most $`1/12`$. Given the tape, all other rows can be simulated with independent randomness at the fixed nuisance vector. The integrated lower bound applies to the retained rows.
* For balanced cells with the **specified** $`h=2A`$ the same price $`\Theta(A^{9/2})`$ holds for preset bits. Cap by stopping before the sum of row fractions $s$ would exceed $`12P/(4A)`$ on the hard path. The loss is at most $`1/12`$ since every contributing row costs at least $`4As`$. Empty rows are deterministic. For nonempty rows $`z\ge1/2`$, and (9) holds down to that point with an adjusted constant by the same fourth moment. Now $`\int_{1/2}^{8A} I_{2A}(z)\,dz=O(A^{-1/2})`$ since below $`A/2`$ the exponential dominates the logarithmic integral and above it use the previous substitution. Thus (10) costs $`O(s A^{-5/2})`$ and integrating forces $`P=\Omega(A^{9/2})`$.
* If optimizing $h$ for detected photons alone on balanced cells, preset bits cost just $`\Theta(A^4)`$. Set $`h=1`$ and spend $`m_0=\lceil C A^3\rceil`$ reads on **each site separately**. Invert the empirical zero probability by negative log clipped at probability $`e^{-2}`$. The true probability is at least $`e^{-1}`$. As above, each estimate has variance and absolute bias $`O(1/m_0)`$, now with bounded derivatives. Independent errors summed per cell have variance $`O(A/m_0)`$ and absolute bias $`O(A/m_0)`$. This suffices for simultaneous accuracy with large $C$. It costs order $`A^4`$ gates and up to order $`A^5`$ photons before masking at full-field illumination.

## Adverse controls

A large measured background alone is insufficient. Keep the two-group task and make the complement **indivisible** with total $`V=4A`$, even revealed. Equivalently restrict masks to include all or none of the complement. Target-containing means can only be $u$ or $`u+4A`$. For any fixed $h$, remove neighborhoods of radius $`A/16`$ about $h$ and $`h-4A`$ from $`[A/4,A]`$. At least $`A/2`$ length survives in at most three intervals. Choose two target means one unit apart in a single surviving interval. In either mask the two means stay on the same side of the threshold and a linear distance from it. Poisson tails at that separation are $`e^{-\Omega(A)}`$ since the means are at most $`5A`$. The first-difference coupling in [the gate test](exposure.md) forces exponentially many expected gates even with feedback. Taking $`h=1`$ and measuring the two groups separately gives an exponential upper bound by the zero-frequency argument. This failure also occurs with spatially dispersed light if the hardware forbids splitting the complement.

If the sites instead produce separate threshold bits before any pooling, the fixed nuisance vector can supply only independent randomness for estimating the single target. [The stationary bound](range.md) still applies to its reads. Thus the useful control is selecting the light **before** comparison. This experiment supplies neither a free reference to an isolated jot nor a bound for learning an undisclosed partition.

## Checks and limits

Run `python3 -B masks.py` here. The integer test checked (7) for 20,480 combinations of five-site labelings and two widths. At $`A=64,128,256,512`$ the deterministic seeds with sparse, dense and heterogeneous light tested every width compatible with adjacent frequency errors of $`1/8`$. The largest shift distances from threshold in units of $`\sqrt A`$ were 11.8750, 11.5789, 11.7500 and 14.0979. Such large constants warn against an inference about practical sample counts. Midpoint quadrature of $`\sqrt A\int_{A/2}^{9A}I_{2A}(z)\,dz`$ gave 1.28370, 1.28050, 1.27890, 1.27811. The script also found separated target pairs in the indivisible control for every integer threshold from one through $`10A`$. These are finite checks only. Very small probabilities may underflow in the numerical tests.

The Lean check used Lean 4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout. From the repository root run

```sh
file="$PWD/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-sensor-prior/Shift.lean"
cd lean
LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

`SceneShift.total` and `SceneShift.decode` use only `propext`, `Classical.choice` and `Quot.sound`. Specialize the two real functions to indicators of the first $k$ and $l$ bin labels. Formal coverage ends at the algebra of (7). The probability estimates, optical hypotheses, minimax claims and scope of the transfer require separate scrutiny.
