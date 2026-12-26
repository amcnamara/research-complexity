# Proof tables after changing the producer

A linear positive answer can coexist with exponential table cost, even when all choices of product order and all mixtures of them are allowed. Two results separate the roles of the language and of repeated input labels.

1. For the standard language testing the guard on the proof support, the obstruction holds for **every** producer, without any restriction on overlap.
2. For **any** sound language covering the pivotal positives the obstruction holds for arbitrary decomposable DAGs. It persists when even a small linear number of labels may occur on both sides of a proof cut. It suffices to find **one** such cut in one accepting proof per test input.

The count applies before any join test. Permitting missed products at zero extra price would not remove it. [A control](escape.md) shows why the overlap condition in the second result matters even for a producer computing the original positive cofactor exactly.

## Total source and target

Use a simple graph $`F=(V,E)`$ on $n$ vertices with $`e\ge1`$ edges and maximum degree $`\Delta`$. The input consists of $2n$ independent bits, a zero-port $`z_v`$ and a one-port $`o_v`$ per vertex. No promise is made. Put

```math
\begin{aligned}
D&=\bigwedge_{v\in V}(z_v\lor o_v),&
C&=\bigvee_{v\in V}(z_v\land o_v),\\[0pt]
G&=\bigvee_{uv\in E}(o_u\land o_v),&
H(x,q)&=D\land(C\lor q),\qquad f(x)=H(x,\neg G).
\end{aligned}
```

In the [transferred model](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) take one NOT and no retained history. Use exact nonuniform DAGs with free inputs, constants and wires, unrestricted depth and fan-out, binary AND and OR. Counting the guard, the source uses $`B=4n+2e-1`$ binary gates and one NOT. The zero cofactor $`A=D\land C`$ costs $`a=4n-1`$ binary gates. The one cofactor is $D$.

A word with exactly one port per vertex is an **orientation**. Identify it with the vertices $I$ using their one-ports. The positive pivotal words are exactly orientations of independent sets, since being pivotal requires $`D=1,C=0`$. On orientations, failing an edge test in $G$ means one of its zero-ports is present. Thus on the **whole** cube

```math
f=D\land\left(C\lor\bigwedge_{uv\in E}(z_u\lor z_v)\right).
```

This proves monotonicity and gives a positive DAG with $B$ binary gates. Every port is essential by deleting it from the empty-set or a singleton independent-set orientation. Both pins at the NOT fail, on the empty set and on an edge.

## One-language incidence matrices

Let $Q$ be any positive binary proof DAG on the raw bits and constants with $b$ binary gates. Its proof syntax is the one in [the transfer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#certifying-the-history). At an OR choose one tagged child, at an AND take both. A one constant has an empty-support proof and a zero has none. Different uses of one gate may take independent proofs. Write $K$ for a fixed set of complete proofs. Let $J$ be true when some proof in $K$ is enabled, meaning its port support is contained in the input word.

Assume only $`J\le f`$ on all words and $`J=1`$ at every positive pivot. These imply $`f=A\lor J`$. The usual agreement of $Q$ with $D$ below the guard is allowed, but the lower bound does not require it. Every accepted support itself enables its proof. In particular it contains a port at **every** vertex by soundness. On an orientation acceptance therefore requires the exact orientation as support. The default language accepts precisely proofs whose supports make $`G=0`$. The first result applies more generally whenever every accepted support makes $`G=0`$.

At a physical binary gate $v$ match subproofs $p$ with single-hole contexts $c$ of that gate. Include all occurrences, fixing the other occurrences in each context. The entry is one exactly for $`c[p]\in K`$. Let $`d_v`$ be the fewest all-one rectangles covering all ones of this matrix. A rectangle is any product of a row set and a column set. A prime-row table of width $`w_v`$ gives $`d_v\le w_v`$. For each prime take all rows containing it and all columns in it. Finite descent decomposes each row as a union of contained primes. The same bound holds for prime columns by transposition. Thus, with any mix and maximum width $w$,

```math
R=\sum_{v\ \mathrm{binary}}d_v\le\sum_v w_v\le bw .
```

This argument allows even arbitrary rectangle covers chosen separately at the gates. It never asks the covers to compose. No claim is made that one can compile arbitrary such covers efficiently.

## Balancing a proof occurrence

For $`X\subseteq V`$ with $`|X|\gt3(\Delta+1)`$, call $`T\subseteq V`$ balanced if

```math
|X|/3\le |X\cap T|\le 2|X|/3 .
```

Write $`\sigma_X`$ for the minimum over such cuts of the number of vertices sufficient to touch every edge between $T$ and its complement. For example, if every balanced cut crosses $h$ edges or more then $`\sigma_X\ge h/\Delta`$.

Use orientations of **maximal** independent sets $I$. Select any accepted proof enabled on one of these words. For any occurrence, let $L$ be the set of vertices whose one-ports occur in its subtree. Give it weight $`|X\cap N[L]|`$ where $`N[L]`$ contains $L$ and all its neighbors. This weight is at most $`\Delta+1`$ at a leaf and is $`|X|`$ at the root by maximality. At a selected OR it is unchanged. At a product the two dominated sets combine by union, even for repeated labels. Descend through a child of weight above $`2|X|/3`$ while possible. At the stopping product some child has at least $`|X|/3`$, and neither has more than $`2|X|/3`$. The chosen child must itself be binary. Set $`T=N[L]`$ there.

The occurrence gives an incidence $`(p,c)`$ at its physical gate. Write $`L(p)`$ and $`M(c)`$ for the one-ports inside the subproof and outside it. The latter set includes contributions from other uses of this gate. Then

```math
L(p)\cup M(c)=I,\qquad
N[L(p)]\cup N[M(c)]=V .
```

In particular the balance test concerns actual proofs. Neither a fixed variable order nor a fixed partition at the gate is required.

## One rectangle can omit many vertices

Group the selected incidences by gate and covering rectangle. Consider any nonempty subclass in which **every** splice $`c'[p]`$ between members has support with $`G=0`$. This holds automatically for the first result. Define $U$ as the union of the $`L(p)`$ in this subclass and $W$ as the union of the $`M(c)`$. There is no edge from $U$ to $W$, since its endpoints would coexist in a splice. The sets can overlap.

Fix **one** member $`(p_0,c_0)`$ and use its balanced cut $`T=N[L(p_0)]`$. Every vertex in $`U\setminus W`$ belongs to $T$. Otherwise $`M(c_0)`$ dominates it, impossible since it is outside $W$ and has no neighbor in $W$. Dually $`W\setminus U`$ is disjoint from $T$. The vertices in $`U\cap W`$ have no neighbors in $`U\cup W`$. It follows that

```math
Z=V\setminus(U\cup W)
```

touches every crossing edge, so $`|Z|\ge\sigma_X`$. Every orientation in the subclass avoids $Z$, even though each member could have selected a different cut.

To charge a common measure to all the subclasses, choose a uniformly random independent set and extend it greedily in fixed order to a maximal one. Put $`\beta=1+2^{-\Delta}`$. For any fixed $Z$, the resulting set avoids $Z$ with probability at most $`\beta^{-|Z|}`$. To see this, condition the original set to avoid any already tested vertices, thereby deleting them from the graph. At the next vertex $v$, take a set missing it, remove its neighbors and add $v$. The map has at most $`2^\Delta`$ preimages per result. Thus the chance to miss $v$ is at most $`1/\beta`$. Multiply the conditional estimates. Extension cannot make avoidance more likely.

In the first result the whole rectangle class works, so summing over the rectangles gives

```math
bw\ \ge\ R\ \ge\ \beta^{\sigma_X}. \qquad (1)
```

The proof uses only the support condition on the crossed proofs in each rectangle. The producer itself may share labels, repeat tests, and even change its computed function away from the required inputs.

## Any sound language with a limited number of repeated labels

On an enabled orientation define the overlap at an occurrence as the number of vertices with a port appearing both in $p$ and outside it in $c$. This counts repeated **labels** too, since only one port per vertex is enabled. Require that for each maximal independent orientation there exists an enabled accepting proof with **some** balanced occurrence as above of overlap at most $k$. Make these choices when selecting incidences.

In each rectangle group further by the set of repeated vertices and their port values. The number of groups per rectangle is at most

```math
L_k(n)=\sum_{i=0}^{\min(k,n)}2^i\binom ni .
```

For any two members both splices are accepted by the rectangle. Consequently both supports cover every vertex. Away from the repeated set, each member supplies exactly one side at each vertex. These sides have to agree across the two members, for otherwise one splice would omit the vertex. On the repeated set the port values agree by the grouping. Hence each splice is an orientation. Soundness now forces $`G=0`$ on it. The previous argument gives

```math
bwL_k(n)\ \ge\ R L_k(n)\ \ge\ \beta^{\sigma_X}. \qquad (2)
```

In particular arbitrary DAGs with decomposable ANDs on raw input labels have $`k=0`$. A repeated label across a cut would lie in both children of the first common branching ancestor, an AND. The same conclusion holds just from one proof without repetitions per test word. Arbitrary ORs, changes of order, nondeterministic choices, shared subproofs and even other proofs with unbounded repetitions are harmless under the stated existential condition. If a list of producers and sound languages covers the words jointly, sum their respective $`R L_k(n)`$ charges before applying the lower bound. For partial coverage the right side is multiplied by the covered probability under the same maximal-set law.

## Linear source lengths and costs

Take $`X=V`$. For every sufficiently large $n$ a graph of degree at most four with at least $`n/20`$ edges crossing every balanced cut is available. Use the [two paths in the representation comparison](https://github.com/amcnamara/research-complexity/blob/e1ae57ba1ad497694c730e8904b5d725a23d5742/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-045058-alignment.md). Here is the short existence argument. In a uniform random spanning path the two sides of a fixed cut form a uniform bit string of fixed weight. At most $`2^{1+nH_2(1/20)}`$ strings have at most $`n/20`$ transitions, by choosing the first bit and transition sites. The number at the prescribed weight is at least $`2^{nH_2(1/3)}/(n+1)`$ by the binomial mode. Here $`H_2`$ is binary entropy in bits. Square the ratio for two independent paths and sum over at most $`2^n`$ cuts. The result tends to zero since $`H_2(1/3)-H_2(1/20)\gt 1/2`$. The simple union retains all the crossing edges of either path. This choice is nonuniform.

Now $`\sigma_X\ge n/80`$, so in (1) and (2) the right side is at least $`(17/16)^{n/80}`$. For $`k\le\delta n`$ with $`0\lt\delta\lt1/2`$, the binomial tail gives $`L_k(n)\le2^{n(H_2(\delta)+\delta)}`$. Every sufficiently small absolute $`\delta\gt0`$ retains an exponential bound. Thus at polynomial producer size the chosen width must be exponential in the **original** $2n$ input bits.

Let $t$ be the number of missed prime columns over the physical products as in [the repair price (14)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md). The nominal certificate charge

```math
\min(B,a+1)+b(w^2+w^3)+t\binom{w}{\lfloor w/2\rfloor}
```

already dominates $bw$. Neither paying for these misses nor ignoring that summand can yield a polynomial certificate here. The bounds also apply directly to the sum of chosen table sizes. They concern the specified proof descriptions. The displayed linear-size positive circuit explains why their price cannot lower-bound the optimum under arbitrary redesign.
