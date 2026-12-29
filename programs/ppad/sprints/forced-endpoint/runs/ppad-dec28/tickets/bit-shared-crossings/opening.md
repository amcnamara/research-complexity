# Reproducing one opening bit costs more than deciding the colour

Fix the [full-horizon schedule](simulation.md#the-transcript) with $`p=2^m`$, drop factor $`2^m`$, and the public catalogue of ordered distinct live names with dummy dependencies allowed. The first field is the binary count of actual drops, **excluding** zero and the sentinel. The field is unchanged from the [previous protocol](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/paths.md#the-protocol-for-any-number-of-paths). This is a statement about its computation, independent of the coding of the final interval.

**Claim.** Computing the low bit of that first field on all unique inputs has polynomial-size circuits if and only if $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$. The necessity holds even if both halves can be read centrally, on a family with just one genuine edge and a one-pin colour answer. The promise admits either colour. The simulation in [the preceding note](simulation.md#local-resources-and-the-full-promise) gives sufficiency. In particular this is a test against requiring a redesigned circuit to recover a specific hidden statistic. It gives no lower bound on an arbitrary separator for this easy family.

## Amplifying a change of one live coordinate

Write $`R=\log_2 m`$ with $m$ a sufficiently large power of two. There are $`k\le m^{1/4}`$ live coordinates including colour, a marker, and a flag. Live successor rows read only live coordinates. The marker successor is constant one. The colour successor is a constant bit chosen freely in the input. The other live rows have locality at most two, and the orbit starts at zero. Reserve

```math
 q=\left\lfloor\frac{3m}{2R}\right\rfloor
```

additional successor coordinates copying the flag. The remaining $`m-k-q`$ rows are constant zero. The predecessor is the all-zero map. Consequently only zero can be a mutual tail and its edge goes to $`S(0)\ne0`$. The first output table bit of the colour row gives the unique other endpoint's colour. Both choices satisfy all source conditions and the rest of the graph consists of isolates.

For $`d\le m`$ write

```math
 A(d)=1+2d+8d(d-1).
```

This counts descriptions of a row with live names in a prescribed set of $d$ coordinates and a given output on the zero vertex. Fixing the first output halves the possibilities in every row. Hence $`C_1=A(m)^m=2^{-m}C_0`$ and the first drop is always one. Subsequent counts multiply over rows because the observed input vertices are fixed.

1. If the flag stays zero, all nonlive rows have constant zero history. Each retains at least $`A(m-k)`$ possibilities by naming only stationary coordinates. The $k$ live rows retain at least their actual records. Through the entire horizon this gives

```math
 \log_2(C_1/C_p)\le k\log_2 A(m)+(m-k)\log_2\!\frac{A(m)}{A(m-k)}
 =O(k\log m+k)=o(m).
```

2. Suppose the flag first turns on at time $t$. It is reachable within $`2^k-1`$ steps since the live system is autonomous and started at a state with flag zero. Each copy changes its output at time $`t+1\le p`$. To exhibit this change, any surviving description of that row must read a live coordinate. Before this observation all other coordinates were zero. Thus at most $`A(m)-A(m-k)=O(km)`$ first-step possibilities per copy can survive. This gives

```math
 \log_2(C_1/C_{t+1})
 \ge q\log_2\!\frac{A(m)}{A(m)-A(m-k)}
 \ge q(3R/4-O(1))=(9/8-o(1))m .
```

So at least one further drop occurs. In the other direction every copy retains at least $`m-1`$ possibilities **for the entire history**, by reading the flag with any distinct dummy second input and ignoring that input. Each remaining constant row retains $`A(m-k-q)`$ choices. Hence

```math
\begin{aligned}
 \log_2(C_1/C_p)
 &\le k\log_2 A(m)+q\log_2\!\frac{A(m)}{m-1}
 +(m-k-q)\log_2\!\frac{A(m)}{A(m-k-q)}\\[0pt]
 &\le O(kR)+q(R+O(1))+O(k+q)=(3/2+o(1))m .
\end{aligned}
```

For both estimates, $`\log_2(A(m)/A(m-v))=O(v/m)`$ uniformly for $`0\le v\le m/2`$ by the quadratic formula for $A$. The last upper bound is strictly below $`2m`$ for large $m$. Two further drops would multiply to a loss of at least $`2m`$, even with overshoot. The opening integer is therefore **one if the flag stays off and two if it ever turns on**. The least significant bit determines this event.

## Why the live system is sufficient

The iteration idea is classical. [Goles, Montealegre, Salo and Törmä, v1, Lemmas 3 and 9](https://arxiv.org/pdf/1501.03992v1#page=9) show hardness of a designated coordinate ever becoming one under a depth-one iterated circuit, even with a monotone basis. Compare the [journal record](https://doi.org/10.1016/j.tcs.2015.09.014). Here the start is prescribed, the marker and colour are separate, and only the prefix multiplicities are communicated. For precision the following argument supplies the version needed here.

Take any fixed deterministic polynomial-space decider and input. Configurations have polynomially many bits, and a single transition has a polynomial-size Boolean circuit. One may mark the head in each cell of a bounded tape and update the cell and finite state from a constant-size neighborhood. Include an initially zero acceptance flag and have halted configurations persist. Use fan-in two and insert copies for level alignment. The resulting transition $`F=F_D\circ\cdots\circ F_1`$ has polynomial depth and total width, and maps a configuration to its next one.

Use registers $`U_0,\ldots,U_D`$ with the following synchronous equations, where a plus superscript is one update.

```math
 U_0^+=U_D,\qquad U_j^+=F_j(U_{j-1})\quad(1\le j\le D).
```

Initialize $`U_0`$ at the starting configuration $v$ and $`U_j`$ at $`F_j\circ\cdots\circ F_1(v)`$. These initial values require just one transition's work. In the first $`D+1`$ updates $`U_0`$ is always $`F(v)`$, by the initialization of the intermediate registers. At any time $s$ its value $`D+1`$ steps later is $`F(U_0(s))`$. Thus its designated flag ever turns on precisely upon acceptance. To start at the required all-zero vertex, XOR each coordinate with its own known initial value, folding the input and output flips into each local table. This preserves arity. The designated flag was initially zero and is unchanged by conjugation. The colour and marker remain independent.

The live width $k$ is polynomial in the input length. Use fixed padding for each input length and take a power of two $`m\ge k^4`$ within a factor two of $`k^4`$, increasing a fixed lower cutoff if necessary. All printed fields, including the initial-value conjugations, are produced by polynomial-size circuits. Composing with the first-field bit circuit and complementing the bit gives polynomial-size circuits for the original language. This proves the necessity direction with no premise about separation of complexity classes.

There is no requirement to inspect this orbit after the source edge to solve the promised **colour** problem on the constructed pairs. Indeed a protocol can first check that Bob has the constant-zero map and short-circuit this family. That redesign is one reason the claim concerns a specified opening field. If charging a physical circuit cut, conditional branches still count toward total circuit resources.

## Checks

The [integer check](counts.py) evaluates exact prefix multiplicities without enumerating whole descriptions. For each input history it groups coordinates by their observed patterns. For every ordered selection of zero, one or two distinct names it counts unused table entries after testing whether the required outputs agree on repeated projections. It multiplies the counts over rows. The control has four live bits, a delayed flag that either stays off or switches at time three, and both possible colours. A repeated state is tested for an extra step, after which there are no new constraints.

| $m$ | Actual drops with flag off | Actual drops with flag on | Largest loss from position one in bits divided by $m$ |
|---|---|---|---:|
| 256 | 1 | 1, 4 | 1.82481 |
| 512 | 1 | 1, 4 | 1.75753 |
| 1,024 | 1 | 1, 4 | 1.71741 |
| 4,096 | 1 | 1, 4 | 1.67596 |

Use the [replay commands](simulation.md#checks). The drop comparisons use integers. The last column is a rounded diagnostic only. [Interval.lean](Interval.lean) verifies the exclusion of a third drop given the multiplicity inequality. The estimates, simulation and class implication are hand proofs.
