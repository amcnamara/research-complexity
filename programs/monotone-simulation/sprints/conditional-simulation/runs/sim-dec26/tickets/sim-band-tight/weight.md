# Full-width placements can retain every key

**BAND · sim-band-tight · [partition](../../../../../../OBLIGATIONS.md)**

Take the signed-window premise of [the parent, (11)–(15)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/tiling.md). There is **no universal strict loss**, even if every NOT has to affect the output when replaced by a constant or bypassed. In fact all aligned full blocks can occupy every key of the **same** source, and every inter-block join can contribute a drop.

## Inputs and promise

Use [Kardeş v1, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$ and the [fixed choices](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.md#fixed-model). At large length $n$ the increasing output is the majority of two increasing endpoint-preserving branches and HALF-CLIQUE on $`v=\lfloor\sqrt{n/8}\rfloor`$ vertices. There are $`Q=\binom v2`$ graph bits. All active bits together number at most $`3Q\le3n/16`$. At $u$ vertices let $`N=\binom u2`$, $`b_u=\lceil u/2\rceil`$. A graph is positive if it has a clique of size $`b_u`$. Its mixed weights are exactly

```math
[W_u,T_u],\qquad W_u=\binom{b_u}2,\qquad
T_u=\max\{|G|:\mathrm{HC}_u(G)=0\}.
```

Adding to a minimum yes graph and deleting from a maximum no graph give both answers at **every** such weight. Write $`R_u=T_u-W_u+1`$ when nonempty. The parent gives $`T_u=N-O(u)`$ from the balanced multipartite extremum. Thus $`R_u=\Theta(N)`$.

Suppose a nonuniform signed circuit of size $S$ agrees with K3 at all words of total weights $`[P,P+d-1]`$ in the middle third. We only require exactness there. Eventual ordinary size $`n^A`$ at a fixed exponent $A$ suffices by taking $`S\le n^A`$. A supplied polynomial-size signed window is enough for the argument. Binary AND and OR and unary NOT cost one each including input negations. Constants, wires and fan-out are free. Allow arbitrary depth and sharing. All logs are binary.

A key is the input word of the NOTs in a fixed topological order followed by the answer bit. Take lexicographically sorted distinct keys attained on the promise. Count one plus adjacent answer falls from one to zero. Keep all gates and the order when restricting. Use $M$ for this count on the source, and $K$ after concatenating block lists in increasing order of their native weights. Each constant tail, if present, contributes its bit once.

## The zero-slack constraint

An aligned full block comprises all graphs of $d$ consecutive mixed weights beginning at $a$. Plug a graph $G$ into the source via any map that keeps the answer, lands inside the source promise and strictly increases total weight under each single-edge addition within the block. In particular this covers every choice of one wire per edge with constant other bits. It also covers retaining the edge wires while adding increasing padding.

For any $G$ in the block there is a chain through it meeting every block weight, by deleting and adding edges. The $d$ images are strictly increasing in weight in an interval of $d$ integers. There is only one possibility,

```math
|\phi(G)|=P+|G|-a. \qquad (1)
```

More generally if the chain has length $x$ and $`x\le d`$, its zero-based member $i$ lands between $`P+i`$ and $`P+i+d-x`$. Count the earlier and later distinct weights. Thus exact alignment is forced at zero slack even if the placement is chosen **after** the whole circuit has been seen.

## A circuit with the complete list

Choose any fixed integer $`k\ge1`$. Group the promised layers into cells of $k$ consecutive weights, except possibly a shorter last cell. Write

```math
m=\lceil d/k\rceil,\qquad p=\lceil\log m\rceil,\qquad
r(x)=\lfloor(|x|-P)/k\rfloor
\quad\text{on the promise}.
```

Construct positive even cuts $`[r\ge i]`$ by total weight thresholds, and odd cuts $`[2r+f\ge2i+1]`$ by the K3 answer $f$ clipped to cell $i$, zero below and one above. This construction uses the signed source as input to a **redesign**. The saturation statement concerns all actual keys of the resulting single signed DAG.

For the price, the clipping argument of [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) applies even with a promise. For a cell $`[c,e]`$, clip the signed answer with the two thresholds to get an increasing total function $H$. In a two-rail simulation of $H$ replace every complemented input $`\neg x_j`$ by

```math
H\!\mid_{x_j=0}\ \lor\ [|x_{-j}|\ge e].
```

This lies between the zero and one restrictions, so all true literals stay true on a yes, and all false literals stay false on a no. The substituted circuit is positive in those literal wires. The replacement is clipped on $`[c,e-1]`$ with that input fixed low, or a threshold for a singleton. Repeat with the restricted signed source. Keep the original total length as the size bound on the number of available inputs, and use constant thresholds out of range. Each level has branching at most $n$ with the replacement shared among occurrences. A node costs $`O(S+n^2+1)`$ for the signed evaluation in both polarities and counting thresholds. Thus the whole bank and readout below cost

```math
O\big(m n^k(S+n^2+1)+n^2+m\big). \qquad (2)
```

For each fixed $k$ this is a single polynomial when $S$ is polynomial. No estimate uniform in growing $k$ is claimed. Alternatively use any supplied positive circuits on the cells, adding two clipping gates per cell and one common threshold bank.

### Reading the rank with essential negations

Pad on the right to $`2^p`$ leaves. Start the root flag at one. At each internal level take every parent flag AND its own split threshold for $r$, giving the right child. OR all right flags on that level and apply **one NOT** to that OR. The left child of each parent is the parent flag AND this shared complement. At the leaves OR the active flags AND their own odd tests, with padded tests low. Out-of-range splits are zero. This uses $`O(m)`$ extra gates including $p$ NOTs. Inductively one flag is active, its interval contains $r$, and the inputs of the NOTs give exactly the $p$ bits of $r$ in high-to-low order. The active odd cut gives $f$. This is the [pair decoder](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md#exact-price-given-the-ordered-comparisons) with full binary padding. See also [the reviewed rank readout](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#recovering-the-prescribed-transcript).

Whenever all ranks occur with both labels, every NOT is individually necessary **in this wiring**, even on each such block. Number the bits from the low bit zero. Forcing the output of NOT $j$ low, or bypassing it by its input, kills the only path on a yes at rank zero. Forcing it high on a no at rank $`2^j\lt m`$ activates the false left alternative spanning $`0,\ldots,2^j-1`$. Its rightmost path stays on because every split down that path is passed. Its final odd test is true since that leaf is strictly below the real rank. This gives a wrong answer even if some other flags also remain high. For $`m=1`$ there is no NOT to test. These are gate fault tests, with no claim of minimal size under redesign.

### Exact count

Whenever there is a full block placement, (1) and mixedness give every rank with both labels already on that block. The source has no other keys. **Simultaneously on every such placement** its entire attained key list is

```math
(0,0),(0,1),(1,0),(1,1),\ldots,(m-1,0),(m-1,1). \qquad (3)
```

Here the first entries denote fixed-length binary words. Thus $`M=m`$, using the least possible number $`\lceil\log M\rceil`$ of NOTs for that many occupied runs since $q$ NOTs allow at most $`2^q`$ runs. Each full block starts in zero and ends in one. Every join between them is an actual fall. For $J$ such blocks alone, even with a lower zero tail and upper one tail, $`K=Jm`$ exactly. This is equality for the specified ordered lists and for the decoder restricted to their suffix indicators by the [chain argument](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md#exact-price-given-the-ordered-comparisons).

For a redundant control, add NOTs at any subset of the $`d-m`$ remaining within-cell weight boundaries, after the rank bits. Feed each threshold AND its complement to the final OR. Within each old cell the extra address increases lexicographically at every selected boundary. Each piece still has both answers. Each extra NOT adds exactly one run on every full block and on the promise, up to $d$ runs. This generalizes the earlier [dummy-gate example](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/glue.md#exact-price-given-the-ordered-comparisons) to these fixed targets. The proof of (3) used none of those gates.

## Original and nested placements

**All $Q$ edges.** For a mixed block beginning at $a$ with $`d\le R_v`$, fix opposite branch outputs. If their fixed inputs have $h$ ones take $`P-a-h`$ ignored ones. This is nonnegative since $`a+h\le3Q\le P`$, and at most the ignored capacity. Every such filling works, as does any pair of opposite branch pins. Different block starts require different outside weights. No simultaneous equality of the fillings is needed.

**A smaller graph.** Fix one outer interval $I$ of $d$ middle-third weights of the $Q$-edge graph beginning at $b$, with one fixed K3 filling as above. Require $`6\le u\le\lfloor v/128\rfloor`$ and $`d\le R_u`$. There is a simple version of [the nested placement (7)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#staying-inside-the-original-interval). Use $u$ free vertices and a clique of $`b_v-b_u`$ vertices joined to them. The core has $`c=u+b_v-b_u`$ vertices. Make outsiders independent with at most $`b_v-2`$ incident edges each to the core. No outsider can enter a clique of size $`b_v`$, so the answer is precisely $`\mathrm{HC}_u`$. Write $C$ for the fixed core ones. Eventually

```math
C+N=\binom c2\le Q/3,\qquad
C+(v-c)(b_v-2)\ge 2Q/3.
```

Indeed $`c\le b_v+v/128`$ and $`C\ge\binom{b_v-b_u}2`$, with $`b_u\le v/256+1`$. For an inner block starting at $a$ set $`b-a-C`$ exterior edges high among the allowed positions. The inequalities ensure room. Now (1) holds at each step of the placement. Every full inner block retains both the outer list and the original list. The parent's larger layout with fixed panels and all flags low works too. No matching hardness premise is used.

If an outer interval of width $w$ is already shorter than $d$, a full inner block of width $w$ retains **the outer list** by alignment to the outer graph weights. Its run count is the number of source cells met by the outer interval. A claim of equality with the entire source would require meeting all cells. For $`d\gt R_v`$ or $`d\gt R_u`$ there is no full mixed block of that width at the corresponding length.

### Retiling and the degree

For the preceding layouts every shorter mixed block of width $x$ with constant pins still lands on $x$ consecutive source layers. The same argument works for any placement strictly increasing in total weight along chains whose total weight depends only on the native weight. Each cell met supplies both labels. Each block costs at least $`\lceil x/k\rceil`$ runs, including the option to replace a singleton by its answers. Every boundary between mixed blocks falls. Thus if $R$ denotes the relevant mixed length,

```math
K\ \ge\ \lceil R/k\rceil,\qquad
K=\lceil R/k\rceil\quad\text{achievable when }k\mid d. \qquad (4)
```

For equality take full blocks and put the last remainder at the start of the source window. These placements fit with the same formulas. At zero remainder omit that block. The constant tails add no falls. This is an exact obstruction for retiling **these lists**. The lower bound for shorter blocks assumes the indicated dependence of total weight on weight. The full-block assertion needs only the strictly increasing property.

For the [supervisor's single-read candidate (1)](https://github.com/amcnamara/research-complexity/blob/391e003041076de22bac42a6783f68590b2a9cbd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/singleton-read.md#statement), keep the branch pins and all data wires fixed. In the direct placement use a fixed order of the ignored bits and take the required prefix. In the nested placement hold the outer ignored bits fixed and take a prefix in one fixed order of permitted exterior edges. With the parent panels all flag edges remain low. The only varying pins in either tiling form **one** list, so the cited estimate applies with the actual $K$. At $`N=\Theta(n)`$, $`K\le N`$, assembled size is $`O(s\log n+n\log^2 n)`$ with $`\lceil\log K\rceil`$ NOTs, where $s$ is the size in (2) and the new source has $`p=O(\log n)`$ NOTs. For the direct graph take $`N=Q`$. Arbitrarily changing layouts are covered by (3), with no assertion of that shared gate price.

For all sufficiently large vertex counts one may take $`n=8v^2`$ for the direct graph and $`n=8(128u)^2`$ for the constant-fraction smaller graph, assuming the signed source on those lengths. If $`N=o(n)`$ retain the ambient price in (2) and the length terms in the cited estimate. A polynomial in $n$ guarantees a fixed native degree by this argument when $`N\ge n^\delta`$ for fixed $`\delta\gt0`$. No transfer across arbitrary sparse length sets is implied.

The conclusion also holds verbatim for growing cells **if** positive circuits of one polynomial size bound on all those cells are supplied. That assumption is substantial. The construction for fixed $k$ only shows $`M=\Theta(d)`$ as $d$ grows. The distinction matters when asking about a growing saving.

## Checks

[Weight.lean](Weight.lean) verifies chain displacement, exact alignment and the count across joins. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [weight.py](weight.py) checked 27,125 chains, 17,030 decoder rows and 2,355 faults, plus all 2,130,944 labelled graphs on five through seven vertices. These give 390 full blocks, 104 tiling checks and 42,390 shorter placements. The tests concern discrete implications. The circuit construction, growth bounds and graph embeddings are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight
python3 -B "$dir/weight.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Weight.lean")
node graph/github_math.cjs "$dir/weight.md"
```
