# A shared NOT for changing boundary queries

**REDESIGN · compare · candidate.** Componentwise comparability in place of equality changes the [matched and blanked test](../l3-scalar-decoder/erasure.md). On a common exterior, linearly many boundary edges can participate. The mixed records are ordered on the two matches and **equal** after blanking. Yet every positive and every crossed negative has the **same actual NOT-input word**. The blanks use a lower word. There is no fall of the required sign in this order.

This is a transformation of **any** correct separator, including one with arbitrary raw access, sharing and feedback across any chosen partition of gates. For $n$ participating vertices and $g$ interior boundary vertices it adds at most $64n+85g$ gates including one NOT. It applies to a hypothetical growing saver at the literal cap if that much room is available. The two width-seven controls of [the scalar test](../l3-scalar-decoder/selector.md) use circuits of size $O(P^6)$ and fit outright. This does not construct a growing saver.

## Fixed model and query rows

Use the [sprint brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At each sufficiently large order $v$ take the labelled Lift2 ordered split host, all constants, socket choices, matching and order, and the first-core singleton charge, before circuit and budget. There are $P=16v$ ports. Accept every superset of a coherent assignment of binary addresses to edges. Reject every subset of the row permissions defined by common two-entry binary edge tables whose addressed values sum to the charge at every vertex modulo two. Require zero error on both closures. Gap answers are free. Count every physical binary AND, OR and unary NOT once including complements and shared producers. Inputs, constants, wires, depth and fan-out are free. Circuits are nonuniform.

Take disjoint connected regions with vertex-disjoint boundaries in the following sense. Mark every edge from a region to its exterior. The exterior endpoints of all marked edges are distinct and outside all regions. This makes the graph of marked edges a forest of stars. The interior endpoints are the $g$ centers. At each such vertex there are $1\le d\le4$ marked coordinates. Each exterior leaf has one. Write $n$ for the number of vertices incident to marked edges, so $2g\le n\le v$. A row at an incident vertex with local marked pattern $x$ has a **fiber** consisting of the tuples with exactly those marked bits, the other bits free.

For a boundary pattern, use just the corresponding fiber at each incident vertex. Both ends of each marked edge take the same bit. Take all other rows full for one common exterior. This gives a match for every pattern. One may leave entire stars open with all their rows full. A coherent word uses the chosen bits and zeros elsewhere. Work in any order of the regions with previous matches retained and future regions open. At a test region compare the all-zero pattern to **any** nonzero pattern. Other regions have identical settings in the pair. Blank the query rows at the exterior ends of the changed edges on both inputs, or blank all the exterior ends of that region.

Both crosses are negative. An opposing bit on even one edge suffices. Put slope one there, zero elsewhere. The local sums of the slopes times the addresses have odd total. Add the charge vector to these sums and realize the even offset demands by eliminating leaves of a spanning tree. The resulting binary affine tables cover all enabled tuples. With an empty row one can instead place the unique parity defect at that row using constant tables. Both arguments survive further deletions.

As in [the earlier test](../l3-scalar-decoder/erasure.md#observations-and-their-price) at `015a464f8935aa45d34778848a2e6b083213a95c`, pure wires have variable ancestors in exactly one row. Observe the outputs of mixed binary gates with a pure input, at arbitrary depth. We prove the stronger comparison on **every** gate having variable ancestors in at least two rows. The observation is a test of the given decision. There is no report output.

## A transformation of a whole circuit

Let $C$ have size $s$ and $k$ NOTs. For every incident vertex $u$ and pattern $a$ on its marked coordinates, let $U_{u,a}$ OR the corresponding fiber and $V_{u,a}$ AND that same fiber. Compute

```math
 L=\bigwedge_u\bigvee_a U_{u,a},\quad
 F=\bigwedge_u\bigvee_a V_{u,a},\quad
 Z=\neg F,\quad R=L\land Z .
```

Thus $L$ requires live rows and $F$ requires at least one full fiber per row. Introduce exactly one new NOT, with producer $F$. Feed the original circuit the same unmarked rows. At **each** incident vertex replace every raw port $x$ by

```math
 Y_x= F\lor(R\land x).
```

Build the inner AND first and use the replacement at **all** original occurrences including raw bypasses and NOT inputs. Constant fan-out cost is zero.

For a star centered at $u$, write $w_j$ for its leaf number $j$. For each nonzero $d$-bit pattern $a$, form

```math
 p_a=U_{u,a}\land\bigwedge_{j=1}^d U_{w_j,a_j},\qquad
 H=\bigvee_{a\ne0}p_a .
```

Start the binary product with the center and a leaf for which $a_j=1$. Append the remaining leaves. Make $H\lor Z$ once. Form the following ORs **before** their conjunction.

```math
 D_u=(U_{u,0}\lor(H\lor Z))\land
       \bigwedge_{j=1}^d (U_{w_j,0}\lor(H\lor Z)).
```

The decision is $C(Y)\land\bigwedge_u D_u$, the latter conjunction running over centers only. If $F=1$ each test is precisely feasibility on the marked coordinates of its star ignoring all other bits. If $F=0$ each test is one.

## Full closure proof

If $F=0$ and $L=1$, the old circuit sees the original input. If $L=0$, all incident rows supplied to it are empty, so rejection is forced. An original positive always has $L=1$.

If $F=1$, all incident rows become full. A positive still has its witness and the same witness satisfies every star test. For an original negative a failed star test suffices to reject. Suppose all pass. Select one compatible pattern per star. This fixes each marked edge to a common value on both ends. At each incident vertex some tuple with the selected local pattern is enabled.

Consider the actual covering tables of the original negative. Every **unmarked** edge incident to such a vertex has equal table entries. Indeed it can be varied alone inside a full fiber at that vertex, with both resulting tuples covered. The full fiber need not have the selected pattern. Now replace each marked edge table by its constant value at the selected bit. At an incident row every tuple has the same parity as the selected enabled tuple had before replacement. At every untouched row the equations are unchanged. Hence the new tables cover $Y$ and the old circuit rejects. This proof permits arbitrary correlations of the unmarked coordinates on the original input and uses no correctness on gap words.

## Compare physical values

On each match, each cross and each open setting of other stars, $F=L=1$, $Z=R=0$. Thus all incident inputs to $C$ are one. On each blank, $F=L=R=0$, $Z=1$ and those inputs are all zero. The other inputs stay fixed. Consequently all computations inside the old circuit agree within each of these two cases, including all feedback across an arbitrary gate partition. The inner raw bypass ANDs give zero in both cases.

Between the zero match and another match, all mixed products computing $H$ in the changed region start at zero on the zero match. Their first gate includes a leaf requesting bit one. Their values can only increase. Every final OR factor of $D_u$ is one on both matches. The reduction trees of $L$ and $F$ also agree. On the blanks each nonzero product in the changed region still starts with a zero leaf. That leaf is blank if changed and still pinned to zero otherwise. The factor $H\lor Z$ is one. All other regions agree between the paired evaluations. Thus the full mixed vectors satisfy

```math
 M(P_0)\le M(P_1),\qquad M(E_0)=M(E_1).
```

The comparisons also hold on simultaneous changes from zero at several regions with the indicated common blank. At a changed star the product for the new nonzero pattern really rises. Deleting the pure row computations from the observation is important. They use the differing tuples directly.

Put the new NOT first. For fixed exterior, the positive and crossed words are all $(1,T_C(Y_{\rm full}))$ and the blanked words are all $(0,T_C(Y_{\rm empty}))$. Here $T_C$ denotes the old actual NOT inputs in one topological order. With the lower word only negative and the higher word supporting both signs, ordering first by word then by sign gives zeros followed by ones. This also follows for any topological order since the lower input to the old circuit is contained in the higher one. Every negative obtained by further deletions has word at most the common positive word by monotonicity of the actual transcript. **No ordered transition from a positive to a later negative is forced on these tests**, including overlapping changes. Nothing here asserts absence of other falls on the full promise.

## Cost and necessity

The $U$ bits followed by the live bit cost 15 binary ORs per incident vertex. The full-fiber computation similarly costs 15 gates. The two outer conjunctions cost $2(n-1)$ and $Z,R$ cost two. All port replacements cost $32n$. Per center the nonzero products use $d(2^d-1)$ gates, their OR uses $2^d-2$, the common OR with $Z$ uses one, and there are $d+1$ factors and $d$ combining gates. This is at most 84 gates. The final ANDs cost $g$. The total is at most

```math
 s+64n+85g\le s+107n\le s+7P,\qquad k+1\text{ NOTs}.
```

Each physical gate of $C$ is used once. The same producer $F$ and its complement serve every boundary and every change. For a growing saver the new capacity $2^{k+1}$ is still $o(P)$. At the eighth power the sufficient condition is $s+64n+85g\le P^8$. A saturated source alone certifies only the additive overhead.

These differences do work in the decision. Removing an entire $D_u$ accepts a crossed negative with all other stars matched. Removing a nonzero product rejects its unique matched pattern. Removing a literal from that product accepts a conflict obtained by switching the omitted endpoint alone. Removing a zero factor similarly accepts a single endpoint change from the zero pattern. In each case the old circuit sees the same positive full word. Forcing $Z=1$ bypasses the star tests and admits a cross. Forcing $Z=0$ rejects a coherent singleton word because a leaf has no full fiber and the replacement empties the incident rows. These are physical deletion and constant-substitution tests on this circuit. They confer no minimality under general redesign.

## Full boundaries of growing connected regions

Here is a supply of the stipulated tests on the **unaltered** host. Use [the split ownership](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#what-can-be-gained-by-choosing-the-graph-first), [socket and request construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) and [fixed convention](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `015a464f8935aa45d34778848a2e6b083213a95c`. A region consists of the complete guest material of a connected set of skeleton owners, including all its half trees but no core vertices. At one socket, changing a tuple one coordinate at a time preserves a common cycle coordinate at each step. Its cell tree connects the two tuples. Cycle trees connect the sockets, the unit tree connects the anchor, and each owned half tree attaches to its tuple leaves. Root joins along the connected set link these parts. These regions are connected.

Choose owner sets with no links between distinct selected sets. The entire external boundary consists of requests matched to distinct core vertices, and root joins to outside half trees. Each outside root has only one such join. Thus the required distinctness holds even across the selected regions. Every owner contributes at least its anchor's three requests. All constants per owner are fixed.

For $t=1$ a greedy independent set gives linearly many regions. For larger sizes use just the graph part of the [induced packing premise](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). At the full skeleton order $N=\Theta(P)$ it gives edge expansion $h\gt0$ and maximum degree $\Delta$. For any $1\le t\le N/2$ choose a connected set of exactly $t$ owners in a remaining component of at least this size. Delete it and its neighbors and repeat. At termination the remaining components all have fewer than $t$ vertices. If $a$ owners have been deleted, their incident edges must cover the expansion of the remaining components, so $\Delta a\ge h(N-a)$. Each step deletes at most $(\Delta+1)t$. This gives $\Theta(P/t)$ regions with $\Theta(t)$ boundary edges apiece, including when $t$ grows. No source lifting or degree assumption enters the transformation.

[Promote.lean](Promote.lean) checks the local parity replacement, the masked compatibility identity and the three input-routing cases. [boundary.py](boundary.py) constructs the physical gates preceding and following the old decision. It tests 215 ordered pairs with simultaneous blanks and both crossing orientations, 16,793,872 projected permission assignments, 128 omitted-factor witnesses and 480 covered local choices. The whole host, arbitrary receiver and size calculation are hand proofs.
