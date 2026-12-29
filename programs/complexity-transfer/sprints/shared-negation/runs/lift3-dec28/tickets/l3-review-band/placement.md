# Checking the space left for padding

This is an independent placement check for the [band review](review.md). All choices are made while fixing a projection for a particular matrix. Neither the positions nor any random bits are inputs to the circuit.

Let $G$ be the socket graph with $J$ vertices and $`M=\sum_u q^{\deg(u)}`$ permissions. It has degree at most three and fixed positive edge expansion $`\chi`$. In fact, for owner expansion $h$, degree bound $`\Delta`$ and cycle length $`L=\Delta+1`$, a cut of size $d$ splits at most $d/2$ owner cycles. Round each cycle to the side of a representative. At most $`d+\Delta d/2`$ owner links cross after rounding. If the smaller rounded owner count is $b$, then $`hb\le d+\Delta d/2`$ and the smaller original side has at most $`L(b+d/2)`$ sockets. This gives a uniform expansion bound. Also $`Jq^2\le M\le Jq^3`$.

The guest is a simple graph of affine constraints, with one binary variable on each edge and degree at most three. Its size $s$ counts vertices plus edges. We need only

```math
 s\le \kappa J/\log_2^2 J
```

for some sufficiently small fixed $`\kappa\gt0`$. We need $o(J)$ active sockets. A bound on the number of endpoints alone would not justify the available padding.

## First check by disjoint copies

[Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) gives a minor model of every guest of size at most $`\gamma J/\log_2 J`$ for a fixed $`\gamma\gt0`$ here. Take the expander parameter smaller than both $`\chi`$ and one and use maximum degree three. Apply it to the disjoint union of $`\lfloor\log_2 J\rfloor`$ copies of our guest after choosing $`\kappa\le\gamma`$. The branch sets of one copy occupy at most $`J/\lfloor\log_2 J\rfloor`$ sockets in total. Keep only this copy.

Choose one host link per guest edge and span the attachment points in each branch by a tree. For three attachments choose their median as center. For two, one or zero choose an attachment if present and any point otherwise. Repeated attachments at degree three give zero-length arms at the median. The paths to the center are internally disjoint. Joining the arms along the chosen links gives a subdivision. Route one bit along each path by equality constraints. All unused incidences at active vertices are fixed at zero. In particular each unary permission controls exactly one tuple besides the constantly allowed zero tuple. The remaining sockets are free for padding subject to keeping their zero tuples enabled.

## Second check without the minor theorem

Here is a separate proof of the capacity needed in this review. It uses at most eight labels per edge. It allows paths of incident guest edges to share host edges. This tests whether a crossing could produce extra feasible coefficients.

**Mixing.** With graph Laplacian $L_G$, the transition matrix $`D=I-L_G/6`$ is symmetric and stochastic with spectrum in $[0,1]$, since the Laplacian quadratic form is at most six times squared norm. For any nonnegative vector $z$ supported on at most half the vertices, integrate the cut inequality for the level sets of $`z^2`$. Cauchy–Schwarz gives

```math
 \chi\sum_u z_u^2
 \le \sum_{uv\in E(G)}|z_u^2-z_v^2|
 \le \left(6\sum_u z_u^2\right)^{1/2}
     \left(\sum_{uv\in E(G)}(z_u-z_v)^2\right)^{1/2}.
```

For a mean-zero vector subtract a median, then split the result into positive and negative parts. Their energies sum to at most the original energy, and their squared norms sum to at least the original squared norm. Thus on the orthogonal complement of constants the norm of $D$ is at most $`1-\chi^2/36`$. For $`t=\lceil36\ln(2J)/\chi^2\rceil`$ every entry of $`D^t`$ is at least $`1/(2J)`$ by comparison to the constant projection.

**Placement.** Choose all guest vertex images independently and uniformly. For each edge sample a length $t$ walk conditioned on its chosen endpoints, using an independent random seed for each edge. The endpoint pair is uniform on ordered pairs. Relative to a stationary walk the probability of a trajectory from $u$ to $v$ has ratio $`1/(J(D^t)_{uv})\le2`$. Each time marginal is bounded by $2/J$ per vertex.

Forbid three kinds of collisions.

* Two guest vertices coincide.
* A guest vertex lies on a walk of a nonincident edge.
* Two walks for edges with disjoint guest endpoints share any vertex.

Within each event the two tested objects are independent. By the time marginal bound and a union over pairs of times each event has probability at most $`p=4(t+1)^2/J`$. An event depends on seeds for at most four vertices and two edges. Each vertex seed can influence just the vertex and up to three incident walks, each edge seed just one walk. Each of these objects has at most $s$ possible partners. Thus each event shares a seed with at most $`18s`$ others. It is independent of the entire collection of nonneighbors.

Choose $`\kappa`$ small enough that $`36sp\le1/2`$ eventually. Conditioned on avoiding any set of other events, the chance of a specified event is at most $2p$. Induct on the conditioning set size. First condition only on the nonneighbors. The numerator is at most $p$ by independence. If any neighbors remain, each has conditional probability at most $2p$ by induction, so the probability of avoiding all of them is at least $`1-36sp\ge1/2`$. This proves the bound and yields positive probability of success by avoiding events successively.

**Shared edges.** Erase loops in the walks. The used paths and vertex images occupy at most $`s(t+1)=o(J)`$ sockets. At a given host edge all guest edges using it are pairwise incident. In a simple subcubic graph such a family has size at most three. Two intersecting edges specify a common endpoint and two other endpoints. Either every edge uses the common endpoint, or the only possible third edge completes the triangle.

Encode all bits on a shared edge by a single label, using a fixed ordering of those guest edges at both ends. Require equality of each separate bit along its path. No path runs through another guest vertex, and at an endpoint only paths incident to that vertex appear. Thus each unary input still changes only one tuple. At any socket the permitted decoded bits satisfy the indicated affine equations. The [marginal check](Marginal.lean) transports each decoded bit separately because both ends see identical sums at **every** label. A linear equation holds on the extracted bits by the odd coefficient total. Conversely, simultaneous consistent guest bits give one label per edge and one permitted tuple at every active vertex. All unused edges take zero. The extra labels enabled for padding cannot affect this argument.

The second check uses only fixed expansion. The first gives a disjoint realization even at the binary subalphabet. Both apply to the size range in the assignment.
