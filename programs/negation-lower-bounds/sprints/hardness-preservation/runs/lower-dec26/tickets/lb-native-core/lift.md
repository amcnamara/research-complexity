# A weight-preserving restriction to minimum degree two

**Claim.** Let $G$ be any simple bipartite host with $h$ vertices on each shore and $`m\ge h\ge1`$ edges. There is no degree bound on $G$. An input selects a spanning subgraph by one independent bit per edge. Put
```math
H=60m+3h,\qquad M=3H,\qquad W=7H/3 . \qquad (1)
```
One simple **cubic** bipartite host $B$ of side $H$ and $M$ edges has the following property. It is fixed before the starting weight, gap or circuit. For every $`0\le a\le m`$ there is a positive coordinate projection from words on $G$ to words on $B$, using each source flag **once** and otherwise constants. On the entire source cube it preserves perfect matching and sends weight $w$ to
```math
W+w-a . \qquad (2)
```
Every selected graph in the image has minimum degree two on both shores. It stays connected after deleting any one vertex, and every cut has at least $`1/2244`$ times the smaller number of vertices in crossing edges. All flags of the full host are essential.

More strongly, for any $`0\le D\le m`$ a single positive circuit accepting the matching yes words at $W$ and rejecting the no words at $`W+D`$ on graphs with these properties gives one at **the same gate price** for all weights $`a,\ldots,\min(a+D,m)`$ on $G$. The target circuit has no obligations on any other inputs. Take binary AND and OR, arbitrary depth, sharing and redesign, free constants and wires. The separation is simultaneous on the two indicated sets. This holds also for $`D=0`$.

## Two kinds of attachment

Use $m$ labels. At each label $i$ put two disjoint alternating cycles $`A_i,B_i`$ of length 58 each, with 29 rows and 29 columns. The extra edges to be **present** at these cycles may leave a row of $`A_i`$ or enter a column of $`B_i`$. Rows and columns are the left and right shores. No extra present edge may touch a column of $`A_i`$ or a row of $`B_i`$. Thus in every perfect matching all 29 columns of $`A_i`$ use all 29 of its rows. The opposite statement holds at $`B_i`$. No extra edge incident to a cycle can be used. The cycles themselves can always be matched.

At each vertex of $G$ of host degree $r$ put a path with $`r+2`$ ports on the original shore alternating with $`r+1`$ links on the opposite shore. Both endpoints are ports. Keep the entire path. Use its $r$ **interior** ports, once each, to place the old incident edges. Join the two corresponding ports for each old edge and give only this edge the old bit.

Each end port gets a present attachment to a cycle. So does **every link**. An attachment from a path row ends at a cycle $B$ column. A path column receives an attachment from a cycle $A$ row. Per shore these use $`2h+(m+h)=m+3h`$ cycle positions. These will be disjoint. The attachments make even a path of a vertex with no selected incident edges part of the same expanding graph.

A matching must cover all links internally. This leaves exactly one port per path to match externally and that port must use an old edge. The chosen old edges therefore give a perfect matching of the input. Conversely, removing the port used by a given matching leaves two even paths, possibly empty, with unique internal matchings. Combining them with independent choices on all cycles gives the exact identity
```math
\#\mathrm{PM}(\text{image})=2^{2m}\#\mathrm{PM}(\text{input}). \qquad (3)
```
A degree-zero vertex gives no possible interior exit and hence no lift of a yes word. This handles isolated vertices without exclusions. This use of odd paths follows the [degree-three split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60). The extra endpoints and saturated cycles are needed here to keep selected degrees high on **both** signs.

## All physical positions

Number rows and columns on each cycle from one through 29. Each extra edge between cycles uses the same position number at both ends.

1. At positions one and two join the row of $`A_i`$ to the column of $`B_i`$. Keep both.
2. At positions three through ten use eight permutations $`\pi_j`$ of the labels. Join $`A_i`$ to $`B_{\pi_j(i)}`$ at the corresponding position and keep these edges. A choice supplying the claimed expansion is proved below.
3. The four positions 11 through 14 at all labels offer $`4m\ge m+3h`$ slots on each side. Use the first $`m+3h`$ slots in the same order on both sides for the two lists of path attachments, one attachment per slot on each side. For every unused slot add the edge from $`A_i`$ to $`B_i`$ and pin it low.
4. At the remaining 15 positions join $`A_i`$ to $`B_i`$. The resulting $`15m`$ edges are optional. We may keep any subset independently without changing (3), the lower degree bound or the cut guarantee.
5. Join every row of $`B_i`$ to the corresponding column of $`A_i`$ and pin all these edges low.

No two cycle edges coincide, even if some permutations agree, since they use distinct slots and the two cycles are disjoint. Every cycle vertex has exactly one off-cycle edge in the host. Every link and interior port has degree three in the host. Each end port has one path edge and one attachment, hence degree **two** so far. Pair the $`2h`$ row end ports bijectively with the $`2h`$ column end ports by extra edges pinned low. End ports of opposite shores are in different paths and carry no old edges. This makes the host cubic and simple. Each host edge is in some perfect matching. Indeed Hall's criterion holds by counting the edges out of any row set, and removing a perfect matching leaves a regular bipartite graph, so the three perfect matchings obtained by repetition partition the host. Deleting an edge on the input consisting of its matching proves essentiality. The selected inputs still have minimum degree two.

Each shore has $`58m`$ cycle vertices and $`(m+2h)+(m+h)`$ path vertices, as in (1). The constant number of present edges before optional and data edges is
```math
C=116m+(4m+4h)+(2m+6h)+10m=132m+10h . \qquad (4)
```
The terms are the cycles, paths, attachments and the first ten positions. Since $`W=140m+7h`$, keeping
```math
R=W-C-a=8m-3h-a,\qquad 4m\le R\le8m \qquad (5)
```
optional edges proves (2). The cost counts all $`M=180m+9h\le189m`$ coordinates of the target, even the ones fixed by the projection.

## A pair of weights already covers a band

Order the optional positions once, and write $`X_j(x)`$ for the image with its first $j$ optional positions high. Use **one fixed substitution** $`X_R`$ to evaluate the target circuit. For $`w=|x|=a+t`$ with $`0\le t\le D`$, the three words
```math
X_{R-t}(x)\ \le\ X_R(x)\ \le\ X_{R+D-t}(x) \qquad (6)
```
have weights $`W,\ W+t,\ W+D`$. The available positions suffice by (5) and $`D\le m`$. All three have the same matching answer. On yes inputs the first word forces acceptance at the middle word by positivity. On no inputs the last forces rejection there. The two outside words are used only in the correctness proof. No gate or advice computes the input-dependent index $t$. This argument allows a different input-independent distribution over circuits if every outcome is positive and correctness is pointwise with bounded error, by applying each pointwise bound at its applicable extreme word.

For an exact pair of old weights $`a,a+d`$ with $`0\le d\le D`$ the fixed projection itself gives gap $d$. In particular no multiplicative or additive enlargement of the weight difference is needed. At any absolute price the directed test gap between any two laws also stays exactly the same under the common fixed projection. Tests pull back freely, and original test wires are still available.

## Selected expansion and connectivity

We include the existence argument to avoid a uniformity or randomness premise. A nonuniform host suffices. Choose eight independent uniform permutations. For a fixed set of $s$ labels, $`1\le s\le m/2`$, the probability that fewer than $`s/2`$ of its $`8s`$ outgoing arcs leave is at most
```math
\binom{8s}{\lfloor s/2\rfloor}(s/m)^{8s-\lfloor s/2\rfloor}.
```
Enlarge the exceptional set of arcs to the indicated size. Each other prescribed image must be inside. Within one permutation sampling without replacement gives the displayed upper bound on this probability, and the permutations are independent. Summing over sets of size $s$ costs at most
```math
\left[\mathrm e(16\mathrm e)^{1/2}(s/m)^{13/2}\right]^s\le(1/4)^s .
```
Here $`\binom{8s}{j}\le(8\mathrm e s/j)^j\le(16\mathrm e)^{s/2}`$ for $`1\le j\le s/2`$, with the bound also valid at zero. The sum is less than one. Fix successful permutations. At any nontrivial label cut the number crossing in each direction is the same, so at least the smaller label count crosses overall. There are at least two crossing arcs. Distinct arcs have disjoint endpoints as physical edges. For $`m=1`$ no nontrivial label cut is needed.

Make a connected vertex set for each label. Start with both cycles joined by their two local edges. Add the end ports and links attached at this label, at most eight vertices. Assign each interior port to the set of its preceding link in path order. Each link gains at most one such vertex. These disjoint sets partition the graph and each has at most $`116+8+8=132`$ vertices.

For an arbitrary vertex cut, fix one representative per label and take the smaller side of the induced label cut, of size $s$. Let $p$ be the number of split sets and $F$ the number of crossing permutation edges in the vertex cut. Since each label has 16 incident arc ends, $`s\le F+16p`$. At least $p$ additional edges cross within the connected sets, using only the local edges, attachments, cycles and paths. The smaller vertex count is at most the count on the side of those $s$ representatives. Thus
```math
\min(|S|,|S^c|)\le132(s+p)\le132(F+17p)\le2244|\partial S| . \qquad (7)
```
Neither optional edges nor old input values entered the argument.

Deleting one vertex of a cycle leaves the rest connected. At least one local link between the two cycles of its label survives, and at most one permutation edge is lost. Every label cut therefore remains crossed. Every intact path retains at least one end attachment, since they use different cycle vertices. Deleting a path vertex instead leaves each nonempty piece attached through an original endpoint. This proves connectivity after each deletion. These bounds concern the selected graphs, strengthening the [earlier ambient expansion comparison](https://github.com/amcnamara/research-complexity/blob/5d7d0a0fa31878cc3c21bd23e9c484099730ce13/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md).
