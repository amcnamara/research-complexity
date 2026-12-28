# Two tests for a measured row

I checked the [preorder proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md) by summing a scalar clock and by weighting a prefix by the source time. Both calculations are for one fixed positive external transcript at a time. They do not couple the readings of all first-column names.

## Pricing a late guess

Use the [joint timer convention](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger). Let $`J=j+2`$ and $`b=J+1`$. Suppose Begin and $`J-1`$ consecutive marks have been retained. These are the first $J$ source rows. At the next row the heads are at $J$. A horizontal prefix of length $J$ has no right delimiter. This remains true during every further mark and on End. A head still moving right outside that prefix cannot enter it across the cut. The delimiter, once written, stays fixed. A left delimiter can occur only at column zero. These are local implications along adjacent rows, so the [retained violation argument](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#induction-on-the-order-with-no-fixed-ranks) suffices. In particular no upper bound on the actual guess has been used.

On a test or hold tick clip each timer position at $J$, using $J$ for a head absent from that prefix. Subtract this position from $J$ for a leftward timer. Let the resulting digit be $`p_i`$ for $`0\le i\lt d`$, and set every digit to zero during setup and at the terminal stop. Let $`r_0`$ indicate a running tick, and $`r_{i+1}`$ a relay by timer $i$. A move back into the prefix enters at its last position. An incoming signal without relay can therefore increase the digit by at most one. A relay uses a destination delimiter, and the digit drops from $J$ to zero. On the final relay all digits do so together. Start supplies zero, and the stop and wrap contribute no spurious increment. Consequently

```math
 \Delta p_i + b r_{i+1}\le r_i,\qquad
 \Delta\left(\sum_{i=0}^{d-1} b^i p_i\right) + b^d r_d \le r_0 .
```

The second inequality combines the local tests on a single edge. All digits are visible in the same two horizontal prefixes. Any disputed head action can be checked separately against that same joint tag. The weighted change has sum zero by transport over the first column. The first column has total mass $s$, with one stop and one final relay. Therefore

```math
 (j+3)^d\le [Xr_0]\le s-1=2j+3+(j+2)^d ,
```

impossible already at $`d=2`$ and for every larger exponent. In the fixed implementation the timing reserve is stronger. This argument allows an arbitrary number of hold ticks.

## Recovering the strict prefix from one reading

Once the guess has been identified, the first-column reading gives a time $`\tau`$ starting at zero and increasing by one off the wrap. Sum only over first-column representatives. Retain such a reading at $a$. For a representative $x$ write $`q(x)`$ for the indicator of $`x\prec a`$ and $`e(x)`$ for the indicator of $`x\sim a`$. In each branch on a vertical edge the following identity holds.

```math
 \tau(vx){\bf1}_{vx\preceq a}=(\tau(x)+1)q(x).
```

At the wrap both sides vanish, including when $a$ is last. On an ordinary step immediacy gives the comparison exactly. Sum and reindex the left side on the target. Brackets here include the first-column indicator.

```math
 [\tau q]+[\tau e]=[\tau q]+[q],\qquad
 [q]=[\tau e]=\tau(a).
```

The last step uses unit tied mass and agreement of the path for the same first-column name. For any further positive conditioning retaining the reading the same proof gives the same answer. With two measured representatives $`a\prec b`$ the strict prefix for $b$ includes both the strict prefix and the tied class of $a$. Thus $`\tau(b)\ge\tau(a)+1`$. Tied representatives coincide. This proves order agreement without inducting on the conditional distribution of time. A comparison to a name whose time was never read gives no such fixed numerical value.

In particular, a putative split at an unobserved position cannot spoil the argument. If an intermediate class were allowed on an increasing edge, one could have $`x\prec a\prec vx`$. The right side of the first identity would then be positive and the left side zero. The rule excluding that comparison is used at each summand.

## Formal scope

[Measured.lean](Measured.lean) checks the weighted edge calculation, the strict inequality for late guesses, the strict-prefix identity after transport and the one-unit separation on every refinement. The first-column masses, conditions at a clipped head and the graph interpretation of the weighted sums are hand arguments. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` across these declarations. The arithmetic inequality uses only the first and last of those axioms.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Measured.lean"
)
```
