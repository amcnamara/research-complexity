# From a query intersection to one communication problem

This is the first transfer test for the `lift` obligation, before comparison with the receiving result. The implication uses **field degree lower bounds**. A black-box class noncontainment by itself does not supply them.

## Claim and parameters

There is one total relation with a single answer alphabet and a single partition of its input for which the following hold in [Göös, Kamath, Robere and Sokolov (GKRS), ITCS 2019, Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38).

* SoML, PLS, PPADS and PPA protocols each cost $`O(\log^2 N)`$ bits. SoML here is their **acyclic** line model with strictly decreasing, input-dependent potentials and **all** sinks. We supply it separately from the two individual directed upper bounds.
* PPAD cost is $`N^{\Omega(1)}`$. More precisely, over each field $K$ of characteristic different from two, the logarithm of the algebraic partition number is $`N^{\Omega(1)}`$. The relation, gadget and upper bounds do not depend on $K$. Over characteristic two the logarithm is $`O(\log^2 N)`$. We use the field lower bounds separately, with no need to interchange field and asymptotic quantifiers.
* Here $N$ counts underlying Boolean variables. For the index lift, total input length is $`\Theta(N^3)`$. For an alternative equality lift it is $`\Theta(N\log N)`$. Each choice gives its own single relation supporting all conclusions. All protocols are deterministic and exact. The charge is log number of vertices plus maximum communication to report one vertex's data. Each vertex has a fixed answer label. We count bits, including pointer and level descriptions. No protocol is charged for walking a whole line.

This realizes the pattern of [Li, Pires and Robere, ITCS 2024, Theorem 39 and Lemma 45](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) in communication. Their stronger query source class combines SOPL with PPA, thereby retaining both PLS and PPADS. Their other separation has target PPADS and would need a different lower bound. Section 7.2 of the conference text states Lemma 45 and Theorem 46 and then ends. The argument here uses neither an unseen proof nor a generic lifting theorem for PPAD.

## Exact relation

Take $`h=2^a-1`$ with $`a\ge2`$. On disjoint bits use the following two systems.

1. The $`h\times h`$ SoPL grid of [Göös et al., v3, pp. 11 and 30, Definition 7](https://arxiv.org/pdf/2205.02168v3#page=30). Successors and predecessors in adjacent rows use $a$ bits with zero for null. Only mutual pointers make an edge. Let $r=(1,1)$ be the root. A node above the last row is active if it has an outgoing edge. Each last-row node has its own activity bit. Valid answers are the inactive root, any active last-row node, and any inactive node with an incoming edge.
2. The $a$-dimensional Boolean cube graph on $`B=2^a`$ vertices. Each edge has one Boolean variable. The required parity of selected incident edges is one at vertex zero and zero elsewhere. Return any vertex where parity fails.

An answer is **either** a tagged grid node **or** a tagged cube vertex. The same answer can have many different witnessing pointer patterns. No clause, transcript, address, neighboring pointer or local assignment is part of the answer. Both systems are total as search problems, by following the root and summing parities respectively. Any answer can be verified by reading $O(a)$ bits. There are
```math
N=2h(h-1)a+h+aB/2
```
bits. Let $`M=2^{\lceil\log_2(2N^2)\rceil}`$. For each bit Alice has one address in $[M]$, Bob has one $M$-bit table, and the bit is the addressed entry. In the equality variant Bob has one symbol in $[M]$ and the bit is equality of their symbols. One simulated bit costs $`\log_2 M+1`$ by announcing Alice's symbol and the resulting bit. Both players know every response. The same partition and input are used no matter which answer the caller receives.

## Directed and parity upper bounds

**Acyclic lines.** Leaving unused nodes on the board fails. On an all-null grid with all bottom flags zero, every node is a sink under Definition 13, yet only the root is a valid grid answer. Self-loops are unavailable under strict decrease.

Enumerate the $`H-1`$ nonroot nodes $`v_i`$ where $`H=h^2`$. Prefix the grid with a chain of $H$ new nodes $`p_1,\ldots,p_H`$, followed by $r$. The new distinguished source is $`p_1`$. If $`v_i`$ has no incident mutual grid edge, replace the link from $`p_i`$ to $`p_{i+1}`$ by a detour through $`v_i`$. Keep every actual grid edge.

Assign level $h+2(H-i+1)$ to $`p_i`$, one less to its detour when present, and $h+1-j$ to every remaining grid node in row $j$. The chain and the grid decrease strictly. Every vertex has at most one successor and one predecessor. Missing pointers name the same vertex. No vertex lacks both pointers, so even dropping the potential check creates no extra edge. The distinguished source is always proper. The only sinks are the original root if inactive and nonroot nodes with an incoming grid edge and no outgoing grid edge. On the last row either flag then gives a valid answer. Each grid vertex can use its own label. No prefix vertex can be an output. Reporting a prefix vertex tests the isolation of at most two named grid nodes. Reporting a grid vertex reads at most a constant number of pointers. This proves the SoML bound with $2H$ vertices. Dropping predecessor checks gives PLS with the same DAG. Dropping levels gives PPADS. Neither transformation requires an intersection equality between communication classes.

**Parity.** Definition 17 also treats degree zero away from the distinguished vertex as an output. Allocate two ports per edge, one at each end, and join them. For an unselected edge add a second path between its ports through three private vertices. For a selected edge put these three vertices in a separate triangle. Join a new distinguished vertex to an extra port at vertex zero. At each cube vertex pair its selected ports and its charge port if present in a fixed order, adding one edge per pair. Any unpaired port has degree one and reports its own cube vertex, which violates parity. All other nondistinguished vertices have degree two. The distinguished vertex has degree one. The simple graph has $5aB/2+2$ vertices. Reporting neighbors reads at most $a$ bits. This works even on inputs with many violations.

## Why the original labels are hard for PPAD

**Signed count.** For a directed protocol let $`i_v,o_v`$ be actual incoming and outgoing degrees after mutual tests. Charge vertex $v$
```math
b_v=[v=v_*]+i_v-o_v .
```
The charges sum to one, including in the presence of loops. Nonzero charge implies an allowed answer by Definition 15. The same is true if only proper ordinary endpoints are permitted and the exceptional root rule is retained. At a root with incoming but no outgoing edge the charge is two. [GKRS Remark 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=12) motivates the count. The shorthand “sinks minus nondistinguished sources” sums to the indicator that the root is a source. A directed two-cycle through the root defeats that count. The formula above handles the exceptional root directly.

For each fixed vertex run its protocol and those of its two reported neighbors. If vertex protocols have public transcript outputs at cost $c$, this costs at most $3c$. Make private outputs public if needed at an additional $`O(\log |V|)`$ bits per call. A nonzero leaf is a rectangle with one fixed valid label and a constant signed weight. Thus the all-ones matrix is a sum of at most $`|V|2^{3c}`$ weighted rectangles in the public convention. Reducing the count in any field gives an algebraic partition in the sense of GKRS §3. Allowing a further decoder of cost $b$ multiplies this bound by at most $`2^b`$.

**Direct rank inequality.** Write $`f_z`$ for the Boolean validity indicator of answer $z$ on the underlying $N$ bits. Work over any field $K$ on the Boolean cube. Let $t$ be the minimum possible maximum multilinear **multiplier** degree in
```math
1=\sum_z p_z f_z.
```
Let $`\chi_K`$ denote the minimum number of rank-one matrices supported on valid answer sets whose sum is the all-ones matrix on the lifted inputs. Then for either gadget
```math
\chi_K\ \ge\ \frac{(M-1)^N}{\sum_{j=0}^{N-t}\binom{N}{j}M^j}\ \ge\ \frac14(M/N)^t .
```

Indeed, by linear separation in the space of functions there are weights $w(x)$ summing to one and annihilating $`p f_z`$ for every $z$ and every multiplier of degree below $t$. Let $`P(x)=(-1)^{N-|x|}w(x)`$ on the cube. Its top multilinear coefficient is one. The coefficient at set $S$ in $`P f_z`$ is
```math
(-1)^{N-|S|}\sum_x w(x) f_z(x)\prod_{i\notin S}(1-x_i).
```
This is zero for $`|S|\gt N-t`$. This step uses the entire validity predicate, with no partition of a label into certificates.

Lift $P$ entrywise to a matrix $A$. Both gadget matrices have rank $M$ over every field, since each contains an identity submatrix. A lifted monomial uses the gadget on its support and all-ones factors elsewhere. Subtract the first row from each other row in **each tensor factor** and drop the first row there. This kills every monomial except the full one, leaving rank $`(M-1)^N`$. Conversely, lifting $`P f_z`$ costs rank at most the displayed denominator by summing monomial ranks. Entrywise multiplication of $A$ by a rank-one term supported on label $z$ is row and column scaling of the lift of $`P f_z`$. Sum over the partition and use subadditivity. Finally $`(1-1/M)^N\ge1-N/M\ge1/2`$, and the denominator divided by $`M^N`$ is at most the geometric tail $`2(N/M)^t`$. The argument works also for characteristic two.

This specializes the degree-to-rank method of [Pitassi and Robere, STOC 2018, Definitions 2.11 and 3.1](https://www.cs.utoronto.ca/~toni/Papers/pr-stoc18.pdf) and [de Rezende et al., v1, Theorems 3.4 and A.8](https://arxiv.org/pdf/2001.02144v1). Their canonical labels or structured rectangles need care here. GKRS Theorem 6 is stated for constant arity, whereas the pointer verifiers use growing width. The direct inequality avoids invoking any of those statements outside their hypotheses.

For the converse cost bound on **partitions**, take $L$ labels with Boolean verifiers of depth $d$. Each multiplier expands into at most $`\sum_{j=0}^t\binom Nj`$ monomials. Simulating its monomial and its answer verifier on the lifted input takes at most $`(t+d)(1+\log_2 M)`$ bits. The accepting transcript rectangles with their coefficients give
```math
\log_2\chi_K\le \log_2 L+\log_2\left(\sum_{j=0}^t\binom Nj\right)+(t+d)(1+\log_2 M).
```
This does not construct directed endpoint protocols out of partitions.

## Field degree for the two factors

**Grid.** Use [Göös et al., v3, Lemma 2 and Claim 2](https://arxiv.org/pdf/2205.02168v3#page=16), the public manuscript corresponding to [JACM 2024](https://doi.org/10.1145/3663758). The one external lower-bound premise here is their $`h^{\Omega(1)}`$ Nullstellensatz degree for the SoPL formula over any field. This is a published result, used without rechecking its lower-bound dependencies.

For an individual valid grid answer, read the successor and agreeing predecessor blocks necessary to decide activity and the predecessor and its successor to decide arrival. The root and bottom use only the relevant blocks. Each accepting transcript fixes at most $4a$ bits and contains a violation of a clause of Definition 7. For the root, null or a bit witnessing a mismatched predecessor suffices. At the bottom an active flag alone suffices. A proper sink gives the incoming match and a null successor, a mismatched next predecessor, or a false bottom flag. Thus each validity indicator splits into disjoint literal products factoring through the indicated violations. A multiplier identity of degree $t$ on this grid gives a refutation of degree at most $t+4a$ by factoring these products and reducing powers using Boolean axioms. In particular, the minimum grid multiplier degree is $`h^{\Omega(1)}`$.

**Cube.** Write $`X_T=(-1)^{\sum_{e\in T}x_e}`$ for an edge set $T$, and $`\delta U`$ for a cut. In characteristic other than two these characters form a basis. A monomial of degree $j$ expands in characters on at most $j$ edges, using $`x_e=(1-X_{\{e\}})/2`$.

Any side $U$ of size at most $B/2$ has at least $`|U|`$ boundary edges. To see this, induct on dimension, using the two half-cubes. For side sizes $`s\le t'`$ in the halves of size $b=B/2$, the within-half bounds sum to $`\min(s,b-s)+\min(t',b-t')`$ and the cross edges add at least $`t'-s`$. Since $`s+t'\le b`$, the total is at least $`s+t'`$. The one-vertex base case is immediate.

Choose $`D=\lfloor B/4\rfloor`$ for large $a$. Define a functional on characters of support size at most $D$. On a cut give it value $`(-1)^{[0\in U]}`$ for the smaller side $U$, otherwise zero. The cube is connected, so for such a cut the smaller side is unique and has size at most $D$. The empty set has value one. For a star at $v$ and $`|T|\le D-a`$,
```math
\Lambda(X_{T\triangle\delta\{v\}})=(-1)^{[v=0]}\Lambda(X_T).
```
Indeed, toggling a star preserves cut membership, and toggling one vertex keeps the small side below half. Consequently the functional annihilates every multiplier of degree at most $D-a$ times the parity violation $`(1-(-1)^{[v=0]}X_{\delta\{v\}})/2`$. Extend arbitrarily on larger supports. This proves the required cube degree bound over each such field, including characteristic zero.

**Combination.** Tensor the two separating functionals, each normalized at one. A mixed monomial of degree below the smaller degree bound times any accepted-label predicate is killed in its own factor. Thus $`t\ge h^{\Omega(1)}=N^{\Omega(1)}`$. Conversely an identity on either factor works on the union of answer sets. In characteristic two the sum of cube violation indicators is one since each selected edge contributes twice. Then $t=0$, proving the stated cheap partition upper bound. This precludes a simultaneous all-characteristics lower bound.

## Verification and scope

Run from this directory, using the repository toolchain.

```sh
python3 -B endpoints.py
python3 -B rank.py
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Endpoint.lean
```

* [Endpoint tests](endpoints.py) check all adjacent partial matchings and bottom flags on grids of sides two and three. These determine the graph even when raw pointers disagree. Of 28 and 9,248 cases, 16 and 7,802 fail without the prefix and none fail with it. All 16 and 4,096 edge assignments on the square and cube pass the port test. On 16 and 729 directed pointer inputs the old count misses 8 and 243, respectively. The new count passes every input.
* [Rank tests](rank.py) check the 8,464 star toggles through multiplier degree two on the four-dimensional cube with cutoff six. A separate example has two labels with predicates $1-uv$ and $v$ for the two disjoint pair parities $u,v$ on four bits. The identity uses multipliers one and $u$. Fiber weights of $1,-1,1$ on $00,01,11$ respectively, uniform within fibers, exclude degree one over the fields of orders three and five. For equality alphabet four the witness matrix has rank 241 and the two masked matrices have ranks 15 and 16 in some order. This tests masking at a smaller alphabet than the asymptotic bound requires.
* [Lean](Endpoint.lean) proves `Endpoint.balance`, `Endpoint.total` and `Endpoint.supported` for an integer adjacency matrix on a vertex list. Support assumes both degree bounds. The axiom reports contain `propext` and `Quot.sound`, plus `Classical.choice` for support. The graph constructions, rank proof and field arguments are hand derivations. No verification of the external SoPL lemma or independent review is implied.

**Simulation limit.** The field obstruction already excludes all low-degree integer identities for this encoded family by reduction modulo three. Exact integer coefficient sizes play no role in that step. The result supplies neither a binary-easy family at comparable degree nor a general conversion to unary coefficients. It is a statement about query and communication models only.
