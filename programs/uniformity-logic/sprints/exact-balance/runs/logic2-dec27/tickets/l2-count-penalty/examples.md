# Bounded losses at every sufficiently large even order

COUNT · candidate · [notation and graph bound](penalty.md) · [matching upper bounds](charts.md) · [replay](examples.py)

For the original one-isolate compiler we exhibit a positive bounded deficit carrying normalized mass $`2^{\Omega(n)}`$. With the changed digit rule the mass we exhibit is $`2^{\Omega(\sqrt n)}`$. Both constructions work at **every sufficiently large even** $n$ for the [fixed universal machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and for the [waiting control](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md). This includes orders off the image and orders with zero middle coefficient.

Use the full product alphabet and the [one-sided tape tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero). We need at least one tape and a directed cycle of length $`D\ge1`$ based on a walk of length $`u_0-1\ge0`$ from the start to a state with a stop tag. Use the finite graph of indexed transitions, **ignoring** read and motion guards. Find the walk and cycle by finite search. Unbounded accepting times suffice by a repeated state on a long accepting run. The universal construction has unbounded accepting times already from codes accepting at time zero in the simulated computation, with unbounded padding. The blank-preserving stay instruction toggling a state bit with an optional stop at zero gives $`u_0=1,D=2`$.

## Cut components with one failed corner

For every $`w=u_0+Dt`$, $`t\ge0`$, take the ordinary square on residues modulo $w$ with first column and row at zero, signs of column minus row, and any of the $`A_w`$ [original decorations](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#counting-the-free-fields) or the single [changed decoration](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md#existence-and-uniqueness-with-cuts). Insert $t$ copies of the cycle in the walk. Use the resulting $w-1$ instructions and final stop as constant row tags with the indicated states.

Set every symbol blank and **every head absent**. The initial head test fails at the corner. At every other site the initial constraints, if applicable, hold. Reads and motion guards are tested at heads, and there are none, including for scanned-symbol conditions at a stop. All symbols copy and there are no arrivals. Successive states, the stop position and the geometric tests agree. Even for side one, the only failure is at the corner.

Use the specified uncoloured cells with all external joins realized. These are simple subcubic graphs with one shortened tail per cut square. A start on a tail checks the rule there and only the required structural parses at other destinations and prefixes, by the [exact test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Thus each such component has $`2cw^2-1`$ vertices and loses exactly $c-1$ eligible votes in a graph satisfying the guards. No other position there can supply a vote. Compare the [earlier wrong-read example](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/seam.md#sharpness-at-one-tail). Here the same complete machine is used throughout and its whole progression of sizes is available.

## A periodic component with one failed site per tile

For the changed rule there is little choice on a cut square. Use instead an **uncut** torus with arbitrary binary data along a row. We give the construction because a periodic approximation that loses a whole seam would spend too many votes.

First take $`L=2^k`$, $`k\ge1`$, and the $L$ by $L$ torus. Use no flags and constant positive signs. Away from the origin divide the two residue coordinates by their largest common power of two and reduce modulo two, giving a nonzero vector. This is well defined since the exponent divided out is below $k$. Give the origin colour $`C=(1,1)`$. Use the [six steps and signals](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md#six-directions).

For any listed step $`d=(a,b)`$ the order is $L$ since one coordinate is odd. Its parity colour is ignored. The determinant $`aj-bi`$ is constant modulo $L$ along the line through $`(i,j)`$. The zero fibre is exactly the line through zero, by solving in a unit coordinate. On every other line its valuation $`e`$ is below $k$. The divisibility exponent of the site is at most $e$, with equality precisely at the active sites. Indeed after removing the common power a zero determinant modulo two means that the colour equals the step parity. The active sites are therefore exactly where both coordinates vanish modulo $`2^e`$. One coordinate with odd step suffices, by the determinant. This gives a single residue class of step parameters modulo $`2^e`$. Successive active colours differ by the step parity after division, including at wrap. There are $`L/2^e`$ active sites, an even number.

On the line through zero, every nonzero site is ignored. Thus a nonempty active subsequence either alternates cyclically or consists only of the origin. In each direction propagate from active sites through the ignored ones. In the first three directions active sites emit the other active colour, in the last three their own. On a wholly ignored line use a constant allowed signal. Store the copied first-group bit and second-group value, pair $`(2,1)`$ and the next first carry as right carry, exactly as in the rule. All required inputs agree away from the origin. In direction $`(1,0)`$ the origin is active and receives its own output, which differs from its required input. It fails. This proves **exactly one** failed site in the auxiliary checks. The case $L=2$ allows coincidences among walk endpoints and uses distinct signals for the different steps.

Repeat this tile $D$ times along both axes, making a torus of side $`W=DL`$. All the checks lift, with exactly $`D^2`$ failures. Use the $D$ cyclic instruction tags repeated over its rows. There is no initial or last row, or motion boundary. Obtain at least $`2^L`$ different tape arrays as follows.

* With two symbols on some tape, suppress all heads and freely set either symbol in each column on that tape, constant in time. Set all other tapes blank. This gives $`2^W`$ arrays on the universal machine.
* If every tape has one symbol, freely set a binary head pattern of period dividing $L$ on the first tape and translate it according to each instruction. Its displacement after $W$ steps is $L$ times the net displacement on the cycle, so the vertical wrap agrees. Use no other heads. Reads and writes are forced to the only symbol. The tests allow this because the unique-head initialization is absent. For the stationary waiting control one may even choose the full $W$ bits independently.

The component has $`2cW^2`$ vertices and exactly $`cD^2`$ missing tail votes. In particular, adding two isolates alone gives an even order with deficit $`1+cD^2`$. The extra isolates have no votes.

## Fitting the order

Here is an explicit threshold. Put
```math
 Q=\lfloor n/(2c)\rfloor,\quad e=n-2cQ,\quad
 T=32+\lceil u_0/D\rceil,\quad
 Q\ge\max\{16(u_0+DT)^2,8D^2\}.
 \qquad (13)
```

For the original compiler set $W=0$. For the changed one take the largest $`W=D2^k`$, $`k\ge1`$, with $`W^2\le Q/2`$. Thus $`Q/8\lt W^2\le Q/2`$ in this case. Let $`M=Q-W^2`$ and take the largest $`t\ge0`$ with $`8u^2\le M`$ for $`u=u_0+Dt`$. Then $`t\ge T`$. Write

```math
 M-8u^2=2D^2 z+E,\qquad 0\le E\lt2D^2.
```

Since $`M\lt8(u+D)^2`$, we have $`0\le z\lt8u/D+4\le16t+4\lt t^2`$. By [Lagrange's four-square theorem](https://www.cs.toronto.edu/~yuvalf/Lagrange%20four%20square%20theorem%20%28English%29.pdf#page=1) choose $`z=\sum_{i=1}^4 x_i^2`$, with all $`0\le x_i\lt t`$. Use the eight sides $`w_j=u\pm D x_i`$, both signs for each $i$. They are in the required progression and

```math
 \sum_{j=1}^8 w_j^2=8u^2+2D^2z=M-E.
```

A search over pairs of squares suffices to produce these numbers. Take the eight cut components, the periodic component if $`W\gt0`$, one isolate and one path on $`r=7+e+2cE`$ vertices. This odd $r$ lies between $7$ and $`5+4cD^2`$. The path has no hub and hence contributes no cells or votes. The guards hold. In [(3)](penalty.md#from-votes-to-partial-permutations) we have $`m=Q-E`$, $a=8$, $j=1$ for the isolate count, and

```math
 2cm-8+r+1=n,\qquad
 0\lt\delta=\frac{7+r}{2}+8(c-1)+\mathbf1_{W\gt0} cD^2
 \le
 \begin{cases}
 B_o=c(8+2D^2)&\text{original},\\[0pt]
 B_c=c(8+3D^2)&\text{changed}.
 \end{cases}
 \qquad (14)
```

## Counting the actual labelled graphs

For each array choice on these ordered components assign all $n!$ bijections to $[n]$. Bound the number of presentations per labelled graph. The isolate and path are identifiable, with at most two orientations for the path. The [intrinsic hubs, letters and directed ports](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#why-the-factorization-is-exact) are fixed by the unmarked geometry even where a rule fails. There are at most $8!$ assignments of the cut components, allowing all repetitions. Within each such component the unique corner fixes the entire coordinate system. On the distinguishable uncut component any choice of origin fixes the coordinates, giving at most $`W^2`$ choices. Every internal cell position then has a prescribed role and every letter is recovered. This counts both array coincidences under translation and automorphisms in the same bound.

Consequently at the **single positive loss** (14) the mass after division by $n!$ satisfies

```math
 \begin{aligned}
 \log_2 M_\delta&\ge\sum_{j=1}^8\log_2 A_{w_j}-\log_2(2\cdot8!)
 \ge (Q-E)/5-\log_2(2\cdot8!) &&\text{original},\\[0pt]
 \log_2 M_\delta&\ge W/D-\log_2(2\cdot8!\,W^2) &&\text{changed}.
 \end{aligned}
 \qquad (15)
```

The first line uses [the free-prefix bound (3)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix). Any sufficient penalty must satisfy $`h\delta\ge3+\log_2 M_\delta`$. Once the corresponding lower numerator is positive, divide it by $`B_o`$ or $`B_c`$ for an explicit necessary bound. This gives linear and square-root lower orders respectively.

The same examples test the scale of the [letter bound (10)](charts.md#from-patches-to-the-whole-array) when loss grows. Take $p$ periodic components of side $W$ and two isolates. The order is $`2cpW^2+2`$, the loss $`cpD^2+1`$, the mass at least $`2^{pW/D}/(2p!W^{2p})`$. For $`1\le p\le W`$ and growing $W$ the log mass is $`\Omega(pW)=\Omega(\sqrt{n\delta})`$. Already on fixed permutations with fixed failed sites the independent words give $`pW/D`$ bits before quotienting.

## Checks

[examples.py](examples.py) uses the pinned graph readers on reduced alphabets. Both clean side-three squares balance. Suppressing their heads costs 154 at $c=155$ and 162 at $c=163$. Two-isolate periodic components at sides two and four give exactly the predicted losses for both column choices. Combining eight identical cut components, a path on eleven vertices and one isolate gave loss 793 on 1,588 vertices, and with the changed rule and a periodic component loss 1,957 on 7,828. These tests measure all votes on each fixed labelled graph.

The signal tests found exactly 196 failed sites among 611,632 periodic cells, at the intersections of tile starts, with powers of two through 128 and one, two or three repeats per axis. Twenty additional patterns tested a moving head with a nontrivial shift at wrap. The script also checks the translation factor by grouping all binary words for five small tori through side eight, and verifies 600 arithmetic size fittings including threshold cases. None of these bounded tests replaces the argument over all orders.
