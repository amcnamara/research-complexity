# When can a slow window around first acceptance be removed?

**The two windows give different answers.** Write $`b(M,n)=n+2+|M|`$. The premise is a single deterministic inspector correct on every pair, with time at most $`b(M,n)^{f(M)}`$ for a total computable $f$ whenever the blank source never accepts or its first accepting time satisfies $`|t_M-n|\gt s(n)`$. The conclusion asks for some correct inspector and some total computable exponent giving this bound everywhere. The conclusion may change both the inspector and the exponent.

* For $`s_1(n)=\lceil n^{99/100}\rceil`$ the implication holds at **every** oracle. One call suffices. It always lands strictly outside the slow window.
* For $`s_2(n)=\lceil n/2^{\lfloor\sqrt{\log_2(n+2)}\rfloor}\rceil`$ there is a [recursive counterexample](sparse.md) with at most one member per length. Linear time plus computable setup suffices outside the window. Every correct inspector exceeds every proposed computable exponent on some negative and some positive inputs.

These are relativized statements. They give no ordinary lower bound. The exponent is computable in the ordinary sense. A computable exponent on codes yields one on code lengths by finite maxima.

[General criterion](criterion.md) · [Irregular windows](packing.md) · [Comparison with approximation](prior.md) · [Verification](verification.md)

## Conventions

Use the [explicit binary lists](https://github.com/amcnamara/research-complexity/blob/aaba142e6bd5d70ffab28385f9f78297d4e56960/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-empty/auxiliary.md#one-short-auxiliary-with-explicit-accounting) with binary state names of width $`\lceil\log_2(S+1)\rceil`$ for $S$ states, fixed finite alphabet and unary tape count. Machines have finitely many one-sided tapes, with heads initially at zero, moving at most one position per transition. The source is blank and nondeterministic. Its $`t_M`$ is the least number of transitions to acceptance on any branch, counting the initial configuration at zero. It is infinite if no branch accepts, including for malformed codes, which we treat as rejecting. The inspector receives $`(M,1^n)`$, $`n\ge0`$, and answers yes exactly for $`t_M\le n`$. The two polarities have the same time requirements.

All machines share one membership oracle. A transition writes at most one query symbol. The separate reply step takes the selected reply branch, clears the query tape and resets its head. There is no advice, free preprocessing or space restriction. All query writes, unary bounds and simulations are charged.

## A single compiled source with exact times

We construct $`P(M)`$ independently of $n$. We need exact times because knowing only that a polynomial bounds the time of a branch gives no lower bound on the distance between consecutive possibilities.

For a positive fixed integer $D$, use $D$ new counter tapes. Initialize them in parallel with a sentinel followed by six ones, with heads on the next blank. This takes seven transitions. The old tapes stay blank. Hardwire the transitions of $M$ into the finite control and simulate each transition in two steps.

1. Perform the source transition, keeping all counters stationary. For an oracle reply take the same reply transition, with the original clearing and reset. Enter an intermediate state remembering the destination, even on acceptance.
2. Append one unit to every counter and move its head right, leaving all original tapes unchanged. Enter the destination, redirecting acceptance to the delay routine. Rejection can halt without acceptance.

Initial acceptance goes directly from initialization to the delay. Nonaccepting dead ends never start it. Each counter now holds $x=t+6$ ones after $t$ original transitions. The query interface sees precisely the same writes and replies as on the original branch. The inserted work steps never invoke the oracle.

A level-zero routine takes one step. A routine at level $`j+1`$ starts with its own head on the blank after the ones, steps left once, then on each one steps left and executes a routine at level $j$ on the remaining tapes. At the sentinel it steps right, scans right once per one to the blank and takes one exit step. Each routine restores all its heads. The nested calls have fixed depth and use finite-control destinations for entry and return. The exit of the top routine accepts. Thus the exact times are

```math
R_0(x)=1,\qquad R_{j+1}(x)=3+2x+xR_j(x),\qquad
F_D(t)=7+2t+R_D(t+6).
```

The counter alphabet only needs zero, one and blank. All frozen tapes use stationary moves. The transition table including intermediate and routine states is effective in the prescribed encoding. Enumerating any needed variants for the symbols on idle tapes has a computable cost depending only on $M$ and $D$. Invalid inputs can be rejected at parsing or compiled to a fixed rejector.

The polynomial $`R_j`$ is monic of degree $j$ with nonnegative integer coefficients. For $`x\ge6`$, induction gives $`R_j(x)+3\le4x^j`$ since $`6+2x\le3x`$. Consequently, for $`D\ge1`$,

```math
F_D(t)\le 6x^D,\qquad
F_D(t+1)-F_D(t)\ge D x^{D-1},\qquad x=t+6 .
```

The increment follows already from the leading term. Strict increase gives $`t_{P(M)}=F_D(t_M)`$ for finite first times, including time zero. Infinity stays infinite.

## The exact gap for the power window

Set $D=101$, $x=n+6$ and form the unary bound

```math
N=F_{101}(n)+12x^{100}.
```

Then $`N\le 8x^{101}`$. In integers,

```math
N^{99}\le 8^{99}x^{9999}\le(8x^{100})^{100},
\qquad s_1(N)\le8x^{100}.
```

* If $`t_M\le n`$, the compiled first time lies at least $`12x^{100}`$ below $N$.
* If $`n\lt t_M\lt\infty`$, it lies at least $`(101-12)x^{100}`$ above $N$.
* An empty source stays empty, where the premise also requires the clock.

Both finite margins are strict after rounding. The construction includes $n=0$ and the hard neighboring cases $`t_M=n,n+1`$ with no exceptional prefix.

Run the given inspector on $`(P(M),1^N)`$ and return its answer. The compiled description depends only on $M$, and forming $N$ takes polynomial time in $n+2$ including its unary output. In particular $`N+2+|P(M)|\le b(M,n)^{a(M)}`$ for a total computable $a$ by the displayed bound and $`b(M,n)\ge2`$. Increase $a$ to cover compilation and writing. The call then costs at most $`b(M,n)^{a(M)f(P(M))}`$ before any simulation overhead. A fixed polynomial overhead and addition of the preparation cost are absorbed into another computable exponent. No estimate of the running time inside the window is used.

## Range and interpretation

The same proof handles any $`s(n)=O(n^{1-\delta})`$ for fixed $`0\lt\delta\le1`$. Choose $`D\gt1/\delta`$ and use $`N=F_D(n)+x^{D-1}`$. Both margins are at least $`x^{D-1}`$ and $`s(N)=O(x^{D(1-\delta)})=o(x^{D-1})`$. A fixed finite prefix can use direct bounded search, at computably bounded cost in $M$ even allowing all possible oracle replies.

The power-window implication uses only correct and timely answers **outside** the window. It even tolerates arbitrary behavior inside. Conversely the wider-window example supplies an **exact** inspector, including inside its window, where it may be slow. A different, always timely approximation can stop at the ambiguous case. These two specifications should be distinguished when comparing to published approximation results.
