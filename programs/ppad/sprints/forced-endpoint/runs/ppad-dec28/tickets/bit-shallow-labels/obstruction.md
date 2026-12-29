# Depth with limited copying and two formula lower bounds

GEOMETRY · Candidate evidence for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

Use the [fixed layout and print](layout.md) at `b032af31313263163d726271e93b688568b3bc95`, with the [parent placement](../bit-simplex/geometry.md) at `64e8ee8daecb756571a0202b1e0dd341d5f2e679`. The parameters are the raw printed names and tables. A circuit gets those bits and both coordinates together, deterministically and exactly. No preprocessing or additional advice about the particular instance is available. Nonuniformity by length is allowed. Take $K$ fixed and $m$ large.

* **Generating labels.** Require just that a diagonal tile $`Q_{vv}`$ for nonzero $v$ contains a full triangle exactly when $v$ is an endpoint. Even if required only on unique blue instances, for $`K\ge1`$ any pair of Boolean formulas for the labels needs $`\Omega(m^2)`$ occurrences of printed **name** bits. All interior labels may be redesigned. With fixed test locations the same bound holds on unique instances covering both colours at $`K\ge2`$.
* **Bounded branching.** Require the signed bijection with that tile placement, with a constant number of raw incidences per parameter. With fan-in cap $b$ and internal fan-out cap $F$, each at least two, the optimal depth up to constant factors is $`1+\log_b m+\log_F m`$. An absent cap contributes zero. This holds even restricting to unique blue instances. The upper bound works on every valid source. The gate basis is AND, OR, NOT.
* **Deciding the bit.** For $`K\ge2`$ any Boolean formula for the common bit, even just on unique instances, needs $`\Omega(m^2\log m)`$ name leaves. The bound transfers to deciding the common half from the specialized whole print. This last family has moving sinks. It gives a different test from evaluating a label.

Here a formula is a tree, with leaves also counted across the two outputs. Allow unrestricted depth, arbitrary binary Boolean gates, NOT and unbounded AND and OR. Count each occurrence, including under negation. In the circuit statement fan-out counts wires with multiplicity, including output ports. All conclusions concern exact answers on the stated promise for **every** completion outside it.

## What can one block of names express?

Mark a block of printed positions. Freeze all variables outside it in some way and evaluate the resulting function on a common set of allowed block settings. Call the resulting list of bits a profile. Both the legal settings and the outside assignments may be chosen for this particular block. Every combination used below satisfies the promise.

If the formula has $s$ marked leaves and $s=0$, there are at most two profiles. Otherwise there are at most $`4^{2s-1}`$. Binarize AND and OR without adding marked leaves. Retain paths from marked leaves to the root. There are $s-1$ binary forks with both children retained. The chain above each leaf or fork, ending before the next fork or at the output, acts as a unary Boolean map once outside variables have been fixed. Empty chains give the identity. There are $2s-1$ such chains and four possible unary maps on each. Everything else, including which literal occurs at each leaf, is fixed. Thus $R\gt2$ profiles cost at least $`(\log_2 R)/4`$ marked leaves. Costs for disjoint blocks add even if the outside assignments used to exhibit them are different.

For the label test take an OR over the $512$ triangles of a single tile. Test all six permutations of the three labels on the three vertices in each triangle. Each such vertex test needs at most one copy of each output formula for its fixed two-bit code. Thus this auxiliary formula uses at most $`512\cdot6\cdot3=9216`$ copies of each formula. Supply **separate coordinate variables** to the copies. Fix them outside the marked block to the vertices of the tile being tested. Only these consistent settings are used. The tile may consequently depend on the outside assignment, though it must be independent of the query within the block. This distinction matters for the first construction.

## One-input maps

Use $m=2n+2$ bits, comprising colour, a tag, $n$ data positions and $n$ slots. Fix slot $r$ and arbitrary data $`z\in\{0,1\}^n`$. Let $a$ have tag one, data $z$ and everything else zero. Write $`e_r`$ for the corresponding slot unit vector. With $j$ a data position, set

```math
S(x)=a\oplus x_j e_r,\qquad P(y)=y_r a.
```

Every output is constant or a projection. The only tails of mutual edges solve $`x=x_j a`$. Thus there is always $`0\to a`$ and precisely when $`z_j=1`$ there is also $`a\to a\oplus e_r`$. No other edge or loop occurs. The start satisfies $P(0)=0$ and the unique other endpoint is blue. Tile $`Q_{aa}`$ is occupied exactly when $`z_j=0`$.

Mark the first printed name of $`S_r`$. Its legal settings here are the indices of the $n$ data positions. For each $z$, the rest of the print and all triangle coordinates for tile $`Q_{aa}`$ are fixed independently of $j$. The $`2^n`$ choices of $z$ give $`2^n`$ different profiles. Repeat for the $n$ disjoint slot names. Dividing the block bound by the constant cost of the tile test proves $`\Omega(m^2)`$ name occurrences. In particular some name bit is read $`\Omega(m/\log m)`$ times. The common bit alone is constant on this family.

There is also a fixed-location test at locality one if extra blue endpoints are allowed. Add a separate bit with unit vector $`e_H`$. Use $S(x)=a$ when $`x_r=1`$ and $`S(x)=e_H`$ otherwise, and $`P(y)=y_j e_r`$. The only possible tails are zero and $`e_r`$. The edges are $`0\to e_H`$ and, exactly when $`z_j=1`$, $`e_r\to a`$. Tile $`Q_{e_r e_r}`$ detects a negative triangle on the parent layout. Vary the first name of $`P_r`$ instead to get the same count.

## A fixed tile with uniqueness and two colours

Use $m=2n+4$, comprising colour $d$, three bits $A,B,C$, data $u$ and $n$ slots. Fix active slot $r$ with bit $`\rho`$. Both maps set all inactive slots to zero. Suppress them in the formulas. Let $z$ be any data word and $j$ a data position.

```math
\begin{aligned}
S(d,A,B,C,u,\rho)&=(\rho,\neg(A\lor B),A,B,(\neg B)z,u_j\oplus\rho),\\[0pt]
P(d,A,B,C,u,\rho)&=(0,B\land\neg C,C\land\neg\rho,0,(B\lor C)z,C\land d).
\end{aligned}
```

The bits of $z$ are constants in the tables. Both maps have locality at most two. In $P(S(x))=x$, colour and $C$ vanish, $`A=A\land\neg B`$, $`u=(A\lor B)z`$, $`\rho=B\land\rho`$ and $`B=B\land\neg(u_j\oplus\rho)`$. In particular at $B=1$ the last test forces the residual to vanish. The three choices of $A,B$ that remain give exactly the three tails on the following path, where $`c=z_j`$.

```math
0\ \longrightarrow\ (0,1,0,0,z,0)\space
\longrightarrow\ (0,0,1,0,z,c)\space
\longrightarrow\ (c,0,0,1,0,0).
```

Substitution gives all three edges and $P(0)=0$. The unique noninitial endpoint is the displayed sink. The two possible sink vertices are independent of $r,z,j$. Testing the red tile gives $`z_j`$. For each $r$ mark just the first name of $`S_r`$. All remaining bits can be fixed independently of $j$. The same disjoint blocks and profile count as above apply. Here the test can pin literal coordinates once for the entire family.

For larger fixed $K$ use dummy inputs with fixed names and ignored table dimensions. To cover every sufficiently large $m$, choose the largest $n$ fitting the specified fields and append zero bits. Set these outputs to zero in both maps and never read them. Any mutual edge has both ends zero there, the colour stays first and $`n=\Theta(m)`$.

## Tight depth order for preserving the placement

Suppose each parameter feeds at most $p$ wires in total, including every raw copy. Unfold both outputs into trees. A slot can occur at most $`pF^D`$ times for depth $D$, by counting choices of its first wire and subsequent outgoing wires along a path to an output. Consequently

```math
pF^D=\Omega(m/\log m)
```

by the unique blue family. This is the obstruction to replacing the shared buffers of [the construction](layout.md) by bounded copying at all levels. With $p$ constant it implies $`D=\Omega(\log_F m)`$. Arbitrary fan-out at gates defeats this inference even for one raw wire per slot.

For the fan-in obstruction one can let the labeller change all interior labels. For every nonzero blue $v$ use constant $S(x)=v$ and $P(x)=0$. The only edge is $`0\to v`$. Distinct $v$ require distinct unique full triangles by placement. Let $t$ count the coordinate positions used in the two output cones of the fixed circuit. For each chosen triangle record its three vertices in a fixed order. At an interior vertex record only the projection to those $t$ bits. Even allowing a free fixed outer boundary override, one of three special symbols suffices for any boundary vertex. Equal triples for two triangles would force identical triples of labels for either fixed description, contradicting uniqueness. Hence

```math
2^{m-1}-1\ \le\ (2^t+3)^3,\qquad t\le 2b^D.
```

Thus $`t=\Omega(m)`$ and $`D=\Omega(\log_b m)`$ up to an additive constant. At least one gate is needed for large $m$. The maximum of the three lower bounds suffices for their sum up to constants. The argument also works for any fixed inverse that forces distinct geometric answers for these singleton instances. The parent already observed coordinate sensitivity for its exact labelling.

For the matching upper bound, start with [the shared layout](layout.md). First balance each large AND or OR as a tree with at most $b$ children per gate. Then distribute the original gate outputs and pins along balanced trees of double negations with at most $F$ branches per node. Each original edge charges only constantly many new gates and wires in aggregate. The intermediate gates internal to the first kind of tree have fan-out one. Between two original layers the added depth is at most $`O(1+\log_b(W+2)+\log_F(W+2))`$, where $W$ is the original wire count. The original depth is constant and $`W=O_K(m^2)`$. The resulting depth has the asserted order. This keeps one outgoing wire per parameter and $`O_K(m^2\log(m+1))`$ printed bits. In particular, with unbounded fan-in and constant parameter incidence, constant depth is possible exactly when the fan-out allowance is at least $`m^\epsilon`$ for some fixed $`\epsilon\gt0`$ and all large lengths.

## A stronger formula test for the decision

For locality two there is a separate family with $m=5n+1$ and $n\ge6$. Write $`[n]=\{1,\ldots,n\}`$, $`T=\{3,\ldots,n-2\}`$. Choose an arbitrary function $`f:[n]\to T`$, an active register $`r\in[n]`$ and a query $`(k,j)\in[n]\times T`$. The fields are colour $d$, two words $X,Y$ of length $n$, and $n$ triples of bits. Write the active triple as $V,W,G$. Both maps output zero in every inactive triple. In each column use the same input field notation for that map's argument.

| Field | Output of $S$ | Output of $P$ |
|---|---|---|
| $d$ | $V$ | $W$ |
| $`X_i`$ | $1$ for $i=1$, else $`X_{i-1}\lor X_i`$ | $`X_{i+1}`$ for $i\lt n$, else $0$ |
| $`Y_i`$ | $`X_{f(i)-1}`$ | $`X_{f(i)+1}`$ |
| $V$ | $`X_{j-2}`$ | $`X_j`$ |
| $W$ | $`X_j`$ | $`X_{j+2}`$ |
| $G$ | $`Y_k\land\neg G`$ | $G$ |

**Entire mutual relation.** A tail solves $P(S(x))=x$. This forces $`X_n=0`$ and $`X_i=X_i\lor X_{i+1}`$ for $i\lt n$. Thus $X$ is a prefix of $t$ ones followed by zeros with $0\le t\lt n$. The successor extends it by one. Substitution in the other coordinates forces

```math
Y_i=[f(i)\le t],\quad V=[j-1\le t],\quad W=[j+1\le t],\quad
d=[j\le t],\quad G=Y_k\land\neg G.
```

The last equation is solvable precisely when $`t\lt f(k)`$, then $G=0$. Define stage $t$ by those first four formulas, its prefix and $G=0$. For $`0\le t\lt f(k)`$, applying $S$ to stage $t$ yields stage $t+1$ and applying $P$ to that stage recovers stage $t$. These are all mutual edges. Stage zero is zero, $P(0)=0$, and all stages are distinct by their prefixes. Hence every other vertex outside this path is isolated. The only noninitial endpoint is the sink at stage $`f(k)`$, with colour $`[j\le f(k)]`$.

**Many profiles.** For each active $r$ mark the first name in each of the five rows $`S_V,P_V,S_W,P_W,S_G`$ of that triple. Only these names vary when changing $k,j$. Use the joint assignments corresponding to the queries above. Repeated or correlated addresses within the block are allowed. For fixed $r$ all remaining printed bits can be chosen as a function of $f$ alone. Any two different $f$ give different profiles. Take $k$ where they differ and $j$ the larger value there. Every query for either function has a unique endpoint. There are therefore $`(n-4)^n`$ profiles on each of $n$ disjoint blocks of $5h$ name bits apiece. The leaf bound gives

```math
\Omega(n^2\log n)=\Omega(m^2\log m)=\Omega_K(N^2/\log N)
```

occurrences of printed names in **any** formula deciding the bit. As before, padding covers all large lengths and all fixed $K\ge2$. Some name bit occurs $`\Omega(m)`$ times. This counts only occurrences at the named input positions, allowing arbitrary auxiliary work on the other inputs.

**Transfer to the geometric decision.** In the [specialized printed circuit](layout.md), the $N$ live slots are a projection of the input and all other positions are fixed constants. Substituting these constants and literals into any formula deciding the half of the unique full triangle gives exactly a formula for the bit on the above family. This uses the parent all-triangle claim. Each surviving leaf corresponds to a slot occurrence, with no cost to evaluate a generated gate. Therefore these same lower bounds apply to **live slot occurrences** in a formula reading the entire geometric print. At this layout's total print length $`B=\Theta_K(m^2\log m)`$ the size bound is linear in $B$. The physical sink location in the prefix family can vary with the query, so this argument gives no corresponding stronger estimate for the pointwise label formulas.

The same path counting argument for a decision circuit on the literal slots yields $`pF^D=\Omega(m)`$. Unrestricted sharing defeats the conversion from occurrences in a tree to physical gates. Both formula bounds are polynomial. The existence of a polynomial-time separator remains open.

This use of disjoint blocks already reaches the order available from summing log profile counts in $N$ input bits. For a block of $t$ bits there are at most $`2^{2^t}`$ profiles by truth tables and at most $`2^N`$ by outside assignments. All nonempty blocks smaller than $`(\log_2 N)/2`$ contribute at most $`N\sqrt N`$ in total. At most $`2N/\log_2 N`$ larger blocks can occur and each adds at most $N$. A change of disjoint partition alone therefore cannot yield a superpolynomial lower bound.

## Evidence, prior work and next test

The subfunction argument is classical. Compare Beame, Grosshans, McKenzie and Segoufin, [arXiv:1608.01932v1](https://arxiv.org/pdf/1608.01932v1#page=29), Proposition 8.1 and proof for formulas, [Lemma 2.5](https://arxiv.org/pdf/1608.01932v1#page=6) for indirect storage access, and [Proposition 8.2 and Theorem 8.4](https://arxiv.org/pdf/1608.01932v1#page=30) for the order and limits of the method. The deductions here put the varying names in disjoint rows of local tables and force the whole graph to meet the promise. The constant tile test and literal-slot substitution are distinct ways to transport that count.

I authored the parent construction. Before comparisons I expected a shallow layout and an obstruction to copying without sharing. I recorded the fixed-terminal data query prediction before testing it, then the moving prefix prediction and the unique unary variant before their respective tests. The first prefix prediction used the opposite inequality. The stages implement $`[j\le f(k)]`$, which still distinguishes every pair of functions. This is a candidate proof without independent review.

Scoped, semantic and academic searches included Sperner, PPAD, constant depth, Nečiporuk and indirect storage access. The [layout note](layout.md) and [parent comparison](../bit-simplex/geometry.md) give the geometric sources and versions. The local academic checks used S2AG CS v2 of 10 November 2026, arXiv 316 with changes through 25 December, and Crossref to arXiv of July 2026. Citation checks under the Beame et al. [preprint](https://arxiv.org/abs/1608.01932) and [published identifier](https://doi.org/10.1145/3013516) returned four incoming and no outgoing edges in the subset. The Chen–Deng journal identifier did not resolve there and the Liao, Sotiraki and Zampetakis preprint had only metadata in this subset. A local index warned of staleness. Locators use the inspected preprints, with possible edition differences unresolved. Priority is open.

[Binary print checks](check_print.py) write and parse seven complete templates, testing individual slot flips for the four smallest. At $`m=65,K=2`$ the $4116173$ bits include $2340$ live slots. A reverse path count on this particular layout gives $113272136640$ parameter leaves and up to $65763360$ copies of a single slot in the two trees obtained by literal unfolding. These large counts describe that expansion only. The lower bounds above allow the formulas to be optimized from scratch.

[Finite checks](controls.py) compare all mutual edges, including possible loops, to the claimed lists. They also check disjoint blocks, independence of outside settings from the query, independence of the query bits from the outside word, and distinct profiles. Both proposals force inactive slots to zero. Thus enumerating the active assignments suffices to check all possible tails. Tile checks evaluate the actual fixed layout with the parent's signed square test.

| Family | Instances | Profiles per block | Diagonal tiles sampled |
|---|---:|---:|---:|
| Unary, fixed slot tile | 72 | 8 | 4 |
| Unary, unique blue endpoint | 72 | 8 | 4 |
| Three edges | 72 | 8 | 4 |
| Prefix | 4608 | 64 | 4 |

[Tags.lean](Tags.lean) proves `start` and `edges` for the active three-edge graph. [Prefix.lean](Prefix.lean) proves `source`, `mutual_iff`, `answer` and `profiles` for the active prefix graph with a zero-based array extended by zeros. The range $`j+2\le n`$ keeps the printed names legal. Lean 4.19.0 reports `propext` and `Quot.sound` for `start`, `source` and `profiles`, and additionally `Classical.choice` for `edges`, `mutual_iff` and `answer`. The embedding of active fields into the print, unary examples, counting argument, geometry transfer and resource bounds here are hand proofs.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shallow-labels
python3 -B "$d/check_print.py"
python3 -B "$d/controls.py"
(cd lean && ~/.elan/bin/lean "../$d/Tags.lean" && ~/.elan/bin/lean "../$d/Prefix.lean")
node graph/github_math.cjs "$d/layout.md" "$d/obstruction.md"
```

A distinct next test is to minimize **name occurrences in trees** for generating these labels when locality is two and depth is unrestricted. The lower bound is quadratic, while directly unfolding the displayed circuit uses $`O_K(m^3\log m)`$ total parameter leaves. Test whether regrouping the repeated selections in the two mutuality predicates removes that gap. An independent check should first try to break the block counts with outside-dependent tile coordinates and malformed non-prefix states.
