# What a polynomial reverse simulation would imply

**WIDTH · sharing · candidate.** Take the [NNF and NBP conventions](simulation.md#statement). All statements here are about families of total functions. Polynomial bounds are in the number of inputs, with arbitrary nonuniform design and no obligation to follow a particular traversal.

Write $`\mathrm{SAC}^1`$ for nonuniform polynomial-size logarithmic-depth NNF with unbounded OR and binary AND. Write $`\mathrm{NL}/\mathrm{poly}`$ for polynomial-size NBPs with rereads. The latter convention follows by using a program as advice and remembering a vertex, or by layering the polynomially many configurations of an advised logarithmic-space machine. A shortest accepting path repeats no configuration. Read-only advice is fixed at each length and each transition uses at most one input bit, after splitting tests if necessary.

**Equivalence.** Each of the following universal statements implies all the others.

1. $`\mathrm{SAC}^1=\mathrm{NL}/\mathrm{poly}`$ in the above nonuniform convention.
2. Polynomial-size syntactically disjoint NNF always has polynomial-size NBPs, even if the simulation theorem is assumed only for logarithmic-depth NNF with unbounded OR.
3. Polynomial-size NNF with syntactic intersection at most one at each AND always has polynomial-size NBPs, with no depth bound.
4. Polynomial-size NNF satisfying the polynomial growth condition below with $`h\le b=O(\log(n+2))`$ always has polynomial-size NBPs.

In particular a universal polynomial simulation for the **semantic** overlap-one model would settle (1). The reverse direction proved here requires an extra condition. It does not resolve (1) or force a cost on unrestricted separators.

## Lift and identification

NBPs belong to the circuit class by repeated squaring of Boolean reachability. Start with arcs passing their tests and identity pairs. For each ordered pair OR over middle vertices the AND of the two previous relations. After $`\lceil\log_2\max(2,V)\rceil`$ rounds on $V$ vertices this detects every accepting path. Size is polynomial even counting wires.

Conversely start with a circuit of size $s$ and AND-depth $d$ in $`\mathrm{SAC}^1`$. Give each gate a copy for each reachable word of length at most $d$ describing the successive AND turns taken on a physical dependency path from the root. OR edges preserve the word. The two AND edges append zero and one respectively. A literal of position $i$ at word $w$ reads the new variable $`(i,w)`$, with the same sign. All variables below the first child have prefix $`w0`$ in their word, all below the second have prefix $`w1`$. This proves syntactic disjointness even with reconvergence at OR. There are at most $`2^{d+1}-1`$ words. Size including the input banks is $`O((n+s)2^d)`$, polynomial, and depth is unchanged.

On the diagonal identifying every $`(i,w)`$ with $i$ the answer is the original function. A polynomial-size NBP on the lift restricts by relabelling its arcs to an equally small NBP on that diagonal. This last step uses the freedom to reread. For families, pad the lifted input counts up to a common strictly increasing polynomial in $n$ and use constants at other lengths. This proves (2) implies (1). Implications (4) to (3) to (2) follow from the scopes below. No assertion about logspace-uniform conversion is needed.

## A sufficient growth bound

For each gate choose a set $`S_g`$ containing its essential positions. At AND require the two sets of its children to intersect on at most $h$ sites. Permit nonnested sets. Take $`b\ge\max(1,h)`$, and replace any gate with $`|S_g|\le b`$ by a terminal testing its truth table on those positions. Treat original literals and constants as terminals too. Each terminal has a polynomial-size, depth $`O(1+\log b)`$ circuit using one balanced literal conjunction per true row followed by OR. Measure proof trees first with these tests atomic.

Give terminals mass zero and other gates mass $`m_g=|S_g|-h\ge1`$. For each nonterminal let

```math
 \lambda_g=\max\left\{1,\frac{L_g}{m_g}\right\},\qquad
 L_g=\begin{cases}
 m_u+m_v & g=u\land v,\\[0pt]
 \max_{u\text{ child of }g}m_u & g\text{ an OR}.
 \end{cases}
```

Let $P$ be the maximum product of these factors along any path. The growth condition is $`P=n^{O(1)}`$ for some such choice. If all child sets lie inside their parent set, $`P=1`$. Indeed at AND with two nonterminal children, inclusion-exclusion gives $`|S_u|+|S_v|\le |S_g|+h`$, and one nonterminal child alone fits by nesting. This covers syntactic scopes. Even without nesting, a constant number of increases per path suffices since each factor is at most $`2n`$.

A successful proof tree chooses one child occurrence at OR, takes both at AND and ends in true tests. Give each occurrence its mass divided by the product of the factors of its strict ancestors. The sum of these adjusted masses at each distance from the root never increases, by the definition of $`L_g`$. A nonterminal contributes at least $`1/P`$. Thus at most $`Pn`$ nonterminals occur at any distance. With original depth at most $D$, any successful proof has at most

```math
 T=1+2Pn(D+1)
```

nodes, since each node other than the root has a nonterminal parent of fan-out at most two in the proof. This counts occurrences only to obtain a depth reduction. Repeated proof occurrences are never charged as separate source gates.

## Balancing the certificates

Here are details of the polynomial proof-size step in the style of [Venkateswaran](https://doi.org/10.1016/0022-0000(91)90020-6). They avoid any uniformity assumption about finding the scopes.

Use full tests indexed by a root gate and context tests indexed by a root and a designated hole gate. A context is a successful proof with one occurrence left unchecked, the hole. Size counts all nonhole occurrences. Tests at threshold $t$ are sound at arbitrary size and complete through size $t$. At $`t=1`$ use the terminal tests for full proofs. For contexts use identity holes and single OR steps. In each new layer carry forward all existing tests. Raise the threshold to $`t'=t+\lceil t/2\rceil`$ in two stages.

* **Full proofs first.** OR over choices of the cut gate, joining an old context to an old full proof by AND. For a proof of size in $`(t,t']`$, follow a largest child until its size first drops to at most $t$. Its parent has size at least $`t+1`$ and at most two children. Thus this subtree has at least $`\lceil t/2\rceil`$ nodes. The context left over has size at most $t$.
* **Then contexts.** On the spine from root to hole give each nonhole occurrence weight one plus the size of any off-spine subtree there. In a nonempty context of size at most $`t'`$ choose the first occurrence where cumulative weight reaches half the total. Strictly before and strictly after it, weights sum on each side to at most $`\lfloor t'/2\rfloor\le t`$. OR over possible central wires on this spine. Join the two old contexts by that wire, requiring also the new full test for the other child at an AND. Its size allowance is $`t'`$ because this side subtree can be large. The two contexts run from root to the central gate and from its selected child to the original hole. At an OR there is no side test.

Each expression glues actual certificates, so accepting larger certificates early creates no false positives. All conjunctions use at most two binary levels. Each threshold needs $`O(s^3)`$ wires or fewer, from the choices of roots, holes and cuts. After $`O(1+\log T)`$ thresholds the full root test decides the function. The depth including table expansion is $`O(1+\log T+\log b)`$. This proves (1) implies (4).

Allowing one output complement by length does not change the unrestricted polynomial NBP comparison. For completeness, topologically number the vertices of a program with the start first and a single accepting sink last. Keep the exact number reachable among the first $j$ vertices. To process vertex $`j+1`$, scan the prefix again, guessing a subset of that known size and witnessing reachability of each selected vertex by an actual path. The only successful subset is the reachable set. Check all arcs from each selected vertex to $`j+1`$ against their labels, recording whether any passes. This determines the new bit exactly and updates the count. Start with count one and accept if the last bit is zero. All scans, indices, counts and path lengths are polynomially bounded with a constant number of registers, hence polynomially many states after layering. This is ordinary inductive counting. It need not preserve a prescribed reading order.

## A separate route through projected functions

There is another sufficient restriction even if the original masses grow rapidly. At a gate $g$ reached with a set $B$ of active sites put $`p(x)=f_g(x|_B)`$ and let $R$ be the essential set of $p$. Start with all positions active. Since $`R\subseteq B\cap E_g`$, we have $`p(x)=f_g(x|_R)`$. Descend to **every** child with mask $R$. An internal projected function is exactly the AND or OR of these projected child functions. A literal becomes either the original literal or a constant. Every child has essential support inside its parent's new essential set. Sibling overlap at AND is still at most $h$.

Identify occurrences at the same physical gate with the same projected function. Their essential sets agree so the next masks agree, and the original topological order still works. For $`M_g`$ distinct projected functions at $g$, size is at most $`\sum_g (1+\deg(g))M_g`$, with degree counting child wires. Even the syntactic support of this new circuit lies within the corresponding essential set by induction from leaves. Consequently a polynomial bound on this sum yields a polynomial-size syntactic circuit and the class comparison applies. It also suffices that a gate loses only a bounded number of its original essential sites on any incoming route, since the omitted subset then has only polynomially many possibilities. This construction does not preserve the small stack count of [the other simulation](simulation.md#traversal).

**Adverse example.** Take $k$ pairs of independent positions $`x_i,t_i`$. Write $`C_i=\neg t_i\lor\neg x_i`$ and $`Z_i=\bigwedge_{j\lt i}C_j\land\bigwedge_{j\gt i}\neg x_j`$. Share prefix and suffix products, interpreting empty products as true. Define

```math
 \begin{aligned}
 P_0&=\bigwedge_{j=1}^k\neg x_j,\\[0pt]
 Q_i&=P_{i-1}\lor (x_i\land Z_i),\\[0pt]
 P_i&=(t_i\land P_{i-1})\lor(\neg t_i\land Q_i).
 \end{aligned}
```

Inductively $`P_{i-1}=\neg x_i\land Z_i`$ as functions, so $`Q_i=Z_i`$ and $`P_i=C_i\land Z_i`$. Every AND has disjoint essential inputs. The circuit has linear size. On $`x=0`$ every setting of $t$ selects an accepting route to the same physical $`P_0`$, going via $`Q_i`$ exactly when $`t_i=0`$. In the projection construction, at the choice for $i$, variable $`x_i`$ is still essential and no earlier index has been lost. The direct route keeps it and the route via $`Q_i`$ removes it, with all previously removed variables still set to zero. The $`2^k`$ resulting functions at $`P_0`$ are the distinct conjunctions of the retained negative literals. If stopping on constants, count just the $`2^k-1`$ nonempty subsets. For any fixed table threshold one may likewise count subsets larger than that threshold. Yet the output is the product of the disjoint $`C_i`$, with a linear-size deterministic program. The growth argument also applies directly with small factors, since a step at $`Q_i`$ can increase scope size by just one and the sizes along the chain are of order $k$.

Conversely, replace a conjunction $A$ on $k$ variables repeatedly by $`(A\land B)\lor(A\land\neg B)`$ with a common conjunction $B$ on $k$ other variables and its negation written as an OR of literals. Use $`h=0`$ and $`b=1`$ with $`k\ge2`$. With essential sets each wrapper doubles the mass ratio at the OR and $k$ wrappers give $`P\ge2^k`$. The projection construction sees the $B$ variables fixed to zero from the start and needs only one projection per gate. These are tests of the sufficient criteria on given circuits. Neither large number proves hardness under redesign.
