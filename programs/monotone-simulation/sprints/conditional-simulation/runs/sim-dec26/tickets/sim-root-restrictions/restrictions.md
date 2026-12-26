# Which lengths inherit the ordinary source?

**ROOT · family · conditional derivation.** Write $C$ for minimum exact single-output size in the [shared basis](../../../../../../../negation-bounds.md) of binary AND and OR and unary NOT, including input NOTs. Each gate of the nonuniform DAG costs one. Constants, wires and fan-out are free. All logs are binary. Assume a fixed $A$ with $`C(F_n)\le n^A`$ eventually for the fixed K3 family. Every restriction below uses constants and relabels distinct remaining inputs. It preserves a NOT cap if supplied. Adding ignored inputs costs nothing.

## Direct restrictions at length $n$

Use [Kardeş v1, (1), (6) and Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7), with $`\varepsilon=1`$. At each sufficiently large length set

```math
\begin{aligned}
L&=\log n,\quad m=\min\{p\text{ prime}:p\ge L^2(\log L)^3\},\\[0pt]
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
j=\lfloor\log(Q/m)\rfloor,\quad b=m(2^j-1),\\[0pt]
F_n(X,Y,Z,I)&=\mathrm{Maj}_3(T_{j-1}(X),T_{j-1}(Y),H_w(Z)).
\end{aligned}
```

Here $`H_w`$ asks for a clique of size at least $`\lceil w/2\rceil`$ on the $Q$ labelled edge bits. The $I$ block has $`n-2b-Q`$ ignored bits. Undefined small lengths are zero. Keep the exact seed $`h_m`$ at this length, with the same fixed admissible integer choices $`c,k`$ in every occurrence. All arguments work for every such choice. There is no appeal to consistency after recomputing parameters at a different ambient length.

In [Section 3, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) the seed accepts when some polynomial of degree below $c$ over $`\mathbb F_m`$ has image $S$ on $`1,\ldots,k`$ with $`2|S|\ge k`$ and all positions in $S$ set. Here $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$. The identity polynomial witnesses the all-one endpoint eventually, and the empty support fails. The same endpoints hold for $`H_w`$ and for every tree by induction. Start with $`T_0=h_m`$. Each next majority combines two disjoint copies of the previous tree and a fresh seed.

| Retained function | Values fixed on the other blocks | Free length |
|---|---|---|
| Root graph test | $`X=1^b,\ Y=0^b`$ | $Q$ |
| Left tree | $`Y=0^b,\ Z=1^Q`$ | $b$ |
| Right tree | $`X=1^b,\ Z=0^Q`$ | $b$ |
| Any selected descendant, including a fresh seed | At each ancestor set one off-path child to all ones and the other to all zeros | $`B_i=m(2^{i+1}-1)`$ for $`T_i`$ |

In each row discard $I$ or leave it free. These substitutions use $`\mathrm{Maj}_3(u,0,1)=u`$. They cost no gates even if the given circuit shares arbitrary internal signals across blocks. They give separate copies of size at most $`n^A`$. Three simultaneous outputs can always be bought for $`3n^A`$ by duplication. No internal gate need equal a child.

Since $`Q\sim n/16`$ and $`Q/2-m\lt b\le Q-m`$, each first-level bound is also $`O_A(\ell^A)`$ in its own length $`\ell`$. Moreover $`2b+Q\le3Q\le3n/16`$. For **every** sufficiently large vertex count $v$ take $`n=8v^2`$, so $w=v$. For $`N=\binom v2`$,

```math
C(H_v)\le (8v^2)^A=\left(\frac{16v}{v-1}N\right)^A.
```

This gives one degree on all triangular lengths, with zero elsewhere by convention. In particular $`A\ge1`$ is forced, since each edge is relevant (use a clique of threshold size with just that edge missing and isolate the other vertices). A binary circuit with $N$ relevant inputs needs at least $N-1$ combining gates by connectivity.

The same numerical conversion fails at $`i=0`$. The direct bound $`n^A`$ exceeds every fixed power of the polylogarithmic $m$. A smaller K3 tree would use its own prime and depth. Even if its prime coincides, attaining prime $m$ requires $`\log n=\Omega(\sqrt m/(\log m)^{3/2})`$ by the prime bound in Theorem 3.2. Re-embedding via the **graph** test avoids this loss.

## A separate restriction for every small tree

The following version of the [compatibility graph in Kardeş, Lemma 4.1](https://arxiv.org/pdf/2612.00464v1#page=8) keeps exactly one graph edge per data coordinate. That lemma uses a matching seed. Here the graph has to check a different witness.

First take any increasing bit on $B$ inputs of the form

```math
f(x)=1\quad\Longleftrightarrow\quad
\exists y\in\{0,1\}^B,\ z\quad y\le x\ \land\ V(y,z)=1 ,
```

where $V$ has a bounded fan-in Boolean description with $s$ gates. Use one part for each gate with its constant number of consistent local Boolean assignments, including its output wire. Add a constraint requiring the final bit to be one. Include a two-vertex part for each $`y_a`$, and a singleton anchor. No edges within parts. Between parts join exactly consistent assignments to common wires, except that the edge from the anchor to the choice $`y_a=1`$ is the free bit $`x_a`$. All other edges are constants. Each input occurs on one edge only.

With $p$ parts on $U=O(B+s+1)$ vertices, a $p$-clique is exactly a legal accepting assignment. It must take one vertex per part, so agreement defines a global assignment and the anchor enforces $`y\le x`$. Conversely a witness supplies that clique. Add $`(U-2p)_+`$ vertices joined to one another and the entire old graph, or $`(2p-U)_+`$ isolated vertices, as appropriate. The resulting vertex count $`v'=2\max(p,U-p)`$ has half threshold $`p+(U-2p)_+`$. Thus $f$ is a restriction of $`H_{v'}`$, hence of $`F_{8(v')^2}`$. We use this for growing $B$ and $`p\ge2`$.

**Seed verifier.** Let $z$ describe the coefficients, range-check them and form the $k$ evaluations in binary. Each Horner step with a fixed argument costs $`O(\log^2 m)`$ Boolean gates by shifted addition and binary modular reduction (one comparison and conditional subtraction per incoming bit). The $`O(kc)`$ steps together cost $`O(m\log m)`$. For each evaluation, all $m$ value indicators cost $O(m)$ by a binary tree of prefix tests on $`\lceil\log m\rceil`$ bits. OR across evaluations to get each image indicator. Test inclusion in $y$ and require at least $`\lceil k/2\rceil`$ distinct indicators by the prefix threshold recurrence, at cost $O(mk)$. Total $`s=O(m^{3/2})`$. These are constraints on witnesses inside the graph. No input-dependent preprocessing is being supplied to the restricted circuit.

**Trees.** On $`B=B_i`$ bits, give each seed block its own witness and acceptance flag, making invalid witnesses produce zero. Feed these flags through the same positive majority tree, at linear cost in the number of blocks. On $`y\le x`$ every flag is bounded above by the corresponding true seed on $x$. For $y=x$ the witnesses of all true seeds coexist, since the choices are private. Thus the existential description is exact with $`s=O(B\sqrt m)`$. The graph and length bounds are

```math
v'=O(B\sqrt m),\qquad
8(v')^2=O(B^2m),\qquad
C(T_i)\le O_A((B^2m)^A)\le O_A(B^{3A}).
```

This holds simultaneously as a bound for **every** permitted $m,i$, including the seed. It never needs the small source at length $`8(v')^2`$ to have prime $m$. Its recursive branches are set to opposite endpoints. Alternatively, buying a separate copy of the local seed circuit for each block gives $`O_A((B/m)(m^{3A}+1))`$ gates, often less. This last assembly spends gates. In particular, an ordinary polynomial source for native HC also suffices for ordinary polynomial K3 by this assembly and the graph root.

## Padding and the boundary of the assertion

For any one of these functions on $`\ell`$ bits, its extension to $`P\ge\ell`$ inputs by ignoring coordinates has **the same** minimum size, even under a fixed NOT cap. Discard wires one way and set the extras to zero the other. Thus the displayed bounds extend, for example, to $`P=4\ell`$, and one common bound $`O_A(P^{3A})`$ covers the entire list. Increasing the exponent by one absorbs fixed constants eventually. The original K3 and the graph retain $`O_A(P^A)`$. A padded copy of $`F_n`$ need not equal $`F_P`$.

Arbitrary restrictions with no relation between ambient and live lengths admit no such general conversion. In fact every increasing $B$-bit function occurs by taking $V(y)=f(y)$ in the graph above with its full positive DNF, allowing very large $U$. Already the upward closures of subsets of the middle layer give $`2^{\binom B{\lfloor B/2\rfloor}}`$ functions. At any fixed degree $d$ only $`2^{O_d((B^d+1)\log B)}`$ circuits of size at most $`B^d`$ exist by listing gate types and predecessors. Thus the lengths and structure of the named descendants matter.

These ordinary sources give no specified monotone behavior on a weight interval. In particular, ignoring wires in an ordinary circuit does not supply a positive circuit on a growing middle interval of the padded function. The separate question is which blocks still need that hypothesis or a different way to share inversions.
