# Two windows and a cut horizon

CHECK · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Pinned rate claim](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md) · [Pinned table argument](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md)

## Independent test

Put the entire prefix error on two entries at opposite ends of the two sampling windows. A test of small typical errors could miss a factor exponential in the description length. Also cut the output horizon at a moving jump, and put both the description and the deadline exactly at their respective caps.

For a single integer array $H$ of length $X$, true prefixes $C$ and windows starting at $a,b$ with $`a+q\le b`$ and $`b+q\le X`$, suppose $`C(b+i)-C(a+i)=T`$ for $`0\le i\lt q`$. [Window.lean](Window.lean) proves

```math
\left|\sum_{i=0}^{q-1}\bigl(H(b+i)-H(a+i)\bigr)-qT\right|
\le \sum_{n=0}^{X-1}|H(n)-C(n)|.
```

The triangle inequality charges two disjoint subarrays. Thus for positive width the amplification of **mean** error before rounding is at most $`X/q`$. An upward unit error at the last right entry attains it. A downward unit error at the first left entry can double both errors with the same ratio. This is an array example. It says nothing about which errors an estimator must incur.

For an inclusive jump at $s$ delayed to $`t\ge s`$, the same file proves that its total lost area over $`0\le N\lt X`$ equals $`\min(t,X)-\min(s,X)\le t-s`$. Every move is to the right, so delayed true jumps have losses of one sign. Replacing the delayed weights with estimates incurs a separate absolute error.

## Finite controls

[positions.py](positions.py) uses sparse integer positions. Its all, empty and repeated endpoint populations are arbitrary labels on well-framed words. It never runs the tables. The all-word data include leading zeros and empty words. Frames of different description lengths occur together.

* At lengths $`20\le\ell\le44`$ and $`(c,d)\in\{(1,1),(3,2),(5,5)\}`$ there were 408,444 labelled points across the tests. All 4,428 window pairs had the correct difference and attained the amplification above under opposite perturbations. In 168 cases the first point was exactly on the first quarter boundary. Another 252 bins had index width two. Monotonicity checks at the extreme arguments cover each unperturbed window.
* All 30,360 integrals at selected horizon cuts agreed with summed clipped displacements. The script checks the individual displacement and the full band bound separately. With $`J=2^\ell`$, $`p=2d`$ and $`K=2c(8+4^d)^2`$, the polynomial has nonnegative coefficients and $`S(2J)\le KJ^p`$. Thus $`xS'(x)\le pS(x)`$ gives an upper spacing bound $`pKJ^{p-1}`$ on the band, also for $`d=1`$.
* The exact one-row mass bound at $`z=101/200`$ is $`246640528456967/256158936000000\lt1`$. There were 896 column checks using up to two rows, repeated work columns, unused symbols, and digit widths through 128. These check finite charges.
* For $`\epsilon=1/4`$ take $`R=r+1=2^{4k}`$ and $`a\in\{0,5k-1,5k\}`$. The last choice saturates the deadline promise. Invert the two billing segments directly to find the last permitted source time, or record an empty set. The 3,520 checks include 1,815 endpoints with $`Dt=M`$ for slowdown $D$, source time $t$ and budget $M$. The slowdown and setup times here are test parameters. They do not measure any concrete implementation.

## Replay and limits

I compared all eight SHA-256 digests at `ddd15b13c4e46fdd42beb96066d3bc0491b0c94a` against the pin, including its result record. The pinned [Python controls](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/arithmetic.py) reproduced 4,352 column checks, 280,584 timings including 10,450 earlier endpoints, 780 aligned pairs with 741 errors after deliberate misalignment, and 536 tail cases. The latter include 437 large descriptions, 99 nonempty long tails, 143 covered terms and five endpoint terms.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the three new declarations and ten from the pin. All use `propext` and `Quot.sound`. All three new declarations and the pinned `columns`, `isolate`, `full`, `mass`, `clipped` and `longDeadline` also use `Classical.choice`. The pinned code covers [column and symbol inequalities](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Columns.lean), [isolation given the time relation](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Gate.lean) and [squared capacity estimates](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Weights.lean). The independent Lean bounds assume the true window differences or ordered jump positions. The grammar, actual row layout and timing, analytic rates and total bit costs remain hand arguments. No graph construction, acceptance search or estimator is implemented.

From the checkout root with the pinned dependencies, run

```sh
set -eo pipefail
rev=ddd15b13c4e46fdd42beb96066d3bc0491b0c94a
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-rate
git show "$rev:$src/arithmetic.py" | python3 -B -
python3 -B "$here/positions.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for name in Columns Gate Weights; do
    git show "$rev:$src/$name.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  done
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Window.lean"
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
