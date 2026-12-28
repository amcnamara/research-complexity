# Many prefixes survive every sparse clamp

Fix the [common-cut model](../l2-common-cut/evidence.md#fixed-decision-and-scope) at `9a8c4ba9d6068d3a6d93e9da072637ac276f52c0`, including both full closures, the singleton charge and $P=16v$. Drop the saving assumption for this test. All logs are binary except $`\ln`$. Fix $`h\ge4`$ and any constant $C\gt0$. For each sufficiently large order take $`1\le j\le C\log\log P`$.

**Adverse test.** There are deterministic complete separators of size below $`P^8`$ with the stipulated shallow first $j$ NOT inputs and

```math
k\le j+\log P-\min\{j,(h-3)\log\log P\}+O_h(1).
\qquad (1)
```

For every fixing touching at most $`v/8`$ vertices that permits some coherent positive, at least $`c_{C,h}2^j`$ distinct $j$-bit inputs to the first NOTs occur **on each sign separately**. Here $`c_{C,h}\gt0`$ is independent of the fixing and the size. In particular no choice of a sufficiently large fixed coefficient of $`\log\log P`$ gives the proposed sparse-clamp confinement from the depth and size conditions alone. The continuation below uses about $`\log P`$ or more NOTs in total. A putative additional constraint of a growing saving is a different question.

## One coarse count

For any fixed probability distribution on the ports put $x$ equal to its mass on enabled ports. For each $`u\in[0,1]`$ a positive depth $h$ formula can distinguish

```math
x\le u-\eta \quad\text{from}\quad x\ge u+\eta,\qquad
\eta=K_h/(\ln P)^{h-3}
```

with binary expansion size below $`P^5`$ for a sufficiently large constant $`K_h`$. This is a nonuniform worst-case sandwich. Compare [Limaye et al., v2, pp. 1–2](https://arxiv.org/pdf/1809.04092v2#page=1) for the monotone coin problem and its antecedents. Here are the details to account for all words, the fixed exponent and the depth.

Sample independently at every leaf, with equal probabilities choosing zero, one or a port from the given distribution. On a fixed word the success probability is $`p=(1+x)/3`$. Write $`p_0=(1+u)/3`$, $`\delta=1/(4h)`$. Combine disjoint independent copies throughout. Start with an AND of $`\lceil\delta\ln P/\ln(1/p_0)\rceil`$ samples, and call success the rare event. At each subsequent level through level $`h-3`$ define the new rare event as **none** of

```math
M=\left\lceil\frac{\delta\ln P}{-\ln(1-a)}\right\rceil
```

independent preceding events, where $a$ is their probability at $`p_0`$. At every level the new reference probability lies in $`[P^{-\delta}/3,P^{-\delta}]`$ for large $P$. All fan-ins so far are $`O_h(P^\delta\ln P)`$.

At the two test values $`p_0\pm\eta/3`$ the logs of the first event probabilities differ from the reference log on opposite sides by at least $`c_h\eta\ln P`$. For a subsequent step, if the current event probability is $y$, the absolute log discrepancy becomes

```math
 M\lvert\ln(1-y)-\ln(1-a)\rvert
 \ \ge\ M a\lvert y/a-1\rvert
 \ \ge\ c_h\ln P\min\{1,\lvert\ln(y/a)\rvert\}.
```

The sides reverse. Thus for sufficiently large $`K_h`$ the two final probabilities $`q_H\gt q_L`$ have ratio at least $64$, with $`q_H\ge P^{-\delta}/3`$. Indeed, up to the first discrepancy reaching one, we multiply the lower bound by $`c_h\ln P`$ at each step, and one further step after reaching one suffices. The same conclusions hold if one test point is outside the attainable range, using the formal Bernoulli probabilities there.

OR $`\lceil4\ln P/q_H\rceil`$ copies. At the high side the miss probability is at most $`P^{-4}`$. At the low side it is at least $`P^{-1/4}`$ by $`\ln(1-q_L)\ge-2q_L`$. AND $`P^2`$ such outputs, then OR $`P^2`$ independent copies. The errors are at most $`(P^{-2})^{P^2}`$ and $`P^2\exp(-P^{7/4})`$. Each is below $`2^{-P-1}`$. All levels have uniform polarity. If the high event corresponds to small $p$, complement the result. Pushing complements through all gates leaves only positive leaves and depth $h$. Monotonicity in $p$ gives the same bounds throughout the two tails. A union bound over the $`2^P`$ words fixes all sampled wires. The leaf count is at most $`P^{4+(h-3)\delta+o(1)}`$.

For a register of $b'$ bits put $`R=2^{b'}`$ and use the $`R-1`$ thresholds $`u=i/R`$, $`1\le i\lt R`$. Take

```math
b' \le b=\lfloor\log(1/(8\eta))\rfloor=(h-3)\log\log P+O_h(1).
```

The results are nested automatically since the ambiguity intervals are disjoint. The largest passing index $r$ (default zero) confines $x$ to $`[r/R-\eta,(r+1)/R+\eta]`$. Within $`1/(4R)`$ of a cell center the register reads that cell exactly.

Read this index in ordinary binary from high to low. Given the earlier bits $z$ of this register, the next bit is the threshold at the midpoint of the corresponding index interval. Physically OR over candidate earlier strings $y$, gating each candidate threshold by all earlier NOT outputs at positions where $`y_i=0`$. On an actual input the eligible strings have $`z\le y`$ coordinatewise, and include $z$. Midpoints increase in lexicographic order, so the answer is the threshold for $z$. Even after hardwiring an arbitrary earlier NOT-output prefix this function reduces to **one** threshold of depth $h$. Add one NOT per bit. All registers together have polynomial total frozen description size even counting the $`2^j`$ prefixes. The actual binary and unary gates cost $`P^{5+o(1)}`$ or less.

## Why no compatible sparse fixing suffices

Split the $j$ bits into consecutive registers of $b$ bits with a possibly shorter last one. Their number $`m=\lceil j/b\rceil`$ is bounded in terms of $C,h$. Partition vertices as equally as possible into $`2m`$ types. Let $`x_i`$ be the ordinary enabled fraction among all ports of type $i$. For register $l$ use the weighted mass

```math
y_l=\sum_{i=1}^{2m} A_{li}x_i,\qquad
 A_{li}=\frac{i^{l-1}}{\sum_{a=1}^{2m}a^{l-1}},\qquad 1\le l\le m.
```

Every $m$ columns are invertible by Vandermonde. The first register approximates the ordinary weight fraction up to an additional $`O_m(1/P)`$ perturbation from unequal type sizes.

After the fixing, at least $m$ types each retain at least half their vertices untouched for large $v$. On the positive side keep any one compatible coherent row and toggle the fifteen other ports at each untouched vertex arbitrarily. On the negative side choose one untouched vertex as a hole and set all its ports to zero. There are constant edge tables meeting the charge everywhere else and missing it at the hole, since the modified demands have even sum on a connected graph. Thus all other untouched ports are free on this side too. Fix all remaining choices consistently. On either side the selected $m$ types vary independently on grids of mesh $`O_m(1/P)`$ over intervals of length at least $1/3$.

In the continuous relaxation their image contains an axis-parallel cube of side $`c_m\gt0`$ inside $`[0,1]^m`$. Center at the image of the midpoints and bound the infinity norms of the inverses of the finitely many submatrices. In the middle half of this cube there are $`\Omega_m(R_l)`$ cell centers along each sufficiently fine register of length $`R_l`$. Keep any coarse coordinates at the cube center. For every combination round a preimage to the type grids. Each mass changes by $`O_m(1/P)`$, so the chosen fine registers read exactly those indices. Coarse registers lose at most a constant factor in the count. This proves the claimed lower bound for both signs, even when the two cubes have different centers. A single count would run out of resolution as $j$ grows. The overlapping counts avoid that failure.

## A legal continuation using the first register

The first $`b_1=\min(j,b)`$ bits put the integer weight in a known interval of at most $`O(P/2^{b_1})`$ integers, by the guarantee above. Compute equality flags for the register using the available two polarities. If desired, split these into full-prefix flags with every later register too, and recombine after selection. Use binary search on that interval with one shared NOT per level. Indeed OR the ANDs of the active-node flags with their ordinary weight thresholds, negate once, then split the flags by both polarities. Pad shorter intervals by dummy leaves. Exactly one flag remains live. This takes at most $`\log P-b_1+O(1)`$ more NOTs. All selection costs including binary expansion are $`P^{1+o(1)}`$ given the thresholds.

With weight $w$ known, the complement of port $i$ is the threshold at $w$ on all other ports. Gate by the exact weight flags and OR. Positive dynamic programming computes every required threshold with $`O(P^3)`$ binary gates, including the full weight thresholds. Finish with the two-polarity binary span separator of [the escape bounds](../l2-escape/bounds.md) at `79d997fc471f24135a695d148b0d44f9291dbf96`. Its enabled tuple columns carry the public charge and one cell per incidence. A coherent row sums to the charge unit. Bob supplies a functional killing all enabled columns and taking one on that unit. Binary elimination costs $`O(P^3)`$, computing both polarities gate by gate with no further NOTs. This proves (1) within the cap. Nonuniform choices were fixed before the input. There is no error or free counting primitive.

Thus even the availability of **some** legal continuation within the size cap does not give the suggested sparsity of prefix values. For $`j\le(h-3)\log\log P-O_h(1)`$ the total NOT cost here is just $`\log P+O_h(1)`$. No lower bound with an unbounded excess over that cost can hold throughout this range.
