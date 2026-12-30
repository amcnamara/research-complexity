# A simultaneous tie cost on the negative side of a signed graph

Take the [fixed price and projected face](rows.md) at $u$ for the published-input bound (3). Fix any polynomial budget on the total lift sizes specified below. The graph can be redesigned with this price in view.

**Local conclusion.** Suppose a finite acyclic graph computes $`h_{C_n}`$ exactly on some open neighborhood of $u$. Allow arbitrary signed real affine combinations with biases and reuse, finite maxima, and scalar support calls on affine inputs to arbitrary fixed polytopes with ordinary lifts. Treat a maximum as the support of a simplex on its input slots. Charge one call for each physical evaluation, allowing its answer to be used freely. Require polynomial total inequalities for the support calls, including the slot counts for simplex lifts. Even the sum of the inequality counts on the active faces suffices. Scalar affine gates are free.

At $u$ keep the full winning face $`X_i`$ of each call $i$. For a finite maximum this retains every tied slot. Define the subset $\mathcal J$ of calls that can contribute a choice to the negative output by the explicit rule below. Then

```math
\sum_{i\in\mathcal J}\log_2|\mathrm{vert}(X_i)|
\ \ge\ \Omega\!\left(\frac{n^2}{\log\log n}\right).\qquad (7)
```

In particular polynomially many ordinary binary comparisons require that many **physical ties at the same nonzero input**, in the indicated part of the graph. Calls outside this subset are omitted even if their answers vary. A looser version of (7) counts only those calls with **some** downstream path containing a negative coefficient after the restriction. There is no lower bound here on the number of separate negative wires. Conditional on S1 the right side becomes $`\Omega(n^2)`$ at its own specified price.

## Directional graph

Use derivatives in direction $`\pi^\top z`$. Each affine gate drops its bias. Each support call retains precisely the maximizing vertices at the base and takes their maximum on the directional inputs. Indeed along each fixed ray every scalar is affine for all sufficiently small positive steps by induction, and among finitely many competing forms only base winners can persist. Tied inputs are retained even if different as functions. This extends the [FACE derivative rule](../face-transfer/projected.md#proof) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. The derivative graph computes the support of (5) in [rows.md](rows.md). We can eliminate affine steps by substitution and treat the final linear combination as a singleton call. After this substitution each signal is

```math
f_i(z)=\max_{\xi\in X_i}
  \left(a_i(\xi)\cdot z+\sum_{j\lt i}c_{ij}(\xi)f_j(z)\right)
```

with $`a_i,c_{ij}`$ affine in $\xi$. The order is topological. The coefficient on the same earlier signal is collected before taking extrema. The choice of optimal vertex in a call can depend on the direction. In contrast $`X_i`$ is fixed at the base for all directions.

## A common shift for all choices in a gate

Write $`f_i=A_i-B_i`$. For each $j\lt i$ define

```math
l_{ij}=\max(0,-\min_{X_i} c_{ij}),\qquad
r_{ij}=\max(0,\max_{X_i} c_{ij}).
```

Compute two scalar functions at this node, using the earlier pairs.

```math
\begin{aligned}
B_i &=\sum_{j\lt i}(l_{ij}A_j+r_{ij}B_j),\\[0pt]
A_i &=\max_{\xi\in X_i}\left[
a_i(\xi)\cdot z+\sum_{j\lt i}
\big((l_{ij}+c_{ij}(\xi))A_j+(r_{ij}-c_{ij}(\xi))B_j\big)
\right].
\end{aligned}
```

Every multiplier of an earlier signal in this new graph is nonnegative. Every slot at $`A_i`$ gains exactly the same $`B_i`$ over its old directional value. Thus subtraction gives $`f_i`$ and every winning subset is unchanged. $`B_i`$ is just a nonnegative sum, with no optimization at this step. This is the signed-to-convex shift used for maxout by [Hertrich and Loho, Theorem 4.1 and its proof](https://arxiv.org/pdf/2411.03006v4#page=12). Here we track which choices enter a **single** output of that construction on the tied graph.

Use one directed edge for each earlier signal with a coefficient positive at some point of the relevant winning polytope, including the fixed coefficients for $`B_i`$. Let $o$ be the final node. Define $`\mathcal J=\{i:A_i\text{ has a directed path to }B_o\}`$. On such a path the first passage from an $A$ to a $B$ uses $`l_{ij}\gt0`$, so some active choice has $`c_{ij}\lt0`$. All other nonzero edges also project to nonzero dependencies in the directional graph. Consequently a call in $\mathcal J$ has a downstream path with at least one negative coefficient. Requiring **odd parity** along that path would not follow. For instance in $`-\max(-f,0)`$ with $`f=\max(x,y)`$, the outer maximum has upper function $`\max(0,f)`$, which enters the final negative output. The path from $f$ has two sign reversals.

## One lift despite arbitrary reuse

Each of $`A_o,B_o`$ is a support function of a polytope, since nonnegative sums and maxima over finitely many vertices preserve this property. The following argument bounds the lift of $`A_o`$ and also applies to $`B_o`$.

In the expanded acyclic graph write the function at a node $i$ as the maximum of a direct linear input contribution plus a nonnegative linear combination of earlier node values. The direct vector and the multipliers are affine in a point of a polytope $`Y_i`$, either a copy of $`X_i`$ or a singleton. Give the chosen output one unit of demand, all others zero initially. In reverse order at node $i$ use total demand $`d_i`$ and scale a lift of $`Y_i`$ by $`d_i`$, multiplying every constant on the right by that variable. Send to each earlier node its scaled multiplier, and add the scaled direct vector to the lifted output. Affine constants in these maps are multiplied by $`d_i`$ as well. Demand at a node is the sum of its incoming contributions and the initial demand. These are linear equations.

At positive demand division gives a feasible point of the original lift. At zero demand any feasible auxiliary direction projects to zero, because it is a recession direction of a nonempty lift with bounded image. Thus reverse induction guarantees all demands and transfers nonnegative, with no inequality needed for a sign that is already implied. The zero auxiliary vector always works at zero demand. Singleton nodes cost only equations.

For any $z$, each scaled node value bounds from above its own direct contribution evaluated at $z$ plus its outgoing demands times earlier node values. Summing cancels every internal demand, leaving just the output bound. Conversely choose a maximizing point per physical node for this same $z$ and scale any feasible lifts in reverse order. Every inequality of values then holds at equality. Hence the linear image has exactly the desired support. It is a polyhedron bounded in every direction, and is the required polytope. There is one copy per node, with all consumers contributing to the same demand. In particular the inequality count is at most the sum of the given lift sizes. Restricting a call to its winning face costs one equation.

No finite coefficient bound is assumed. For $N$ scalar nodes the expanded pair graph has $2N$ nodes and at most $`O(N^2)`$ scalar dependency pairs. If a readout uses $d$ coordinates of a call and the input dimension is $d'$ then its direct and multiplier maps can use $`O((d+1)(N+d'))`$ entries. Repeating every edge occurrence in the original graph is unnecessary. Uniform generation, sizes of the real extrema and lengths of their encodings are separate questions.


## From actual choices to a point list

Let the polytopes of $`A_o,B_o`$ be $R',Q'$ respectively. Support equality gives (5) plus $Q'$ equal to $R'$. Its positive lift has polynomial size, so [the product estimate](rows.md#published-input-and-choice-of-sizes) applies directly to this pair on the smaller dictionary.

For every binary row menu in that proof choose one winning vertex per physical call, resolving any ties according to a fixed order on the vertices. Keep only the choices in $\mathcal J$. Freezing them in the computation of $`B_o`$ leaves a linear function of $z$ because every other ancestor is a fixed nonnegative sum. Its value is at most $`B_o`$ on every input by monotonicity, and equals $`B_o`$ on that menu. The vector of this linear function is in $Q'$ by separation, and maximizes the menu there. This argument does not require the optimizer to be unique. The resulting list meets every menu face of $Q'$ and has length at most the product of the vertex counts in (7). Inequality (6) now proves (7).

In fact the log of the number of distinct simultaneous choice records on those menus satisfies the same lower bound. On the original input graph choose the same fixed vertex orders. For a finite set of directions the ray argument permits one sufficiently small positive step for all of them, so the records can be read by perturbing the common base. There is no uniform lower bound on that step here. A bounded error on all real inputs gives the homogeneous conclusion after dividing along rays and dropping biases. The original biased graph need not then tie at $u$. Sampling a finite box alone does not justify this derivative.

The [supervisor's prefix argument](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` already gives a larger total binary maximum count. The extra information in (7) is the location at one nonzero input and the restriction to choices used for the negative term. The argument applies to every exact realization even after choosing a different graph. A gratuitous addition to a representation can increase this count.

## Checks

Run `python3 -B choices.py`. It checks 81 small networks, 10,125 rational perturbations, 1740 tied gate evaluations on these perturbations and the negative linear forms arising from 314 records. It tests the even-parity example separately. Its scalar graphs include biases, shared consumers, signed reuse and repeated choices. It checks equality of all winners and the flow identity for both outputs on the tested directions.

[Choices.lean](Choices.lean) proves the coefficient shift, preservation of ties and the finite demand cancellation identity given the balance equations. Use [the command](menus.md#costs-and-checks) with `Choices.lean`. All three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The gate induction, polyhedral lifting and list argument are human proofs.
