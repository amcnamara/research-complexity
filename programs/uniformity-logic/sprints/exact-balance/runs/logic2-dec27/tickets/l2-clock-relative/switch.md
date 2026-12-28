# A relative tail from reversing two multipliers

CLOCK · [Original rules and weights](cuts.md) · [Local arithmetic](Switch.lean) · [Tests](switch.py)

Write $W(s)$ for the weight of a multiplier word $s$, with all free boundary and terminal choices. The following comparison relates different words **with the same exterior rows**. Its small side counts a specified event within a word. The large side allows all fillings of the other word.

## Trigger

Take any $D$ in $s$. Write $x$ for its input row, $h$ for its output row and $b$ for the starting carry shifted into $`[0,3]`$. Set

```math
 R_i=\sum_{a=1}^i(6-h_a),\qquad
 S_i=\sum_{a=1}^i(x_a-3).
```

Count the event

```math
 \left\lfloor\frac{b+R_w}{2}\right\rfloor-
 \left\lfloor\frac b2\right\rfloor\le1 .
 \qquad (1)
```

It includes every case $`R_w\le2`$. It also includes **every doubling with input average at least three**, since $`b+2S_w+R_w\le3`$. Conversely (1) implies $`R_w\le3`$. Take $`w\ge5`$ throughout.

If the step has a successor, that successor must be $N$ on this event, since the total of $h$ is at least $`6w-3`$ and the two endpoints can only correct by three. If there is a preceding step, it must be $D$. In fact the total of $x$ is at least $`3w-3`$ by (1) and the carry equation, while an incoming $N$ would give at most $`2w+1`$.

Replace this $DN$ by $ND$. At the last step replace just $D$ by $N$. Call the changed word $s'$ and leave the terminal multiplier itself free. At the specified position $t$, let $`W_t^*(s)`$ count the event, taking zero for incompatible letters. Then

```math
 W_t^*(s)\le E_w W(s'),\qquad
 E_w=16\binom{w+3}{3}(2/3)^{\lfloor(w-1)/2\rfloor}.
 \qquad (2)
```

The sum of all weights discarded by excluding (1) anywhere is at most $`(w-1)E_w A_w`$. In particular, the same is true of any set of schedules every one of whose fillings triggers (1) somewhere. This exponentially small bound beats $`2^{-j}`$ on the clock sides $`w=2j+4+(j+2)^d`$ for the fixed $`d\gt1`$, once $j$ is large. At side 1024 the relative bound is already below $`2^{-257}`$.

## Proof of the weight comparison

Fix the exterior of rows $x,h$, leaving their incident interfaces open. This includes the preceding digit row $y$ and the following digit row $z$ whenever present. Keep the starting carry $a$ on the incoming interface to $x$, if present. Also fix $h,b$ and, when present, the starting carry $c$ from $h$ to $z$. Always retain the terminal pair and its entire carry vector as exterior data, even when $h$ is terminal.

The digit choices of $x$ are a product over prefixes. For $`1\le i\le w`$ define

```math
 r_i=-\left\lfloor(b+R_i)/2\right\rfloor,\qquad
 G_i=a+2\sum_{j=1}^i y_j-3i.
```

The carry $`b+2S_i+R_i`$ must be in range, giving $`S_i\in\{r_i,r_i+1\}`$. Intersect this pair with $`[G_i-3,G_i]`$ when $y$ exists, since the incoming carry is $`G_i-S_i`$. Otherwise use the entire pair. At zero use $`S_0=0`$, which lies in the indicated pair. By (1) the integers $`r_i`$ never increase and drop by at most one in total. Any successive choices give legal digits $`3+S_i-S_{i-1}`$. Carries are then forced. Ignore empty families.

In the changed word take the intermediate row to consist of ones. Consider two enlarged products. At each prefix other than zero add either the lower neighbor $`r_i-1`$ everywhere or the upper neighbor $`r_i+2`$ everywhere, still intersecting with the incoming interval. Omit both enlargements at the two positions flanking the possible drop. This leaves at least $w-2$ eligible positions.

* Within a constant stretch adjacent new deviations differ by at most two, and across a drop we have the old pairs. Every horizontal digit is legal.
* Each enlarged product has all its possible deviations, including zero, in a common interval of integer span at most three. On the $N$ step into ones take starting carry minus the minimum of that interval, choosing the interval to contain zero as an actual value. Then the carries are that starting value plus $`S_i`$.
* If $z$ exists, put $`Z_i=\sum_{j=1}^i(z_j-2)`$. Originally $`c-R_i-3Z_i\in[0,3]`$. As $`R_w\le3`$, the span of the $`Z_i`$ is at most two. On the new $D$ step out of ones use carries $`\max_j Z_j-Z_i`$, including at zero. If $z$ is absent there is no such step.

At each eligible prefix the old set has one or two elements. An incoming interval of four consecutive integers meeting the old pair must admit at least one of its two extra neighbors. Therefore the product of the two enlarged local sizes is at least $3/2$ times the square of the old local size. For the precise integer exponent, assign each eligible prefix to one successful enlargement. One direction gets at least $`\lceil(w-2)/2\rceil=\lfloor(w-1)/2\rfloor`$ prefixes and never loses choices elsewhere. Multiplying the gains gives at least $`(3/2)^{\lfloor(w-1)/2\rfloor}`$ times the original family size.

The changed family keeps the exterior and the starting carry $a$ visible. Only the fixed $h,b,c$ need be charged to bound overlap between images, using at most $`16\binom{w+3}{3}`$ possibilities by summing deficits at most three. This proves (2), including the first and last steps. At a fixed step the word change is injective among words carrying the event. Sum (2) there and take a union over positions for the claimed relative bound. Both free ends are included in the prefix argument. The factor $`2\cdot4^{w+1}`$ for the terminal fields occurs on both sides.

## What the comparison cannot discard

An input with average three need not permit the reverse switch while keeping that input. Start a square with the alternating word $`5,1,5,1,\ldots`$, take $N$ to ones with starting carry zero in the shifted convention and then $D$ to twos with zero carries. Continue with ordinary floors from slope two. The first digit five prevents a $D$ step from that row since $`2\cdot5-6\gt3`$. Even widths give exact average three.

Nor is the test a property of the letters alone. For example a first $DN$ through sixes can switch as above, while $DN$ from a constant two through fours misses the trigger. The corresponding second outputs can be formed and extended by floors. Long words require separate compatibility with the continuation. No bound in (2) on $W(s)$ itself follows without controlling the complementary fillings. To use the estimate to discard entire words one can test, for instance, whether every feasible integer total path takes some $D$ at total at least $3w$. Propagate reachable totals as in the [old filter](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) forbidding just those moves. Emptiness certifies safe omission within the stated budget. A remaining word still needs its weight. This test does not establish how many words remain heavy.

## Checks

Run `python3 -B switch.py` here. It checks 1,400 enlarged product families, including arbitrary incoming intervals meeting the old pair, and tests the reverse failure at widths two through 129. It verifies the side-1024 bound with integer arithmetic. [Switch.lean](Switch.lean) checks the trigger implications, local pair arithmetic, digit differences, outgoing carry span and the product gain for eligible positions. It leaves the family construction, integer pigeonhole step, overlap and summation to the argument above.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-relative
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Switch.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`.
