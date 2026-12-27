# A dense conjunction defeats even optimized common signs

Here is an obstruction to the [product bound](demands.md) at `7520a47a80946bcdc8ce207a94c112b675d528a1` giving a small answer from $A$ alone. It holds for every choice of common signs satisfying the port condition, even if chosen with knowledge of the column. It also separates the additional [local representation premise](local.md) from the first moment. It is **not** a counterexample to the proposed rejection inequality.

Use any sufficiently large graph of the assignment, the given star law, $`P=\Theta_\Delta(v)`$ and the original closure and gate conventions. There is a deterministic test with $`s=O_\Delta(v^2)`$, $`A\le 2^\Delta`$, accepting every raw row, for which the following hold.

1. On a constant fraction of masks, for **every** odd demand, the scalar inequalities

```math
B(fg)\le B(f)B(g)+1/(32M),\qquad M=A+1,
\qquad (14)
```

cannot hold for all the listed gate products and Boolean squares of the demand proof. This lower bounds even the probability of an actual error in a common system of signed sums, before using a union or moment bound.
2. A norm-one wire forces an exponential cost in either the number of shifts or the domination mass in (11).
3. Every tuple term used for the contradiction changes the final answer on some actual column if disabled. The rejection probability is strictly positive and exponentially small. The product obstruction also holds at every rejected column.

## The choice of a space

Put $`h=m-v+1=\Omega_{\alpha,\Delta}(v)`$ by the spanning tree argument in [the first example](tails.md). We need an $h$-dimensional binary frequency space $W$ with

```math
W\oplus K_E=\mathbb F_2^E,\qquad
\Pr_D[W\oplus K_D=\mathbb F_2^E]\ge1/32,
\qquad
\min_{a\in W\setminus\{0\}}|a|\ge \zeta v
\qquad (15)
```

for some fixed $`\zeta\gt0`$ depending only on the graph parameters. Here $`K_E`$ is the cut space of the full graph. Each cut space has dimension $`v-1`$.

Take a uniformly random linear map to $`v-1`$ bits. Its restriction to $`K_E`$ is injective with probability $`\prod_{j=1}^{v-1}(1-2^{-j})\ge1/4`$. Indeed the factors after the first have product at least one minus the sum of their deficits. Conditional on any such restriction and for any fixed $D$, extend a basis of the intersection to one of $`K_D`$. The additional images are independent uniform vectors, since the additional basis vectors are independent modulo $`K_E`$. The same product bound gives conditional probability at least $`1/4`$ of injectivity on $`K_D`$. On full rank the kernel has dimension $h$.

Take $`\zeta`$ small enough that the number of nonzero vectors of weight below $`\zeta v`$ is at most $`2^{v/2}`$, by the ball bound of the local proof. Each is killed with probability $`2^{1-v}`$. Subtracting their total failure probability from $`1/16`$ and averaging over maps proves (15) for all large $v$. Fix one such kernel. It is part of the nonuniform design.

## Physical test

For each edge $e$ obtain two address bits $`X_{e,b}`$ by OR of the tuple ports with that address at one fixed endpoint. On rows they are complementary indicators. On every full-mask column both bits are one because minimum degree is at least two.

Compute a wire $F$ whose row function is $`[x\in W^\perp]`$. For each basis vector of $W$, test parity zero by the two-state recurrence on the relevant address bits. At a merge, for either output parity OR the two possible ANDs. AND the zero tests across the basis. Thus $F$ costs $`O(hm+P)`$ gates and is one on every full-mask column. On rows

```math
\widehat F=2^{-h}1_W.
```

Also form the [full-mask test](tails.md) $G$. It accepts every row, rejects every full-mask column and accepts all other columns of this law.

Use the following selectors to make the branches observable. For each vertex $w$ and each tuple $t$ at $w$, choose a distinct odd vector $`r^{w,t}`$ with its bit at $w$ equal to the parity of $t$. This is possible greedily since there are $`2^{v-2}`$ choices for each pair and only $P$ pairs. Form a marker $`I_{w,t}`$ by AND over the vertices of the corresponding full-star parity existence bits. It is zero on every row, and on full-mask columns is one exactly at that vector. For each $`e,b`$ let $`V_{e,b}`$ be the OR of the markers for which $`e\ni w`$ and $`t_e=b`$. Make the following physical outputs, writing $`Z_{w,t}`$ for the actual port and implementing every longer AND and OR by binary gates,

```math
\begin{aligned}
H_{e,b}&=F\land X_{e,b}\land(G\lor V_{e,b}),\\[0pt]
L_{w,t}&=Z_{w,t}\land\bigwedge_{e\ni w}H_{e,t_e},\\[0pt]
R_w&=\bigvee_t L_{w,t},\\[0pt]
T&=G\lor\bigvee_w R_w.
\end{aligned}
```

Share each $`H_{e,b}`$ across both endpoints. On rows the function of $`H_{e,b}`$ is $`F[x_e=b]`$, and every $`R_w`$ has row function **exactly** $F$. The output accepts all rows. On a full-mask column at a marked vector, the sole enabled edge bits among the $H$ wires are those prescribed by that tuple at its vertex. The corresponding port is enabled. Every other vertex has at least one incident edge outside this star by simplicity and minimum degree two. Thus exactly the marked term $`L_{w,t}`$ succeeds. On unmarked full-mask columns all $H$ wires are zero. In particular the test rejects mass

```math
p=\Pr[D=E]\left(1-P\,2^{1-v}\right)\le e^{-\tau m}.
```

The all-unmarked vertex draw has positive probability and yields $`D=E`$. This proves the claimed observability and positivity. All tests are monotone and the rejection applies downward.

There are $`O(Pv+\Delta P+hm)`$ physical gates including the selectors. On rows, completed parity states and individual conjunctions of affine constraints are zero or affine indicators, of norm at most one. The same holds for intermediate ANDs in the parity recurrence. The marker ORs are zero on rows and their OR with $G$ is constant one. Initial ORs at a vertex and partial ORs of its tuple terms have norm at most $`2^\Delta`$ by the triangle inequality. A partial OR of completed $`R_w`$ still has row function $F$. This proves the norm bound for the whole circuit.

## Why signed multiplication fails

Fix a mask complementary to $W$ as in (15). The argument only requires that the signs assigned to each frequency be the same across all wires, be of magnitude one, and cancel the failed ports. Use any such choices, and any odd demand. Since every cut coset meets $W$ once, $`B(F)=1`$. Consequently $`B(R_w)=1`$ for every vertex.

For each edge, the two row functions $`F[x_e=b]`$ have coefficients

```math
\tfrac12\big(\widehat F(a)+(-1)^b\widehat F(a+e)\big)
```

with $e$ now denoting the unit vector. Each cut coset meets both $W$ and $`W+e`$ once. In the signed sum for one coset the two contributions have the same absolute size. Exactly one choice of $b$ retains their full combined size, while the other gives zero. This also holds if the points coincide. Summing gives

```math
B(H_{e,0})+B(H_{e,1})=1.
```

Suppose (14) held. The Boolean-square inequality makes a score at most half small, in fact at most $`2/(32M)`$. Choose one address per edge whose **opposite** bit has small score. This defines a single global assignment, using the same edge choice at both endpoints. At some vertex its active parity violates the demand by odd total. At that vertex every tuple either differs from the assignment on an edge, hence uses a small $H$ wire, or agrees and has a failed port of score zero. The AND and OR estimates of the demand proof propagate small scores through every term and their OR at that vertex, contradicting $`B(R_w)=1`$.

The argument uses neither a specific bad pair of cosets nor a preassigned cause of failure. In particular for each such mask the probability over demands of some excessive product discrepancy is one, for every permitted choice of representatives. Bound (8), including the second moment variant, has right hand side at least $`1/32`$ here. The mask event in (2) of the first rounding proof also has probability at least $`1/32`$, even with its separate centers. In fact the two $H$ wires for one edge have the same absolute coefficients because $`e`$ is outside $W$ by minimum distance. Thus their wire measures coincide. If the center condition held, one could choose identical wire centers for those two scores. The splitting identity would still hold, and the small-score induction with changes of centers would give the same contradiction at $`R_w`$. The argument makes no assertion about arbitrary unrelated representations of the row functions at different uses.

## Why local domination fails

Suppose (11) holds at $F$ with $K$ shifts and total cost $B$. Set $`d=\lfloor\zeta v/(3\Delta)\rfloor`$. The balls of radius $`\Delta d`$ around the shifts each contain at most one element of $W$, by minimum distance. A local space of dimension below $d$ is contained, after the shift, in its corresponding ball. For any local space of dimension at least $d$, take the span of $d$ independent local generators. Each translate of this subspace has diameter at most $`\Delta d`$ in edge weight, so it meets $W$ at most once. Partition the larger shifted space into those translates. Its uniform law gives $W$ probability at most $`2^{-d}`$. Summing (11) over $W$ outside the balls therefore forces

```math
1\le K\,2^{-h}+B\,2^{-d}.
```

This is an exponential price at a wire of spectral norm one. The unrestricted endpoint remains open. In particular, a future proof may give rare affine wires small weight regardless of their signed coset scores, or use a different notion of error on a rejection trace.
