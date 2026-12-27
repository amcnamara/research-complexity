# Two sign changes on one list of triple scopes

[Construction and alignment](pair.md) · [Column changes and erasures](columns.md) · [Evidence, attribution and limits](evidence.md)

**Claim for circuit, using one external lower bound.** For every sufficiently large $N$ divisible by three there is an ordered list of $`p=4N/3`$ triples of distinct variables on $N$ variables, each used exactly four times. There are two signings $E,H$ on this list. Both are deletion-minimal contradictions. Two literals on the same variable exchange signs and nothing else changes. Distance two is optimal. For the full two-address product their singleton encodings have the very same positive map and length $`L=8p=32N/3`$. The minimum binary monotone gate counts for the two promises and the total monotone complexity of their common positive upward closure satisfy

```math
g_E=\Theta(N),\qquad g_H=2^{\Theta(N)},\qquad
\mathop{\mathrm{mon}}\nolimits(\uparrow U)=2^{\Theta(N)}.
```

Thus the least extension in pointwise order costs exponentially more than the cheapest monotone extension for $E$, even relative to the **actual input length**. The hard lower bound uses the [external Walsh theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L149-L157). The construction, distance, port comparisons and easy upper bound are independent of that theorem. Divisibility is necessary by counting literal slots. The list may have parallel unsigned scopes.

## The lower-bound premise and exact sizes

Use the [bounded incidence reduction](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md). Here are the hypotheses, quantifiers and maps used in this comparison. For **one** positive integer $q$ independent of $k$, for every $`n=4^k\ge384`$, McGuire's `PCL.Walsh.dag_exponential` gives a size bound strictly above $`2^{8n}`$ for the following problem. There are $n$ vertices, $8n$ arc coordinates and at most 16 distinct nonloop arcs in each vertex check. The origin has charge one and all other charges are zero. Each nonloop arc is checked at both ends and loops are ignored. Alice has one address in $[q]$ per arc. Bob has unrestricted $q$-bit tables, independently per arc. The answer may be **any** vertex where the selected incident parity differs from the charge. See the pinned [incidence system](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L19-L48), [rectangle and output definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [Index composition](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17). A finite DAG can be ordered children first without duplicating vertices.

Give each used arc a binary selector of $`\lceil\log_2\max(2,q)\rceil`$ bits, with a fixed surjection onto $[q]$ and section, and $q$ Boolean data variables. Include a fresh dummy coordinate per vertex, ignored in its parity. At every vertex enumerate the strings for all its selectors including the dummy. For each such tuple and wrong-parity data word including the dummy bit, form two events. The first says the selectors equal those strings. The second says the data **at the addresses fixed by the enumerated strings** equal the word. Build separate fresh binary AND trees of signed literals for the two events. A single literal serves as its own root. For each gate $`h=r\land t`$ use

```math
(\neg r\lor\neg t\lor h),\quad(r\lor\neg h),\quad(t\lor\neg h).
```

Forbid the two roots jointly by one binary clause labelled by the vertex. Append a disjoint positive binary clause per vertex and discard unused variables. This gives a list $S$ with $u$ used variables, $m$ clauses and $`\ell`$ literal occurrences, all $`\Theta(n)`$ for fixed $q$. Each clause has two or three distinct variables. All definitions are exact. A consistent evaluation must have a bad vertex since summing all selected parities cancels every arc but the total charge is odd. Thus $S$ contradicts for arbitrary helpers.

Map the external product into the full binary Index product of $S$. On selector bits and selector gates Alice uses the intended Boolean value as address, using the section, and Bob gives table $(0,1)$. On data bits and data gates Bob repeats the intended value in both cells and Alice fixes address zero. Use fixed dummy inputs and ones on the extra clauses. Each gate can be evaluated on its own side. On this image **every** possible failed clause returns a bad vertex. Taking separate preimages of every rectangle preserves all covers, including overlapping ones, and costs no extra node. Hence $`D(S)\gt 2^{8n}`$ where $D$ counts every physical node including sinks in a binary rectangle DAG for finding a violated occurrence.

Apply the [two-sign construction](pair.md). Before its two size adjustments the variable count is $`N_0=435m+60\ell-15u+2190\le Cn`$ for a fixed $C$. For a requested large admissible $N$ choose the largest power of four $n$ with $`Cn\le N/2`$. Then $`n\gt N/(8C)`$ and $`N-N_0\ge2088`$ is divisible by three. Use the extra binary clauses and chain subdivisions there to hit $N$ exactly. The same filling for both signings gives

```math
D(E)=O(N),\qquad D(H)\ge D(S)\gt 2^{8n}.
```

The upper bound works on arbitrary auxiliary tables. The lower bound pulls back **any** redesigned graph. Its constants can depend on the possibly very large fixed $q$.

## The promise and all legal outputs

Use the [singleton specialization](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md). Alice supplies $N$ address bits $a$, Bob supplies $2N$ independent table bits $b$, and $`z_i=b_i(a_i)`$. Denote the ordered scope at occurrence $c$ by $`S_c`$ and the falsifying pattern for signing $F$ by $`s^F_c`$. The $L$ wires, one per occurrence and binary address tuple, are

```math
X(a)_{c,t}=[a|_{S_c}=t],\qquad
Y_F(b)_{c,t}=\bigvee_{i\in S_c}[b_i(t_i)\ne s^F_{ci}].
```

Accept $`U=\mathop{\mathrm{im}}\nolimits X`$ and reject $`V_F=\mathop{\mathrm{im}}\nolimits Y_F`$. The positive word recovers every address since every variable occurs. Thus $`|U|=2^N`$ and even its labelling by $a$ is identical. A directed difference must have $`X=1,Y_F=0`$ there. It gives a violated clause and its actual tuple, and every violated occurrence has precisely that one directed tuple on this pair. No tie rule, distribution or sampler is needed. A port label costs $`\lceil\log_2 L\rceil`$ bits in a public enumeration. The clause alone costs $`\lceil\log_2 p\rceil`$ bits. Alice can supply the three extra bits if communicating a tuple after a clause. In the graph the corresponding branching is charged below. Outside the separator, forming the maps costs at most $`N+2L`$ and $`2N+2L`$ gates respectively with shared complements.

Let $`g_F`$ minimize binary AND and OR gates with free inputs, arbitrary shared fan-out and constants. Prune unused gates and fold constants. Count a fan-in $r$ operation by $`r-1`$ binary gates. Write $`K_F`$ for the directed game on the images. Root rectangles are the full product. At an internal node the two child rectangles cover its rectangle. A terminal label must work on the whole terminal rectangle.

* A circuit gives a graph on true rows times false columns for each gate or used input. Use a true child on OR and a false child on AND. Each port need appear just once. Preimages under the two maps and forgetting the tuple then give $`D(F)\le D(K_F)\le g_F+\min(L,g_F+1)`$.
* Conversely, a clause graph with $I$ internal nodes and $s$ sinks can split each sink by its attained row tuples, at most eight, once per physical sink. The entire column side falsifies the label on each such tuple. Empty cases may be pruned. Taking images preserves covers. Merging equal port leaves into their full directed rectangles gives at most $`I+7s+L`$ nodes. For each rectangle compute a wire true throughout its rows and false throughout its columns. Leaves use the named input. If both child wires are true on all parent rows take AND. If one misses a row, the other is false throughout the parent columns by the cover. So when both miss a row take OR, and when exactly one misses use the other wire. This uses at most one gate per internal node. Empty rectangles can use constants. Hence $`g_F\le I+7s\le7D(F)`$ on an optimum graph.

**All ports are needed.** For any clause $c$ take its private assignment, one violating only $c$. Repeat each bit in both cells. In **both** negative images this yields the same word with zeros exactly at the eight positions of $c$ (the assignments may differ). Against a row attaining $t$ there, the only directed answer is $(c,t)$. A monotone circuit ignoring that bit would accept a word coordinatewise dominated on its used inputs by this negative. Hence it needs all $L$ inputs and at least $`L-1`$ binary gates by connectivity. Even the clause-only graph needs at least $L$ sinks. For each $c,t$ take a row attaining $t$, put the private bits at its selected cells and their complements at the other cells. Only $c$ is legal. Two different tuples for that clause cannot share a terminal, since crossing one row with the other column satisfies $c$. Thus each graph has at least $`2L-1`$ nodes by binary branching. These counts allow unbounded reuse.

In fact $`D(K_F)=g_F+L`$. A directed graph already has input wires at the leaves, so the same cover argument charges at most one gate per internal node without any tuple splits. It needs at least $L$ sinks by the single-answer pairs. The circuit construction attains the sum. Forgetting the tuple then realizes the minimum sink count $L$ for clause search as well. The gap between the graph sizes therefore persists for both output rules when each graph must use exactly this minimum number of terminals.

## One total function

For arbitrary input $w$ define

```math
T(w)=\bigvee_{a\in\{0,1\}^N}\bigwedge_{c=1}^p w_{c,a|_{S_c}}.
```

This is the indicator of $`\uparrow U`$. It accepts every positive and rejects every negative of **either** signing by the directed property. Every monotone extension must accept its whole one-set. Thus it is pointwise least for both. Its explicit binary size is at most $`p2^N-1`$. Every circuit for it separates the hard promise, so $`\mathop{\mathrm{mon}}\nolimits(T)\ge g_H\ge D(H)-L`$. Combining this with the easy graph and all-port bound proves the claim. In particular $`\mathop{\mathrm{mon}}\nolimits(T)/g_E=2^{\Theta(L)}`$. Here the cost of the cheapest total monotone extension is exactly the minimum promise cost by definition.

With one NOT the two promises even have a **common** constant-size separator. In any fixed block a positive has weight one. A negative has weight zero or at least four, because one true literal at one address makes all four completions one. Test for weight one. Combine two groups by OR on their nonempty flags. For the at-least-two flag OR together the two old such flags and the AND of the two nonempty flags. Seven four-gate merges and a final NOT and AND suffice. This gives no upper bound for the specified total function on off-promise inputs. No unrestricted lower bound follows.
