# Linear size allows many simultaneous changes of origin

Here is an obstruction to deducing the section and cut bounds needed for a contradiction from the preprocessing budget alone. It uses the [designated sites and other flag controls](sections.md). It is a **map to slots**, without the assertion that its physical matching output computes (2). Whether constant density is possible remains open.

## Statement

There is one binary positive DAG of size $`O(M)`$ with $`\Theta(M)`$ distinct outputs for actual slots, with $`M=tn=\Theta_\delta(h)`$ as before. Every displayed output depends on **every** site. Fixing the controls to any word makes each gate constant or a wire as a function of the sites. Thus the common circuit for the output sections can use $`q=0`$ gates.

Fix any $`0\lt\eta\le1`$. After **any** restriction retaining at least $`\eta M`$ free sites, prescribe at most $B$ possible sites per output, with $`B\ge2`$ and

```math
k=\lceil\log_2(4B/\eta)\rceil \le d=\lfloor(\log_2 M)/2\rfloor .
```

For sufficiently large $M$ there is a single control word on which at least

```math
\frac{\eta M}{2(k+1)}
\qquad (9)
```

distinct outputs are wires from distinct free sites **outside** their respective lists. The word can be realized on logically essential flags, even with the regional disjunction experiments in force. This is enough to force the same order as the right side of [the necessary cut bound](cuts.md#removing-shared-signals-at-the-cost-of-positive-certificates) (8) for **every positive implementation** of this map.

## Positive selectors

To select among data bits $`x_j`$ with guard bits $`c_j`$, output one if at least two guards are high, the indicated bit if exactly one is high, and zero otherwise. Use an accumulated OR of the guards and a data value, both initially zero. For successive pairs use the old values $`a,v`$ to form

```math
a'=a\lor c_j,\qquad v'=(v\lor(a\land c_j))\lor(c_j\land x_j).
```

This costs at most four binary gates per pair. With guards fixed, if the data signals are constants or wires, so are all new gates. In particular the inner OR is already high when two active guards could have brought together different wires. No complementary signals or promises on guard settings are needed in the DAG.

Use one such selector over all $M$ sites with one guard per site. Call its output $G$.

## A layered array

Let $`W=2^d`$ and $`L=\lfloor M/W\rfloor`$. Assign different sites to the $`LW`$ positions with layer $`0\le r\lt L`$ and column $`a\in\{0,1\}^d`$. At each position put a selector with four fresh guards. Its data inputs are

1. its own site,
2. $G$,
3. the preceding layer's value in the same column,
4. the preceding layer's value in the column obtained by flipping bit $`(r-1)\bmod d`$.

Use zeros for the last two in layer zero. Expose the data value at every position as a distinct slot output. There are enough actual edge slots, since there are at least $h$ of them by the high-input perfect matching and $`M\le tb\lt h`$. All remaining slots can be constant. Each exposed function can transmit any site through $G$, and can select its own site independently of other outputs. The circuit uses at most $`4M+16LW`$ binary gates. Column flips are fixed wiring of the standard butterfly graph.

In the logical graph the required $`M+4LW`$ guard bits are available even on meaningful tests. At each point use at most five disjoint triples of old labels away from the at most four labels of the [regional test](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups). [More than twenty labels](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md) are available. In each triple a root without a loop has two outgoing arcs to the other two labels. Give those labels high loops and high arcs back to the root. Read the guard on one root arc and another independent flag on the other. Use no additional arcs on the triple. It requires the OR of these two flags. Both flags are essential with the others suitably set. In our witness control word set exactly one of the two high, whichever gives the desired guard. Both are input pins, with no complementation gate in the circuit. The triples then all have covers, independently of the regional choices. In these tests each high guard is forced into the cover. The circuit still has defined positive outputs on the full cube.

## One word for many missed sites

Consider every starting layer $r$ with $`r+k\lt L`$. A string of $k$ decisions sends the entire layer forward, keeping columns or flipping the next prescribed bit at each step. Each step permutes columns. Each start position has exactly $`2^k`$ equiprobable destinations under a uniform string because the $k$ bit positions are distinct. This also holds backwards for each destination.

Use the same string for all potential starting layers for the moment. At most $`(k+1)W`$ sites are outside the array or in the last $k$ layers. At least $`3\eta M/4`$ starts are therefore free eventually. For each destination, the probability that its source is in its prescribed list is at most $`B/2^k\le\eta/4`$. In expectation at least $`\eta M/2`$ starts are free and routed outside the destination lists. Choose a string attaining this count.

Keep one residue of starting layers modulo $`k+1`$ giving at least (9) successes. The corresponding layer intervals are disjoint. At each of those starting layers select the local site at every column. In the next $k$ layers select the predecessor given by the string. Use zero guards elsewhere, including at $G$. This is one legal word with all the claimed simultaneous transmissions. Different successful starts have different destinations.

## Why redesign and a cheap cut do not restore small lists

Take **any** positive circuit computing these same slot functions, cut any signals as in (8), and use any common restriction retaining $`\eta M`$ sites. For each exposed output with at most $B$ nonconstant sections after cutting, list the free sites transmitted as individual wires by those sections on the restricted cube. For the other outputs give empty lists. Use the control word just constructed.

At the top of this restricted cube let $`v^*`$ be the actual cut values. Take a positive certificate of size at most $r$ there as in (8), with $r$ now denoting certificate cost. At most $r$ of the transmitted free sites are covered by it. For an uncovered transmission $`z_i`$, write $f$ for the output section with cut values held at $`v^*`$. On the entire restricted cube, $`f\ge z_i`$ because the actual cut values can only decrease and the remaining circuit is positive. At the top with just $`z_i`$ lowered, the certificate keeps all cut values unchanged, so $`f=0`$ there. Monotonicity gives $`f\le z_i`$ everywhere. Thus $`f=z_i`$ on this cube, even though the certificate need not stay high everywhere on it.

Consequently each uncovered success must come from an output with more than $B$ nonconstant sections. These functions are distinct since at the same controls and cut values they transmit distinct free bits. Hence

```math
r+e_B\ge\eta M/(2(k+1)).
\qquad (10)
```

This applies also when the counts are taken before the common restriction, since restricting a function cannot increase its number of nonconstant sections. The example reaches the order needed to escape the contradiction in (8) even though computing the sections themselves on $z$ is free. It does not show that any one particular set of regional choices forces the bad guard settings. A proof that uses the physical AND identity could favor different guard settings or exploit the need to transmit the right alternatives for the **same** test.
