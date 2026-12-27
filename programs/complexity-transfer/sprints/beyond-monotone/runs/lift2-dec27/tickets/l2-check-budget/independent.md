# Independent budget checks

The [parent](https://github.com/amcnamara/research-complexity/blob/944e6796e851ff6e7956bae02ae1c7670a737e08/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/checks.md) gives three bounds on the log size of one-NOT separators. These are separate checks of the implications. I retain the parent's sparse matching and minor premises for the lower bounds. The regular graph calculation below also gives the needed expansion facts directly.

## Overlapping parity sets

I checked the [upper bound](https://github.com/amcnamara/research-complexity/blob/944e6796e851ff6e7956bae02ae1c7670a737e08/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md) by allowing the parity sets to overlap and dropping the count of unordered deletion sets. Keep the fixed exceptional edges and density reduction there. Write $D$ for the maximum induced excess on at most $b$ vertices, including the empty set. When $D$ is positive the remaining graph has excess at most $`2D|S|/b`$ on each such set $S$.

Take a fixed graph $F$ of initially free edges outside the exceptional set. Its support has size at most $b$ and it has at most $`2b`$ edges. Its maximum excess $j$ is at most $D$. If positive, there are at least $`bj/(2D)`$ distinct edges lowering $j$ by one. Indeed a smallest maximizing set lies inside every maximizer by supermodularity and has at least that many vertices by density. All its internal edges work. This reasoning remains true after any deletions.

Sample an ordered list of $D$ subsets of the remaining host edges. Include each edge independently in each subset with probability $`1/(2b)`$. At the current step require exactly one edge of the **still unprocessed** part of $F$ in the sampled set, and require that edge to lower the maximum excess. The previously processed edges can recur. Conditional on past success at current excess $`h\gt0`$, the probability of success is at least

```math
\frac{bh}{2D}\frac1{2b}\left(1-\frac1{2b}\right)^{2b-1}\ge\frac{h}{4eD}.
```

Here $`(1+1/(2b-1))^{2b-1}\le e`$. Stop imposing conditions at zero. The product is at least $`j!/(4eD)^j\ge(4e^2)^{-D}`$ since $`D^j/j!\le e^D`$. For $`j=0`$ the empty product is one. Thus $`\lceil(2v+1)(4e^2)^D\rceil`$ lists cover all edge sets by the union bound. Use a single empty list when $`D=0`$.

In each list guess one parity for each subset and one bit per exceptional edge. Filter possible values **in list order** using the two possible parities of the other edges in the current subset. On a list successful for the input, every guess retaining nonempty permissions fixes the designated edges successively, since earlier ones have at most one value. Any further reductions help. The remaining free edges form a subgraph of a pseudoforest. Each true global assignment supplies a guess surviving every step. Overlapping sets add only a polynomial factor to the monotone binary gate count. As in the parent, the circuit takes an OR of guesses within each list and an AND over lists, with a single negated guard. The successful list need never be identified by the circuit.

## Why the component choices fit

Start every vertex test from the same filtered domains for a single guess. For each connected component of the graph of two-valued edges, take a successful test at a vertex on its unique cycle if such a cycle exists. In that branch the pinned vertex has fixed all its incident bits. At the nonempty fixed point, each side of an edge supports exactly the same available bits as its other side. The two-valued edges in the component now form a forest. Order the vertices from roots outwards. At most one earlier edge needs a match and support supplies it. The remaining earlier edges already have a unique value.

The chosen branches for different components need not agree on their guesses of tuples away from the component. Each edge joining distinct components had only one possible value **before** any pin. Consequently the choices restricted to their own components glue. The goal is one address assignment on the input, with no requirement to satisfy any guessed parity after gluing.

[Budget.lean](Budget.lean) proves `forest` for an ordering with one possible earlier constraint per vertex, taking all surviving tuples as its domain. Use agreement on a common edge for the pair predicate and the true predicate for nonneighbors. `glue` proves the final combination including an actual global edge word, given the local choices and fixed crossing values. `orCut` proves the one-NOT reduction on a disjunction used below. `forest` prints `propext` and `Quot.sound`. The other two add `Classical.choice`. Establishing the premises for the graphs and circuits remains by hand.

## A direct sparse matching projection

I also checked both lower bounds without the earlier cubic triangle and ordered-switch gadgets. This simplification uses the **total** budget and full negative closure in the question. It does not assert two additions per row.

Take two copies of the degree-three-bounded matching graph on two shores of size $n$ from the [separation premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L77-L94). There are $`N=4n`$ vertices altogether. A deletion bit is one when the corresponding edge is absent. Let $f$ mean that one copy has an odd component after deletions. The disjunction on independent inputs means that the union admits a binary vertex coloring constant on all retained edges with total color sum one modulo two.

* Send each color to one input of a binary sum tree and all its edge tests. Use equality at a single vertex for two or three uses, and two joined ternary equalities for four uses. The matching premise forces a perfect matching of the original graph for large $n$, so there is no isolated vertex.
* On each tested edge use a single degree-two vertex. Allow $00$ and $11$, with both $01$ and $10$ wired to its deletion bit. At each sum vertex allow all four triples of even parity. Pin the final output to one.

The graph is simple and connected. Its order is at most $`2N+3N/2+N=18n`$, its degree at most three, and vertices plus edges at most $`45n`$. On a subdivision propagate equality at internal vertices. Require all unused coordinates zero. Away from the subdivision allow only the zero tuple. Every row has at most four tuples. A true coloring gives a coherent positive with at most $`3u`$ additions if the occupied order is $u$.

On a false input each retained component has even order. Select a subset of retained edges giving odd degree everywhere by assigning a spanning tree upwards. Give the two incidences at each edge test slope one for a selected edge and zero otherwise. Give the whole sum tree slope one, including its inputs and output. The total external slope at an equality group is even. For a four-way split use the common parity of the two pairs on the joining wire. All permitted tuples have zero weighted sum except the pin, where the sum is one. Relay the same slope along each path and put zero slopes elsewhere. Offset both entries to change this one pin charge to the host charge, using evenness of the difference. This gives a single negative witness.

Thus the same separator under this substitution computes the disjunction everywhere. Apply `orCut` with $g$ the NOT input and the continuation $F$ increasing in the cut bit, or simply fix one input copy to zero if no NOT occurs. The same monotone lower bound follows. For a supplied expander use $`\lceil3v/b\rceil`$ copies in one minor and average their occupied orders. For the constructed family the parent's geometric list still fits and $`3u\le54n`$ suffices. This independently prices the relay vertices and rules out hidden additions on unused scales.

## Independent check in the pairing model

This proves the random-host input and supplies cubic cores for all large even orders. Take $`d\in\{3,4\}`$ with $`dv`$ even. Pair the $`dv`$ distinguishable half-edges uniformly, $d$ per labeled vertex. Each simple graph has exactly $`(d!)^v`$ realizations.

**Conditioning.** Count as bad events specified loops and specified pairs of parallel edges. Their expected counts tend respectively to $`(d-1)/2`$ and $`(d-1)^2/4`$. The numbers of candidate events are $`v\binom d2`$ and $`2\binom v2\binom d2^2`$, with probabilities $`1/(dv-1)`$ and $`1/((dv-1)(dv-3))`$. Let $`\mu`$ be the sum of the two limits. For each fixed $k$, the sum over ordered distinct $k$-tuples of events of their joint probabilities tends to $`\mu^k`$. Indeed disjoint vertex choices give the product limits, since only boundedly many labels and pairs are excluded at each choice. Incompatible overlaps have probability zero. Every compatible union uses at least two half-edges at each involved vertex. In any connected component with overlapping distinct events at least one vertex uses more than two, since a connected degree-two multigraph containing a loop or double edge consists of just that one event. Thus an overlap with $h$ vertices requires at least $`h+1`$ pairs. Each of finitely many types contributes $`O(v^h v^{-h-1})`$. The odd Bonferroni truncations for no bad event therefore tend, for fixed truncation order, to the corresponding partial sums of $`e^{-\mu}`$. Choose a sufficiently large odd order to have a positive lower bound. All events below with failure probability tending to zero survive conditioning.

**Small sets.** For $`s\le v/4`$ and $`l=s+t`$ with $`t\ge1`$, a fixed set of size $s$ has at most $`(ds)^{2l}/(2^l l!)`$ ways to specify $l$ disjoint internal pairs. When feasible $`2l\le ds`$, so the probability of each specification is at most $`(2/(dv))^l`$. Summing over vertex sets gives at most

```math
(ev/s)^s(4es/v)^{s+t}\le [e(4e)^2]^s(s/v)^t
```

for $`t\le s`$ as forced by degree. Set $`t=\lfloor12s/\log_2(v/s)\rfloor+1`$. The bound is at most $`2^{-s}`$ since $`e(4e)^2\lt2^{11}`$, and tends to zero for each fixed $s$. Summing first over a fixed initial segment and then bounding its tail gives one simultaneous event. On this event the excess is at most $`12s/\log_2(v/s)`$ for all such sets. In particular for $`s\le2^{-48}v`$, the internal edge count is at most $`5s/4`$, so the boundary is at least $`s/2`$ even at degree three.

**Larger sets.** Write $`x=s/v`$ and $`2^{-48}\le x\le1/2`$. The expected number of sets with boundary $j$ is zero for infeasible parities and otherwise equals

```math
\binom vs\binom{ds}j\binom{d(v-s)}j j!\frac{(ds-j-1)!!\,(d(v-s)-j-1)!!}{(dv-1)!!}.
```

Choose the crossing ends, match them bijectively, and pair the remaining ends on each side. Write $`y=j/v`$, $`p=dx`$, $`q=d(1-x)`$, $`g(z)=z\ln z`$ with $`g(0)=0`$, and $`H(x)=-g(x)-g(1-x)`$. By the even pairing count $`(2m-1)!!=(2m)!/(2^m m!)`$ and Stirling's estimate, the natural log divided by $v$ equals

```math
H(x)+g(p)+g(q)-g(y)-\tfrac12\left(g(p-y)+g(q-y)+g(d)\right)+O(\log v/v).
```

The error is uniform, including at zero factorial arguments. At $`y=0`$ the main term is $`(1-d/2)H(x)`$, uniformly negative on this compact interval. By continuity it stays uniformly negative for all sufficiently small $`y\ge0`$. The polynomially many choices of $s,j$ do not offset this decay. Together with the small sets and conditioning, this gives fixed positive expansion with probability tending to one. The degree-four excess bound and expansion hold on one event independent of charge and budget.

## Finite adverse tests

[controls.py](controls.py) uses the Cartesian product of a triangle and a six-cycle. There are 18 vertices, four edges per star and six triangle layers. Fix every unused coordinate to zero. At active vertices impose parity on just the active edges. All inactive rows are singletons.

* Two separated triangle layers cost six additions over a row when coherent. Exactly 16 of 64 right sides are coherent. All 48 others have a negative witness, even when both triangles have odd demand, by using slopes only on one offending triangle. Unpinned support alone misses every inconsistency, since each parity pair projects onto both values. Pinning a tuple on a cycle forces its two adjacent bits and gives a consistent third edge precisely for even total demand.
* Two adjacent layers with their three joining edges form a prism. Exactly 32 of 64 right sides are coherent. Coherent words cost 18 additions. All 32 inconsistent right sides are legal negatives even at budget six, and pass the six-multiple-row guard. A single pin fixes three bits, but the remaining internal degrees are at least two. Every residual parity relation still projects onto both values on each remaining edge. Thus testing every vertex separately without the preliminary restrictions fails. The three nested parity masks on the joining edges recover each joining bit successively, even with arbitrary fixed contributions. The remaining two cycles give exactly the original coherent patterns over all guesses.
* For each of these fixtures the script checks 20,736 enabled-port identities across every inconsistent pattern and each possible singleton charge using actual table offsets. It also compares odd cuts and odd factors on all 512 deletion patterns of the complete bipartite graph with three vertices per side. Half have an odd component. Of the remaining half, nine have no perfect matching. This tests the direction from perfect matchings to even components and illustrates why the converse is unnecessary.

Run from the repository root with Python 3.12 or newer and the sibling mathlib build. I used Python 3.14.0 and Lean 4.19.0.

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-budget
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Budget.lean"
)
```
