# Paying for overlapping copy windows at every cut

Supervisor audit · 10:00 UTC · 20 December 2026. Independent lower-bound construction for the [spacing criterion](i20-rank-spacing.md) at `dd45963fc`. The word has $N$ letters from a fixed alphabet of size $q$ at least two. At each proper cut $t$ permit TV error $`\alpha_t`$ in a separate rank-one joint probability fit. A competitor may use different quantum instruments at every position and horizon. All persistent classical information is charged.

Let $`A(L)`$ be the minimum sum of cut allowances over a list of boundaries including zero and $N$, with gaps at most $L$. The endpoints are free. **For every integer $`2\le L\le N`$ there is a qualifying law** for which TV error $`\eta`$ requires memory dimension

```math
 d\ge q^{\lfloor L/2\rfloor}\big[1-e^{-A(L)}-\eta\big]_+^2 . \qquad (1)
```

This uses $`A(L)`$ at the actual copied length scale. The [earlier independent-block argument](i20-rank-spacing.md#arbitrary-profiles-even-at-rank-one) used half the cost at twice the gap. The asymptotic polynomial criterion is unchanged.

## Exact allocation of activation probabilities

Pay for reaching a cut by $`f(0)=0`$ and $`f(t)=\alpha_t+\min_{\max(0,t-L)\le j\lt t}f(j)`$ for $`1\le t\le N`$, taking $`\alpha_N=0`$. Cutting at the last predecessor proves $`f(N)=A(L)`$. For $`0\le i\le N-L`$ put

```math
 h_i=\min_{i\le j\lt i+L} f(j),\qquad y_i=h_i-h_{i-1}\quad(i\ge1).
```

The entering value $`f(i+L-1)`$ is at least the preceding minimum. Thus each increment is nonnegative. Their sum is $`h_{N-L}-h_0=A(L)`$. A window starting at $i$ uses letters $i$ through $`i+L`$. Its internal cuts run from $i$ through $`i+L-1`$. At cut $t$ write $`b=\min(t,N-L)`$ and $`a=\max(0,t-L)`$. Then

```math
 \sum_{a\lt i\le b}y_i=h_b-h_a\le f(t)-h_a=\alpha_t .
```

Indeed $t$ lies in the minimum defining $`h_b`$, and the predecessor minimum for $`f(t)`$ equals $`h_a`$, including the initial segment where both equal zero. Conversely each window crosses a selected internal boundary for every admissible list. Summing the capacity constraints at the selected boundaries bounds every such packing by $`A(L)`$. Assume allowances lie in the unit interval, as may always be arranged by capping TV budgets before computing $A$.

## What survives overlap

Independently activate every start $i$ with probability $`y_i`$. An active start writes a one, a uniform length-$`\lfloor L/2\rfloor`$ word and the same word again, padding with a zero if needed. Payloads are independent. Each site takes the letter from the **earliest** active start covering it, or zero if uncovered. Disable every start crossing a given cut. This changes the word with probability at most the load at that cut. The two halves now depend on disjoint random sources and hence give a rank-one fit. These disabled starts depend on the tested cut.

The first nonzero letter marks the earliest active start. No later start can overwrite either copy there. With $`K=q^{\lfloor L/2\rfloor}`$ and first-start masses $`a_i`$, the target puts $`a_i/K`$ on each such diagonal outcome. The total active mass $`a=\sum_i a_i`$ is at least $`1-e^{-A(L)}`$.

For the competitor, let $`u_{ix}`$ be the probability of first seeing a one at that start after only zeros, followed by word $x$. The next copy is a measurement on its memory. Let $`v_{ix}`$ be the trace of the effect for outcome $x$. The probability of the joint diagonal outcome is at most $`u_{ix}v_{ix}`$ because a normalized memory state is bounded by identity. For each start the traces sum to at most $d$, while the prefix events across all starts and words have total mass at most one. The common mass on the diagonal is at most

```math
 \sum_{i,x}\sqrt{u_{ix}v_{ix}a_i/K}\le\sqrt{ad/K}.
```

The remaining target mass is $`1-a`$. Thus $`a-\eta\le\sqrt{ad/K}\le\sqrt{d/K}`$, proving (1). No independence of the competing emissions enters. With $S$ the least gap allowing cost at most one, thinning the boundary list by an integer factor $k$ proves $`A(kL)\le A(L)/k`$ when $`kL\le N`$. Choosing $k$ with $`1-e^{-k}\gt\eta`$ and $`L=\lfloor(S-1)/k\rfloor`$ gives a positive constant times the exponential in (1) for $`L\ge2`$. For one polynomial width and vanishing error, choosing $L$ a large constant times $`\log N`$ forces $`A(L)\to0`$. The matching upper uses the [representative theorem](i20-check-realization.md) on the retained blocks and charges storage within each block.

[Schuch and coauthors](https://arxiv.org/pdf/0705.0292#page=3) amplify rare entangled terms for approximation of pure states by matrix product states. Here the measured first nonzero letter supplies a stopping rule against arbitrary instruments generating a nearby classical distribution. This audit makes no priority claim.

[Python](i20-supervisor-windows.py) checks 83,652 profile and gap pairs, with direct boundary enumeration through length seven. Exact output enumeration checks all cuts on three profiles, including six overlapping windows with first-start probability $`3367/4096`$ for at least one start. [Lean](i20-supervisor-windows.lean) checks the telescoping sum and capacity implication. The recurrence, probabilistic construction and instrument reduction above are handwritten.
