# Identical local observations, different costs at one NOT

**Candidate, two-address closed promise.** Fix any positive integer $t$. There are pairs of increasing producers on the same simple four-regular expander, with the same essential ports and the same gate count in the construction, having all the following properties.

* They agree on the whole cube except at raw Alice words. In particular they agree on **every** legal negative.
* Their zero sets on legal positives have equal size and the same projection **with multiplicities** on any $t$ complete vertex blocks. Even fixing arbitrary values of any $t$ port bits gives the same counts of producer zeros and ones on the full cube.
* Repair of the **whole** reversed product takes polynomially many physical vertices for the first producer. For the second, the log cost is linear in the port count under the [reviewed product premises](https://github.com/amcnamara/research-complexity/blob/d665c663fbb7d70e0d6fa2c5ed9d319e316110c4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product/review.md). There is a separate superpolynomial route using the earlier grid construction and published lifting only.
* Either producer can feed one physical NOT with two parents in a correct separator. All of its reverse product reaches that gate. The parent rectangles can have a common part and two exclusive parts, each containing the hard image in the second case.

The costs refer to exact forward-coordinate repair with binary rectangle covers. The circuit demonstrating reachability pays for a full separator. The result limits inference from local data about the reverse region. It does not separate two minima for the full circuit problem.

## From a named port to a producer

Use [the sprint promise](../../../../CONTROL.md#the-promise-matters). On $v$ vertices write $U$ for the upward closure of the raw Alice words $A(a)$ and $V$ for the downward closure of the raw Bob words $B(b)$. A port $(w,u)$ on a star is one on $A(a)$ when $u$ is its selected tuple. It is one on $B(b)$ when the table bits at that tuple have the prescribed parity. $U$ and $V$ are disjoint by odd total charge. For a monotone producer $h$, let $R(h)$ count the minimum number of physical vertices including sinks for a forward coordinate on

```math
(U\cap h^{-1}(0))\times(V\cap h^{-1}(1)).
```

Every child pair covers its parent rectangle. Overlap, enlargement, reuse, and arbitrary local computations specifying each side are free. Each sink has one fixed coordinate valid everywhere. There is no distribution or advice to select a transcript.

For comparison let $D$ count the forward-coordinate minimum on $U\times V$. At **any single port** $i=(w,u)$ on a nonempty star, $`(D-1)/2\le R(x_i)\le D`$. Here is the vertex-port adaptation of [the two-copy argument for clause ports](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/reverse.md). Choose a raw positive below the given positive and a raw negative above the given negative by fixed separate maps. Split the rows by the address on one incident edge $e$. Within each group permute that address and Bob's two entries together to put the selected cell opposite $`u_e`$. Set the unused cell at $`u_e`$ to make the entire tuple $u$ pass at $w$. This is a column map within the group. All selected values are preserved and the new port runs backwards. At each output undo the fixed address permutation on its tuple if incident to $e$. The coordinate is now forward on the original raw pair and therefore on the given pair. One root and two copies of the entire repair prove the claim. This says nothing by itself about a region chosen by a computed bit.

## Realizing an arbitrary restriction of Alice's addresses

Let the graph be four-regular with **even** order, $2v$ edges and $P=16v$ ports. Let $F$ be a nonempty family of address strings. There is a monotone $`h_F`$ for which

```math
U\cap h_F^{-1}(0)=\{A(a):a\in F\},\qquad
V\cap h_F^{-1}(1)=\{y\in V:\text{some star has at least two ones}\}.
```

The right side contains every raw Bob word. Define $J$ to detect two ones at the same star. For each endpoint $w$ of $e$ and each bit $d$, let $`L_{w,e,d}`$ be the OR of the eight ports at $w$ using $d$ on $e$. Form

```math
W=\bigwedge_{e=uw}
\big((L_{u,e,0}\land L_{w,e,0})\lor(L_{u,e,1}\land L_{w,e,1})\big),
\qquad h_F=J\lor(W\land Q_F).
```

On a raw Alice word, let $`Q_F`$ detect $`a\notin F`$. This can be increasing on the full cube. Use the two selectors at one fixed endpoint of each edge as the two literals. For an ordinary membership circuit produce each gate and its complement by De Morgan's laws, swapping references at negations. This requires at most twice the binary gates, all monotone, with unrestricted sharing. Correctness of the two literals is required only on the raw rows.

If $J=0,W=1$, each star has exactly one tuple and adjacent choices agree, so this is exactly a raw Alice word. Every proper increase of a raw Alice word gives a collision. A legal negative cannot be a raw Alice word. On a raw Bob word at least one vertex passes at the all-zero tuple, since failing everywhere would give even total defect parity. At that vertex the local parity is affine in the four address bits. It passes on either eight or sixteen tuples. This proves both identities and equality to $J$ **everywhere off the raw Alice image**. Each port is essential on the full cube by comparing a singleton at that star to a pair including the port.

The guards cost $`240v-1`$ gates for $J$ by pairs, $56v$ for selectors, $`8v-1`$ for $W$, and two final gates, hence $304v$ before $`Q_F`$. Let $`s_F`$ be the full-table vertex-search cost restricted to addresses in $F$. Then

```math
s_F\le R(h_F)\le31s_F.
```

Pulling back to raw words and dropping the tuple gives the first bound. For the second, a positive gives its actual address word. Choose one raw Bob table word dominating the negative locally. Pull back the vertex DAG. At each vertex sink split Alice by the local tuple into at most sixteen parts, with at most 31 vertices including the new fixed leaves. This gives the correct coordinate even when the negative has lost some ones. The construction uses one refinement per physical sink regardless of indegree.

## Two placements of one linear space

Take two copies of [the cubic eight-port graph](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) $`H_q`$ of order $`n=8q^2`$ and add a matching of corresponding vertices between them. Put the only charge at port zero of the origin in the first copy. Now $v=2n$. This is simple and four-regular. If the halves have expansion $\alpha\le1$, so does this graph. For a set of size at most $n$ with parts of sizes $a\ge b$, use expansion inside both parts if $a\le n/2$. Otherwise the internal boundaries plus the matching give at least

```math
\alpha(n-a+b)+(a-b)\ge\alpha(a+b)
```

since $`a-b\ge2a-n`$. For the stated family use $`\alpha=1/40`$ under the spectral premise in the cited proof. The number of ports is $`P=16v=256q^2`$.

Put $k=4t$ and $m=v+1$. Choose the least integer $r$ such that

```math
2^r\gt\sum_{j=0}^{k-1}\binom{v}{j}.
```

Take sufficiently large $v$ so $`k\le r\lt m`$. Pick $m$ binary vectors of length $r$ with the first $r$ the basis and every set of at most $k$ independent. Greedily avoid the sums of at most $`k-1`$ earlier vectors, including the empty sum. Their count is bounded by the displayed sum. The $m$ inner products of a seed with these vectors form a systematic linear space. This is the standard [Gilbert–Varshamov column argument, Theorem 1.38](https://web.mat.upc.edu/sebastia.xambo/CC/cc.pdf#page=49). Any $j\le k$ output coordinates take each pattern $`2^{r-j}`$ times by rank.

In each family leave $v-1$ edges free and put this **same** ordered space on all other edges.

1. For $`F_T`$ the free edges form a spanning tree.
2. For $`F_H`$ the free edges contain the first copy of $`H_q`$. This uses $`3n/2`$ of $`2n-1`$ slots. Include two edges at one vertex of the second copy, and fill the remaining slots arbitrarily.

Both families have $`2^{v-1+r}`$ distinct words. Each pattern on $j\le k$ arbitrary edges occurs $`2^{v-1+r-j}`$ times. Observing $t$ entire star blocks uses at most $4t$ edges, so the tuple histograms, including overlaps, are identical. The raw address map is injective. The two producers also agree off those raw words, proving the full-cube count statement. For $`Q_F`$ use parity checks of the last $`m-r`$ coordinates against the first $r$. Each binary XOR with both outputs available uses four AND and two OR gates for the two result bits. Each check uses at most $r$ such steps. OR the failed checks. The two copies can use exactly the same gates with different input references, at most $`304v+(6r+1)m`$ gates per producer.

### Tree upper bound with fixed port answers

We adapt the [tree states with Bob-dependent charges](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/sharp.md#a-rectangle-graph-priced-by-cycle-rank) to cost the forward task directly. Split Alice by the $r$ systematic bits with $`2^r-1`$ internal vertices. For each seed every non-tree address is fixed. Choose raw tables for Bob as before. Incorporate the selected non-tree values into the endpoint charges, now functions of Bob with odd total. Root the tree. Each state fixes only the seed and incoming tree address on Alice's side and requires that the incoming selected bit disagree with the sum modulo two of all adjusted charges in that subtree on Bob's side. The virtual incoming bit at the root is zero.

At a vertex with $d$ children split Alice by their addresses. Bob now knows the whole local tuple and the bits. If the vertex is defective use a fixed port leaf. Otherwise at least one child subtree has the state discrepancy, since the XOR of the local defect and the child discrepancies is the incoming discrepancy. Split Bob on the first applicable outcome. The chosen child state can forget every earlier tree choice other than its incoming address. This gives a cover by rectangles even under reuse. There are at most $`2v-1`$ states per seed. Each pays $`2^d-1`$ internal row splits and at most $d$ internal column splits and one local leaf per row choice. This is at most $`(d+2)2^d-1\le95`$ vertices. Thus

```math
R(h_{F_T})\le192v\,2^r.
```

For fixed $t$ this is polynomial. Every reversed pair uses the same DAG. The seed is selected inside the graph and is not supplied as auxiliary input.

### Hard pullback and its premises

On the first copy use unrestricted private product bits $a_e,b_e$, encoded as address $a_e$ and table $`(0,b_e)`$. Set all other addresses and entries to zero. These addresses are in $`F_H`$ and every exterior star passes at every tuple. Every forward answer identifies a defective first-copy vertex. The two maps are separate, so inverse images of a repair cost no new vertices. In particular

```math
P(H_q)\le R(h_{F_H})\le 2^{2v+1}\cdot 2v,
```

where $`P(H_q)`$ denotes the full one-bit product vertex minimum, distinct from port count $P$. The loose upper bound splits by address word, then by Bob's first defect.

* **Reviewed transfer with external premises.** The [product review](https://github.com/amcnamara/research-complexity/blob/d665c663fbb7d70e0d6fa2c5ed9d319e316110c4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product/review.md#external-inputs-actually-used) gives $`\log_2 P(H_q)\gt\lfloor q/L\rfloor^2/36864-2`$ for sufficiently large $q$ and an absolute constant $L$. The singleton meets the charge hypothesis even outside the distinguished set. This uses the published shear spectrum, project routing and the [December 26 degree and lifting release](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG). The latter is an external preprint premise with formal sources, not rebuilt here. Thus log repair cost is linear in $v$ and in $P$ under those premises.
* **Separate candidate using published external inputs.** Contract the eight-cycles. The [two-shear layout](https://github.com/amcnamara/research-complexity/blob/e2d03b3bb5d03d95b783f6e1710fb0cc992378d1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component/families.md#a-wall-in-the-same-host) gives a grid minor of side at least $`\lfloor q/25\rfloor`$. In the square starting at $`\lceil q/5\rceil`$ in both coordinates, route each horizontal unit step through $`(X-2Y,Y)`$ and each vertical step through $`(X,Y-2X)`$ modulo $q$. For large $q$ both coordinates of square points lie between $`q/5`$ and $`3q/10`$. The changed intermediate coordinate lies between $`3q/5`$ and $`9q/10`$, so the two intermediate sets and the square are disjoint. Each intermediate map is injective. Apply the grid-side estimate of [the earlier product construction](https://github.com/amcnamara/research-complexity/blob/e2d03b3bb5d03d95b783f6e1710fb0cc992378d1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component/lower.md#routing-full-index-into-the-charged-component) directly to the full graph. This gives $`\log_2 P(H_q)=\Omega(v^{1/8}/\log^{3/4}v)`$ using the hand routing and crossing arguments and [de Rezende and Vinyals, CCC 2025, Theorem 11, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6). This second route has no fixed-range degree or general excluded-grid premise. It has no independent review here.

The comparison extends to a small **linear** number of observed stars with an exponential ratio under the first set of premises. If $`\log_2 P(H_q)\ge cv`$ eventually, take $`k=4\lfloor\eta v\rfloor`$ with a sufficiently small fixed $\eta\gt0$. For $`x=(k-1)/v`$, the binomial sum is at most $`x^{1-k}(1+x)^v`$. Hence $`r\le1+(k-1)\log_2(ev/(k-1))\lt cv/2`$ eventually. The ratio is exponential although the upper bound for the tree case in this regime need no longer be polynomial.

## What the actual parents pay

Use the [two-parent circuit](comparison.md#circuit-use-and-two-parents) with $h=h_F$ and any increasing separator $f$. At the chosen exterior vertex let $p$ test the first designated address for zero, and $q$ test that address for one OR the second for zero, using the selectors already built. These signals cover every positive and overlap. The total construction uses at most the cost of $f$, the displayed producer cost and eleven additional gates including the single NOT. Count physical gates once, with free wires and fan-out. Every pair in the stated reverse product must reach the NOT in this traversal.

For $`F_H`$, in the hard pullback set the two exterior free addresses to $01,10,00$ respectively. The first forces just the first parent on positive rows, the second just the second, and the third permits both. Bob still uses zero exterior entries. All three parts separately admit the lower pullback. Adding three lower bounds would charge shared vertices repeatedly. There is also no coordinate reversed on the entire product. For any proposed coordinate, Bob can set both cells on each edge equally to arrange the sole defect at its vertex, by a path from the charge. This raw column has zero there and still belongs to the reverse product.

**Boundary of the result.** Both example producers can be forced to one at the same time as a hard first-copy image survives. Raise a second-copy star of each positive to contain two tuples, with the second copy and matching tables constant zero. Those ports are all present on every corresponding negative. Any separator with either specified producer therefore has a monotone restriction with every forward answer on the first copy. This is consistent with [the supervisor's separate extraction by disjoint subgraphs](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md). That argument can change the active images. A conversion by replacing the actual cut on the **original** promise still needs a bound in terms of the **whole** supplied separator, or a justified smaller product covering every incoming obligation. The number of gates in the producer, local projections and the cost of one named reverse answer do not classify its actual repair cost.

### Paying for the complete separator on this host

For clarity, on these matched graphs the supervisor's disjoint-subgraph argument **does** give a polynomial bound on any reverse repair in terms of full one-NOT separator size under the linear-exponent premise. Write $s$ for the size of a supplied separator including its NOT and producer. Put the first-copy product image from above on the first half, with matching addresses zero. Raise the second half of each positive to all ones. All negatives already have ones throughout that half.

If the producer is one on all these positives, fixing the NOT to zero preserves acceptance there and rejection on the negatives by monotonicity of the cut circuit. Otherwise save a positive with producer zero. For a second image use the product inputs on the second half, set the matching table between the charged vertex and its mate to constant one and all other matching tables to constant zero. Keep the matching addresses zero. All first-copy tables are constant zero. The first copy now passes at every tuple, and the second copy has the corresponding singleton adjusted charge. Fix the first-copy positive blocks to the saved tuples, lowering the negative blocks to match them. Every new negative is below the saved positive. Fixing the NOT to one preserves all these rejections and all positive answers. Both cases give a monotone cover of the product problem on one copy with at most $`2s+1`$ physical nodes. A circuit without a NOT uses the first restriction directly.

Thus $`P(H_q)\le2s+1`$ for this family. Under $`P(H_q)\ge 2^{cv}`$, the elementary full row expansion bounds **every** $R(h)$ by $`4v\,2^{2v}\le (2s+1)^{O(1/c)}`$ eventually, independently of the producer restriction. This conclusion is a cost comparison obtained by changing images. It does not give a small repair priced by the producer or a polynomial comparison on every host. Credit the [packing argument](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) and compare [GLOBAL's chosen-host result (5)](https://github.com/amcnamara/research-complexity/blob/ebd4e27d71c4445ff0b0b844b9a9b0c26794f052/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/span.md). The distinction here concerns the prices **within** one fixed host and a fixed promise.

## Evidence and attribution

[Ports.lean](Ports.lean) proves monotonicity given an increasing bad-row test, consistency of the detected address word, equality off raw words, and exact selection of positive rows. It assumes every vertex has an incident edge for rigidity. Lean 4.19.0 with trust zero reports at most `propext`, `Classical.choice` and `Quot.sound`. Circuit implementation, physical counts, the parity and code applications, and the lower transfers are hand deductions.

[ports.py](ports.py) uses two copies of $`K_4`$ and the matching. At $k=4,r=7$ it checks all 65,536 raw address words, the literal and parity-check circuit, and one missing, inconsistent and increased star per row. The producers differ at 24,576 rows, select 16,384 each and match on all 1,820 four-edge histograms. For each seed the program builds the tree states and checks the XOR identity of affine coefficient vectors in all 32 table bits on every local address branch. The count is 5,632 identities over 1,920 states, 23,807 vertices budgeted including the seed split. It tests 12,288 hard pullback pairs over the two exclusive parts and their overlap. At this small order only one exterior address is free after reserving the first copy, so the second designated bit is a systematic seed bit. It also checks 131,072 forced reversals at one star. These are finite checks of construction steps, with no asymptotic inference.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse
python3 -B -Werror "$d/ports.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Ports.lean")
node graph/github_math.cjs "$d/ports.md"
```

The [earlier projection comparison](https://github.com/amcnamara/research-complexity/blob/ad2b57d72e7610a4f86de9af0b47f1400e004328/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-trace/proof.md) even matches every proper projection multiset for its small contradiction. It concerns a different relation and a much smaller size gap. Here the matched sets have bounded or small linear order, use the two-address closed vertex promise and arise at physical gates. The positive simulation of complementary literals is standard. Compare [Jukna, §10.1.1, slice functions](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=288). The collision and agreement tests specialize the simulation to exactly the raw address words. This argument uses no randomness in the repair and no error or computational access assumption on the address law.

Searches included the program and historical indices for implication reversals, reverse rectangles, address projections and circuit slices, and the academic index for rectangle DAGs, the bounded-occurrence construction and central slices. Local vectors were stale. The S2AG CS snapshot is dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref links through July 2026 and arXiv metadata through December 25. Reference and citation probes included the 2003 Berman–Karpinski–Scott report, STOC 2018 and the 2020 journal version of Garg et al., CCC 2025 and the 1986 central-slice paper. The journal DOI had no resolved corpus ID. The tagged arXiv reference in the STOC record was a different paper. Older references and later updates can be missing. Neither priority nor independent review is claimed.
