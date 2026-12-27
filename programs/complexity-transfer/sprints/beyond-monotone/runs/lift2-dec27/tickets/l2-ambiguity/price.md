# Paying for ambiguity in one joint decision

**REVERSE · reuse · conditional lower, constructive upper.** Take exactly the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/tree.md#fixed-comparison) at the hidden-layout pin. This fixes the lexicographically first labelled construction with the same admissible constants, incidence order, trees, filler, request matching and singleton charge on the first core vertex **before** all budgets. The arguments work for any admissible choices there. The connected simple host has degree four, order $v$, $P=16v$ ports and $`\ell=\log_2 P`$. Work at every sufficiently large order.

Keep all $U$, words supporting a choice of common binary edge addresses. Write $V$ for all words below some table column. Retain the entire translated union $`Z_G`$ there. On a word $x$ define $`\mathcal W(x)`$ by taking one bit $`s_e`$ per edge and one bit $`r_u`$ per vertex such that

```math
\sum_{e\ni u}s_e a_e=r_u
\quad\text{on every enabled tuple at }u,\qquad
\sum_u r_u=1
```

over the binary field. Each pair is counted once. Table offsets realizing the right sides exist since their required incidence sums have even total, by elimination on a spanning tree. Hence $V$ is exactly the set with nonempty $`\mathcal W`$. The new question is on

```math
Y=Z_G\ \cup\ \{x:1\le|\mathcal W(x)|\le P\}.
```

Require error zero on the two indicated sets and give free answers elsewhere. No witness, label, setting or word type is supplied. Count every physical binary AND, binary OR and unary NOT including complements of inputs and every shared producer once. Depth, fan-out, constants, inputs and wires are free. Allow arbitrary rewiring. Write $`K_8`$ for minimum NOT count at size at most **$`P^8`$**. Use $`J_m`$ for the minimum size of one binary monotone DAG giving nested cuts for $m$ ordered ranks on the cube and all $m$ increasing decisions, each required correct only at its own rank. Optimize all outputs jointly.

### At the literal cap

There is a joint circuit of size $`o(P^8)`$ and $`O(P/\ell)`$ ranks for the following union.

* Keep $`Z_G`$, even the [larger regional and template test](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/masks.md#one-rank-for-every-template).
* Include all of $V$ with an empty star.
* For nonempty stars, take all of $V$ with **either** $`T\le B`$ or $`Q\le B`$, where $`B=\lfloor C P/\ell\rfloor`$ for any fixed $`C\gt0`$. The two charges below are computed on surviving **local** spaces. No bound on $`|\mathcal W|`$ is needed for these inclusions.

Thus on this union, or on its intersection with $Y$, the exact asymptotic answers are

```math
K_8=\ell-\log_2\ell+O(1),\qquad
\min\{m:J_m\le P^8\}=\Theta(P/\ell).
```

For $Y$ itself the **lower** halves follow. For the upper on $Y$, a bound on true witnesses alone would have to justify a further step. For example, encode each enabled tuple as a column consisting of its incident bits on the $2v$ edges and the unit at its vertex on $v$ more coordinates. At rank $d$ of these columns, a negative has $`2^{3v-d-1}`$ true witnesses. Indeed their defining linear form on the annihilator takes both values. Thus the new negatives have $`3v-d\le1+\lfloor\ell\rfloor`$. This gives no such bound on the sum of local ambiguities.

The lower uses exactly the [three reviewed premises and the old inclusion](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/price.md#at-the-literal-cap). Keep the simultaneous induced packing of bounded-degree expanders covering a fixed positive fraction at every integer size from ceiling log through the skeleton order. Keep the full-product Index lift at $`q=2^{32784}`$ sending size $s$ including sinks to rational polynomial calculus degree at most $`d'=256\lceil\log_2(2s)\rceil`$. Keep the connected odd Tseitin premise on simple sources of order at least four excluding degree $d'$ if every inclusive middle-third cut has more than $3d'$ edges. The pinned fixed layout inside $`Z_G`$ alone forces the two lower bounds at this same size and order.

## Local spaces used by both charges

Use a label of five bits at each vertex, four incident slopes and the right side. Start with the linear space satisfying the star. Initialize every pair of distinct vertices by their product with equality on the shared edge if present. Repeatedly project to the singletons and require each pair to extend across each third vertex respecting the other two pairs and all current singletons. Intersect with the previous lists at each round. Retain idle zero. This takes $`O(P^2)`$ rounds, since the alphabet is fixed. It costs $`O(P^5)`$ binary gates using only positive tests on **availability**. At a fixed point write $`H_u,H_{uw}`$ for these spaces. Pair projections are onto the singletons. Projection and intersection preserve linearity. All global solutions of the local equations with matched edges survive, regardless of total parity.

All these flags decrease with the actual word. Physically compute their complements, starting with the OR of violating ports. Dualize positive constructions by exchanging AND with OR and interchanging constants. Every decreasing threshold described below is supplied in this way as its increasing complement. The procedures also make sense with empty stars. An independent final AND with nonemptiness rejects those.

The same argument permits extra tests by consistent linear projections on specified groups before this calculation, if they retain every global homogeneous solution, use only positive availability gates and fit the available cost. The estimates below require just the singleton and pair calculation. In particular no enumeration of all logarithmic subsets is included.

## A free allowance in each component

Join neighbors if some surviving label uses their edge. Either end gives the same test. Put $`a_u=\max(0,\dim H_u-1)`$ and $`D(A)=\sum_{u\in A}a_u`$ on each resulting component $A$. Set $`h=\lfloor\ell/2\rfloor`$. Define

```math
T=\sum_A (D(A)-h)_+ .
```

Think of $`a_u`$ numbered tokens at $u$. Keep a fixed global ordering. A present token is charged exactly when at least $h$ earlier present tokens are reachable from it, including at its own vertex. This realizes every threshold on $T$ positively on availabilities, even when components merge. Use all-pairs reachability in $`O(P^3)`$ gates by extending paths, then quadratic threshold tables for each token and the final sum. Dimension thresholds are constant tables ORing over independent sets. The same cost gives the flags for membership in a large component, meaning $`D(A)\gt h`$.

For a local linear functional $f$ at $u$, intersect $`H_u`$ with its kernel, and again enforce consistency. Call the new charge $`T_f`$. If $f$ vanishes on $`H_u`$, there is no change. Otherwise the dimension drops at $u$. In a large component this implies $`T_f\lt T`$. Indeed if the old dimension was at least two then a token is lost immediately. If one, $u$ becomes idle. Follow a shortest live path to any vertex of dimension at least two. Each intervening one-dimensional space must become idle since its unique nonzero label used the lost edge. Thus at least one token is lost. Splitting a component never increases the sum of its excesses. This proves strict loss in the positive-excess case. For this calculation one can use **just edge support pruning** after the intersection. It leaves other components unchanged. We use that version so that a query wholly in a small component leaves $T$ unchanged.

Use ranks $`\max(0,B+1-T)`$. At rank zero give a constant acceptance for this branch. At a positive rank the value $T=t$ is fixed. On this rank the test $`[T_f\lt t]`$ tells exactly whether $f$ takes value one on a **large** site. It is increasing on the input. Its opposite rail on this rank is the OR of the increasing flags for a small site and for $f$ vanishing on $`H_u`$. Thus we obtain exact paired rails for the subspaces on large components with all other sites replaced by zero. Use all 31 nonzero functionals per site. A subspace is determined by its annihilator, so a constant truth table suffices for any desired label flag. These tables and all subsequent Boolean tests use AND and OR in both rails, interchanging wires for negation.

Given exact rails, test for existence of an odd solution on the retained labels by elimination on $O(P)$ binary equations and variables. The annihilator lists give linear equations with an enable flag, and we include edge equalities and the odd right-side sum. Each of $O(P)$ columns uses a first unused pivot, row selection and parallel row addition at quadratic cost. The two-rail implementation returns the absence bit with $`O(P^3)`$ binary gates. In particular, it tests actual compatibility rather than choosing a preferred surviving mask. Run this per positive rank.

### Including the small components

Use the [history simulation](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/histories.md#one-copy-with-fixed-wiring) and its [component count](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/components.md#the-component-bound) once on the surviving labels. For a starting edge and its fixed initial end, every query demands a specified incident one. This allows at most $`2^{a_u}`$ labels. All written vertices are in that end's component, and each is written only once. Hence when the end is small every layer has width at most $`2^h`$, including failed prefixes. A true odd component can be followed from any of its one-edges. For these starts the dual simulations compute absence exactly, using $`O(P^5 2^{2h})`$ gates in total for all starts by the [full cost argument](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/deletions.md#circuit-price). This bound needs only correctness at small starts separately, so the fixed hash lists may be chosen on the corresponding sets of inputs for each start.

On rank $T=t$ use the test putting the starting vertex's entire space to zero and propagating edge support as above. A strict fall below $t$ is exactly the increasing exemption flag for a large start. OR that with the corresponding dual absence bit, and require all the results. A matched assignment on a component extends by idle elsewhere. Every odd assignment has an odd component. On all positive ranks, ANDing this test with the large-component absence test is therefore exact for nonempty stars. In particular the history computation has no unguarded false rejections on positives.

All the modified charges cost $`O(P^4)`$ after the common pair calculation, using $`O(P^2)`$ gates for each edge propagation and $`O(P^3)`$ for each reachability and count computation. Thresholds serve all ranks. The total for this branch is $`O(P^6)`$, including every decision and the shared simulations.

## One charge for many correlated labels

Keep the original pair spaces without dropping any components in this branch. Choose any nonempty list of at most $`P^2`$ vertex orders, fixed before the input. For one order $`\pi`$, charge each site $u$ its dimension or the smallest remaining dimension when **one** earlier site is set to zero in its pair with $u$, whichever is least. In formulas,

```math
c_u(\pi)=\min\left(\{\dim H_u\}\cup
\{\dim\{a:(a,0)\in H_{uw}\}: w\prec_\pi u\}\right),
\qquad
Q=\min_\pi\sum_u c_u(\pi).
```

All comparisons with a lower bound on these numbers are positive on availability, using AND for the minima. This one score allows a different earlier site for every vertex on every input. For example a large number of exact copies of a two-dimensional choice need pay only two units in total when no other choices are present. If the projection on one site determines all others through the pair lists, an order starting there suffices. Conversely $Q$ bounds from above the dimension of the space of actual matched assignments by exposing sites in the indicated order. Every conditional fiber has dimension at most the indicated minimum.

**Strict loss.** Suppose the consistent lists shrink coordinatewise, and some singleton strictly shrinks. For any order take the first such singleton $u$. Its standalone dimension drops. In each pair with an earlier site $w$, the pair space projects onto both singletons before and after. Hence its dimension drops and the dimension at $w$ is unchanged. By rank-nullity their difference, the dimension with $w$ set to zero, drops too. Thus every alternative in the minimum drops at $u$, and none increases elsewhere. This holds in particular for the order realizing the old minimum. No monotone choice of an optimizing order or a parent is needed.

For each local functional $f$ intersect the singleton with its kernel and **repeat the pair consistency**. If $f$ was zero on that space, the old fixed point is unchanged. Otherwise it strictly shrinks there, so $`Q_f\lt Q`$. As before, rank by $`\max(0,B+1-Q)`$ and accept on rank zero. At any other rank $`Q=q_0`$ the increasing bit $`[Q_f\lt q_0]`$ and the increasing removal test for all labels with $f=1$ are opposite rails. The same elimination now tests the complete matched system, even if many global assignments survive.

The pair consistency and every threshold of the score cost $`O(P^5)`$ per modification. Indeed one order takes $`O(P^2)`$ gates with quadratic counting, and the minimum combines all orders at all thresholds. There are $O(P)$ modifications, with all ranks using the same modified networks. The $O(P)$ elimination circuits cost $`O(P^4)`$ more. Thus this branch also costs $`O(P^6)`$ in one DAG.

## Combine before selecting

Both new branches accept $U$. Either is conclusive when its own charge fits. AND them with nonemptiness and the retained regional decision, which uses $`o(P^8)`$ gates and $`O(P/\ell)`$ ranks at the [pinned parameters](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md#cost-before-and-after-selecting-the-rank). Use the [addition of ranks](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#joint-ranks-add) twice. For two ranks $i,j$ the combined rank is $i+j$. Each interlaced unary list has population twice its rank plus its selected answer. Hence threshold $2(i+j)+2$ in the concatenation gives AND on that combined rank. Even quadratic threshold tables suffice. This adds at most $2(B+1)$ ranks to the regional count and $`O(P^2)`$ gates. A single [selector](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#select-one-decision) at the end costs at most $6(m-1)$ gates including at most $`\lceil\log_2 m\rceil`$ NOTs for the resulting $m$ ranks.

These counts allow arbitrary physical sharing. They give one explicit implementation at the literal cap, even when the tests overlap. They do not show that another implementation must compute any of these ranks. For example, replacing the charge by an exact dimension of the **global** solution space in the strict-loss proof would require a way to compute the corresponding increasing comparisons within the same cap.
