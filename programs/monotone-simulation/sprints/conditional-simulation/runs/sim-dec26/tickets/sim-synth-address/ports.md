# What access to the graph buys

The [positive construction](splice.md) separates two operations. One comparison can share the graph across all rank shifts. Recovering the answer with a fixed budget of NOTs can require repeated uses of a graph component. The second statement below concerns circuits restricted to specified signals. It holds even if only the final answer is requested.

## A hidden graph and a selected sum

First hide $`h\in\{0,\ldots,R-1\}`$ and a bit $f$ behind the [GLOBAL comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). Here $`R=2^q`$. A call on a single set of $q$ address wires of value $z$ and one bit $e$ returns

```math
[2h+f\ge2(R-1-z)+1-e].
\qquad (1)
```

Supply $`0\le r\lt R`$ by the unary bits $`U_i=[r\ge i]`$. Fix the known sum to $`r+h=R-1`$ and the two branches to opposite constants. The task is just $f$. Use positive gates only.

**Exact parallel price.** The minimum number of calls with addresses independent of the replies is $`w=\binom q{\lfloor q/2\rfloor}`$. Indeed the two choices of $f$ at each $r$ must give different replies somewhere. That requires $z=r$ and $e=0$. In a single call the address forms a coordinatewise chain as $r$ grows. At most one mask of the middle weight can be hit, proving the lower bound. In particular even on a selected total rank one opaque comparison fails at $q=2$.

For the upper bound partition the address cube into $w$ symmetric chains. In the [classical product construction](https://www.math.iitb.ac.in/~mks/papers/lbtk.pdf#page=1), start with the empty word. When adding a bit, append the upper copy of the last element to the lower copy of each chain. The remaining upper copies give the second chain if nonempty. The endpoint weights of each new chain sum to the new dimension, and consecutive weights differ by one. Thus each chain meets the chosen middle layer once.

In each chain enable its call at the least member. Supply the greatest member at most $r$ in numerical order, setting the address to zero before activation. Each address wire just uses the threshold of the first chain element setting it, or zero. AND each reply with its enable wire and OR these together, spending at most $2w$ gates outside the calls. The largest enabled address is exactly $r$. Thus even without the sum promise the same wiring with common $e$ gives $`[2(r+h)+f\ge2(R-1)+1-e]`$.

**Adaptive addresses.** With $a$ calls and positive dependence on earlier replies, $`w\le2^a-1`$. Assign each middle mask to the first call distinguishing its two answers and the common earlier reply string. Each such assignment still gives a chain. The number of strings summed over call positions is $`2^a-1`$. This refines the single-address-wire count in [GLOBAL's scalar control](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#what-the-graph-comparison-saves) for this final-answer test. Even cuts at the same sum have the same middle-mask argument for $q\ge2$ by fixing $f=1$ and comparing adjacent graph ranks. There is also a $q+1$ call upper bound. For each graph bit ask (1) with $e=1$, the current complemented prefix, a zero wire at that bit and ones below. This realizes the corresponding native input used in [the one-pass argument](splice.md#why-the-carry-does-not-require-a-negative-wire). Supply its replacement by (3) there. Finally ask (1) at the completed address and $e=0$. Apply the same guards and fold. In particular the order of the adaptive price is linear in $q+1$.

## A circuit allowed to use every native NOT input separately

Now give more graph access, allow signed adaptive wiring and charge one specific type of call. Fix integers $`1\le q\lt d`$ and put

```math
R=2^q,\qquad N=2^d,\qquad K=N-R+1 .
\qquad (2)
```

Require correctness for all $`0\le r\lt K`$, $`0\le h\lt R`$ and all three bits $P,Q,f$. On the tree side supply only $U_i$ and the clipped answers $`[r\gt i]\lor([r\ge i]\land P)`$ and similarly for $Q$, for every $`0\le i\lt K`$. The graph side supplies the following ports, meaning gates that read the hidden graph state only through these formulas. Each occurrence may take a different address.

```math
\begin{aligned}
B_j(z_{\gt j})&=\left[h+\sum_{k\gt j}2^k z_k\ge R-2^j\right],
&&0\le j\lt q,\\[0pt]
A(z)&=[2h+f\ge 2(R-1-z)+1],
&&z=\sum_{k=0}^{q-1}2^k z_k .
\end{aligned}
\qquad (3)
```

Here $`z_k`$ are actual wires. All these ports are positive in their address bits and in the score $2h+f$. They are genuine frozen inputs and answer for a native circuit. Starting at the highest bit, applying a NOT to each $`B_j`$ and using those results as higher address bits makes $`B_j`$ test the true next bit of $h$. The final $A$ returns $f$. The ports have finite positive implementations on unary score inputs, by OR over constant addresses gated by the corresponding score threshold and the required one bits of the address. Only the named port outputs are available to the combining circuit.

Use arbitrary acyclic wiring, constants, reuse, AND and OR and at most $d$ NOTs anywhere. Require only $`\mathrm{Maj}_3(P,Q,f)`$. Let $c$ be the minimum number of occurrences of $`B_0`$, each counting once with unlimited fan-out. Even granting free use of every other port,

```math
\min(d-1,R/2)\ \le\ c\ \le\ \min(d+1,R/2).
\qquad (4)
```

The [splice](splice.md) proves the first upper option. Each of its $d+1$ passes calls each port once. Alternatively precompute all graph cuts. For $`1\le a\lt R`$ the test $`[h\ge a]`$ uses $`B_j`$ at the complemented high bits of $a$, where $j$ is the least significant one position of $a$. Only odd $a$ cost a call to $`B_0`$. Take the zero cut as one, obtain all odd score tests from $A$ and use [ROOT's pair construction (3)](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/transfer.md#one-inversion-budget-for-the-full-root) with those tests as the answers at equality. It spends $`O(KR+N)`$ other gates including the guards and decoder, and $d$ NOTs.

### Forcing the transcript by the output

Take a path of unit increases from $`(r,h)=(0,0)`$ to $`(K-1,R-1)`$. Call a step increasing $h$ vertical. For every $`s=r+h`$ make two inputs in order, first with answer zero, then one. Let $u$ indicate an incoming vertical step and $v$ an outgoing vertical step, using zero for a missing step. At that location take

```math
(P,Q,f)=(u,0,0),\qquad (P,Q,f)=(1,1-v,v).
\qquad (5)
```

The majority has the required value. All tree signals and the graph score are nondecreasing. On a vertical step the tree stays at $(1,0)$ in the active pair and $f$ resets as $h$ rises. On a horizontal step the previously active pair stays high by clipping, the next pair starts low and $f$ stays zero.

Read the inputs to the combining circuit's NOTs as a binary integer in topological order. Pad on the left by zeros if needed. This integer cannot decrease on the path. At the first different NOT input, previous signs are identical and every intervening operation is monotone. With equal words the output cannot fall. Thus the $N-1$ falls between consecutive locations exhaust the entire range of $d$ bits. Both inputs at each $s$ must have word $s$. This is [Markov's decrease argument](https://doi.org/10.1145/320941.320945), also in [Fathi, Sections 23 and 25](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=31), used here on the visible signals only.

### Why the same paid call cannot serve two selected steps

Set $`m_*=\min(d-1,R/2)`$. In decreasing order of $`j=m_*,\ldots,1`$ require a vertical step ending at

```math
s_j=N-2^j,\qquad h_j=R+1-2j,\qquad r_j=s_j-h_j.
\qquad (6)
```

These are feasible. We have $`1\le h_j\le R-1`$ with increments of two, $`s_j\ge N/2\ge R`$, and $`r_j\le N-R`$ since $`2j\le 2^j`$. For $`j\ge2`$ the next horizontal coordinate increases by $`2^{j-1}-2\ge0`$. Connect the specified steps by any path of unit increases.

Across the selected fall the word changes from $`s_j-1`$ to $`s_j`$. Its first differing NOT has weight $`2^j`$. The graph score changes from $`2h_j-1`$ to $`2h_j`$. All $A$ tests at fixed address are unchanged, since their thresholds are odd. Every $`B_k`$ with $`k\gt0`$ has an even rank threshold, unchanged because $`h_j`$ is odd. All visible tree signals are identical. Before that first differing NOT, the first differing gate must therefore be a $`B_0`$ with identical address on both inputs. Its weighted address is forced to be

```math
Z_j=\sum_{k\gt0}2^kz_k=R-1-h_j=2j-2 .
\qquad (7)
```

Compare the upper endpoint of this step to the upper endpoint of any later selected step. Every NOT input **above** position $j$ equals one at both points by (6). Thus all gates before that NOT, including the chosen port's address wires, can only increase. The forced address in (7) strictly decreases. The two steps need different occurrences. This proves (4) without asking the circuit to report either rank.

**Scope.** At $K=R+1$ the bound forces at least $q$ paid occurrences. When $`d-1\ge R/2`$ it gives exactly $R/2$. If each use is an indivisible module of cost $b$, the lower charge is $`b\min(d-1,R/2)`$. Even an $`O((q+1)b)`$ bound on that charge alone fails uniformly, for example at $`d=q^2`$ as $q$ grows. The obstruction depends on full capacity (2) and the visible signals (3). Access to raw data or internal gates can bypass the charge.

For example, the same interface values can occur with **increasing** underlying answers. Give the tree rank its own unary data and let $P,Q$ be independent bits. For a graph with half threshold $k$, reserve $R-1$ edges among the other vertices outside a fixed $k$-set, leaving at least one edge unreserved there. This is possible for sufficiently many vertices at fixed $R$. Let $h$ count the reserved edges. Keep all cross edges and other outside edges absent. Switching the fixed set between empty and complete gives either HC answer for every $h$. On the whole cube the ports have positive implementations using weight tests and a possibly enormous positive HC circuit. The path in (5) orders the observations, while the raw data may be incomparable. This example supplies neither the actual tree rank of K3 nor an unrestricted size lower bound.

## Replay

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address
python3 -B "$p/splice.py"
python3 -B "$p/ports.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/Ports.lean")
```

[Parallel-call checks](splice.py) validate the partition and the whole relation in 349,524 cases through $q=8$. [Path checks](ports.py) evaluate all addresses for each native port and check monotonicity, the unique changed test and the forced prefixes on 63 paths, 143,368 rows and 340 selected steps. There are 188 further parameter checks through $q=32$ and $d=1025$. [Ports.lean](Ports.lean) proves saturation from weak increases and strict drops, the first distinguishing address and the count from prefix agreement and address monotonicity. Those hypotheses follow from the circuit order by the hand argument above. All three printed declarations use at most `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. No independent verification of the full argument is claimed.
