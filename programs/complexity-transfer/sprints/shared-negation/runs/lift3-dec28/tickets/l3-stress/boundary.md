# A growing saving on the square torus

**An unconditional counterexample for general hosts.** Fix $`G_t=C_t\square C_t`$ for each $`t\ge3`$, with vertices in lexicographic order, edges between cyclic nearest neighbors along one axis, and charge one only at $(0,0)$. Put $`v=t^2`$, $P=16v$ and $`\ell=\log_2 P`$. At every sufficiently large $t$ the two-closure experiment has

```math
 K_8(G_t)\le\ell-\log_2\ell+O(1).
```

Consequently **no** additional unbounded term over $`\ell-\log_2\ell`$ can be forced for all connected simple four-regular hosts. This includes every proposed coefficient $`\beta\lt1`$ on the loss. The graph is even vertex-transitive before marking the singleton. It has no fixed positive expansion bound. The split family and expanders remain separate questions.

I fixed this test graph, its charge and the predicted $`\Omega(P/\ell^2)`$ hard copies in the initial private checkpoint at 23:33:44 UTC on 28 December 2026 before reading the earlier proofs. I had seen the brief and the known cheap edit outcome. The upper bound here was **not** part of that prediction. All repository references to earlier work below are at `c060812c806717c8acbca153a2de1d39121b3dfc`.

## Experiment and permissible answers

Use the [sprint conventions](../../../../SPRINT.md). A port is a vertex and a tuple of incident address bits. A coherent word selects the local tuple of one common assignment to all edges. One table word enables all tuples for which the sum over incident edges of the addressed table entries equals the public vertex charge in $`\mathbb F_2`$. Each edge has **one** unrestricted two-entry table shared by both ends. The raw pairs range over all $2v$ address bits times all $4v$ table bits independently. Accept all supersets of coherent words, reject all subsets of table words, answer either way elsewhere. Summing on a common assignment proves disjointness by odd total charge. There is no auxiliary output. The nonuniform circuit has zero error, free constants, inputs, wires, fan-out and depth. Each physical binary AND, OR and unary NOT counts once, including all producers and input complements.

## One score for all groups

Partition a graph with this promise into $g$ groups. Give group $i$ one position per incident crossing edge, $`d_i`$ in all. Count $`D=\sum_i d_i`$ and $`Q=\sum_i 2^{d_i+1}`$. Suppose positive binary circuits of total size $L$ give the lists $`Z_i`$ of boundary strings admitting internal addresses with all local tuples present. A circuit suffices with

```math
 \lceil\log_2(D+1)\rceil\text{ NOTs}, \qquad L+O(Q^3)\text{ physical gates}.
```

This extends the [grouping and rank argument](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) to logarithmically growing interfaces. Enumerating all affinely independent point sets at such interfaces would give the wrong cost. The calculation below counts failed equations and deletes just **one test bit** at a time.

Reject any empty list. Otherwise test consistency of one bit per crossing edge with membership in every local binary affine hull. Coherent assignments give a witness even with extra ports. For any subset of a table word, sum the table equations in a group. Internal data cancel in pairs. Each remaining table is affine in its one bit, so the resulting equation holds on the list and all of its affine hull. Any common assignment cancels all crossing data on summation over groups, contradicting odd charge. This argument permits multiple crossing edges between groups and empty or disconnected interiors.

For a list of length parameter $d$ (strings of $d$ bits), use all equations $`a\cdot z=b`$ including $a=0$ and both values of $b$. Put $`q_{a,b}=1`$ if **some** listed point violates the equation. These are ORs of list bits. For a nonempty list of affine dimension $r$, exactly $`2^{d-r}`$ equations hold throughout. The normal must annihilate the direction space, and then one constant works. Hence the count of ones is precisely

```math
 T_d(r)=2^{d+1}-2^{d-r},\qquad 0\le r\le d .
```

These levels start positive and increase strictly. Give the group one score unit for each threshold $`T_d(j)`$ passed by its count, $`0\le j\le d`$. The contribution is $r+1$, or zero for an empty list. This convention includes $d=0$.

For nonempty lists the total score $S$ lies between $g$ and $g+D$. Select $S$ by binary search. Pad to a power of two with higher values. At each level form the OR over nodes of their active flag AND their split threshold on $S$. Negate this single result once. AND both signs separately with the parent flags to route to children. From the unique active root this gives a unique correct leaf. Scores below $g$ need no guarantee because the independent positive nonemptiness guard rejects. All threshold tables are positive, built by the prefix recurrence for at least $j$ ones among $i$ bits using the previous thresholds at $j$ and $j-1$. The selector uses $O(D+1)$ extra gates, including its NOTs.

For **each** equation bit $q$, temporarily replace that count input by zero and form the same threshold score $`S^{(-q)}`$ anew. OR the original leaf flags ANDed with the corresponding modified thresholds. This produces

```math
 [S^{(-q)}\ge S]=1-q .
```

If $q=0$ nothing moved. If $q=1$ the local count dropped below its highest attained threshold, even at dimension zero. The modified count need not represent a list. One physical selector suffices for all these complements.

The list-to-test ORs cost $`O(Q^2)`$ in all. Computing the local and then global threshold tables costs $`O(Q^2)`$ per score, since $`\sum_i(d_i+1)\le Q`$. This includes the $Q$ modified scores at total cost $`O(Q^3)`$. The equations with $q=0$ define exactly the hull by separation from an affine subspace. Use the two signs to supply either that equation or a zero row. As in the [split review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md), an echelon consistency circuit inserts at most $Q$ rows into at most $Q$ pivot slots, with $O(Q)$ binary operations per slot to reduce, insert or pass an augmented row. Contradiction is a zero left side with unit right side. Computing both signs by De Morgan duality and swapping wires at internal inversions gives $`O(Q^3)`$ AND/OR gates. No extra physical NOT is used. All estimates include the final guard. No behavior on unspecified inputs of a prior separator is assumed.

## Tiling and the exponent

Use $`s=\lfloor\ell/8\rfloor`$ and split each cycle into $`\lceil t/s\rceil`$ consecutive intervals of lengths at most $s$, with the last possibly short. Take products. For large $t$, groups are nonwrapping rectangles, $`d_i\le4s`$ and

```math
 D=4t\lceil t/s\rceil=O(P/\ell),\qquad Q\le 2v\,2^{4s}\le 2v\sqrt P.
```

For each fixed boundary string sweep a rectangle in row-major order. Keep a bit per assignment on the internal edges from the processed to the unprocessed vertices. It indicates existence of a compatible processed assignment. Initially the empty state has value one. On processing a vertex, extend by at most four incident bits, require its port by AND, and OR predecessor contributions with the same new state. Induction gives the required list bit at the empty final cut. Each column has at most one vertical edge in the cut and only one horizontal edge can cross within the current row. Thus at most $s+1$ bits are live. Over **all** boundary strings and groups, $`L=O(v\,2^{5s+1})`$. The combined cost is $`O(P^{9/2})`$, hence at most $`P^8`$ eventually, with the claimed NOT count. Large and small tiles can use different constant factors in separate arguments on this one fixed graph.

For the [fixed split graph](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md), keep the prescribed trees, constants, owner order, matching and first-core charge. If every group has at most half the vertices, fixed edge expansion $h$ gives $`D\ge hv`$ by summation. A group containing more than half would need a different proof of cheap list computation. This counterexample changes no part of the split comparison $`\ell-\log_2\ell-O(1)\le K_8\le\lceil\ell\rceil-16`$ under its named assumptions.

## Narrow graph and retrospective controls

* **Predicted narrow control.** On the square of a cycle, with edges at cyclic distances one and two, $`n\ge5`$, labels $`0,\ldots,n-1`$ and singleton at zero, sweep one group in cyclic order. At most six edges cross any prefix, at most three per end. The same recurrence gives $O(n)$ positive gates and $`K_8=0`$ eventually. It recognizes existence of a coherent assignment on the entire word. Every legal positive passes, and any legal negative would contradict the parity sum if it passed.
* **One addition per positive row.** On the unchanged split family the [reviewed one-NOT circuit](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-edits/review.md) accepts a coherent assignment with at most one extra port per vertex and rejects the entire lower closure. Invert one overflow test for any row of size at least three. On rows of size at most two eliminate vertices in a fixed order, storing pairwise compatibility including diagonals. Require each retained pair to have a common compatible allowed choice at the removed vertex, with its diagonal satisfied. A coherent solution survives. To extend a solution backwards, the sets of possible choices in the removed row are nonempty by diagonals and intersect pairwise by the pair tests. Within a two-element universe they have common intersection. Test the last diagonal for existence. Thus every acceptance gives a coherent assignment, including when attacked with missing rows. Bounded work on $`O(v^2)`$ entries per round gives $`O(v^3)`$ gates. Full upward closure fails already by adding two ports to one row of a coherent word.
* **Three deletions per negative row.** Conversely the [other reviewed circuit](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md) keeps the whole upper closure. Reject empty rows. Every other promised negative row retains at least five tuples, hence admits at most one nonzero-mask affine equation. Prune equations requiring an unmatched edge until stable. Genuine table masks survive. A single inverted uniqueness test permits acceptance on ambiguity. With uniqueness, any selected support is a union of components of the reciprocated edges. An odd right-side component prevents coherence by summation, and any promised negative must have one by total parity. The cited positive two-sign reachability calculation tests this in cubic size, ignoring vertices without a surviving equation. This bound uses the deletion promise. Four coplanar survivors can admit several masks.
* **Both edits at once.** Even two additions and four deletions jointly allow an elementary guard. Require every row nonempty and invert the test that some row has at least four ports. Positives have sizes one to three. Every surviving negative row is empty or has size at least four. This uses $O(v)$ gates with one NOT. Neither of the two full-closure requirements follows from this joint test.

All edit statements are retrospective. Their cheap decision needs no answer on the discarded inputs. Logic3 supplied no comparison.

## Checks

[Boundary.lean](Boundary.lean) proves positivity, ordering, the rank score and complement decoding from the count formula. It uses Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the union of printed axioms is `propext`, `Classical.choice` and `Quot.sound`. [boundary.py](boundary.py) checked 65,814 lists through dimension four against direct affine closure, 8,515 selector paths and 800 raw or edited words on the three-by-three torus, including 279 negative words with every group list nonempty. The finite comparison enumerates joint boundary choices in place of the asymptotic consistency circuit. Graph, counting, gate and asymptotic arguments are by hand. No priority or independent verdict is claimed.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-stress
python3 -B "$d/boundary.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Boundary.lean")
```
