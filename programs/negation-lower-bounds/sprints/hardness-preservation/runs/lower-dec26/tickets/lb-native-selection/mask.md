# A single positive cut for every actual batch boundary

Use the [batched graphs (32)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes) with
```math
p\gt4,\qquad b=m^4,\qquad q=m^{p-4},\qquad M=bq,\qquad
V=2048M,\qquad N=\binom V2,\qquad R=\log_2 N .
```
Here $p$ is any fixed integer. Take all sufficiently large $m$, any of the specified simple subcubic bipartite hosts with $m$ essential matching flags, and the [permitted parameter choices of (37)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/lift.md#a-positive-cut-throughout-an-interval-of-the-array-sweep). Namely, each parity coordinate occurs on at most $`\lceil\sqrt M\rceil`$ rows, and at most $`\lceil M/2\rceil`$ selectors ask for either value of any one bit of the selector number. These choices exist by the union bound and complementary code pairs there. They do not change the experiment. Unused bucket addresses need no special default.

**Claim.** There is a polynomial size positive circuit returning, in unary, the number $J$ of high bits in the $`q(m+1)`$ programmed positions of the selected row. It works at once for every prescription, every array on the entire $`M^2`$-cube and every vertex labelling. The other array entries can take either value. The circuit may depend on the fixed construction. Its size bound is polynomial in $N$ with one fixed degree. Only binary AND and OR count, with free fan-out, constants and wires.

For source weights $a$ and $`a+d`$, $`d\ge0`$, this gives
```math
J(\text{initial yes})=qa+1,\qquad
J(\text{terminal no})=q(a+d+1). \qquad (1)
```
In particular the **same cut** $`B=[J\ge q(a+1)]`$ drops from one to zero at every reset of (33) on the actual laws, before and after any relabelling. One can instead take $`[J\ge qa+j]`$ for any $`2\le j\le q`$. No interior law is redefined. This strengthens [the fixed native layer test (36)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/relabel.md#consequence-for-the-actual-comparisons) on this family. It does not purport to separate the two signs by a positive test in the *forward* direction.

## First remove all data, without losing the prescription

Recall the [incidence rules](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/routing.md#the-full-cube-graph). The $M$ selector vertices are independent. Each of the $M$ demanding vertices lies in a part with its idle partner. The selector-to-demanding edges are precisely the data array. Write $W$ for the fixed number of nonisolated vertices, which include the fillers, the controls and all choice vertices. Let $`r_0=\lceil\log_2 M\rceil`$. On the original graph make the positive marks
```math
U_v=[\deg(v)\ge1],\qquad A_v=[\deg(v)\ge W-M-2].
```
Then $A$ selects **all nonisolates other than the selectors** for the whole data cube.

* A selector at row weight $t$ has degree $`W-2M-128r_0+t\le W-M-128r_0`$. A demanding vertex at column weight $s$ has degree $`W-M-2+s`$, including equality at an empty column.
* A control vertex misses at most $`256(1+8\lceil\sqrt M\rceil)`$ positions including its own part among the controls. Its field can cost at most $`\lceil M/2\rceil`$ additional neighbours in the selector case or at most $b$ in the other cases. The fields are disjoint and $`b=o(M)`$.
* The remaining main vertices miss $`o(M)`$ neighbours. The row choices and section choices together have size $`O(q(m+1)m^2)=o(M)`$. A bucket has at most $`b+1`$ options. An idle vertex misses its partner and at most eight bucket options. Each equality requirement costs at most $`128\lceil\log_2 M\rceil`$ missing control edges.

Make the first positive image $`x'_{uv}=x_{uv}A_u A_v`$. Write $C$ for the number of high pins outside the entire data array, constant across prescriptions as each switched parity class has 128 options. The vector $`(U,A,x')`$ has constant weight
```math
W+(W-M)+C-M(W-2M-128r_0).
```
Indeed the lost pins are exactly the incident high pins of all selectors. On any vector of fixed weight $w$, both rails for every entry are available positively. The negative is the threshold for $w$ other ones. Thus ordinary polynomial circuits on this report can be implemented positively at polynomial cost. The ordinary test only has to work on the specified report. This uses unary counting and two rails for every gate.

In the graph on the $`W-M`$ marked vertices, the demanding vertices are exactly those missing one **other** vertex. That vertex is their respective idle partner. An idle vertex misses at least two since every column has at least one bucket incidence. A filler misses none. A control misses at least 127. Every bucket unused option conflicts with at least the $`m+1`$ real flag choices for its bucket. An incident bucket option has a nonempty control requirement. Each real or dummy row option has its own large row part, and the section choices have their $q$-element independent part. All bounds here concern other vertices inside $A$.

We can now make a positive bit for whether an edge is **outside** the array, since this is an ordinary predicate of the first fixed-weight report. AND that bit with the original edge for every pair. The resulting graph $`x^0`$ is the original graph with only the data array zeroed, and has weight $C$. The joint report $`(U,A,x',x^0)`$ has fixed weight too. In particular the selector-to-control edges have been restored. It suffices to recognize the programmed positions by ordinary polynomial predicates of this second report. These two successive fixed-weight reports are why the argument tolerates even dense arrays.

## Recognizing exactly the positions used by the programme

We give the ordinary size argument because the prescription is hidden even after deleting the data. On the report we can substitute any specified data array. The following two consequences of [the earlier hidden-part proof (35)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/relabel.md#what-an-ordinary-circuit-can-infer-on-this-family) will be useful. Here a supported vertex means a member of some threshold clique of the particular substituted graph.

1. There is a polynomial family of independent sets containing every part, with fillers treated as singletons. Require nonnegative masses totalling $`V/2`$ on nonisolates and at most one on each such set. Each actual part must sum to one. For a specified vertex $v$ there is an ordinary polynomial bit $P_v$ given by the modulo-two predicate there. It holds on every supported vertex. For external vertices it excludes any incorrect requirement. For a control option it implies that its assignment extends to a consistent global assignment meeting all basis equations.
2. The rational constraints with the further zeros $`y_v=0`$ when $P_v$ fails contain the indicator of every threshold clique. We may also require $`y_u=1`$ for a single named vertex $u$. This is an ordinary polynomial feasibility bit. In a feasible solution a positive real row option forces its programmed bucket option, the corresponding demanding vertex and the corresponding data edge to be positive, positive and present, respectively.

For clarity, the control assertion in 1 follows by summing the marked options modulo two on each of the true control parts. They agree on overlaps by the connected-component equalities between the parts. If $v$ belongs to a control part then $P_v$ sets its bit to one and all other options of that part to zero, so the global assignment agrees with $v$. For 2, the real row option is incompatible with the unused choice in its bucket. All wrong addresses have zero mass, so the prescribed address has positive mass. This is incompatible with the idle vertex. The positive demanding mass now requires adjacency to the unique correctly prescribed selector, whose mass is one. Only these implications of (35) are needed, without any assertion about exactness of forced feasibility on general inputs.

Substitute the all-high array, calling this graph $G^+$. The unique selector passing $P_v$ is the prescribed one. In fact **every vertex passing its predicate on this graph is supported**.

* A compatible global control assignment works with any correct transversal outside the controls since all displayed bits are fixed by the basis. The all-zero control assignment is always one such assignment.
* A real row option passing its requirements has the correct bucket. Its flag belongs to a perfect matching by essentiality, with the enabling row compulsory in the selected section. Select that section and extend by this matching. A dummy can use another section because $`q\ge2`$. Every section can itself be selected.
* Any correct incident bucket option can be used in an unselected section with its address demanding. The unused option can be used there as well. Demand or idle at a given address is also possible by leaving its section unselected. The remaining vertices are the prescribed selector and fillers.

For each demanding vertex $v$ with idle partner $i_v$, let $`G^{-v}`$ have the column of $v$ low and the rest high. Mark this column if there is a vertex $u$ satisfying all three conditions.

* $`P_u`$ holds on $G^+$.
* $`u\ne v`$ and either $`u=i_v`$ or $u$ sees $`i_v`$ in $G^+$.
* The further rational constraints in 2 on $`G^{-v}`$ are infeasible with $`y_u=1`$.

If this column is programmed, take $u$ to be the real row option of the corresponding flag with its prescribed bucket. This includes the enabling flag. The option is supported on $G^+$ and sees $`i_v`$. Positive mass on it requires the now absent edge, proving the third condition.

If the column is unprogrammed, take any $u$ meeting the first two conditions and a clique through it on $G^+$. No chosen row option requires a bucket option pointing to this column. Replace any such incident options by their unused alternatives. They are nonadjacent to $`i_v`$, so none was $u$. Use $`i_v`$ instead of $v$ if necessary. The resulting clique still contains $u$ and survives on $`G^{-v}`$. Its indicator contradicts the third condition. This covers arbitrary defaults, even ones pointing to an unprogrammed column.

The mark thus identifies precisely the union of the $q$ injections. Together with the prescribed selector it picks exactly $`q(m+1)`$ distinct physical edges. The report and the ordinary size predicates have polynomial length and cost. Only polynomially many choices of $u,v$ enter the tests. Conjoin the resulting positive marks with the original edge bits, then count in unary. All $N$ graph inputs, including every control edge, have been accounted for. This proves (1).

The intermediate all-high and one-column substitutions are evaluations inside a circuit on a fixed report. No graph in the actual sequence of laws is replaced by one of those inputs.
