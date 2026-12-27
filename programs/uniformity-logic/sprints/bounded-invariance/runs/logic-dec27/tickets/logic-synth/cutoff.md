# When the distance check measures the running time

SYNTH for CLOCK · endpoint · 27 December 2026 UTC

**Decision.** A check on the actual word length can enforce the minimum length of an accepting history even if the automaton ignores the amount of trailing filler. For every fixed integer $`d\ge 2`$ this gives an exact reduction with unit cap $`\lceil(\ell+1)^{1/d}\rceil`$, conditional on the row interface below. A promise on every run would remove the mechanism. Exact padding still has independent value for a promise or a unique encoding length.

CLOCK's initial checkpoint, recorded before this comparison, predicted that full-width unary counters would force exact polynomial lengths of any fixed degree at least three with linear peak lag. Their tests were omitted or extra filler, zero steps, the next longer history and dependence on the input bound. This comparison asks what the **external** distance test already enforces. It does not assess the counter construction.

## Interface and construction

Use the [launch rows](https://github.com/amcnamara/research-complexity/blob/8f1243b20475564124ce5ec3b8fdce1a4ebe93e6/programs/uniformity-logic/TWO-HEADS.md) for a fixed nondeterministic machine $M$ on blank tapes. Assume a deterministic one-way binary two-head verifier with the following prefix behavior.

* A successful prefix encodes an actual accepting run of $t$ steps. Every such run has an encoding. It has $t+1$ rows, each with its own delimiter. Row $i$ occupies $`b(2i+2)`$ bits including that delimiter, with fixed integer code width $`b\ge1`$.
* At the terminal check the leading head has just moved past the final delimiter and the other is at the start of the final row. The lag so far is at most $`b(2t+8)`$. For $t=0$ the leader has scanned the single initial accepting row. These positions use the launch schedule *before* testing for the right endmarker. The stop annotation identifies that row. The tests of legality, including the last update, must be complete at this point and independent of the unread tail.

Replace the end test with a check for $8b$ zero bits by the leading head alone. Reject a missing or broken guard. With the leader now stationary, move the rear head through that last row to its coded delimiter, then across the guard. The two heads now coincide. Scan the remaining arbitrary bits in lockstep to the right endmarker and accept. Reading one final row again needs only the fixed code alignment and a delimiter test. The guard length is a constant in the control. No sensing or stored value of $t$ is required.

The minimum prefix length and the exact peak lag are

```math
B(t)=b((t+1)(t+2)+8),\qquad D(t)=b(2t+10).
```

Indeed the distance at the terminal check is $`b(2t+2)`$. The guard adds $8b$, dominating the earlier bound. Catch-up only decreases distance. Every length $`\ell\ge B(t)`$ can be realized for each successful prefix, and the peak includes the step onto an endmarker when the suffix is empty. No amount of filler can repair an illegal prefix. A format that requires simultaneous right moves can use them on the common tail. If moves alternate, the tail adds at most one bit of separation.

For the stated cap, since $D(t)$ is positive, a word passes the check precisely when

```math
(D(t)-1)^d\lt\ell+1,\qquad\text{equivalently}\qquad \ell\ge L(t):=(D(t)-1)^d.
```

Here $`L(t)\ge B(t)`$ since $`D(t)-1\ge b(2t+9)`$ and $`(2t+9)^2\ge(t+1)(t+2)+8`$. Also $L$ is strictly increasing. Thus a word through length $L(n)$ exists iff $M$ has an accepting run through time $n$. At $t=0$ the cutoff is $`(10b-1)^d`$. Deleting one bit at the minimum fails the lag check regardless of which valid history of that time is used. Excess filler can only increase the word length. A history at $n+1$ first passes above the cutoff even if the bare rows fit. The machine and $b$ are compiled once. Writing the unary horizon costs polynomial time of degree bounded in terms of the fixed $d$ with machine-dependent coefficients. No inspector clock is requested.

The path bound is $`2(1+L(n))`$ using the enable bit. Existence gives disagreement, and complementing gives invariance. No probability assertion is needed. The word with a valid prefix and guard but **empty** tail already violates the unit root bound since $`B(t)\lt L(t)`$. The verifier can accept it before the external filter runs. Thus this construction fails an all-input or even an all-accepting-run promise.

## Irregular caps and the first missing hypothesis

More generally fix a nonnegative integer cap $g$ computable in polynomial time on unary lengths. It need not increase. Define

```math
\mu(t)=\min\{\ell\ge B(t):g(\ell)\ge D(t)\},\qquad
R(x)=\max_{0\le\ell\le x}\min\{g(\ell),\ell\}.
```

Use infinity for an empty minimum. The clipping in $R$ simply prevents a very high cap at a very short length from supplying arbitrarily long prefixes.

1. For this schedule, $`\mu(t)`$ is polynomially bounded in $t$ iff there exists a polynomial $p$ with $`R(p(k))\ge k`$ for every positive integer $k$. For sufficiency take $`k=B(t)\ge D(t)`$. A record of at least $k$ gives both required inequalities. For necessity take $t=k$ and the length $`\mu(k)`$, increasing the polynomial to an integer majorant if needed. This is a statement about **all potential times** of this schedule. A fixed machine need not realize every time. When the bound holds, ascending search for $`\mu(t)`$ is polynomial per fixed description without being given $p$.
2. The feasible sets of lengths are nested by $t$. If $`g(\ell)-g(\ell-1)\le 2b`$ for every positive $`\ell`$, their first points are strictly increasing whenever finite. In fact, a common first point $`\ell`$ for $t$ and $t+1$ would be above $B(t)$, with $`g(\ell-1)\lt D(t)`$ and $`g(\ell)\ge D(t+1)=D(t)+2b`$. This requires a larger jump. A strictly increasing first point suffices for exact time calibration of the bounded query.
3. Consider $g$ equal to the greatest power of two at most $`\sqrt{\ell+1}`$. Choose $b$ a power of two, enlarging the fixed code if necessary. At times 1 and 2 the peaks are $12b$ and $14b$, so both first legal lengths are $`(16b)^2-1`$. Both prefixes fit. A machine first accepting at time 2 gives a false positive at bound 1 with the map $`n\mapsto\mu(n)`$. This refutes that exact calibration. It leaves the following decision transfer intact.

## What survives a collision

This step applies [Chen and Flum, Lemma 18, pp. 12–13](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=12) and their [Theorem 31 proof, equations (15)–(16)](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=29) to the checked words. Their application concerns first-order proof lengths. It requires only the implications

```math
t_M\le n\ \Longrightarrow\ W(A_M,\mu(n))
\ \Longrightarrow\ t_M\lt\infty ,
```

where $`t_M`$ is the first accepting time and $W$ asks for any checked word through the unary bound. The left implication uses nested feasibility and the right one uses global soundness. Suppose $`\mu`$ is polynomially bounded as in item 1. If the word inspector reports no, return no for inclusive acceptance. Otherwise enumerate runs by increasing time until the first accepting time is known and compare with $n$. The second branch terminates by soundness. Its entire search cost is a finite constant for each machine on which it can occur. An arbitrarily late first acceptance causes no failure of this particular time requirement.

For nondeterministic recognition of **absence** of a short run, race an accepting branch for absence of a checked word against that same exhaustive search. Accept from the search only if the first time exceeds $n$. On a machine with no acceptance the word-absence branch supplies a short accepting run. On a machine with finite first time the search suffices for every true absence instance. Neither branch can accept falsely. This uses a shortest accepting run guarantee. No effective bound on the search constant is supplied. For logarithmic $g$ the polynomial record premise fails, so this argument gives no reduction at that scale.

## Verification boundary

[Cutoff.lean](Cutoff.lean) proves the root cutoff with the stated length and peak predicate as an explicit hypothesis (`GuardedLag.bounded_iff`), and the necessary jump for a collision of increasing requirements (`GuardedLag.collision_jump`). From `lean/` run `~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/Cutoff.lean`. Lean 4.19.0 reports only `propext` and `Quot.sound` for each. The prefix verifier, conversion of the integer test to a ceiling root, computational costs and applications of prior results are hand arguments. The exact checked-cap comparison needs separate review. Priority remains open.
