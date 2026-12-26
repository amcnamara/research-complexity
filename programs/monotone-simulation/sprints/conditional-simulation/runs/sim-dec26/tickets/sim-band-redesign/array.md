# Independent choices on a quadratic array

Use the [fixed signed K3 model](mass.md#one-source-and-many-possible-tests). Pin one pair of opposed branch inputs and fix all ignored bits. At the exposed graph of order $v$ the bit is existence of a clique of size $`B=\lceil v/2\rceil`$. No estimate of ordinary size for HALF-CLIQUE is needed in this placement.

Let $g$ be increasing on $m$ bits, with any ordinary circuit of size $t$ in the same gate basis. Set
```math
p=m+1\ge2,\quad b=p^3,\quad
r=\lfloor v/32\rfloor,\quad c=\lfloor v/(32b)\rfloor,\quad J=rc.
```
Suppose $`32b\le v`$ and $`4(2m+4t+2)\le v`$. Give each of $J$ cells in an $`r\times c`$ array a separate word of $b$ physical data bits. Thus $`Jb\ge v^2/4096=\Omega(n)`$. There is **one edge per physical bit**, fixed across all the program choices below.

A choice in a cell is an injection $`\pi`$ from its $p$ roles into the $b$ positions. Role zero is the enable, the rest are data. Partition the $b$ positions into $`p^2`$ buckets of size $p$. Call an injection good when no two chosen positions share a bucket. At least half of all injections are good. Two particular positions sampled without replacement collide with probability $`(p-1)/(p^3-1)`$, and multiplying by $`\binom p2`$ gives at most one half.

For every program $`\sigma=(\pi_1,\ldots,\pi_J)`$ of **independent good choices**, setting just the control edges yields on the whole array $X$ the bit

```math
F_\sigma(X)=
\bigvee_{i=1}^J
\big(X_{i,\pi_i(0)}\land
g(X_{i,\pi_i(1)},\ldots,X_{i,\pi_i(m)})\big). \qquad (7)
```

Unused positions may all be one. The **number** of high pins is independent of the program. This construction uses the row and bucket idea of [the native routing proof](https://github.com/amcnamara/research-complexity/blob/62a87587e96b1345cb5171e85f50133eaaa6bf69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/routing.md#routing-an-arbitrary-injection) and the [batch comparison](https://github.com/amcnamara/research-complexity/blob/62a87587e96b1345cb5171e85f50133eaaa6bf69/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes). Here different rows have independent programs and are all selectable in the same graph. Plain pins suffice because no equivalence in a graph game is required. We only need a constant fraction of injections. The comparison on other injections will use positivity of tests on the array without claiming that those injections have a program.

## Graph construction

Make one independent part of $r$ row vertices and one of $c$ section vertices. A cell is a row and section. Use a single ordinary gate description of $g$ with a two-option part per input and at most four records per gate. Each record describes consistent incident wire values, including constants. Require agreement on shared wires across records. A singleton requires the final value one. This enforces acceptance by induction in gate order. Constants and an output which is itself an input can be treated directly. Allow two extra vertices in the count.

In **each section** use the following additional independent parts. All cross edges are high unless restricted. The row-to-option edges marked as controls have their values set once per program.

* Each position has an idle and a demanding option. Its edge from row $a$ to the demanding option is the physical bit of the cell in row $a$ at this position.
* Each bucket has an unused option and one option per position in it. A position option forbids idle at that position. In each row allow exactly one position option of this bucket by **control** edges. For a used bucket this is the address prescribed by the injection, otherwise pick a fixed position. Unused is always allowed.
* Each role has a dormant option, a zero option and one high option per bucket. Section choice requires all roles dormant outside the selected section and forbids dormant inside it. For ordinary roles zero and high must agree with the corresponding gate input. For the enable forbid zero. Each high option forbids unused at its bucket. In each row allow exactly the prescribed bucket among these high options by **control** edges.

A transversal therefore chooses one cell and reads a subword of its assigned flags. Every selected high is witnessed by an actual high data edge at the specified position, including the enable. Thus (7) holds by monotonicity of $g$. Conversely, for an enabled accepting cell take the actual input values and their gate records. Request exactly the chosen buckets and positions for its high roles and use idle and unused elsewhere. Distinct buckets ensure compatibility. This gives a transversal.

For each cell the varying control pins include exactly $`p+p^2`$ high edges, one per role and bucket. All data edges are distinct from these and from the fixed compatibility edges. The core vertex count is at most

```math
r+c+2m+4t+2+c\big(2b+p^2(p+1)+p(p^2+2)\big)
\le r+c+2m+4t+2+6cb\le v/2.
```

With $a$ core parts, join a clique of $`B-a`$ vertices to the core, then isolate the rest. This fits because the core uses at most $`\lfloor v/2\rfloor`$ vertices. Any clique of size $B$ uses every core part and all joined vertices. This proves (7) with exactly the stated data and pin charges.

## Checks

[Array.lean](Array.lean) checks the collision arithmetic, vertex inequalities and the two directions of the bucket demand rule. Lean 4.19.0 at trust zero reports only subsets of `propext` and `Quot.sound`. [array.py](array.py) checked 13,656 good programs for individual cells at two small arities, 8,192 simultaneous data placements and 12,672 host counts. Omitting the row condition on bucket positions allowed 625 false positives in the finite control. The full graph argument and asymptotic comparison are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Array.lean")
python3 -B "$dir/array.py"
node graph/github_math.cjs "$dir/array.md"
```
