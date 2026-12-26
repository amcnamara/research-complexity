# A positive matching circuit up to logarithmic nullity

**Yes.** On the $`N=n^2`$ edge bits of a bipartite graph with $`n\ge 1`$ vertices per shore, let $`d(G)=|E(G)|-2n+c(G)`$ count graphic nullity, with isolates included in the component count. For every integer cap $`D\ge 0`$ there is one deterministic nonuniform Boolean DAG with binary AND and OR, constants, unrestricted depth and fan-out, and **zero NOTs** that

* accepts every graph with a perfect matching,
* rejects every graph without one for which $`d(G)\le D`$,
* has size $`O((3D+1)N^4\,16^{3D})`$.

In particular $`D=\lfloor\log_2 n\rfloor`$ costs $`O((1+\log n)n^{20})`$. The same construction with a change of local relation works for the predicate that every connected component has even order. Each predicate has its own single-output circuit. There is no input giving a forest, a rank, a list of special vertices or a source of random bits.

The idea is to fix a few parities **of a putative witness**. One parity can determine a single unknown bit among arbitrarily many known bits. At a degree-two vertex the other edge bit then follows. A small list of fixed sequences of parity checks suffices to reach every such path, however uneven the path lengths.

## Positive wires for possible values

Use an auxiliary Boolean variable for each potential edge $e$. Its domain has two permission wires, initially $`(1,x_e)`$ for values zero and one. A matching witness assigns exactly one incident one at each vertex. For the other predicate require odd incident parity instead. Such an assignment exists exactly when every component has even order. Summing degrees modulo two proves necessity. For sufficiency pair up each component's vertices, choose a path per pair and take the edges used an odd number of times.

A local check is either an exactly-one constraint or a parity constraint with a fixed right hand side. Use the following common circuit on any specified list of checks.

1. For each occurrence of an edge and each of its two values, compute whether that value has a completion in the check using permitted values at the other positions.
2. Intersect each permission wire with all these supports for that value. Update simultaneously for $2N$ rounds.
3. Require a nonempty domain on each edge and a permitted tuple in each check. The latter guard includes any check of arity zero.

Every satisfying assignment survives every round by using itself for support. The descending process stabilizes by $2N$ rounds since each strict round removes at least one of $2N$ bits. This is a fixed unrolling. No gate tests for stabilization.

For the gate count, represent a segment by two bits for attainable counts zero and one, dropping larger counts for exactly-one, or by two bits for attainable parities. Start with $`(1,0)`$ on the empty segment. To combine adjacent segments use OR over the pairs of states giving the requested result, taking AND within a pair. Counts only increase, so dropping counts above one is safe. The states of a single position are its permission wires. Share all prefix and suffix summaries of a check to obtain every omitted-position support, and the final guard, in linear size in its arity plus one. A parity check here uses only binary monotone gates on domains. It never evaluates XOR on input bits. With all vertex checks and $k$ more masks of at most $N$ positions each, the whole unrolling costs $`O((k+1)N^2)`$ gates.

## How many paths can remain?

First apply the circuit with vertex checks only. Call its final domains the base domains. If the guard fails, reject. Call an edge **free** when both its values remain possible. This description is only for the proof. Feed the two domain wires forward unchanged.

Let $H$ consist of the free edges. It is a subgraph of $G$ because a missing edge cannot gain permission one. Its nullity is at most $`d(G)`$ since edge deletion raises component count by at most one. No vertex has just one free incidence. The fixed values at its other incidences would determine the remaining value or forbid both, against support. At a vertex with exactly two free incidences, fixing either fixes the other in any further supported nonempty subdomains. For exactly-one their values must be opposite, and for odd parity their sum modulo two is determined by the already fixed incidences.

Partition the free edges by joining two when they meet at a vertex of degree two in $H$ and taking equivalence closure. If any edge of a class becomes fixed, all edges in that class are fixed at the next supported fixed point, provided the guard succeeds. The total number of classes is at most $`k=3D`$ when $`d(G)\le D`$.

Indeed, ignore isolates and consider one component with $v$ vertices, $h$ edges and nullity $`r=h-v+1`$. A cycle contributes one class at $`r=1`$. Otherwise each class is a chain with two ends at vertices of degree at least three, counting incidences even when the two ends coincide. To see this, the auxiliary graph with one vertex per edge and one link per degree-two meeting has maximum degree two. A cycle there would use up every incidence at its underlying vertices and be a whole cycle component of $H$. An isolated auxiliary vertex counts as a chain too. The sum of degrees at branching vertices is at most

```math
\sum_{\deg u\ge 3} 3(\deg u-2)=3(2h-2v)=6(r-1).
```

Each chain consumes two of these incidences. Thus at most $`3(r-1)`$ classes occur in this component. Summing proves the bound. Long paths, bridges between cyclic parts, isolated pairs and tree attachments need no guesses of names.

## Fixed masks that isolate the classes

Write $`L=\lceil\log_2 N\rceil`$. A table has an edge subset $`M_{i,j}`$ for each step $`1\le i\le k`$ and scale $`0\le j\le L`$. A schedule selects one subset per step with **nonincreasing** scale indices. There are $`\binom{k+L}{k}`$ schedules, including one empty choice for $`k=0`$.

For a fixed input start with the union of its free classes. At each step require the chosen mask to meet the remaining union in **exactly one edge**. Then remove that edge's whole class from the union. Once the union is empty, ignore the rest. There are at most $`2^N`$ relevant partitions, one per input that passes the base guard and is under the cap. A list of

```math
T=(N+1)4^k
```

tables suffices so that every such partition succeeds for some table and schedule.

To prove existence, include each position of $`M_{i,j}`$ independently with probability $`2^{-j}`$, independently across all cells. For a fixed partition with $`m\ge 1`$ edges remaining, inspect column $`j=\lceil\log_2 m\rceil`$ in the next fresh row. These indices never increase. Given all earlier inspections, the probability of one hit is $`mp(1-p)^{m-1}`$ for $`p=2^{-j}`$. This is one at $`m=1`$. Otherwise set $`q=mp\in(1/2,1]`$. Using $`\ln(1-p)\ge -p/(1-p)`$ and $`(m-1)p/(1-p)\le q`$ gives

```math
mp(1-p)^{m-1}\ge q\exp(-q)\ge \tfrac12\exp(-1/2)\gt 1/4.
```

After success at every required step, pad the schedule with zeros. Its probability of existence in one table is at least $`4^{-k}`$. Across independent tables the probability of missing any partition is at most $`2^N\exp(-T4^{-k})\lt 1`$. Fix a working list before the input. The adaptive inspections prove coverage only. The circuit contains every schedule and never has to know $m$.

## A single output

Share the base wires. For each table and schedule take the **OR** over all $`2^k`$ binary words. For a word, start with the base domains, retain all vertex checks and add the $k$ parity checks on the scheduled masks with that word as right hand sides. Use the preceding unrolling and its guard. Take the **AND** over all tables and schedules and the base guard.

* If there is a witness, every schedule has the word of its parities. The witness survives the corresponding branch. This holds even above the cap.
* On a graph under the cap passing the base guard, use a table and schedule that isolate the classes. Suppose some word passes. Consider its final supported domains, which are contained in the base domains. All edges outside the initial union are fixed. Inductively, in the next selected mask every edge except its one hit is already fixed. A parity check with those values allows at most one value for the hit. By support and nonemptiness it is fixed, hence so is its whole class by the vertex checks. This reasoning takes place in **one final system of domains**. It does not require different branches to agree on fixed values. At the end all domains are singletons. The vertex guards now give a genuine witness in $G$. Thus a no input fails every word of this schedule.

Including all copies and final reductions, the gate count is

```math
O\!\left((k+1)N^2 (N+1)4^k \binom{k+L}{k}2^k\right)
=O\!\left((k+1)N^4\,16^k\right),
```

since $`2^L\le 2N`$. Even storing all table memberships explicitly fits this bound. The list is nonuniform advice. There is no running-time claim about finding it.

## Scope

This improves the [fixed-width deletion bound](https://github.com/amcnamara/research-complexity/blob/380d9dd23831da0885f05810c0ef2e15ead7b0f2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md) for intervals **starting at zero**. The new size depends exponentially on the cap itself. It gives no uniform polynomial cost for logarithmically many consecutive ranks starting at an arbitrary large rank, or for a central interval of edge weights. It also covers at most $`n+D`$ edges for matching. On passing the base guard there are no isolated vertices of $G$, hence $`c(G)\le n`$ and $`d(G)\le |E(G)|-n`$. In the reverse direction, for $`n\ge 2`$ a cycle of length $2n$ has $2n$ edges and nullity one.

[Bessière, Katsirelos, Narodytska and Walsh, Theorem 2 and Corollary 4](https://arxiv.org/pdf/0905.3757#page=4) relate consistency checkers to monotone circuits and discuss the unrestricted matching obstruction. The [archived forest construction](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/optimal-shared-inversions-for-matching-by-forest-parity.md) uses positive parity messages after recovering a forest with charged signs. Here the role of the additional parity checks is to make local supports decisive on an unknown partition with few classes. The upper bound is a hand proof. It uses neither an external hardness premise nor any priority assumption.
