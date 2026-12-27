# One negation against raw Bob, even after some erasures

**Claim for the [vertex words](alice.md).** At fixed maximum degree, one unary NOT and $`O_\Delta(v^3)`$ physical gates separate **every** word in $`\uparrow A`$ from raw Bob. The same circuit works when each Bob row is emptied or keeps enough tuples to have affine dimension at least $`d_w-1`$. It covers further erasures by propagation. In the four-regular control $P=16v$, three arbitrary deletions **per row** are safe. Four in one row can defeat this particular circuit. A one-NOT variant tolerates up to $k$ exceptional rows at cost $`O_{\Delta,k}(v^{k+3})`$ for any fixed $k$.

These are unconditional hand constructions for connected graphs with odd charge. They reverse my prediction that variable Bob row weights could defeat a polynomial one-NOT test. They use a different circuit from the raw Alice test.

## When does a word have a Bob cover?

Identify each tuple with a binary vector indexed by incident edges. Write Bob's table as $`b_e(j)=p_e+s_e j`$ over $`\mathbb F_2`$. At vertex $w$ his enabled tuples satisfy

```math
s|_{E_w}\cdot a=r_w,\qquad r_w=c_w+\sum_{e\in E_w}p_e .
```

Consequently $`Z\in\downarrow B`$ iff one can choose shared edge bits $`s_e`$ and bits $`r_w`$ of odd sum so that every tuple in every $`Z_w`$ satisfies the displayed equation. Indeed $c+r$ has even total and can be realized as the incidence sums of $p$ on a spanning tree. An empty row always gives a cover by taking all slopes zero and concentrating $r$ there. From now on impose the monotone test $G$ that every row is nonempty. Then a vertex with zero slope can only have right side zero. We call this the idle option.

For each vertex consider the $`L_w=2(2^{d_w}-1)`$ other labels $(s,r)$ with nonzero incident mask $s$. Their supports are the incident edges marked one. A **witness** chooses idle or a label at each vertex, has matching edge bits, respects every row, and has odd total right side. The previous paragraph identifies witnesses exactly with covers.

## The producer of the single negation

Use one bit $`M_{w,\ell}`$ per nonidle label to mean **removed**. Initially OR all input ports at $w$ that violate label $`\ell`$. Update in parallel by

```math
M'_{w,\ell}=M_{w,\ell}\ \lor
\bigvee_{e=wu\in\mathrm{supp}(\ell)}
\bigwedge_{j:\ e\in\mathrm{supp}(j)} M_{u,j}.
```

Here $j$ ranges over the neighbor's nonidle labels. This deletes a label if some edge it needs cannot be matched. Use $`\sum_w L_w`$ rounds. This reaches a fixed point because each strict round removes at least one label. No witness loses any of its nonidle labels, by induction on rounds. All bits are increasing functions of the input and the price is $`O_\Delta(v^2)`$ using binary gates.

Let $Q$ be the AND over vertices and unordered pairs of distinct labels there of $`M_{w,\ell}\lor M_{w,j}`$. Thus $Q=1$ means at most one nonidle label survives per vertex. This is a positive circuit of additional cost $`O_\Delta(v)`$. The **only** NOT computes $`\neg Q`$.

If $`Z_w`$ affinely spans a hyperplane or the whole space it admits at most one nonidle label already. Over the binary field an affine hyperplane has exactly one such equation. A nonempty Bob row is full or a hyperplane. In degree four any five tuples span dimension at least three, so the per-row deletion guarantee follows. These facts explain why $G$ and $Q$ suffice to reach the next test on every raw column with no empty row.

## The monotone continuation on the region where $Q=1$

Call a vertex live if it has a surviving label. This description does not require a gate for liveness. At the fixed point, every edge of a surviving mask belongs to the surviving mask at the other end. The live vertices with these edges form an undirected graph. A choice respecting the edge bits uses **all or none** of each component. Conversely every union of components gives such a choice. A witness therefore exists exactly when some component has odd sum of right sides.

We need an increasing circuit $F$ that tests that **all** these sums are even on $G=Q=1$. In particular, one cannot assume free tests for a missing bit. The following implementation also handles vertices with no label.

* At $w$ form the idle-only flag $`I_w=\bigwedge_\ell M_{w,\ell}`$. For any local bit (edge membership or right side), its rail $b$ for $`b\in\{0,1\}`$ is the AND of removal flags for labels whose bit differs from $b$. On a live vertex the rails give the bit and its complement. Both rails may be one elsewhere.
* For each destination $j$ initialize $`R^+_{0,w,j}=[w=j]`$ and $`R^-_{0,w,j}=[w\ne j]`$ by constants. Write $`D^1_{wu},D^0_{wu}`$ for the two rails at the **source** $w$ for edge $wu$. Use $v-1$ rounds.

```math
\begin{aligned}
R^+_{i+1,w,j}&=R^+_{i,w,j}\lor\bigvee_{u\sim w}(D^1_{wu}\land R^+_{i,u,j}),\\[0pt]
R^-_{i+1,w,j}&=R^-_{i,w,j}\land\bigwedge_{u\sim w}(D^0_{wu}\lor R^-_{i,u,j}).
\end{aligned}
```

For a live source and **any** destination these are exact opposite bits for reachability within $i+1$ steps. Each absent edge blocks both dependencies on the neighbor. Each present edge goes to a live neighbor, so induction applies. This is why ambiguous rails outside the component cannot affect the result. A shortest path uses at most $v-1$ edges.

* Let $`B^b_j`$ denote the right-side rails. For source $w$ and each $j$ use $`(R^-\lor B^0_j,R^+\land B^1_j)`$ at the last round as the zero and one rails of the contribution. At a live source, an unreachable destination contributes zero even if its rails are both one. Fold contributions by binary XOR in two rails. For each output value OR the two ANDs for the input pairs giving that value. This costs six binary gates per merge and no NOT. Let $`E_w`$ be the resulting even rail.
* Take $`F=\bigwedge_w(I_w\lor E_w)`$. The idle-only flag handles every source where the reachability argument gave no guarantee.

The two reachability updates cost at most $`4\Delta(v-1)v^2`$ binary gates, with $`O_\Delta(v^2)`$ more gates for rails, parity, tests and final connections. The output is

```math
G\land(\neg Q\lor F).
```

On $G=Q=1$ this decides the complement of $`\downarrow B`$ exactly. On $G=1,Q=0$ it accepts unconditionally. Every upward Alice word passes $G$ and has no Bob cover, so all are accepted. Every raw Bob word is rejected, as is every downward modification passing $Q$ or failing $G$. In particular the all-one and all-zero words get the required answers. All wire reuse is free and there is exactly one paid inversion, internal to this circuit.

## Sharp failure of this test and a repair

In the four-regular control choose $`p_e=0,s_e=1`$ on every edge. Every row is a parity half of size eight. At one vertex keep only the four enabled tuples with a particular address coordinate zero. Both the original parity equation and the equation fixing that coordinate survive there. All original masks remain everywhere and support every incident edge, so pruning never removes the additional label. The output is one on this legal negative. This also gives an interior counterexample when paired with any raw Alice word. No smaller total number of deletions can cause failure.

For fixed $`0\le k\le v`$, consider all sets $T$ of exactly $k$ vertices. Write $`Q_T`$ for the uniqueness test **outside** $T$ after the first pruning. Put $`Q_*=\bigvee_T Q_T`$. For each $T$ enumerate one permitted nonidle label or just idle at each vertex of $T$, retaining idle as an option in all cases. Concretely the enumeration is independent of the input. Set all other nonidle labels there to removed, leave earlier removal bits in force, and repeat pruning. Compute $F$ on the new flags for each enumeration and AND the answers to obtain $`F_T`$. Return

```math
G\land\left(\neg Q_*\lor\bigvee_T (Q_T\land F_T)\right).
```

For $`Q_T=1`$ every enumeration now has at most one surviving nonidle label per vertex. Every original witness survives in some enumeration, and none is created by restriction. Thus each gated $`F_T`$ with true guard decides absence of a witness. There is still just one NOT. With $`L=\max_w L_w`$, the cost is $`O_\Delta(\binom vk (L+1)^k v^3)`$, counting each enumeration separately. This covers any $k$ exceptional rows with arbitrary deletions in addition to the per-row guarantee elsewhere. In particular it covers $4k+3$ total deletions in the control. For $`k\lt v`$ repeating the four-deletion example at $k+1$ different vertices defeats this variant with $4(k+1)$ deletions. The example limits this guard alone. The optimum over one-NOT designs remains open.
