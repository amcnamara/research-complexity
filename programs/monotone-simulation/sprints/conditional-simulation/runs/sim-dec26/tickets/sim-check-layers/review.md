# Selected central layers of HALF-CLIQUE and K3

**Confirmed for the assigned statement.** I checked the [layer argument](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) of `sim-limit-padding` and its [result record](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-limit-padding.json) at `392ace1af4a608dcfb609b3a6eee47ef0a6e9af8`. All twelve pinned hashes matched. This verdict covers the finite positive transfer and the two eventual equivalences. It gives no verdict on the parent's other claims about hardness, covers, NOT budgets or probability.

**Decision for `obstruction`.** For either benchmark, one polynomial-size positive circuit per sufficiently large allowed length covering whole central layers at the chosen scale implies the universal statement, even if the layers are scattered. The reverse proof uses the chosen benchmark's own ordinary-size assumption. Whether the promised coverage follows from that assumption alone remains open.

## Exact finite statement

Count each gate of a nonuniform single-output DAG once. AND and OR are binary. NOT is unary and charged even on inputs. Wires, fan-out and constants are free. Depth is unrestricted. A positive circuit uses zero NOTs. Agreement is exact on every word of each specified weight. Use either target $`T_N`$.

* Native HALF-CLIQUE takes $`N=\binom v2`$ labelled edge bits and requires a clique of size $`k=\lceil v/2\rceil`$.
* K3 uses [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$, fixed admissible seeds, $`v=\lfloor\sqrt{N/8}\rfloor`$ and all ignored bits. Use sufficiently large $N$ for the stated construction.

Suppose one positive circuit of size $S$ agrees on $`d\ge1`$ distinct target weights in $`I_N=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]`$. Let $f$ be increasing on $`r\ge1`$ bits with an ordinary circuit of size $s$, where

```math
v\ge256,\qquad 64(4s+2r+4)\le v .
```

Fix an interval of $`h\le d`$ source weights starting at $`\ell`$, with $`1\le h`$ and $`0\le\ell\le r+1-h`$. Use the first $h$ good target weights in increasing order. The proof below gives a positive circuit of size at most $`S+r(r-1)\le S+2r^2`$, or at most $S$ if these weights are consecutive. The circuit may depend on the interval. An empty request is trivial. No assumption on the ordinary size of the target is needed here.

## An independent restriction

**One edge for each coordinate.** Number two constant wires, all $r$ input wires and then the $s$ gate outputs in topological order. Give each wire a part. Each vertex in a part names a value and may require values of earlier wires. Each constant has one vertex. Input wires have a vertex for each value. A NOT gate has a vertex for each output value requiring the opposite input. At a binary gate use three vertices.

| Gate | First choice | Second choice | Third choice |
|---|---|---|---|
| AND | Output zero if left is zero | Output zero if right is zero | Output one if both are one |
| OR | Output one if left is one | Output one if right is one | Output zero if both are zero |

Join vertices of different parts when each request concerning the other vertex's wire agrees with that vertex. Add a singleton anchor. The anchor forbids zero on the output wire. Its edge to the vertex with value one for input $i$ is present exactly when $`x_i=1`$. Every other anchor edge is present. These two rules are consistent even for an output that is itself an input. Direct constant outputs also work. The core has $`p=r+s+3`$ independent parts on $`U\le2r+3s+3`$ vertices.

A clique of size $p$ chooses exactly one vertex in each part. Read its input values as $y$. The anchor implies $`y\le x`$. In gate order the chosen requests force every value to equal its circuit evaluation on $y$, including on repeated wires. The output must be one. Conversely an accepting $`y\le x`$ supplies compatible choices by taking a sufficient input or both inputs as required in the table. Thus the clique condition is $`\exists y\le x,\ f(y)=1`$, which equals $`f(x)=1`$ by monotonicity. Each input, used or unused, labels one distinct edge. The graph size is a constraint on target order. No gate of the signed source is evaluated by the positive simulator.

**Native padding.** Add $`a=k-p`$ vertices forming a clique joined to the core. Keep the remaining $`v-a-U`$ vertices independent and let each connect arbitrarily to the new clique alone. All counts are nonnegative by the size hypothesis. Any clique meeting a remaining vertex has size at most $`a+1\lt k`$ since $`p\ge2`$. Every other clique of size $k$ must contain all $a$ new clique vertices and a transversal of the core. This argument includes odd orders.

Let $b$ be the number of fixed ones and $`F=a(v-a-U)`$ the number of adjustable edges. With all adjustable edges off, even including all data edges every present edge is inside $`a+U`$ vertices. With them on, every edge meeting the new clique is high. Hence

```math
b+r\le\binom{a+U}{2},\qquad
N-(b+F)\le\binom{v-a}{2}.
```

Since $`p\le U\le v/64`$ and $`v\le 2k\le v+1`$, both $`a+U`$ and $`v-a`$ are at most $`9v/16`$. For an integer $`1\le z\le 9v/16`$, also $`z-1\le9(v-1)/16`$. Therefore $`\binom z2\le(81/256)N\lt N/3`$. The case $`z=0`$ is immediate. This proves the two bounds needed for all permitted target weights.

```math
3(b+r)\le N,\qquad 2N\le3(b+F). \qquad (1)
```

**K3 padding.** Use the same embedded graph with its adjustable edges off. The [seed definition on page 6](https://arxiv.org/pdf/2612.00464v1#page=6) requires a nonempty image in the support, ruling out the zero input. Eventually the identity polynomial has admissible degree and distinct evaluations, so all ones is accepted. These endpoints propagate through majorities. Set the two non-graph children to opposite endpoints. The root now returns the graph bit. Write $`Q=\binom v2\le N/16`$ and $L$ for one child length. With the paper's prime $m$ and $`j=\lfloor\log_2(Q/m)\rfloor`$, equation (6) gives $`L=m(2^j-1)\le Q`$. Counting now in the full input, $`b+r\le L+Q\le N/8`$ and the ignored inputs alone supply $`F=N-2L-Q\ge13N/16`$. Thus (1) holds here as well. Every assignment to the $F$ free positions preserves the answer.

## Paying for gaps once

Write the chosen target weights as $`w_0\lt\cdots\lt w_{h-1}`$. At source weight $`\ell+i`$ the desired number of high free positions is

```math
t_i=w_i-b-(\ell+i),\qquad 0\le t_i\le F .
```

The bounds follow from (1) and $`0\le\ell+i\le r`$. The sequence is nondecreasing since each gap in the integer weights is at least one. For each free position $`j=0,\ldots,F-1`$ find the first $i$ with $`t_i\gt j`$. If there is none, wire zero. If $`i=0`$, wire one. Otherwise use the threshold $`[|x|\ge\ell+i]`$. At the requested weight $`\ell+i`$ exactly the first $`t_i`$ positions are high. The entire target word has weight $`w_i`$ and still represents $`f(x)`$. If the weights are consecutive, all $`t_i`$ coincide and constants suffice.

For arbitrary gaps, insert the input bits one at a time into a decreasing list. Each comparator produces the larger bit by OR and the smaller by AND. After passing $j$ old bits the carry is one exactly if the incoming bit and those $j$ bits were all one. Thus the new list is the threshold list for the enlarged prefix. The cost of the whole table is $`2\sum_{j=0}^{r-1}j=r(r-1)`$. This includes the zero-cost case $`r=1`$. Arbitrarily many free positions may read the same output. Substitute the wires into the single original circuit and retain its one output. The answers off the chosen layers never enter the correctness argument.

**Check against the pinned proof.** Its full local truth tables, demand singleton and anchor give the same accepting-witness equivalence. Its extras may connect to more parts, but avoid two added singletons. An extra then permits only $`1+(k-2)`$ vertices in its clique. For excess $`e=U-p`$ in that proof, the number of extras is $`u=v-k-e`$. Choosing one representative of each allowed part gives $`u(k-2)`$ distinct adjustable edges. With $`p,e,r\le v/64`$, each of $`k-p-1,u,k-2`$ is at least $`12v/25`$ and $`k+e\le13v/25`$. Consequently $`b+r\le (13v/25)^2/2+v/64\le N/3`$ and $`b+F\ge 3(12v/25)^2/2\ge2N/3`$, giving (1) with the parent's own $b$ and $F$. Its prefix table costs at most $`r(r+1)\le2r^2`$ gates. A shorter requested interval uses just a prefix of the selected list, also when $`d\gt r+1`$. I found no missing endpoint or additional gate charge.

## Equivalence at both scales

All logs are binary. Apply this separately to each target. The quantifiers require every sufficiently large allowed target length and every sufficiently large multiple of four on the universal side. Widths may fluctuate. A diverging width tends to infinity. A logarithmic width is at least $`\lfloor c\log l\rfloor`$ at length $l$ for one fixed $`c\gt0`$. The polynomial degree in each assertion is fixed independently of length and of the bit tested there.

**Target to universal.** Assume at each large allowed $N$ there is one positive answer of size at most $`N^B`$ on $`d(N)`$ good central layers. For every large multiple of four $M$, set $`v=512M`$ and take

```math
N(M)=
\begin{cases}
\binom{512M}{2} & \text{for native HALF-CLIQUE},\\[0pt]
8(512M)^2 & \text{for K3}.
\end{cases}
```

These are allowed lengths with the required graph order. For $`r=M`$ and $`s\le M`$, $`64(4s+2r+4)\le384M+256\le512M`$. Use the finite result at start $`M/2`$ with width $`\min(d(N(M)),M/4)`$. This same width works for every bit at that length. Since $`M\le N(M)\le2^{21}M^2`$, the cost $`N(M)^B+M(M-1)`$ fits one fixed power of $M$, for example with exponent $`2\max(B,1)+1`$ eventually. Both widths in the minimum diverge on the first scale. On the second scale each eventually dominates $`\lfloor c\log M\rfloor`$. This direction uses only the circuit on selected layers.

**Universal to target.** Now assume ordinary size at most $`N^A`$ eventually for this target. Suppose at every sufficiently large multiple of four $M$ a common width $`w(M)`$ works starting at $`M/2`$ for every increasing bit on $M$ inputs of ordinary size at most $M$, at positive cost at most $`M^C`$. Fix an integer $`t\ge\max(1,A)`$ and take $`M=4N^t`$ for each large allowed $N$. Extending the increasing target by ignored inputs keeps its ordinary size at most $M$. Obtain its positive answer at this $M$. Put $`L_0=\lceil N/3\rceil`$ and set exactly $`M/2-L_0`$ of the new inputs high, the rest low. This fits since $`M\ge4N`$. The resulting circuit agrees on consecutive target weights starting at $`L_0`$, of width

```math
\min\bigl(w(4N^t),\lfloor 2N/3\rfloor-L_0+1\bigr).
```

Again the truncation preserves either scale, and $`(4N^t)^C\le N^{tC+1}`$ eventually. This schedule includes every sufficiently large graph order, both parities, and every sufficiently large K3 length, including lengths between square steps. Neither proof takes a favorable subsequence of a merely infinitely-often hypothesis.

## Reproduction and scope

I froze the extreme-gap and endpoint test before disclosure. I had already seen the [ROOT consecutive-interval proof](https://github.com/amcnamara/research-complexity/blob/40ee8b94d0988157f75059c3344fc976b24ac424/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/middle.md) in this session. The padding with an independent set adjacent only to the added clique uses its idea. Here I checked both ends of the full middle third, used three choices per binary gate, and verified the positive substitution using insertion comparisons. The immutable review record contains the full prior exposure.

* [Records.lean](Records.lean) proves `closure` and `increasing` for the transversal relation of a numbered DAG with a valid topological order, input layout and evaluation law. It proves the gate-record width bound. The relation imposes record membership, both directions of the pair constraints and the anchor conditions.
* [Substitute.lean](Substitute.lean) proves `capacity` from the two extreme pair counts, `sortedCuts` for the charged insertion table, `compose` for wire substitution and `transfer` for both costs. The `Projection` interface requires the free-position labels, total weight identity and output equality for every filling. The [pinned gate model](https://github.com/amcnamara/research-complexity/blob/3d7a447baf23e513efaeadef4132cf9cdee1e655/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-intervals/Interval.lean) counts all gates and NOTs separately. The actual graph construction, its interpretation as a clique instance supplying that interface, K3 restriction and asymptotic schedules are hand proofs.
* I reproduced the pinned [layers.py](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.py) and [Layers.lean](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/Layers.lean) checks. The latter used Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Both Lean runs used 4.19.0, trust zero and warnings as errors. The displayed axiom checks used only `propext`, `Classical.choice` and `Quot.sound`.
* [replay.py](replay.py) tested 2,802 numbered circuits, including 2,658 with increasing outputs, 8,190 sorting inputs and 18,887 layer placements. It built 36 actual native edge strings at even and odd orders, checked both capacity extremes at all 65,281 orders from 256 through 65,536, and checked 12,288 forward and 48,411 reverse placements. The K3 child-length extremes are synthetic tests of the inequalities. Two negative controls distinguish the hypotheses. The upward closure of $`\neg x`$ accepts $`x=1`$, where the original bit rejects. Duplicating the first data bit sends the equal-weight words $`10`$ and $`01`$ to different weights.

Run the independent checks from the repository root.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers
sh "$dir/check-lean.sh"
python3 -B "$dir/replay.py"
```

**Attribution and priority.** [Karp's compatibility reduction](https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/papers/KarpOriginal.pdf#page=13) is a precursor. [Kardeş v1, 30 November 2026](https://arxiv.org/abs/2612.00464v1) supplies the family and the [Lemma 4.1 comparison](https://arxiv.org/pdf/2612.00464v1#page=8) allowing repeated labels. [Fathi v1, 23 December 2026, page 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks about logarithmic middle layers. Compare the [earlier precise universal test](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md). These preprints provide context and definitions. No external lower bound enters this verdict.

I checked the source versions, the indexed page and matching Zenodo PDF, program and semantic searches, offline citations and OpenAlex. The local academic snapshot covered arXiv changes through 25 December 2026, S2AG CS from 10 November and July Crossref links. Older vectors were stale. The recent arXiv and DOI records had incomplete citation coverage. Priority remains open.
