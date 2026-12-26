# Keeping a smaller native graph inside the same interval

**Result for the partition question.** Under the [three-slot matching bound](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise), a signed K3 window of length $d$ and price $`n^B`$ loses $`\Omega_B(d/\log n)`$ occupied runs on a fixed restriction to a smaller HALF-CLIQUE interval, once $`d\ge C_B\log n`$ for a sufficiently large constant. The smaller graph has $`\Theta(n)`$ labelled edges and the interval has $`\Theta(d)`$ weights. Every graph in it is retained. Its occupied keys still require $`\Omega_B(d/\log n)`$ runs. The constants can also depend on the fixed matching bound. This is a restriction result. It supplies no signed circuit with few runs from small ordinary size.

The [original graph face](face.md) keeps all $Q$ coordinates, with loss given by (1) or [the sparse variant](sparse.md). Here we keep that same face and the **same ignored filling**, then restrict the graph coordinates further. This distinction matters for the stronger loss.

## A restriction of a native interval

Use the model and notation of [the first proof](face.md#fixed-model). Begin more generally with any signed circuit correct on all graphs of $v$ vertices at weights in $`I=[a,a+w-1]`$ in the middle third of $`Q=\binom v2`$. Its attained run count is $`M_I`$, and the price is at most $s$. Fix

```math
6\le u\le\lfloor v/128\rfloor,\quad
N=\binom u2,\quad b_u=\lceil u/2\rceil,\quad
J=[a',z']\subseteq[0,N],\quad w'=z'-a'+1\le w.
```

Require both labels on $J$. Let $`e'=\min(z',T_u)`$ be its last no weight, with $`T_u`$ the Turán endpoint as in (2). Use any bipartite host with $h$ vertices per shore, maximum degree three, and a perfect matching, where $`1\le h\le\lfloor v/384\rfloor`$. Remove edges belonging to no perfect matching. The matching predicate on the remaining $`h\le l\le3h`$ flags is $F$. Each retained flag is essential by keeping only a perfect matching containing its edge. Put

```math
A=\lfloor v/128\rfloor,\quad t=\lfloor v/(384h)\rfloor,\quad
g=\min\left(At,\left\lfloor\frac{w-w'+z'-e'}{l}\right\rfloor\right).
```

For every sufficiently large $v$ there is a fixed placement of all $N$ native variables, each on **one edge**, with all other edges fixed. On the resulting keys of $J$ the answer is $`\mathrm{HC}_u`$ and

```math
1+w_s(\mathrm{HC}_u\!\mid_J)\le M_J
\le M_I-g\,w_s(F). \qquad (7)
```

Use zero for the last charge when $`g=0`$. Feasibility of a nonempty exposure forces its width to be finite. All ranks and topological orders here are those for the corresponding attained subsequences. This part does not require hardness.

### Building two alternatives under one clique

Let $`b=\lceil v/2\rceil`$, $`K=\max(b_u,h+1)`$. Start with a common clique of $`b-K`$ vertices joined to all vertices on the two sides below. Put **no edges between sides**.

* On the first side put $u$ data vertices joined according to the native variables. Join a private clique of $`K-b_u`$ vertices completely to them.
* On the second side put $A$ independent selectors and $t$ panels with $l$ vertices each, one per retained host edge. Two panel vertices are adjacent precisely if they belong to the same panel and have distinct left and distinct right endpoints. Pick $g$ selector and panel pairs. For each chosen pair the $l$ edges from that selector to that panel are a separate set of free flags. Other selector to panel edges are absent. Join a private clique of $`K-h-1`$ vertices completely to all selectors and panels.

The pairs may share a selector or panel. An unordered flag edge determines its selector, panel and host edge uniquely. All free flags and data variables therefore occupy distinct coordinates. Let $G$ denote the native data graph. On the two sides together with the common clique the exact answer is

```math
\mathrm{HC}_u(G)\ \lor\ \bigvee_{i=1}^{g} F(x_i). \qquad (8)
```

A clique needs at least $K$ vertices outside the common part, all on one side. The first side supplies them exactly when there are at least $`b_u`$ mutually adjacent data vertices. A denser witness can omit private vertices. The second needs a selector and $h$ panel vertices since there is at most one selector and at most one vertex per left endpoint. The $h$ vertices then encode a perfect matching in one panel enabled by that selector. This includes $`h=1`$. Either witness extends to size $b$ using the indicated cliques.

This adapts the [star construction](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) and its [review](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md#finite-projection). The additional native side and the two private cliques allow the smaller graph and all of the independent tests to coexist.

### Staying inside the original interval

The number of vertices used is

```math
c=b-K+(K-b_u)+u+(K-h-1)+A+tl
\le b+u+A+tl\le b+3v/128.
```

Leave the outside vertices independent. Allow each to connect to any subset of a fixed $`b-2`$ core vertices. Their degrees preclude a clique of order $b$ through any outsider. This gives $`P_*=(v-c)(b-2)`$ individually adjustable edges, as in the [layer construction](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/layer-size.md#pack-many-copies-while-keeping-constant-weight-room). No weight-dependent wiring is necessary. If $C$ counts core ones with all data and flags low, then eventually

```math
C+N+gl\le\binom c2\le Q/3,\qquad
C+P_*\ge\binom{b-K}2+(v-c)(b-2)\ge2Q/3.
```

Indeed $`K\le v/128+1`$. Dividing by $Q$, the upper estimate has limit superior at most $`(1/2+3/128)^2\lt1/3`$. The lower estimate has limit inferior at least $`(1/2-1/128)^2+1/2-3/128\gt2/3`$.

Set exactly $`a-a'-C`$ adjustable edges high, possible by these inequalities. With flags zero the graph weights are $`a,\ldots,a+w'-1`$. At each no data graph varying all flags stays inside $I$ since

```math
e'-a'+gl\le w-1.
```

This explains the upper tail discount in $g$. For a product at **every** graph use $`gl\le w-w'`$ instead. The placement uses only pins and distinct wires. The ignored bits of an enclosing K3 face never change.

### Counting actual runs

Use the original rank from the **interval** $I$, without requiring any order agreement with weight. For every no graph in $J$, varying the flags computes the disjoint OR in (8). The rank is smallest there with all flags zero, and the positive cuts still cost at most $s$. Thus at this graph the rank at zero flags plus $`g\,w_s(F)`$ is at most $`M_I-1`$, by the width argument in [the proof of (1)](face.md#proof-at-the-original-gate-price). This supplies the upper clip for every retained no. Use lower clip zero. Every retained fall must still cross an original fall below this cap, proving (7). A positive cut of the new face still uses at most $s$ gates. There is no charge for missed transcripts or answers occurring only outside the old promise.

## The logarithmic scale and what survives

Use exactly the matching premise in [the panel proof](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#seed-premise). For some fixed positive integer $`c_0`$ and all sufficiently large $h$ take a degree-at-most-three bipartite host as above whose perfect matching predicate on $`3h`$ slots needs positive size greater than $`2^{\lfloor3h/c_0\rfloor}`$. This is the free-constant formulation. See [Artsemyeu, the matching seed bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L120-L156) and the prior translation cited by the panel proof. Charging two constants can be absorbed by increasing $`c_0`$. I checked the pinned declaration and use the size premise here without rebuilding its dependencies.

At $`s\le n^B`$ choose $`h=\lceil c_0(B+1)L/3\rceil`$ with $`L=\log_2 n`$. The floor in the exponent is at least $`BL`$ eventually. A circuit for the pruned predicate would work on the original slots by ignoring the others. Thus $`w_s(F)\ge1`$, since width zero would give a positive circuit for $F$. On the K3 lengths $`v=\lfloor\sqrt{n/8}\rfloor`$ the host fits and $`At=\Theta_B(n/L)`$. In (7) one can always charge at least

```math
G(w,w')=\min\left\{At,\left\lfloor\frac{w-w'}{3h}\right\rfloor\right\}. \qquad (9)
```

Take $`w=\min(\lfloor d/2\rfloor,\lfloor Q/4\rfloor)`$ consecutive middle-third weights on the original graph. Use either the two-branch bound (1) or the sparse bound (5), with corresponding charge $D$. Taking no seeds and $`D=0`$ also works. For the smaller graph take $`u=\lfloor v/128\rfloor`$, $`w'=\min(\lfloor w/2\rfloor,\lfloor N/4\rfloor)`$ consecutive middle-third weights. Both intervals are mixed eventually, since the minimum yes and maximum no weights as fractions tend to $`1/4`$ and one. At $`d\ge C_B L`$ we have $`w,w'=\Theta(d)`$, using $`d\le n`$ and $`N=\Theta(n)`$. In particular $`G(w,w')=\Omega_B(d/L)`$, taking $`C_B`$ large enough for the floors. We obtain the nested inequalities

```math
1+\Omega_B(d/L)\ \le\ M_J\ \le\ M_I-G(w,w')
\ \le\ M-D-G(w,w'). \qquad (10)
```

For the first inequality **repeat (7)** inside this $J$, with ambient vertex number $u$ and the same host size $h$. Now keep just six vertices and weight three. A triangle and a three-edge star give both answers. The new capacity is still $`\Theta_B(n/L)`$ since $`u=\Theta(\sqrt n)`$. The reserve $`w'-1`$ pays for $`\Omega_B(d/L)`$ groups of flags even without a tail discount, and the final nonempty subsequence has at least one run. This uses the original gate price throughout. In particular it does not estimate $`M_J`$ by converting a bound on $q$ in the wrong direction.

Equation (10) gives the scale asked for **after reducing the graph order**. It leaves open a loss of this order from $M$ to $`M_I`$ for the original unrestricted $Q$ coordinates. A lower bound on $`M_I`$ alone would be insufficient for that claim. The two estimates are compatible.

## Checks

[Native.lean](Native.lean) checks the arithmetic for the two clique sizes, outside degree, vertex count, internal padding and the additive charge for tiling the graph weights. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [native.py](native.py) checked 2,059 candidate subsets after removing the common clique, 89 minimal certificates and 740,352 assignments, including shared selectors and mixed panels. An initial stronger test requiring **all** cliques to yield minimal certificates failed. The retained test counts ten additional sufficient sets, each containing a smaller certificate. No unintended positive input results. It also checks 252,084 reserves. These are finite controls. The graph construction, asymptotics, matching transfer and rank application are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces
python3 -B "$dir/native.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Native.lean")
node graph/github_math.cjs "$dir/native.md"
```
