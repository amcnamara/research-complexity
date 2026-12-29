# A shorter replay for a residual decision

**MERGE · reuse · candidate.** Use the [remaining promise](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md) and the fixed-scale [PRODUCT circuit](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost). The latter application awaits review. The simulation below works for arbitrary circuits and any cheaply supplied **unary** rank. It has no graph or lower-bound premise. It reduces the worst copying factor in the report from linear to logarithmic in the number of NOTs. See the [exact price and tests](price.md).

On the [fixed host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) use the ordered split family, first-core singleton charge, $P=16v$ raw ports, $`\ell=\log_2 P`$ and both full closures with zero error. Let $U$ be the supersets of coherent rows and $V$ the subsets of shared edge tables' permitted tuples. The local predicates are monotone gate computations once the flag for $`R=\lfloor |x|/w\rfloor`$ is supplied, where $`w=\lfloor c\ell\rfloor`$ for fixed positive $c$ as in PRODUCT. The combined local network includes positive gates for every threshold of this rank. Put $`m=1+\lfloor P/w\rfloor`$ and $`k_0=\lceil\log_2 m\rceil`$. Keep the two outputs with $`F_-|_V=0`$, $`F_+|_U=1`$ and the additional covered sets of the source. Give $G$ only the raw ports. It need be correct only on

```math
 (U\cap Z,V\cap Z),\qquad Z=\{x:(F_-(x),F_+(x))=(0,1)\}.
```

Write $s=u+k$ for its $u$ binary AND or OR and $k$ unary NOT gates, including input complements. Assume $`k\le\lceil\ell\rceil`$, $`s\le P^8`$. Count physical gates once, with free constants, fan-out, wires, inputs and depth. Set

```math
 h=\max(k,k_0),\quad N=2^h,\quad d=\lceil\log_2(h+1)\rceil,\quad D=2^d .
```

There is a nonuniform full separator with $h+3$ NOTs and total size at most

```math
 (2d+3)u+O(P^{7/2}).
```

It returns the original residual output and both local wires everywhere before taking $`F_-\lor(F_+\land G)`$ for two gates. On $U$ either the first wire settles acceptance or $G$ is required and the second wire passes. On $V$ the first wire fails and either the second fails or $G$ is required to reject. This includes inputs outside the projected cubes. There is no flag input, promise test or adjustment to the graph.

## Separate the scales of the cuts

List the $k$ NOTs of $G$ in topological order. Let $p$ be the integer whose bits are their **inputs**, most significant first, padded on the right to length $h$ by zeros. For an integer $`0\le x\lt N`$ define

```math
 A(x)=x+\sum_{i=1}^h
 \left\lfloor\frac{2^{h-i}}{D}\right\rfloor
 \left\lfloor\frac{x}{2^{h-i}}\right\rfloor,\qquad
 y=A(p)+R .
```

The code $A$ is strictly increasing. It is less than $2N$ since each summand is at most $x/D$ and $`D\ge h+1`$. Crossing from a prefix ending in zero at position $i$ to its sibling raises $A$ by at least $`1+\lfloor 2^{h-i}/D\rfloor`$, even between the last and first possible words there. Yet truncating all but the leading $a$ bits of $p$ changes $A$ by less than $`2^{h-a+1}`$. Indeed the first $a$ summands do not change and each remaining one loses at most the discarded suffix divided by $D$. This simultaneous control of early jumps and late errors is the reason for the weights.

Maintain integers $`L\le y\le L+W_j`$ before round $j$, initially $L=0$, $`W_0=3N-1`$. Use $H=h+3$ rounds starting at zero. Set

```math
 \begin{aligned}
 a_j&=\min(h,j+d), & b_j&=\max(0,j-d-3),\\[0pt]
 e_j&=\begin{cases}2^{h-a_j+1}-1&a_j\lt h,\\[0pt]0&a_j=h,\end{cases}
 &W_{j+1}&=\lfloor W_j/2\rfloor+e_j .
 \end{aligned}
```

Here the second case has error zero. Write $`p^{(a)}`$ for $p$ truncated to $a$ high bits with zeros in the remaining positions. In round $j$ test

```math
 A(p^{(a_j)})+R\ \ge\ T,\qquad T=L+\lfloor W_j/2\rfloor+1 .
```

On yes, replace $L$ by $T$. On no, keep $L$. The comparison underestimates $y$ by at most $`e_j`$, so either choice satisfies the next bounds, even at width zero. The bit costs one NOT to get its other polarity. For every $`j\le H`$,

```math
 2^j W_j\le W_0+\sum_{t\lt j}2^{t+1}e_t
 \lt 3N+4N=7N .
```

Indeed there are at most $h$ nonzero errors, each contributing less than $4N/D$. Thus $`W_H=0`$ and the final lower endpoint is exact. This search has a predetermined number of rounds. All values of $L$ and $T$ as functions of the earlier answer bits can be tabulated in the wiring.

### Permanent complements

Before a round, permanently reconstruct the true wires through digit $`b_j`$ in order. At $j=H$ finish all $h$ digits. Suppose the prior true prefix is known at digit $i$. Let $z$ be that prefix followed by zero at $i$, then ones. The true producer is $`[p\gt z]`$. Use as its NOT output the **positive** threshold

```math
 [A(z)+R\ge L].
```

If $`p\le z`$ this is one. Otherwise $`A(p)-A(z)\ge1+\lfloor 2^{h-i}/D\rfloor\gt W_j`$ for $`i\le b_j`$, since $`W_j\lt7N/2^j`$ and $`2^{h-i}/D\ge8N/2^j`$. Hence it is zero. At the final step strict increase suffices. The threshold uses earlier complementary pairs, the known search path and the unary tests of $R$. Correctness of a producer follows inductively because each preceding NOT now has its true substitute. All gates depending only on these settled digits may be computed once and retained for the rest of the circuit.

### A comparison with a short temporary suffix

Use the [first disagreement rule](https://github.com/amcnamara/research-complexity/blob/13f391f9ca15b997c4a9d09bb5996cf018e99afb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-check/review.md#what-a-surviving-prefix-certifies). The weighted comparison and recovery here are further deductions. Set $`a=a_j`$. Walk the first $a$ cuts. For each tentative prefix before position $i$ form the largest **truncated** word $z$ with that prefix and next bit zero, followed by ones through $a$ and zeros thereafter. Form the pair

```math
 (c_i,s_i)=(\text{current producer},[A(z)+R\ge T]).
```

Through $`b_j`$ use the permanently correct producers and substitutes in the circuit, while still computing these pairs for the comparison. Later use $`s_i`$ as the tentative NOT output. Use the producer and its substitute as the two flags for extending each tentative prefix. If all earlier comparison pairs are opposite, their substitutes are correct and the current producer equals $`[p^{(a)}\gt z]`$. A pair of ones forces yes, two zeros force no. An opposite pair gives the correct complement. This induction also covers constant padding, consecutive NOTs and any number of consumers per cut.

Use $`[A(z')+R\ge T]`$ as terminal, where $z'$ is the complete tentative truncated word. Fold the pairs backwards with four binary gates per position,

```math
 (c\land s)\lor((c\lor s)\land\text{tail}).
```

The first equal pair overrides any damage further along. If none is equal, the terminal is correct. No answer to this round is needed by its own producers. When $a=0$ the terminal alone is used.

At the end use $L=A(p)+R$ and the exact prefix flags to give all $m$ rank flags. These replace the entire NOT selector of PRODUCT. Thus the simulation does not ask that circuit to regenerate its internal NOTs or recompute a local predicate per round. The new cost is in the producers of $G$, whose [copy counts](price.md) are bounded separately.
