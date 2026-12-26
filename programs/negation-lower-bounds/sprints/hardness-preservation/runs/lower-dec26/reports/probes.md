# A score reader can need nearly every labelled edge

**Candidate for [global](../../../../../OBLIGATIONS.md).** Fix a middle weight of native HALF-CLIQUE. Give a reader every relabelled score comparison in [GLOBAL's construction](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md), plus arbitrary information computed from a fixed set of labelled edges. Saving even one NOT from the constructed budget requires that this set miss only $`O(2^q+v)`$ edges, where $q$ is the original NOT count and $v$ the number of vertices. The set may depend on the weight. This is a necessary condition on a method of extracting the answer from a particular circuit. The original circuit is already a counterexample to a general lower bound at the constructed budget.

## Statement and quantifiers

Use binary AND and OR and unary NOT, charging each gate once, free constants, wires and fan-out, arbitrary nonuniform size, depth and sharing. Write

```math
N=\binom v2,\quad k=\lceil v/2\rceil,\quad w=v-k,\quad
h=\lfloor v/32\rfloor,\quad b=\lfloor N/64\rfloor.
```

Start with any exact circuit for the full graph predicate $F$ with $B$ binary gates and $q$ NOTs, $`K=2^q\le h^2`$. Use GLOBAL's parameter $`L=K`$. The resulting single exact circuit has $`q+1`$ NOTs, size $`O(N^2+K(B+q+1))`$, and rank $T$ given by the actual inputs to its NOTs in order, read as a binary integer. It is chosen **before** the reader. No small source is assumed to exist.

For any one $`t\in[\lceil N/3\rceil,\lfloor 2N/3\rfloor]`$ grant the reader the weight, all cuts $`[2T(\pi x)+F(x)\ge a]`$ for all vertex permutations and fixed integer thresholds, and any Boolean functions of $x$ restricted to a static set $P$ of edges. Grant these inputs free. Outside these data use only the charged gate basis. Put $`M=N-|P|`$.

For all sufficiently large $v$, and any $`1\le d\le K`$, the following implication holds on that layer alone.

```math
M\ge 2v+300(2d+1+h),\qquad
\#\mathrm{errors}\lt 2^b
\quad\Longrightarrow\quad
\#\mathrm{NOTs}\ge\lceil\log_2(d+1)\rceil . \qquad (1)
```

In particular take $`d=K`$ at $`K=O(N/\log N)`$. The hypothesis on $M$ then requires only a vanishing fraction of edges to be hidden. With these edges hidden, the $`q+1`$ bound is attained by decoding one column. Giving all $N$ edges suffices even without score wires, by the original circuit. With unrestricted size even a positive disjunction of clique tests suffices on all edges. The result does not establish the optimal number that can be omitted. It allows arbitrary processing of the same observed edges in isolation, but no free functions combining them with scores. A choice of raw edges depending on the input or the score is a different hypothesis.

## Finding two groups of hidden edges

Choose one edge outside $P$ as a switch, and set its two ends aside. At least $`M-2v`$ hidden edges remain on the other vertices. Choose disjoint sets of $2h$ rows and $h$ columns uniformly on those vertices. Each remaining hidden edge crosses the rectangle with probability

```math
\frac{4h^2}{(v-2)(v-3)}\ge\frac1{300}
```

eventually, since the limit is $`1/256`$. Some rectangle therefore contains at least $`2d+1+h`$ hidden edges. Sort its rows by decreasing hidden degree into the columns. Give the odd rows to a special set and the even rows to an ordinary set. Each has $h$ rows. The difference of their capacities is between zero and $h$ by the alternating sum, so one can reserve $d$ hidden special edges and $`d+1`$ hidden ordinary edges. The column set $W$ will be outside the core in both cases. This shared choice of columns allows concentration of the hidden edges on relatively few vertices.

## The same observed word throughout each chain

Complete the rows and the switch ends to a core of size $k$. Designate two further core vertices as reserved. All core vertices except the $h$ special ones and the two reserved ones are ordinary, numbering $`a=k-h-2`$. There is room since $`a\ge h+2`$ eventually. Put all core edges except the switch in the fixed graph. Outside vertices are independent. Reserved vertices have no outside neighbours.

* Join every special vertex to every outside vertex except those in $W$. At rank $`j\in\{0,\ldots,d\}`$ also insert the first $j$ of the $d$ hidden special edges.
* For ordinary vertices allow a common outside pool of $`w-h`$ vertices containing $W$. Require a common neighbour in the pool outside $W$, possible since $`w\gt 2h`$. For answer $`f\in\{0,1\}`$ include the switch exactly when $`f=1`$. Insert the first $`d+1-j-f`$ of the $`d+1`$ hidden ordinary edges.
* Among the remaining ordinary slots fix $b$ disjoint pairs. A tag of $b$ bits selects one edge per pair. Fill a further fixed number of other ordinary slots as below.

Every core vertex has degree at least $`k-1`$, since even a switch endpoint has a mandatory outside neighbour. Every outside vertex has degree at most $`k-2`$. Only the core can form a clique of size $k$, and it does exactly when $`f=1`$. On graphs with at most $k$ eligible vertices of degree at least $`k-1`$, GLOBAL's rank is

```math
T(x)=\min\left(K,\sum_i\max(0,\deg_x(i)-(v-1-h))\right).
```

Ordinary degrees cannot exceed the threshold. Special vertices start at the threshold, so only the $j$ inserted special edges count. Hence $`T(\pi x)=j`$ **for all permutations at once**.

To check capacity, let $`C=\binom k2-1+h(w-h)+a`$ count the mandatory edges and $`D=a(w-h-1)`$ the ordinary slots after mandatory edges. The switch and two varying lists together contribute exactly $`d+1`$ at every score. Use $`t-(C+d+1+b)`$ fixed filler edges. This many slots remain after reserving $`d+1`$ ordinary edges and $2b$ pair positions because

```math
C+d+1+b\ \le\ \binom k2+hw+a+b\ \le\ t\ \le\ C+D-b .
```

The first inequality uses $`d\le h^2`$. The two outer weight bounds $`\binom k2+hw+a+b`$ and $`C+D-b`$, divided by $N$, tend respectively to $`19/64`$ and $`45/64`$. Thus the middle third fits eventually. Even when the tags or fillers are visible, each tag yields a whole chain with **constant** observed edges. Distinct tags produce disjoint sets of words.

## Counting drops

Fewer than $`2^b`$ errors leave one tag with no errors. In increasing order of $`2j+f`$, all score cuts are nondecreasing, every other input to the reader is constant and the required answer has $d$ drops. As in the [prefix argument](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md#why-no-choice-of-permutations-removes-these-drops), the integer formed by successive NOT inputs is nondecreasing. When a prefix stays fixed the next input is monotone in the supplied wires. With unchanged full prefix the answer cannot decrease. Each drop needs a strict increase, proving (1).

For an input-independent mixture with at most $p$ NOTs per draw and a **common** observed set, pointwise error at most $`\epsilon\lt1/2`$ off fewer than $`2^b`$ exceptional words gives $`2^p-1\ge(1-2\epsilon)d`$. Fix one chain off the exceptions. Each required drop occurs with probability at least $`1-2\epsilon`$ by the union bound on its endpoints. Sum and use the deterministic drop cap. This weaker inequality gives no exact one-NOT conclusion at one-third error.

## Verification

[Probe.lean](Probe.lean) proves the alternating row capacities and counts and the weight accounting. [probes.py](probes.py) checks 99,873 orders for room, 138,444 sorted row profiles for balance, and 2,568 graphs for the fixed observed projection, eligibility, core edges and degree excess. The graph fixtures start with a free rectangle and two tag choices per layer. The averaging argument, full graph realization, asymptotics and randomized deduction are hand proofs. The construction and inversion argument are credited to the linked evidence. Independent review of this extension and priority remain open.

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/probes.py
(cd lean && `/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/Probe.lean)
```
