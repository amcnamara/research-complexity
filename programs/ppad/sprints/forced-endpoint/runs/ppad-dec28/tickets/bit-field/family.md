# Two local inputs per output suffice for a parity prefix and a matching suffix

Fix integers $`1\le k\le n`$. Use $n$ pairs of independent bits $`(x_i,y_i)`$. The family below has the [specified source and endpoint convention](../../../../../../CONTROL.md). Every assignment to the data gives a promised description. Its unique endpoint other than the source has first bit

```math
b=\left(\bigoplus_{i=1}^{k}(x_i\oplus y_i)\right)
    \prod_{i=k+1}^{n}(x_i\oplus y_i).
```

The product of no factors is one. We also give a version with three other endpoints and exponentially many crossings in **each** direction. For fixed parameters every printed bit, including the wiring, is a constant or a literal of one data bit. Conversely each positive data bit appears at a known table address. These properties let us compare the exact cost of literal sums on the same explicit descriptions.

## The rows and the two proposals

Take $`L=n+2`$ rows of four bits, written $`(t_j,u_j,v_j,a_j)`$. Put $`a_L`$ first in the encoding. Row zero is the fixed tuple $`(1,0,0,0)`$, outside the vertex. For the successor, form the following outputs **in parallel from the old rows**. All unlisted data outputs are zero.

```math
\begin{aligned}
t'_j &= t_{j-1} && (1\le j\le L),\\[0pt]
u'_i &= t_{i-1}\land x_i && (1\le i\le n),\\[0pt]
v'_{i+1} &= t_i\land(u_i\oplus y_i) && (1\le i\le n),\\[0pt]
a'_{i+2} &=
\begin{cases}
 a_{i+1}\oplus v_{i+1} & i\le k,\\[0pt]
 a_{i+1}\land v_{i+1} & i\gt k
\end{cases} &&(1\le i\le n).
\end{aligned}
```

The predecessor keeps row $j$ when $`t_{j+1}=1`$ and zeros that row otherwise, taking $`t_{L+1}=0`$. Each output thus needs at most two vertex coordinates. The parameters $`x_i,y_i`$ are printed through table entries. In particular a row of the load table with the preceding clock high gives $`x_i`$, and the difference table with clock high and load zero gives $`y_i`$. All other entries are fixed or copies or complements of the corresponding bit. Choose fixed lists of names even for a table that happens to become constant. The header and any unused fields are independent of the data.

## All mutual edges

Call the four-bit update at row $j$ the map $`F_j`$ on the preceding row. It copies the clock and sends the blank row to itself. Let $`w_0`$ be row zero and $`w_j=F_j(w_{j-1})`$. Write $`p_d`$ for $`w_1,\ldots,w_d`$ followed by blank rows.

For a proposed tail $X$ to have any outgoing edge it must equal $`P(S(X))`$. Its last row must be blank. At each earlier row $j$ the test reads

```math
X_j=
\begin{cases}
 F_j(X_{j-1}) & t_j(X)=1,\\[0pt]
 0^4 & t_j(X)=0.
\end{cases}
```

Indeed, the erasing bit in $`S(X)`$ is the original $`t_j(X)`$. A live row forces the previous row live. Thus the clocks are a prefix of ones of length $`d\lt L`$, every live row is forced inductively, and no data survives after that prefix. Conversely $`S(p_d)=p_{d+1}`$ and $`P(p_{d+1})=p_d`$ for all $`0\le d\lt L`$. This exhausts the mutual edges, since every one has a tail. The remaining vertices are isolated.

The prefix lengths distinguish the vertices. At $`p_0=0^{4L}`$ the predecessor is zero and the first successor is nonzero with predecessor zero. At $`p_L`$ the load at row $i$ is $`x_i`$, the difference one row later is $`x_i\oplus y_i`$, and the accumulator starts at $`a_2=0`$. Its successive XOR and AND updates give $b$. The colour stays blue until the final row becomes live.

## Stress test on the same data

Add two tag bits $`g,h`$ behind the colour. Both maps preserve both tags. Keep the preceding graph on $`g=h=0`$.

* For $`g=1`$ both maps flip just the colour. This gives $`2^{4L}`$ two-cycles, each with one crossing each way.
* For $`g=0,h=1`$ the successor sets all clocks to one and uses the original data updates. The predecessor sets the clocks to $`1^{L-1}0`$ and copies each data bit, including the last accumulator. Any mutual edge has exactly those tail clocks and equal data at both ends. Hence the recurrence forces the same completed data in both vertices, since all preceding clocks are live. These two vertices do form an edge. Its tail is an additional source, its head a sink, both of colour $b$. Every other vertex on this tag is isolated.

This gives three other endpoints for either colour. The blue-to-red and red-to-blue counts are $`2^{4L}+b`$ and $`2^{4L}`$. For $`b=1`$ there are **two** red sinks and one red source. The signed count and the parity of the red endpoint count are one, while the parity of the red sink count is zero.

For a mixed control, flip just the last accumulator in the predecessor on $`g=0,h=1`$. That bit is unused by every successor data output on this tag. The extra edge now starts at colour $`1-b`$ and ends at $b$, so its contribution to the signed count is $`2b-1`$. The total is $`3b-1`$, with no required decision. We impose no constraint from this control in any lower bound.

For all versions the number of vertices is exponential in row count, while the printed length $N$ is $`\Theta(n\log(n+1))`$ in the fixed-width encoding with wiring. The base uses $`m=4L`$ and $`K=2`$. The tagged versions use $`m=4L+2`$ and $`K=4`$. A successor data output may read $g$, its own bit and two preceding bits. A clock output or predecessor output may read both tags, its own bit and one adjacent clock. The literal property survives every selection. The two promised versions can also be printed with the same locality budget of four.

## Coverage and antecedents

[Clock.lean](Clock.lean) checks both directions of the mutual edge description (`mutual_iff`), distinct times (`distinct_times`) and the row conditions for the table choices (`layer`). It allows arbitrary off-path behaviour subject to the two row conditions. The assignment of layer parameters, the final accumulator formula, the tags, the encoding and coefficient bounds are hand arguments. From this directory run

```sh
~/.elan/bin/lean +leanprover/lean4:v4.19.0 -j 1 Clock.lean
python3 -B check.py
```

The Lean axiom reports are `propext`, `Classical.choice` and `Quot.sound` for the edge theorem, `propext` for the time count, and `propext` and `Quot.sound` for the table instance. [The finite check](check.py) compares the cell columns and wiring over all data for $`1\le k\le n\le3`$. Across 153 graphs and 160,579,584 vertex instances it evaluates both compositions on **all vertices** for all assignments through two pairs and five data words for each three-pair setting, on base, tagged and mixed graphs. It checks each proposed path edge, every cycle, both endpoint masks and the signed counts. It also checks finite face counts and the explicit coefficient lists on the data cube.

The [earlier transcript construction](https://github.com/amcnamara/research-complexity/blob/a7701169422a51517213ff8074bac2f3ae26b8c5/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits/replay.md) rechecks stored answers using a bit tree parameterized by a node name. Here the node name itself is the local map input, so inspecting arbitrary prefixes would exceed the two-coordinate budget. The clock and erasure argument verifies this extra constraint directly. [Liao, Sotiraki and Zampetakis, 8 December 2026, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact search convention and a fixed-locality search completeness result. We use only the convention. Neither that theorem nor a hardness assertion about agreement is a premise.
