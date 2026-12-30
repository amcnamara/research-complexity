# When does matching need more comparisons than edge prices?

**Candidate theorem.** Let $H$ be a finite simple graph with $m$ edges and $M$ its **ordinary** matching polytope, allowing the empty matching. Every edge has its own arbitrary real price. Let $p$ be the size of any collection of vertex-disjoint simple cycles of length at least four. Chords are allowed. In the [full-input graph model](strict.md),

```math
G(M)\ \ge\ G^+(M)\ \ge\ S^+(M)\ \ge\ m+p.                            \qquad (5)
```

Here $`S^+`$ minimizes the worst number of simultaneous strict comparisons in a signed affine and binary maximum graph for $`h_{M+Q}`$ over **every** polytope $Q$, including a point. Also $`G(M)\ge S(M)\ge S^+(M)`$. All four minima equal $m$ if and only if $H$ has **no** such cycle. On $k$ disjoint squares they all equal $5k$ for $4k$ prices, for the **one scalar value**. Even a finite uniform error over all real prices permits no reduction.

This example distinguishes rank from work within a tractable family. Every matching polytope here has full dimension by the empty matching and all one-edge matchings. Full raw input rank is always $m$. A single affine observation stage followed by unrestricted processing, with free affine bypass, also needs rank $m$ for these supports at bounded error. On any missed line the output would be affine and could not have the required positive width. Reading the $m$ coordinates suffices in that model.

## What equality at the dimension forces

Suppose a full-dimensional $d$-polytope $P$, $`d\ge1`$, has a graph with at most $d$ strict comparisons at every input. Use the homogeneous form (3) in [the cost argument](strict.md). There are $d$ pivot rows, meaning raw rows independent of all preceding raw rows. They are strict on one common dense open set. **Every other comparison is identically tied**. Otherwise it is strict on a nonempty open set, which meets that dense set. Its positive part is zero and can be dropped. This removes the possibility of hiding useful dependent comparisons behind ties on different regions.

After the invertible change of input to $`x_i=u_i\cdot w`$ for the pivot rows and removal of the linear output term, the graph has form

```math
r_i=\left(x_i+\sum_{j\lt i}a_{ij}r_j\right)_+,\qquad
h(x)=\sum_i b_i r_i,\qquad t_+=\max(0,t).
```

The new support polytope $T$ is an affine copy of $P$. Its description has a special order,

```math
0\le z_i\le U_i(z)=b_i+\sum_{j\gt i}a_{ji}z_j
\quad(1\le i\le d).                                                  \qquad (6)
```

To see this, prescribe arbitrary preactivation values. Choose $`x_i`$ successively by subtracting the already known earlier contributions. Every pattern $`\delta\in\{0,1\}^d`$ of strictly positive and strictly negative preactivations thus occurs on an open region. Reverse substitution gives gradient coordinates $`z_i=\delta_i U_i(z)`$, starting at $i=d$.

For any fixed suffix pattern after $i$, set preactivation $i$ to zero and all the others to the prescribed strict signs. Vary $`x_i`$ slightly in either direction. The earlier values are unchanged and the later signs persist by continuity. The slope of $h$ in this coordinate changes from zero to $`U_i(z)`$. Convexity gives $`U_i(z)\ge0`$ for **every** endpoint suffix, even with signed coefficients. This step would be unjustified for an arbitrary list of gradients from only some activation regions.

Each gradient on an open region belongs to $T$, since the support agrees there with the linear form of a maximizing vertex. Their convex hull is all of $T$, as a direction uniquely exposing any vertex can be chosen off the finitely many comparison hyperplanes. Conversely the solutions of (6) are exactly that hull. Induct backwards over suffixes. Over any convex combination of endpoint suffixes the upper bound is their corresponding convex combination of nonnegative upper bounds. The two ends of the permitted interval are therefore convex combinations of endpoint extensions, and fill the interval between them. Start with the empty suffix. Zero-length intervals cause no problem.

In particular $P$ has at most $2d$ facets. If it has $2d$, each printed inequality must support a distinct facet, so the last two give a parallel pair. This includes arbitrary real coefficients and changes of basis. Moreover **every facet normal of $P$ persists for $P+Q$**. Indeed the exposed face contains a translated facet and lies in a supporting hyperplane. Distinct outward normal rays remain distinct. Consequently a polytope with $2d$ pairwise nonparallel facets, or more than $2d$ facets, forces $`S^+(P)\ge d+1`$.

## Apply the obstruction to cycles

In a cycle of length $`l\ge4`$, index the edges cyclically. Each inequality $`x_i\ge0`$ cuts a facet by the empty matching and all other singletons. Each inequality $`x_i+x_{i+1}\le1`$ also cuts a facet. Both corresponding singletons are tight. Every other edge is disjoint from at least one of these two, so adjoining it to a compatible singleton gives its unit direction in the tight affine hull. The difference of the two singletons supplies the remaining direction. These $2l$ facets have pairwise nonparallel normals. Thus one cycle requires at least $l+1$ strict comparisons somewhere, even after addition.

In $M$ expose exactly the matchings using only the edges of the chosen cycles by assigning all other edges negative price and all chosen edges zero. Chords and edges between cycles are among those priced negatively. This face is the product of the cycle polytopes with the other coordinates zero. If their lengths sum to $r$, equations (2) and (4) give $m-r$ strict comparisons off the product and at least $r+p$ more on it. The small perturbation in (1) realizes the combined charge at a single input. With $p=0$ use the dimension bound directly. The argument does not add charges for cycles that compete for a vertex.

## When the dimension suffices

For clarity the upper bound is the classical simplicial elimination rule of Frank applied to the line graph. [Bodlaender et al., UU-CS-2003-038, proof of Lemma 18, p. 18](https://ics-archive.science.uu.nl/research/techreps/repo/CS-2003/2003-038.pdf#page=19) describe the positive weight update for chordal graphs. Here is the signed value argument and exact count on these matching instances.

In a graph with no cycle of length at least four and with some edge, take a longest simple path $`v_0,v_1,\ldots`$. Every neighbor of $`v_0`$ lies on it and can only be $`v_1`$ or $`v_2`$, by maximal length and the cycle condition. If $`v_0`$ is a leaf, the edges meeting $`e=v_0v_1`$ all meet at $`v_1`$. Otherwise interchange $`v_0,v_1`$ in the path using $`v_0v_2`$. The same reasoning at the new endpoint gives that both endpoints have no other neighbor except $`v_2`$ besides each other. Thus in both cases all edges conflicting with $e$ conflict pairwise. Delete $e$ and repeat, fixing this order before seeing prices.

With $`a=(w_e)_+`$, subtract $a$ from the price of every remaining conflicting edge. The old value equals $a$ plus the new value. A remaining matching uses either one conflicting edge, hence loses exactly $a$ and precludes $e$, or none, in which case the best completion adds $a$. If $`w_e=0`$ and completion is allowed, both choices attain the same value. This proves the identity for all signed prices without requiring a witness output.

There is one maximum per deletion. Each conflicting pair causes one affine subtraction. A binary affine implementation uses at most $m$ further additions, $`O(m+\sum_v\binom{\deg v}{2})`$ wires and maximum depth at most $m$. Coefficients are units with signs or zero. A direct offline search for an edge with pairwise conflicting neighbors at each step is polynomial in the explicit graph size. Signed integer inputs of at most $b$ bits have magnitude at most $`2^b`$, and the largest intermediate absolute value grows by at most a factor two per deletion, apart from the final sum. Thus $`O(b+m+\log(m+1))`$ bits suffice. The empty graph needs no gate.

## One square, many prices, one output

For a square write the cyclic prices as $`w_1,\ldots,w_4`$. The scalar is

```math
\max\big((w_1)_++(w_3)_+,\ (w_2)_++(w_4)_+\big).
```

Each matching is a subset of one opposite pair. This costs five binary maxima, two affine additions, constant many wires and maximum depth two, with unit coefficients. At equality the winning sets are united, with zero-priced edges optional within each winning pair. At zero there are seven winning matchings, counting the empty matching just once. At all ones both perfect matchings win. Requiring a perfect matching instead would give a single maximum of two linear forms.

* **Independent blocks.** Returning the scalar sum or the full tuple costs exactly $5k$ maxima. Add the block values for the sum in $k-1$ affine additions for $`k\ge1`$. Wires are linear in $k$, maximum depth remains two and integer magnitudes need $`O(b+\log(k+1))`$ bits. A price tuple with all entries zero has $`7^k`$ winners. No decoder for this set is charged or inferred. One joint summand coupling the blocks still leaves (5) intact.
* **Only separate requests.** Evaluating one of the $k$ blocks at a time on the same four ports takes five maxima per invocation. If all blocks are visible and a fixed one is requested, the others can be ignored. There is no cost of $5k$ on such an input.
* **Identified prices.** With all blocks equal, the sum is $k$ times one value and takes exactly five maxima, by rescaling in both directions. Even the whole tuple can fan out that value. If instead one matching must serve all prices, the support at the **sum of the prices** takes five maxima after addition. Take a unit price on edge one in one block and a unit price on adjacent edge two in another. The independently optimized sum is two, while the common matching gives one.
* **What a scalar forgets.** Swapping those two blocks for a block of value two and a zero block preserves the independent sum but changes the value tuple and tie sets. For example put price two on edge one alone. This is a failure of decoding from the answer alone. The lower bound uses the behavior of the graph on varying inputs, without positing that it stores all answers or prints witnesses.

The ratio $5/4$ is a work comparison against the number of raw prices. The model allows all raw wires for free, so one must not add another $4k$ mandatory read operations. A matching value oracle priced as one operation would change the model. No conclusion follows about arbitrary lifts or bit-time lower bounds.
