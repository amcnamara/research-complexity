# Saving edge addresses across a shared NOT

**Scope.** This is a sufficient condition for a polynomial comparison on each given host. The existence of the required high-cost subgraphs on every expander is open. The result uses no lifting or minor theorem.

Use the [sprint promise](../../../../SPRINT.md) on any connected simple $G$ of order $v$. Each edge has one address bit. Vertex $w$ has a Boolean input for each tuple of incident addresses. A raw row has exactly the tuples from one global assignment. A raw column enables exactly the tuples at which the selected edge table bits sum modulo two to the public vertex charge. Each edge table has two arbitrary bits shared by its endpoints. The charge has odd total. Write $`C_i(G)`$ for minimum binary AND and OR gates plus at most $i$ unary NOT gates, including on inputs, accepting the upward closure of rows and rejecting the downward closure of columns. All physical gates including producers count once. Inputs, constants, wires, depth and fan-out are free. No output condition holds on the gap.

Write $`M(G)=C_0(G)+1`$ and $`N(G)=C_1(G)+1`$. They are charge independent. The difference of two odd charges has even weight. Choose edge offsets with this incidence vector by solving from the leaves of a spanning tree, using zero on the remaining edges. Adding each offset to **both** table entries transports the columns bijectively without moving any input port. Also $`N(G)\ge P=\sum_w 2^{d_w}`$. Every port occurs in some row. Choose constant tables giving exactly one defect there, by the same tree argument with the charge toggled at that vertex. Deleting that port from the row gives a negative input. All $P$ inputs must therefore occur in the output cone, requiring at least $`P-1`$ binary gates by counting wires.

## Overlap bound

For any two nonempty connected subgraphs $H,K$ of this same graph, allow arbitrary common vertices. The graphs may omit edges between retained vertices. Put $`T=E(H)\cap E(K)`$, $`h=|T|`$, and let $r$ count the components of $`K-T`$, keeping isolated vertices. Then

```math
N(G)\ \ge\ \min\left\{M(H),\frac{M(K)}{2^h r}\right\},
\qquad r\le h+1 .
```

The following argument extends the [disjoint-block comparison](../../reports/packing.md) at `dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892`. It returns actual monotone circuits on the subgraphs, including their entire order closures.

**Substitution.** For a connected subgraph $L$, allow a fixed assignment to any subset of edges disjoint from $`E(L)`$. Send a host port to zero if it disagrees with any incident fixed address. Otherwise send it to the input port restricted to incident $L$ edges at each vertex of $L$, and to one elsewhere. Thus all free extensions use the same wire. This monotone map sends each raw row to a word above a host row, since all addresses extend consistently.

To check columns, charge each exterior component by choosing a spanning tree and one edge to $L$. Use constant tables on all omitted edges, zero except for these trees and links. Solve from leaves to the links so that all exterior vertices are satisfied, independently of the addresses. The resulting adjusted charge on $L$ is odd by summing the exterior equations. Use the active tables for that charge. Even an omitted edge between two vertices in $L$ is harmless with constant zero table. Each substituted column lies below the resulting host column. By charge independence and monotonicity of the substitution this also handles every legal extended input on $L$.

**Two continuations.** Take an optimal one-NOT circuit, with producer $g$ and continuations $`F_0\le F_1`$ from cutting all uses of the NOT to zero or one. The producer and both continuations are monotone. With zero NOTs simply apply the substitution on $H$.

1. Apply the substitution on $H$ without fixed addresses. If $g$ is one on every substituted row, $`F_0`$ accepts these rows. It rejects every substituted column since it is bounded above by the true output. Use $`F_0`$ on $H$.
2. Otherwise save one substituted row with $`g=0`$, hence an assignment on all edges of $H$. For **each** component $L$ of $`K-T`$, substitute on $L$ with exactly those saved addresses fixed. Every resulting word lies below the saved row, even where $L$ and $H$ meet at a vertex. Consequently $`g=0`$ on this image and $`F_1`$ is correct there.

Each returned circuit costs at most $`C_1(G)`$. It keeps at most the original binary gates, regardless of shared subcomputations, and uses only constants and wires in the substitution. No test for the saved assignment or gate for a choice between cases is required. The choice is a nonuniform design decision.

**Reverse conversion.** More generally, delete a set of $h$ edges from any connected $K$, obtaining components $`L_1,\ldots,L_r`$. For each assignment to the deleted edges feed component circuits the slices of the original ports at those addresses. AND their answers for that assignment. OR the $`2^h`$ answers. On a raw row use its actual deleted addresses. On a raw column each assignment gives adjusted component charges by adding the selected deleted table values at each incident end. Even a deleted edge inside one remaining component contributes at both ends. The total stays odd, so some component has odd charge and rejects. Every other component output may be arbitrary. Monotonicity gives both closures. Counting all copies and binary aggregations gives

```math
M(K)\ \le\ 2^h\sum_{i=1}^r M(L_i).
```

The saved addresses in step 2 occur only in the host substitution that produces each component circuit. They do **not** constrain the slices used in this recombination. This proves the bound for all outputs, including cases where different assignments rely on different rejecting components.

## What a polynomial comparison needs

For example suppose each graph in a bounded-degree expander family has such $H,K$ with $`M(H),M(K)\ge M(G)^\eta`$ and $`h+\log_2 r\le ( \eta-\epsilon )\log_2 M(G)`$ for fixed $`0\lt\epsilon\le\eta`$. Then $`M(G)\le N(G)^{1/\epsilon}`$. It also suffices to have $`h=O(\log N(G))`$ with any positive fixed $`\eta`$, since the whole recombination factor can then be charged to $N(G)$. The constants must be uniform given degree and expansion bounds. This is a relative criterion even if the true exponent of monotone complexity is unknown.

At `467830140a56f863779f8974894887f7a23b3aee` [GLOBAL](../l2-global/evidence.md) obtains $`\log_2 N(G)=\Omega(v/\log v)`$ on all the specified expanders using external lifting and minor premises. Row enumeration gives $`\log_2 M(G)=O(v)`$ at bounded degree. This leaves the factor $`O(\log v)`$ in the log comparison. The overlap criterion permits $`O(v/\log v)`$ common edges under those premises. It does not supply two subgraphs retaining a power. A failure at a specified partition would still leave other subgraphs and unrestricted redesign available.
