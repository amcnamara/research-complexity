# Which offsets still read the input?

Fix the [rescaled sentence](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md) once. Its cell parameter $c$ is odd and its stretch $L$ satisfies $`4c\lt L`$. The supplied size is even. All singleton tests use one simple undirected graph of maximum degree at most three with unchanged edges. Write $b$ for the number passing, $N$ for half the order and $`e=N-b`$ for the shortfall. Use

```math
D=c-1+x,\qquad 0\le x\le c-1,\qquad N=cK+h,\qquad 0\le h\lt c.
```

In this note $`K=K_j=(LT(j)+1)^2`$, the scheduled area for a positive index $j$ with numeral $1y$. The set $S$ of genuine accepted square areas consists of exactly the $K_i$ for which the [universal test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) accepts. This includes repetitions in sums and excludes malformed words. Use $`m\in aS`$ for a sum of exactly $a$ members. Each member and $K$ are one modulo $L$.

**Fixed offset theorem.** Put $`B=(c-1)/2`$. On the single family $`n_j=2cK_j+2B`$, existence within $`|2b-n_j|\le2D`$ is equivalent to acceptance for every $`c-1\le D\le c+B-2=(3c-5)/2`$. This same family passes at **every** index as soon as $D=c+B-1$. No change to the compiler, clock, order within that family or tolerance units is used.

More generally the following tests work for all indices.

| Offset condition | Answer at tolerance $D$ |
|---|---|
| $`h\le x`$ | Always yes |
| $`x\lt h\lt c-x`$ | Exactly the encoded answer |
| $`h\gt x`$ and $`c-h\le x`$ | Yes on acceptance. A spurious yes must use $K+1$ checked cells and at least $`2(c-h)+1`$ corners |

## Counting before using geometry

For a qualifying graph there are at least two successes as $K$ is large. The guard passes. By [the port parser](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [the earlier count](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md), let $m$ count disjoint checked cells including any without a successful start, $a$ their corners, $z$ the isolates, $`s=[z=1]`$, $r$ the uncovered nonisolated vertices and $f$ the number of missing eligible votes. We have $`z\ge1`$ and

```math
2N+a=2cm+z+r,\qquad b+a+f=cm+s,\qquad 2e=z+r+a+2f-2s. \qquad (1)
```

In particular $`0\le f\le e`$ by integrality and $`z-2s\ge-1`$. The same count rules out any excess. With $v=N-cm$,

```math
e+v=z+r+f-s,\qquad e-v=a+f-s. \qquad (2)
```

A checked cell is **silent** if its entire eligible tail fails. The [old small-deficit argument](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#what-almost-half-the-votes-force) used $`D\le c-1`$ to confine a silent tail to $h=0$. Here some of the allowance can also pay for extra vertices or extra corners. Keep the two cases separate.

### No silent cell

Every checked cell has a successful start. All one-step destinations are checked, the rules hold throughout and every eligible position succeeds. Hence $f=0$. The [rectangle extraction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) gives $`a\ge1`$ and $`m\in aS`$. This uses all cuts, including in components joined with a shift across a cut. No assumption of one component is needed.

Equation (2) implies $`|v|\le D\le2c-2`$, so $`m\in\{K-1,K,K+1,K+2\}`$. Also $`1\le a\le2D+1\le4c-3\lt L`$. As $`a\equiv m\pmod L`$, the option $K-1$ would require zero residue, impossible. For $`m=K+i`$, $`i\in\{0,1,2\}`$, the residue forces $a=1+i$. For positive $i$,

```math
z+r=1+i+2h-2ci\le0,
```

also impossible. Thus $m=K$ and $a=1$. This forces a genuine acceptance. Conversely at an acceptance use the old square and one isolate, adding a disjoint path on $2h$ vertices if $h$ is positive. It has no hubs. This gives exactly $h$ missing votes, within budget.

### A silent cell

A silent corner costs $c-1$ and any other silent cell costs $c$. Two silent corners would require $`f\ge2c-2`$ and $`a\ge2`$, whence (1) gives $`e\ge2c-1`$. Other pairs cost still more. So there is exactly one silent cell, with $`f\ge c-1`$ and $`a+f\ge c`$. We need no assumption about the validity of the silent cell's rule or the structure of its neighbors. Equation (2) gives

```math
|N-cm|\le e-(c-1)\le x,\qquad r\le2c-2. \qquad (3)
```

Since $`x\lt c`$, only the two adjacent multiples are available. The lower one requires $m=K$ and $`h\le x`$. The upper one requires $m=K+1$ and $`p=c-h\le x`$. In this second case

```math
z+r=a-2p,\qquad 2p+1\le a\le x+p+1,\qquad e\ge c-1+p . \qquad (4)
```

These implications survive an uncut component, a failed local rule, unused vertices and arbitrary skew joins. None can evade (3) in the open middle interval. For $h=B$ and $`x\lt B`$ this proves the fixed offset claim on the hard side.

### The first counterexample

For every $`h\le x`$, use the [headless square and projected walk](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#a-projected-walk-at-every-required-length) on the actual rescaled clock and the one voting isolate. Append a disjoint path of size $2h$ when $h$ is positive. This graph on exactly $2cK+2h$ vertices gives

```math
b=c(K-1)+1,\qquad e=c-1+h .
```

In particular **the first newly lost positive offset is one**, at $D=c$. At any rejecting index and $`0\le h\le B`$ the least qualifying tolerance is exactly $c-1+h$ by (3) and the genuine case. Below $c-1$ the same impossibility follows by monotonicity. Thus no positive offset is being moved with the tolerance.

## Decision and verification scope

The middle offset gives binary $`\mathrm{NE}`$-completeness both for the restricted language and over all even orders in the indicated range. Use the [reviewed layout](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) and [length calculation](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#cost-and-decision-consequences). There is one polynomial-time many-one query with linear binary output length since $L,c,B$ are constants, $T$ is a fixed polynomial and $j$ is given by prefixing one bit. The family is recognizable by binary search on the size. Membership follows by guessing one adjacency table and checking every singleton on it in polynomial time in the numerical order. Unary polynomial time in this range would give $`\mathrm E=\mathrm{NE}`$, and the converse follows by binary conversion. The all-yes conclusion at the next vote on this family alone leaves other orders untreated.

[Ledger.lean](Ledger.lean) checks the two arithmetic implications, taking the counting identities and either the clean residue or the silent-tail lower bound as inputs. The parser, exact layout and graph constructions are hand deductions. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`, `Classical.choice` and `Quot.sound` for both `FirstLayer.clean` and `FirstLayer.silent`. Run with the indicated built dependencies from the root.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Ledger.lean"
```
