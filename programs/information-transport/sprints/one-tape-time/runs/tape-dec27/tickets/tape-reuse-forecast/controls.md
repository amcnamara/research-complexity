# Error, prediction and disclosure controls

Use the [grid format](forecast.md) with $`K=k`$ unless specified. Write $`Q_i(e)`$ for the block parity at orientation $`e`$.

## Early bits from blank

Move the selector list to immediately after the header. There is a fixed deterministic one-work-tape implementation taking $`O(p^2)`$ total time at the assigned length, including the header, setup, returns and sole answer. Here are the changes to [the budget layout](../tape-reuse-budget/layout.md) at `246b67851ecfad4019ede5a162c1198b5893edb8`.

Count the unary header by a binary counter, test $`p=k^2`$ and $`k\ge2`$, and mark $`k`$ cells for selectors. Put a moving next-selector mark there. Reuse one block array of $`p`$ work cells by returning home between blocks. At orientation zero group by column $`j`$ with row coordinate $`\ell`$, and at one group by row $`j`$ with column coordinate $`\ell`$. Keep three cyclic flags in each group, starting at $`0,2j,2j+1`$ modulo $`k`$. For each bundle sweep its group, placing the identity and chosen two bits in separate target tracks at their respective flags, then advance the flags together by one. Each track receives exactly one bit per cell. Within each group the input visits $`\ell`$ in increasing order, and the three destinations are $`\ell,\ell+2j,\ell+2j+1`$ modulo $`k`$. At the end the flags have wrapped to their starting positions. At each $`y`$ bit use the first flag to find its cell. XOR into the running answer the product of this bit and the XOR of its three fields. Advance the first flag. Every product in the target is included exactly once.

At orientation zero visit successive groups for each fixed $`\ell`$, using at most $`k`$ full returns. At one finish each group before the next. Endpoint marks and wrapping of the first flag determine the schedule. A constant number of sweeps of length $`k`$ per bundle or final bit and these returns cost $`O(pk)`$ per block. Initial marks can be made by shifting a fixed number of binary counters along scratch tracks with polynomial cost in $`\log(k+2)`$ per cell, hence $`O(k)`$ per cell. The selector list is adjacent to the home end. Reading the next marked bit and resetting the array costs at most $`O(pk)`$ per block including initialization. Reject a missing bit or extra input, and check the permanent marker before answering. The count includes all holds.

The same implementation handles one block with $`K=1`$ in $`O(pk)`$ time. For actual length $`N`$ a header check takes $`O((N+1)\log(N+2))`$ steps. Start each block setup only when that block is reached. At most $`1+N/(6p)`$ blocks need setup, giving $`O((N+1)^{3/2})`$ steps even on malformed words. The machine can also guess each selector before its block, saving guesses for verification at the end. One branch passes those checks on each well-formed word. This gives an unambiguous recognizer of parity one, with the same upper time bound on every branch.

## The threshold with one fair selector

For $`K=1`$ use $`r=0`$. More generally use just one fair bit independent of $`P,D`$ for the whole list, so the two alternatives are $`0^K`$ and $`1^K`$. With $`r=\lfloor(K-1)/2\rfloor`$, no ball of this radius contains both, hence $`G_r=1/2`$ and $`T_r=\Theta_M(Kp^2)`$ in [equation (5)](distance.md). A single physical final bit works too. The proof uses only the upper bound on the cursor range and invisibility of this choice through the data.

```math
\Pr[A=Q]\le 3/4+\tfrac12\Pr[M\gt T_r]+2^{-\Omega(Kp)}.
```

Success $`3/4+\eta`$ requires a fraction at least $`2\eta-o(1)`$ above the movement cutoff. At exactly $`3/4`$, draw a fair guess before the data and use the early algorithm from blank. If the true bit agrees return its result, otherwise return an independent fair bit. This succeeds with probability $`3/4`$ on **each** well-formed word, rejects malformed inputs exactly and takes $`O(Kpk)`$ time. In contrast the assigned posterior condition makes even success $`2/3`$ expensive for the many-selector problem. All these are error bounds for one final answer.

## Three different effects of preparation

**Rare complete disclosure.** Take $`b`$ uniform and, independently, reveal the whole vector on the tape with probability $`\alpha`$, otherwise a common erasure mark. For $`V(k,r)=\sum_{j=0}^r\binom{k}{j}`$,

```math
G_r=\alpha+(1-\alpha)2^{-k}V(k,r).
```

Taking $`\alpha=2^{-\epsilon k}/2`$ meets the hypothesis for all large $`k`$. On disclosure use the cheap exact layout, elsewhere give a fair answer. Every run costs $`O(p^2)`$ after the cut and the signed mass is $`\alpha`$ at a fixed fractional radius. The exponential scale in $`k`$ of the assigned conclusion is necessary. Taking $`\alpha`$ constant instead leaves average conditional Shannon entropy $`(1-\alpha)k`$ and gives constant advantage at the same cost. Linear Shannon entropy alone fails.

**Nearly complete disclosure.** Reveal the first $`k-h`$ bits of a uniform list in locally accessible cells. Then $`G_0=2^{-h}`$ and $`G_r=2^{-h}V(h,\min(h,r))`$. For $`h\to\infty`$ with $`h=o(k)`$ the exact guessing probability vanishes, yet exact answers cost $`O((1+h)p^2)=o(kp^2)`$ on every input of the law. Use zero on hidden coordinates. Retain all raw bits, predictions and block parities in adjacent arrays, as in [the correction algorithm](../tape-reuse-budget/layout.md#correcting-a-default). Returning to the preparation for each predicted bit, if needed, costs $`O(k^2p)`$ altogether. On reading a mismatched selector replace that block parity. At fixed $`\ell`$ mark it in each group. Scan the groups with source and target marks at $`j,j+2\ell,j+2\ell+1`$ modulo $`k`$, moving each mark forward by a group after each source. The identity stays local. A constant number of array sweeps per source computes its three products even when targets precede the source. The $`k`$ initializations at polynomial cost in $`\log(k+2)`$ per cell and $`p`$ source scans cost $`O(p^2)`$ per wrong prediction. Pause the selector input during corrections. This uses a fixed number of tracks.

**Marginal independence fails.** Draw $`D,b`$ independently uniformly. Set $`F_i=Q_i(0)\oplus Q_i(1)`$ and supply a prepared list $`P_i=b_i\oplus F_i`$. Each of $`b`$ and $`P`$ separately is independent of the entire data. Also $`P`$ is independent of $`F`$. In a block the identity terms cancel in $`F_i`$. If the final array is nonzero the remaining form in the four other source ports is nonzero linear. Otherwise it vanishes. Hence the independent coordinates of $`F`$ give

```math
G_0=\max_f\Pr[F=f]=\left(\frac{1+2^{-p}}2\right)^k.
```

This satisfies the guessing cap for every fixed $`\epsilon\lt1`$ eventually. Compute all-zero orientation parity first and at the end add $`\bigoplus_i b_i(b_i\oplus P_i)`$. This is exact in $`O(p^2)`$ time. The pair $`(b,P)`$ discloses data, violating precisely the joint independence condition. A bound even for arbitrarily many possible preparations must retain that condition.

## Limits of filtering

Even with independent uniform data and selectors the conditional accuracy given $`M\le T_r`$ can equal one. Copy all data sequentially, keeping an all-zero flag, and read the selectors. If all data vanish, output zero. Otherwise first sweep the stored data once for each marked position, then compute the answer exactly from the copy. The deliberate sweeps alone cost $`\Omega(m^2)`$, exceeding the assigned cutoff at a fixed fractional radius for large $`k`$. The all-zero case needs $`O(m)`$ moves with independent length marks prepared on a separate track of the work tape. Its mass is $`2^{-6m}`$. Equation (5) controls the signed mass before dividing by the probability of the event.

An uncharged length-specific finite control retaining full histories would also remove the movement cost. The machine here is fixed across lengths, including the state set and alphabet.

## Finite checks

Run `python3 -B grid.py`. It compares flags and corrections with the direct parity on 5,400 blocks, including all single source and single target basis inputs through side five. It tests all four pairs of guess and fallback coins, 12,276 selector and disclosure-length combinations, the recovery formula under marginal independence, and 166 posterior counts. Indexed arrays check the transformations. The time bounds, uniform implementation and general probability arguments are by hand.
