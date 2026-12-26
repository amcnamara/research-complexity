# Placing the permutation test inside the fixed host

Use the [same concrete graph sequence](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) as before. In particular its torus size, colors of the port construction and numbering are fixed independently of the circuits. We change the family of subgraphs used in the lower bound. This note checks that the changed subgraphs fit.

## Sizes

The base of [the coupling](coupling.md) has $`n=2b`$ nodes, $b$ the torus area, with $`D=16`$ colors and first-word alphabet size $`A=16!`$. Keep [the two table laws](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/tables.md#frames-cells-and-the-available-estimates) with these base neighbors. Denote by $`J_H,J_P`$ the lengths of the positive hole and pigeon tables and by $L$ the number of blocks at each node. For a density factor $K$ set

```math
B(K)=128+\lceil\log_2 K\rceil,\qquad T(K)=2^{5000\cdot 10^7 B(K)}.
```

Use the following fixed integers in sequence.

```math
\begin{aligned}
K_+ &=1,\quad J_H=4 A^3 T(1)^2,\quad J_P=4(A J_H^{16})^3 T(1)^2,\\[0pt]
K_- &=(4(DJ_P)^2)^{J_P},\qquad L=\max\{J_P,16D^3 T(K_-)^2\}.
\end{aligned}
\qquad (10)
```

Compare with [the original construction](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L41-L63) and [tolerance](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/Approximation.lean#L179-L186), using stars for its parameters. It has $`D_*=8^{17}=2^{51}`$. Since $`A\lt2^{45}`$,

```math
\log_2 J_P\le49(137+2\cdot 5000\cdot10^7\cdot128) \lt 10^{15}\lt \log_2 J_{H*}.
```

Indeed $`J_{H*}`$ includes the factor $`(8D_*)^{400 D_*}`$. Thus $`J_P\le J_{P*}`$ and $`K_-\le K_{-*}`$. Also $`B(K_-)\le130\log_2(8D_*K_{-*})`$ and $`5000\cdot10^7\cdot130\le601\cdot40D_*`$. Hence $`T(K_-)`$ fits the original negative tolerance, so $`L\le L_*`$. In particular $`L(DJ_P)+1`$ fits the original block size.

Every single move is a length-seventeen walk by adding eight move-inverse pairs. Repeated colors can use the same base adjacency. The [blueprint](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L52-L92) permits every local shuffle with each allowed walk, its reverse or staying put. Embed the new design at each node by the same injection on both shores. For a node with destination alphabet $Q$ this injection needs $`L|Q|\le L(DJ_P)`$ indices. Pair unused vertices to their twins and set all undesired edges to zero. Keep the same port paths, their internal edges, and the old isolated pairs. A matching uses one external edge per path since its links all require internal matches, and deleting any port leaves two even paths. This gives an exact positive projection to design edges even when several ports read the same variable.

For side $h$ of the fixed host, with its original constant $C$ kinds per torus point, the torus has side $`\lfloor\sqrt{h/C}\rfloor`$. Thus $`n=\Theta(h)`$. Only the constant in this comparison is needed. A circuit on the three slots per left vertex still has the original gate count and span after the projection. Each surviving slot is wired to a design edge or a constant, including slots in rows that can contain several simultaneous flags.

## What changes in the cells

The [CF design](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Inputs.lean#L61-L154) takes a permutation of the base points for each color. Give both copies of each move the same permutation, retaining the different colors in the destinations. Label colors with a distinguished color $0$. The graph inputs themselves are unchanged for this design. Given layouts $`\kappa`$, a positive table $`\xi`$ gives a [perfect matching](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Inputs.lean#L183-L219). Given positions and masks $`\rho`$, a negative table $x$ gives a [graph with a cut of surplus one](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Inputs.lean#L262-L296). The latter keeps exactly the design edges with equal membership at their two ends in the marked set. The two frames are independent.

After $`\rho`$ is fixed, let $`q_u(i)`$ denote the destination at node $u$ consisting of color $i$ and the active position of the neighbor reached by that color. The color is included, so the $D$ destinations are distinct. Let $`\mu_u`$ be the permutation mask there. We use [the encoding](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Encoding.lean#L53-L72) with one change.

* In the positive cell for a word $a$, the entry at the prescribed position is $`\sigma_{u,a_u}\mu_u`$. Here $`\sigma_{u,a_u}`$ permutes $`q_u(i)`$ to $`q_u(a_u(i))`$ and fixes all other destinations. Previously this was a cyclic shift on the active destinations.
* In the negative cell for a word $`b'`$, the prescribed pair in the active block stays $`(\mu_u^{-1}q_u(b'_u),q_u(0))`$. The other external blocks prescribe the empty value. Apply the layout rule also to the closed hole's table, which is ignored by its graph.

In particular the first graph and its scoring orders need no $`\rho`$, and the second need no $`\kappa`$. The cell memberships do use the fresh frame.

**Conflict.** Fix any positive word, a positive table in that cell and a present edge. If a negative input in the other prescribed cell omits the edge, a specific base edge, determined before the negative word, must be violated by $`z_u=a_u(b'_u)`$. To check the change in [CF's proof](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Encoding.lean#L87-L158), a marked plus vertex at a nonclosed active block goes to

```math
\sigma_{u,a_u}\mu_u(\mu_u^{-1}q_u(b'_u))=q_u(a_u(b'_u)).
```

The closed hole has no such marked plus vertex. Minus vertices use the same fixed color $0$ at every active block, including the closed hole. In internal blocks the two marks agree across an edge by the allowed permutation rule. At external minus ports both ends agree because their block addresses must be mutually active and their color zero. At external plus ports unequal membership similarly requires the two active addresses, then exactly one endpoint selecting the given colored edge. This is the violation in (5)'s word. The base edge comes from the wiring of the fixed positive edge.

## Table estimates retained

At fixed positive word, conditioning on positions, multiplication of each uniform mask by the specified permutation still gives independent uniform permutations. For a positive pigeon the effective alphabet before renaming has size $`A J_H^{16}`$ because one anticipates a hole position for each color. At a positive hole it has size $A$. Process pigeons first, then holes. For fixed enlarged indices the pigeon law uses only its own randomness. The holes can now depend on the earlier pigeon positions. Once the positions have been drawn, the index used for a permutation at a node is fixed by that permutation and the frame, independently of the other word symbols.

Consequently [the one-node mean square bounds](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/LongTables.lean#L92-L108) hold with $`K=1`$ and $`\delta=4/J_P`$ or $`4/J_H`$. On the negative side [the unmodified argument](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Conditions.lean#L145-L191) gives the cell-law density cap $`K_-^n`$ and [the bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/LongTables.lean#L255-L260) with $`K=K_-`$, $`\delta=16/L`$ and alphabet size $D$. The two reference laws of tables and cells have the same conditional entropy inequalities as in [the earlier table calculation](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/tables.md#frames-cells-and-the-available-estimates). Those inequalities refer to the reference laws alone. In particular they do not require additive word labels. In every case the local index set $I$ satisfies $`|I|^3\delta\le T(K)^{-2}`$ by (10).
