# Independent derivation of the capped cut

Let $`N=2^n=LB`$ and $`R=9\ell`$ with $`2\le\ell`$ and $`R\le t\le B`$. The inputs form $L$ blocks of $B$ elements. Count every physical gate, including a constant, among the $S$ gates with at most two input pins. Give each of the $D$ output designations a separate terminal with one incoming arc. Neither the designated wires nor the two pins of a gate need be distinct. Paths include both endpoints. Write $`d=t-R+1`$. I use the hypothesis

```math
3N-S-4D-1\ge\frac{nN}{\ell-1}+\frac{3BR(K-1)}{d},\qquad K\ge1 .
```

I tested the contrapositive by following forced paths to the first place a choice is possible. This gives a cut directly, so no converse theorem about routing is required.

## One batch after excluding inputs

For the moment leave $M$ of the original inputs available, deleting only the other sources and their incident arcs. Assume

```math
3M-S-4D\ge 1+\frac{nN}{\ell-1} . \qquad (1)
```

The right side still uses the original $N$. I claim there is a nonempty batch of at most $R$ available inputs whose paths to the terminals are all met by fewer vertices than inputs. Any path from an available input in the original graph survives source deletion, since a different input cannot be internal to the path. I allow a terminal with no remaining incoming arc and leave deleted pins empty. This is a graph operation and adds no constant gates.

Keep just the arcs on paths from available inputs to terminals. If an available input has no such path, take it alone with the empty cut. Otherwise discard unused gates and count the remaining $`s\le S`$ gates. Retain all terminals, including isolated ones. Count parallel arcs with multiplicity. A fork is a vertex of outdegree at least two.

### Charge the forks

Represent each input by the first fork or terminal it reaches, following the unique outgoing arc until then. An input that is a fork represents itself. If two representatives coincide, the two inputs and that vertex suffice. Hence assume all representatives are distinct. Call a gate fork occupied when it represents an input.

Let $p$ be the number of occupied gate forks and $q$ the number of terminal representatives. Then exactly $`p+q`$ inputs have one outgoing arc. Let $u$ count unoccupied gate forks and $h$ other gates of outdegree one. Of the $`M-q`$ representatives that are forks, let $e$ have exactly two outgoing arcs. The others have at least three. Counting outgoing arcs by their tails and bounding by the number of incoming slots gives

```math
\begin{aligned}
s&=p+u+h,\\[0pt]
p+q+h+2u+2e+3(M-q-e)&\le 2s+D,\\[0pt]
e-(u+D)&\ge3M-s-2D-2q\ge3M-S-4D .
\end{aligned}
```

A gate serving as a representative contributes once in the representative term. The $p$ in the first group of outgoing arcs counts the corresponding raw inputs. Their arcs are distinct from the gate arcs. The estimates permit arbitrarily many consumers.

### Turn two choices into one edge

The free targets are the $u$ unoccupied gate forks and all $D$ terminals, even those representing an input. From each of the $e$ two-arc representatives, follow each outgoing arc to the next fork or terminal, through any number of vertices of outdegree one.

For any selected collection $A$ of these representatives, let $W$ be the set of free targets reached and $O$ the set of occupied gate forks reached. Put $`E=O\setminus A`$. Use the distinct raw inputs represented by $`A\cup E`$ and cut at $`W\cup E`$. Every path through a representative in $E$ is cut there. From a representative in $A$, a path reaches the cut or enters another member of $A$. Acyclicity makes the latter case terminate. Thus the input count is $`|A|+|E|`$ and the cut costs $`|W|+|E|`$. In particular, an occupied target already selected as a representative needs no second input or cut charge.

If one representative has no free target, use it by itself for $A$. This gives a deficient batch of at most three inputs. Otherwise make an undirected multigraph on the free targets. Each two-arc representative gives one labelled edge, with a loop if it reaches only one distinct free target. The endpoints of any selected edge family are precisely its set $W$. It remains to find at most $`3\ell`$ edges with more edges than endpoints. This suffices because $`|E|\le 2|A|`$, hence the batch costs at most $`3|A|\le9\ell`$ inputs.

### Find the small excess subgraph

Repeatedly remove vertices of degree zero or one with incident edges. A loop counts twice. The difference between edge count and vertex count cannot decrease. In the remaining graph let $m$ and $v$ count edges and vertices. By (1),

```math
0\lt v\lt m\le e\le M\le N,\qquad m-v\ge 1+\frac{nN}{\ell-1}.
```

Replace each edge by two opposite directed arcs, including two distinguishable arcs for a loop. Start with a uniform arc and take $`\ell-1`$ further steps. At each step choose uniformly from the outgoing arcs other than the reverse of the last arc. At a vertex of degree $a$ every outgoing arc has exactly $`a-1`$ allowed predecessors, each sending it fraction $`1/(a-1)`$ of its mass. Hence each step is uniform on the $`2m`$ arcs.

Write $`a_x`$ for the degree of vertex $x$. The probability of an intermediate vertex having degree at least three is

```math
\frac{\sum_{x:a_x\ge3}a_x}{2m}
\ge\frac{\sum_x(a_x-2)}{2m}=\frac{m-v}{m}.
```

Each such step requires at least one bit of conditional entropy. If $P$ is the random walk, including its arc labels, and $T$ is the number of possible walks, then

```math
\log_2 T\ge H(P)\ge\log_2(2m)+(\ell-1)\frac{m-v}{m}
\gt\log_2(2m)+n .
```

The strict comparison uses the unit in (1) and $`m\le N`$. Thus $`T\gt2mN\ge2v^2`$. Three distinct walks of length $`\ell`$ share one ordered endpoint pair.

Their union is connected. A tree allows only a simple path without immediate reversals. In a connected graph with exactly one cycle, removing its edges leaves trees rooted at the cycle vertices. A walk using cycle edges must take the unique approach and exit paths in those trees. On the cycle one can choose either direction, and the prescribed total length fixes the number of steps, including any complete turns. This includes a loop or a two-edge cycle. A walk avoiding the cycle edges, if possible, is strictly shorter than any walk using them between the same endpoints. Thus there can be at most two walks of one length in either case. The union must have more edges than vertices. It uses at most $`3\ell`$ distinct edges as required.

This is the stationary walk argument of [Babu and Radhakrishnan, Lemma 3.4 and its proof](https://arxiv.org/pdf/1011.1058#page=3), using just the mass at degree three and above. The three-walk step is closely related to [Hsieh, McKenzie, Mohanty and Paredes, Theorem 7.4 and Appendix A](https://sidhanthm.com/pdf/un-expanders.pdf#page=36). I included the argument to specify loop and multiplicity conventions and the finite slack.

## Enforce the cap and accumulate the deficit

After $`j\lt K`$ batches let $U$ be the selected inputs and $H$ the union of cuts. Maintain

```math
|U|\le Rj,\qquad |H|+j\le |U|,\qquad |U\cap Z|\le t
```

for each block $Z$, starting with empty sets. Forbid every previously selected input and every input of a block with at least $d$ selected. Denote their union by $F$. A block with $a$ selected inputs contributes $a$ forbidden inputs if $`a\lt d`$ and $B$ otherwise. In both cases this number times $d$ is at most $`aB`$, since $`1\le d\le B`$. Summation yields

```math
d|F|\le B|U|\le BR(K-1).
```

This single budget pays for the used inputs in partially filled blocks as well as the entire saturated blocks. With $`M=N-|F|`$, the hypothesis implies (1). Obtain a new batch and cut outside the excluded sources as above. A block receiving new inputs previously had at most $`d-1=t-R`$, so its load after the addition is at most $t$. The new inputs are disjoint from $U$. Cuts need not be disjoint. Taking the union adds at most the new cut size and therefore increases the deficit by at least one. Every old path remains covered. This also handles $`t=R`$, when any touched block becomes unavailable, and $`K=1`$, when the exclusion budget is zero.

At $`j=K`$ set $`I=U`$. The cut $H$ meets every path in the original circuit and has $`|H|\le|I|-K`$. Both sets were chosen from the graph alone.

## Image of each fixed complement

With one Boolean value per vertex, fix the inputs outside $I$ arbitrarily. Consider two evaluations giving different output vectors. A differing terminal has a differing predecessor. A differing gate has a differing predecessor since equal pin values force equal results, including for constants. Following differences backwards must terminate at a differing raw input in $I$. Every vertex on this path differs between evaluations. At least one is in $H$, including when the meeting is at the input or terminal itself. Consequently the pattern on $H$ determines the output vector on this restriction, giving at most $`2^{|H|}\le2^{|I|-K}`$ vectors. No new set $I$ is chosen for a different restriction.

The structural cut does not use the alphabet. The image statement uses the program's Boolean convention. If the model instead permits arbitrary word-valued wires and outputs, consider $`n=8`$, $`N=B=256`$, $`L=D=K=1`$, $`\ell=6`$ and $`t=R=54`$. A tree of $`S=255`$ binary concatenations returns all input bits in one word. The left side is $508$ and the right side $`2048/5`$. For any $I$, each fixing gives $`2^{|I|}`$ different words. This demonstrates exactly where the one-bit assumption is needed.

## Verification boundaries

[Lean](Packing.lean) proves `banned_cost` and `pack` for arbitrary finite block partitions and route families under the residual short-cut hypothesis. The same set of paths is used in every round. It proves `forkBudget` from the slot accounting and `residualBudget` after clearing denominators with $`w=\ell-1`$ and $`P=R(K-1)B`$. The declaration `imageBound` proves the output bound from a topological numbering, a cut and the local differing-predecessor property for evaluations with one fixed complement. Its paths include sources and terminals. Finally `cappedImage` combines these steps with `batch`, the stated one-batch graph premise, and quantifies over all complementary assignments after choosing the input set and cut. The arithmetic declarations use `propext` and `Quot.sound`. The others also use `Classical.choice`. The graph reduction, walk bound and their connection to the formal hypotheses are hand proofs.

[Finite checks](stress.py) test 38,844 four-block profiles and 954 connected labelled multigraphs on up to four vertices with at most five edges, including loops and parallel edges. Of these, 168 have at most one cycle and were checked for every length through twelve. For each of the other 786 the check uses the smallest power-of-two ambient size covering its edge count and the first length with the required strict walk growth inequality. A separate nested example puts two occupied representatives in sequence with the same free terminal. Charging both the second representative and the terminal as new cut vertices would erase the strict deficit. These tests are controls for local steps.

From the checkout root run

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-cap
python3 -B "$ticket/stress.py"
file="$PWD/$ticket/Packing.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$ticket/independent.md"
```
