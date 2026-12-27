# One adaptive erasure preserves an exponential gap

**Answer.** Take the hard signing of the [two-sign family](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/separator.md) with the choices specified below. For every sufficiently large $N$ divisible by three, the minimum binary monotone cost **even after optimizing one downward edit per negative word** is $`2^{\Theta(N)}`$. This uses the same [external Walsh bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L149-L157). The cheap signing is still linear after that optimization. For *every* four-occurrence triple contradiction six adaptive erasures give a linear upper bound. For deletion-minimal ones this is tight in order.

## What may change

There are $`p=4N/3`$ ordered clauses with distinct variables in each triple. Alice supplies $N$ address bits $a$, Bob $2N$ table bits $b$. Denote the variables at occurrence $c$ by $`S_c`$ in their specified order and its falsifying pattern by $`s_c`$. Use $`L=8p=32N/3`$ ports. Each original pair is allowed.

```math
X(a)_{c,t}=[a|_{S_c}=t],\qquad
Y(b)_{c,t}=\bigvee_{i\in S_c}[b_i(t_i)\ne s_{ci}].
```

Fix **one function** $E$ on distinct negative words. Require $`E(y)\le y`$ coordinatewise with at most $k$ losses per word. The function can inspect the entire word and has no cost. A separator accepts every $X(a)$ and rejects every $E(Y(b))$, with zero error. Count binary AND and OR gates once, shared fan-out and inputs free. Denote the minimum over maps and circuits by $`g_k`$. The promises stay disjoint because every original pair has a directed difference and losses preserve that fact. The upward closure of the positives always separates in at most $`p2^N-1`$ gates.

A port selected by the row with original column bit zero gives a violated occurrence on the selected values $`z_i=b_i(a_i)`$. Every violated occurrence gives precisely one such port on the pair. With edited columns a new answer may instead name a lost bit. One port name needs $`\lceil\log_2 L\rceil`$ bits in a public enumeration.

## A transfer that pays for the column classes

Start with a full source relation on inputs $u,v$. Write $D$ for its minimum physical size in binary rectangle DAGs. Include all terminals. Children cover each parent, overlap and enlargement are allowed, and a label must work on the whole terminal rectangle. Suppose we have separate encodings with the following two properties.

1. For each $u$ there is a nonempty finite list of alternative rows $a(u,r)$. Bob's tables $b(v)$ are common to all alternatives. Every original directed answer on **any** such pair decodes by its port alone to a source answer.
2. For each $u$ and each set of at most $k$ ports, some alternative selects none of them. It suffices that each port is selected on at most a fraction $`\rho`$ of the list with $`k\rho\lt1`$, by the union bound. The lists can repeat rows.

For a size $g$ separator for any allowed $E$, put $`M=\sum_{j=0}^k\binom{L}{j}`$. Then

```math
D\le M\bigl(g+\min(L,g+1)+1\bigr)-1.\qquad (1)
```

Indeed use a circuit graph of true rows times false columns for each gate and used input after folding constants. At OR choose a true child on the row, at AND a false child on the column. The children cover, and each used input is a terminal. At most $`g+1`$ inputs are used by connectivity. Bob groups the source columns by the exact loss set of $`Y(b(v))`$. Split on these classes with at most $`M-1`$ binary nodes. This message can be named in $`\lceil\log_2 M\rceil`$ bits. In each class Alice uses an avoiding row for that mask and her source input. Pull back the graph using those rows and the edited columns restricted to that class. Every directed answer survives on the original pair since the row avoids every loss. Decode the label. There is just one copy per class, regardless of reuse. This does not require a lower bound on any **individual** class or independent tables inside a class.

[Transfer.lean](Transfer.lean) checks the list counting implication (`avoidSmall`) and this binary graph assembly (`gather` and `recover`). With $`M=n+1`$ messages and node type $V$ the new type is exactly `Fin n ⊕ (Fin (n+1) × V)`. Precompose the given separator graph with the full rows indexed by source input and alternative, and with the edited columns. Use a common index set of alternatives, repeating entries if necessary. An unused port with empty preimage can be given any decoder value. The finite distributions below serve only to prove existence. No randomness is used at evaluation time.

## Choosing the old hard family

Use Sam McGuire's `PCL.Walsh.dag_exponential` at the revision linked above. For one fixed positive $q$ and all $`n=4^j\ge384`$, finding any wrong vertex of the specified parity checks on the full $q$-address product needs $`D\gt 2^{8n}`$ nodes. The [incidence and size bounds](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L19-L48) give $8n$ arc coordinates, at most 16 checked at a vertex. This is an externally stated premise, inspected without rebuilding it locally.

The original construction permits any fixed witnessing alphabet, selector surjection, binary conjunction trees and unsigned repair orders. Make the following choices **once**, before the erasure map is given.

* Use a power of two $`Q\ge 2q`$ as witnessing alphabet. The same bound holds by restriction to the first $q$ addresses. Use a bijection between its binary names and the $Q$ addresses, and put the $q$ original addresses in distinct complementary pairs of names, one per pair. On a hard source column duplicate each original cell into its partner. Fill unused cells arbitrarily. Alice can now use either name for her original address at each arc. Every selector bit can take either value. Dummy selectors can also vary, using a dummy table constant on all its addresses.
* Use the [selector and data construction](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md) for $Q$. For each prescribed tuple of full selector strings and wrong data word at a vertex, it separately tests agreement of the selector strings and of the data at the **prescribed** addresses. It forbids both event roots jointly. Internal ANDs are defined exactly by a triple and two binary clauses. Build each selector tree as a successive conjunction, adding a raw leaf at every step. Under any name choices Alice computes the selector bits and their gate values and supplies them as binary addresses with Bob tables $(0,1)$. Data bits and data gates use repeated Bob values and arbitrary row addresses. All gate clauses hold and any violated event prohibition identifies a wrong vertex on the original input. In particular the duplicated cells serve every choice of names with unchanged Bob tables.

Call an address free here if, at each fixed source row, both values are attainable by these choices. This includes every raw selector bit and every variable with a repeated table. We need just one such slot per triple. No simultaneous independence is asserted for this step.

Apply the [two-sign construction](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/pair.md) on the hard side, fixing the square and extra pairs at $11$. In its filling, a signed copy of a selector variable uses the same row address with polarity implemented in the table. A signed copy of a repeated bit has its own arbitrary address. Thus Bob's entire column remains independent of all name choices.

| Stage | Why a free slot survives in every triple |
|---|---|
| Split Main | The first block includes the switch. Any interior block includes the guard. The last block of a binary payload includes the guard. The last block of a ternary payload represents all three old tests since its entering split bit copies the first. Each ternary selector gate includes a raw leaf. Data gates have repeated tables. |
| Other groups | The Test split descends at a fixed auxiliary mismatch, with a constant split bit. Off, Selection, Equality and Agreement use only constant auxiliaries in the filling. |
| Chains | Copies repeat signed tests. Every link including subdivisions contains a constant enforcer bit and all enforcer clauses use constant bits. |
| Repair | When adding a use of slot $X$ in the old notation, if it is not free put a free slot at $Y$. Each child includes both fresh variables, filled by the literal truths $X,Y$. At least one is free. This choice depends only on the construction. |

The square representative must stay at $Z$ during repair of its triples. Those triples already have free slots throughout, since both edited groups and both outgoing links use only repeated tables on this image. The rule is compatible with the two-sign alignment.

For any announced lost tuple, choose a free address in its scope opposite to the corresponding tuple bit. If this changes a selector name, recompute all its selector gates and signed copies for that row. All original terminal decoders still work. Apply (1) with $`k=1,M=L+1`$. The old size accounting allows $`N=\Theta(n)`$ at every sufficiently large multiple of three, with the extra independent pairs and subdivisions covered above. This proves the lower bound. No claim about all possible orders of the older construction is needed.

## Lower baseline and six-erasure control

For a deletion-minimal contradiction and $`0\le k\le7`$, each clause has a private assignment falsifying just it. Repeating the private bits in Bob's cells gives the negative with zeros exactly on its eight ports. The used inputs of a monotone separator must include a directed difference against every row, since otherwise the positive restricted to the used inputs is dominated by this edited negative. Each port covers one eighth of the rows. At most $k$ used zeros can be outside the block. Thus at least $`8-k`$ ports in **each** block are used and

```math
g_k\ge (8-k)p-1.
```

For the upper control, every original negative's zero tuples cover the entire address cube by their cylinders. If a block has at least two zeros, erase its remaining ones. Otherwise every nonempty zero block is a singleton. There must be two zero tuples opposing each other on some shared variable. If all agreed on intersections, extend them simultaneously and **complement** that row to miss them all. For the two opposed tuples complete the four ports of each block on its indicated half of that variable. This takes six erasures. Use the first eligible choice in a fixed order on the word itself.

Take the AND of the following eight-input ORs. Include every full block and, for each pair of occurrences at a shared variable, the union of the four positions on one side in the first block and the four on the other side in the second, for both orientations. Every positive hits every such union. An edited negative misses at least one. There are at most $`p+2N\binom{4}{2}=10p`$ ORs, so $`g_6\le80p-1`$. The control works even when different tables produce the same original or edited word.
