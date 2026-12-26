# How deep must a surviving proof be on the remaining positions?

Use [the balanced law (10)–(13)](pairs.md), one fixed price set $E$, its fixed pairing, and a signed answer $H$ of size $s$ rejecting all false graphs at $q$. A position outside $E$ is free to the read rule. All gates of $H$ are paid. The test permits unrestricted use of either sign, arbitrarily deep address logic and **any** number of negative replies that an accepting proof bypasses.

## Measuring the proof on a cube

At any prefix keep the still untouched active pairs variable, using a bit and its complement for the two positive labels and the opposite literals for their negative rails. Fix everything else, with either of the two choices at (13). In the following test one may also fix a further set of at most $h$ untouched pairs to their actual values, chosen in hindsight. Denote by $n$ the number of orientations left.

Collapse **any subgate constant on this entire orientation cube**, even if it used live inputs to compute that constant. This is a mathematical test with no recognition or compilation assumption. A subcomputation of all pair counts or the full weight is constant there. The original accepting proof survives for every permitted $D$ and projects to a proof with true constant subgates pruned. Count on each remaining path to a literal the number of maximal consecutive blocks of equal operations, AND or OR. Call the maximum the proof depth on this cube, zero if there is no such path. Depth means this block count throughout this note. Pruning can only reduce it. The same path read from the output of a binary AND tree to one literal has a single block however many gates it visits.

### One circuit for all proofs of depth at most a given budget

For any fixed projection and budget $`d\ge1`$, define a circuit $G$ on the orientations. At a gate, keep the previous operation (or none initially) and a remaining budget. Constants and literals are returned as is. A gate of the same type as its parent is free in this depth accounting. A different type, including the root, costs one. Return zero when the next block would exceed the budget. Otherwise combine the recursively computed children with the gate operation.

This yields

```math
G(x)\le H_{\mathrm{proj}}(x)\quad\text{everywhere},\qquad
G(x)=1\quad\text{if a projected proof has depth at most }d .
\qquad (14)
```

The first inequality follows by positivity in the two rails. For the second, follow the selected proof. A subproof with only constant leaves is already true on the whole cube and can end at a constant gate. Other paths have the required budget. A circuit that reuses a gate need only store its versions for the three parent types and $`d+1`$ budgets. Flatten consecutive blocks of identical operations by joining each gate to the boundary of its block. This does not increase the gate count in the unbounded fan-in model. Thus a safe size bound for the test circuit, allowing literal nodes and constants as well, is

```math
S=10(s+N+1)(d+1).
\qquad (15)
```

The depth is at most $d$. Reexpanding to binary gates would cost at most $`O(S^2)`$ by deduplicating incoming wires. This auxiliary circuit is used only for a lower bound. [Runs.lean](Runs.lean) checks the two implications in (14) and the survival of a pivot in the recursive semantics.

## The external depth estimate

Use [Rossman, Criticality and Decision Tree Size of AC0, June 21, 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6). In a conservative form, for an absolute $`C_0`$ large enough, put

```math
p=(C_0\log_2(2S))^{-(d+1)}.
\qquad (16)
```

For any unbounded fan-in AND/OR circuit with literal inputs of size at most $S$ and depth at most $d$, leave each variable free independently with probability $p$, fixing the others to independent fair bits. The probability the restricted function needs decision tree depth at least $t$ is at most $`e^{-t}`$ for integer $`t\ge1`$. The theorem gives this with the stronger exponent $`d-1`$ on the logarithm and explicit depth dependence in the proof. Further independent restriction only decreases decision tree depth. This is the sole external circuit bound in this argument.

For $x$ uniform on the $n$-cube let $`s_x(G)`$ count single bits whose change flips the output. If $`pn\ge64`$, then

```math
\Pr[s_x(G)\ge n/4]\le 2\exp(-pn/16).
\qquad (17)
```

Indeed sample $x$ first and erase each bit independently with probability $p$. At a word of that sensitivity, with conditional probability at least half, at least $`\lfloor pn/8\rfloor`$ pivotal bits survive by the binomial half-mean tail. A decision tree at the remaining completion must read every such bit. The marginal restriction is exactly the one in the theorem. Use $`\lfloor pn/8\rfloor\ge pn/16`$.

## Simultaneous bound including prefix and proof choice

Fix one read rule as in [the adaptive prefix experiment](pairs.md#adaptive-prefixes), an integer $`0\le h\le m`$ and a target $t$ with $`pt\ge64`$. Except with probability at most

```math
J\left(
2e^{-\alpha^2 m/4}
 + 6(m+1)N^g
 \left(\sum_{i=0}^{h}\binom mi\right)
 e^{-pt/16}\right),
\qquad (18)
```

there are at least $`\alpha^2 m`$ active pairs and $`\alpha m`$ spares in the price set. **Every** proof with $`b\le\alpha m/16`$ has depth **greater** than $d$ for every prefix, further fixing of at most $h$ pairs and choice (13) in either experiment with $`n\ge t`$. Assume $`g\le\alpha m/4`$ throughout.

Here are the quantifiers in the proof. Work before conditioning on the two high counts. Given the exposed layout and a fixed prefix length in active observations, condition on its transcript. For a fixed further set of pairs condition also on their revealed values. In the resulting experiment the remaining orientations are independent and fair. For each fixed $D$ of size $g$ in the priced spares and each of the two projections, build (14) without knowing any of these $n$ signs. There is no requirement that $D$ avoid a proof at this stage.

Except with probability $`e^{-n/8}`$ there are at least $`n/4`$ data-high orientations. If the two count conditions hold, and a proof exists avoiding $D$ with the asserted small depth, (14) accepts. Flipping **any** one of those data-high orientations forces rejection by (13) and (14). Hence the probability of this joint event is bounded by $`e^{-n/8}+2e^{-pn/16}`$ by (17). We used the count conditions in the implication, never to assert independent orientations.

Average over the transcript and the extra fixed values. Sum over at most $`m+1`$ prefix lengths, the extra sets of pairs, both projections and at most $`N^g`$ choices of $D$. Add (12) and use (11). This proves (18). In particular, a strategy that chooses a stopping point, exception set, proof and spare mask after seeing the input is included. The $`N^g`$ factor is a probability union bound, **not** a permitted number of purchased copies.

## Consequences at one polynomial price

Suppose $`m\ge N^\beta`$, $`s\le N^C`$, and take fixed $`0\lt\eta\lt\zeta\le\beta`$. Fix $`0\lt c\lt1`$ and use

```math
t=\lceil cN^\zeta\rceil,\qquad
h=\lfloor N^{\eta/3}\rfloor,\qquad
d=\left\lfloor(\zeta-\eta)\frac{\log_2 N}{\log_2\log_2 N}\right\rfloor .
\qquad (19)
```

Now $`pt=N^{\eta+o(1)}`$. The logarithm of the exceptional set count in (18) is $`O(N^{\eta/3}\log N)`$, and the log price of the probability union over spare masks is $`O((\log N)^{3/2})`$. Thus (18) beats every inverse polynomial. A polynomial list of fixed entries, price sets, pairings and read rules can be tested simultaneously under a single law. A union over several circuits sharing gates is charged by their actual number of named entries and rules here. Binary size is charged once per gate in the common DAG. No bound on the number of proofs or on the number of reachable adaptive histories is used.

Take $`\zeta=\beta`$ and $`c=\alpha^2/4`$. Even at the empty prefix, any cheap winning proof on a typical low graph needs paths of depth greater than $d$ from **more than** $h$ distinct active pairs. Otherwise freeze those pairs at their observed orientations. The previous prunings are still valid, the long paths have lost their variable leaves and at least $t$ pairs remain. This contradicts (18). Thus a few arbitrarily deep paths do not suffice. The same argument works after any prefix leaving at least $`t+h`$ active pairs untouched.

Alternatively take $`h=0`$. Apart from an additional exceptional probability $`J\exp(-\alpha^2m/16)`$ from [the raw reads](pairs.md#adaptive-prefixes), any prefix paying for fewer than $`\alpha^2m/8`$ actual zero replies still has at least half the active pairs left. A shallow terminal after such a history fails even if it uses unboundedly many priced positive leaves. This applies whenever the projected winning proof has the indicated small depth after earlier answers and fixed signals are pruned. An arbitrary gate depending on unread signs is not an earlier answer. The empty-prefix conclusion does not require a read bound at all.

These are necessary costs of a cheap proof. Polynomial-size unrestricted circuits can have much greater depth. In particular a threshold on just the planted data is a polynomial positive circuit on this one layout. A count of all inputs, or of each fixed pair separately, cannot serve the same purpose. No conclusion about other redesigns follows from a depth bound alone.
