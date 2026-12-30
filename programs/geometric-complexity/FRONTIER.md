# Problems worth a large effort

[Decision and controls](CONTROL.md) · [Source identifiers](LITERATURE.md) · [Strategy](STRATEGY.md)

These are proposed tests. Their novelty and feasibility remain open.

**First test after [cancellation boundary](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md).** How often can one physical maximum serve deep restrictions of the same scalar difference? Keep the full signed graph fixed, including shared and bypass wires. The [prefix count](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) proposes a work bound of order $D\log D$ in correlation dimension $D$. Counting faces of a binary hull alone cannot improve this order. Test a growing family of selector splits together with [the negative face](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md). On the lift side, require the same lifted point per column across all tests. On the graph side, bound how often a surviving gate can be charged before adding costs.

**Adverse controls.** A [polynomial outer polytope](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) matches every prefix contact in one split and nearby prices with a single negative point. In [two-by-two matching](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) one shared addition can be deleted wholesale. The [reviewed pyramid](sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-images/review.md) shows why merely changing which large face to read can leave both supplied terms deep.

The [second survey](SECOND-LOOK.md) adds two tests for the same pair. Try to approximate the extra summand on [sparse exposed faces](PROBES.md#sparse-observations-and-the-price-of-cancellation). Then ask how the lift supplies witnesses for every translation. One test uses a short list of points, the other uses affine rules on common pieces. A product of segments defeats naive lists. Matching defeats a universal claim about common rules. Find a dependency between the two tests that survives these controls.

## 1. Can all cheap summands hide the same hard family?

For a direction $u$ let $F_K(u)$ be the exposed face of $K$. Then $F_R(u)=F_C(u)+F_Q(u)$. If $F_Q(u)$ is a point, $F_R(u)$ is a translate of $F_C(u)$. Taking a face and projecting does not increase extension complexity when equations are free. Thus a cheap $R$ forces every direction exposing a hard face of $C$ to tie on $Q$. The difficulty is that $Q=C$ passes this tie test while being expensive itself.

Start with a face fixing some binary variables. Keep the others free. For every allowed fixing, either find a direction with a cheap residual obstruction on $F_Q(u)$ or lower-bound the price of having all those tied faces in one lift of $Q$. A product of many simple segments can enforce many ties. Counting them without pricing the lift is insufficient.

**Success test.** Obtain a quantitative tradeoff for an explicit class with arbitrary pair variation, stable under translation, affine projection and taking exposed faces. Then identify precisely what class of cheap summands it misses. An argument for every summand would meet the main lower target.

## 2. Can a common lift be forced to reveal incompatible answers?

For row direction $a$ and column $x$ choose any $q_x\in Q$. The slack of $R$ on $p(x)+q_x$ equals the slack of $C$ plus $h_Q(a)-a\cdot q_x$. Additive noise removes zeros. A different $q$ for each cell loses the single column required for a factorization. A different factorization for every block loses the single lift.

Try the weakest sufficient condition first. For each column can one choice optimize all its singleton-intersection rows? Then the disjoint entries remain positive and the forbidden entries zero. If only a subfamily survives, bound its rectangle cover. Explore restrictions, several pinned variables, mixed complements and relative faces. Defeat the projected cube and a sum of segments acting on every pair before claiming general leverage.

## 3. Can a signed network evade every local invariant?

The support function is piecewise linear and convex. Across a generic wall the gradient jump is normal to the wall. Around a closed walk the vector changes sum to zero. These are identities, including for easy functions. The research question is whether a common small description forces **additional** relations across many walks after cancellation. Global consistency may be expressed using chains, gluing on overlaps or a filtration of repair costs.

A competing construction should realize many jumps with few gates by sharing a subexpression and subtracting it on a second path. Test tied objectives, novel walls created inside max gates, restrictions to subspaces and complete redesign. Audit any appeal to C4, C5 or C7 for a fixed fan or disjoint inputs.

## 4. Can boundary information be compressed exactly?

For an explicit binary complex $K$, marked edges $I$ and prescribed interior boundary $b$, set $f_K(z)$ to the fewest selected triangles inducing $b$ outside $I$ and $z$ on $I$. Put $+\infty$ at impossible requests. If two pieces share exactly the interface edges and their vertices, and share no triangles, their response at $z$ is the minimum of $f_1(y)+f_2(z+y)$ over binary $y$. This follows by restricting a triangle set and taking its disjoint union in reverse. Storing the entire table costs exponentially many entries in the interface size.

**Two different challenges.** Either construct and compose exact succinct responses with an efficient decomposition and evaluation, or show why some natural representation of them fails. Only the former gives a general algorithm if it covers every explicit input with polynomial total cost. To use the latter against unrestricted algorithms, prove that every such algorithm entails the forbidden summaries at a controlled cost. Include access to the complete input, arbitrary preprocessing and a query known in advance.

## 5. Can the two subjects genuinely constrain each other?

Try to realize a family of support values by interfaces of a single complex or ground-state system per length. The hard requirement is a single shared construction for all parameters, including negative coefficients and ties. Alternatively realize topological gluing by inexpensive operations on virtual formulations. Require a size bound in both original and output encodings. Replacing each input by a fresh NP reduction demonstrates computability and may lose all geometric information.

**Stop test.** If the construction retains only feasibility, preserves just one optimum, enumerates all boundary assignments, or invokes an expensive decomposition as an oracle, say exactly which implication has been lost. Keep a smaller theorem only if it changes a live approach.
