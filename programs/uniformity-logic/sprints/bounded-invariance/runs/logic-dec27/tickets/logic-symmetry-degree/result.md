# Degree three suffices for full bounded inspection at exact half

**Candidate theorem.** Fix the maximum degree $`\Delta`$ independently of the sentence and the unary bound. On labelled simple undirected graphs ask the following question.

> Given an ordinary two-variable first-order sentence $`\theta`$ over equality, adjacency and a singleton first-point predicate $F$, and a bound $`1^N`$, is there a graph of maximum degree at most $`\Delta`$ and some size $`1\le n\le N`$ on which exactly half the first points make $`\theta`$ true?

Each start uses the same graph. Each vertex can be first since the traversals are arbitrary permutations. No information about the rest of the permutation is provided. The comparison $`2b=n`$, with $b$ true starts, takes place separately on every graph.

* For $`\Delta=3`$, and for every fixed larger cap, a single algorithm polynomial in the unary bound per fixed description exists **if and only if** such an algorithm exists for [full bounded order inspection](https://github.com/amcnamara/research-complexity/blob/a39c41da02e5b478889a4b68f39e01fbb754b73a/programs/uniformity-logic/STATE.md#full-target).
* For $`\Delta\le2`$ there is a [uniform algorithm](paths.md) that computes the first balanced size or its nonexistence from the description alone. It even allows unrestricted first-order syntax.

No computable degree bound for either inspector is assumed. This is a comparison of problems. The existence question at degree three remains open.

## Replacing the global layout

The [reviewed exact balance translation](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md) used long-range incidence comparisons. A fixed degree cap together with its bounded diameter for a fixed description would bound the entire graph size. Here a successful start checks a constant number of **local** connections. The lengths and finite tables vary with the description.

1. [A cell in degree three](ports.md) encodes a letter of a finite alphabet and one point of two permutations. Each of three hubs has three incident branches. A single leaf at a coded position along a branch distinguishes its role. From a first point on a private tail, two variable names suffice to recover the cell and follow finitely many prescribed steps of the permutations and their inverses. For $q$ letters take $`k=q+10`$, $`c=3+8(k+1)`$ and $2c$ vertices per cell. Exactly $c$ of them are on the tail.
2. On **arbitrary** graphs, checked cells are identical or disjoint. Their tails contain every true start. With $m$ distinct checked cells, $`2b\le 2cm\le n`$. Exact half therefore forces all vertices covered and all tails voting, so every local test must hold everywhere. Even if a check fails on an entire component, a different component cannot make up the shortfall.
3. [Cuts on commuting permutations](squares.md) force a union of squares. A diagonal test rules out a grid closed in just one direction. A positive row sum that has to double or divide by three rules out a finite orbit closed in both directions. Two boundary marks are therefore present in every orbit. The computation rules read an exact accepting history of $t$ simultaneous steps from a square of side $`t+1`$. Conversely each accepting history supplies one such square.

The construction tolerates multiple accepting components. In fact a [two-pebble argument](doubling.md) shows why requiring the sentence and the half test themselves to enforce connectedness would obstruct unbounded simulation.

## Forward translation and cost

For a least fixed-point sentence $`\chi`$ with auxiliary order, let $`W_\chi(j)`$ mean disagreement on two orders of **one** relational structure of positive size $j$. Construct the following description before receiving any bound.

On unary input of length $j$, guess one table per input relation on $`[j]`$ and two lists of vertices. Check the lists are permutations and evaluate $`\chi`$ on the two orders using the **same guessed tables**. Accept on different truth values. For fixed vocabulary these tables have polynomial length. A positive fixed point of arity $r$ needs at most $`j^r`$ strict increases from empty and a final equality check. Charge a full evaluation on all tuples in each stage and recurse through nested formulas, allowing scans for every table lookup. This gives an effective polynomial bound on every branch on a fixed finite number of one-sided tapes.

Use the [exact timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) with the [reviewed cost convention](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#forward-sizes-and-cost). A blank machine guesses a positive $j$, writing a left delimiter, $j$ marks and a right delimiter together on the input and timer tapes. Return across the marks and spend one step at the left delimiter. This takes $`2j+3`$ simultaneous steps, without moving left of position zero. A guess that continues forever cannot accept.

Run the evaluator with $`D\ge1`$ timers. Signal the first timer every step. Each timer crosses to the other delimiter, then stays one signal there, reversing direction and sending its own signal on **that same step**. Thus one relay costs $`j+2`$ received signals. A fixed product control can handle multiple simultaneous relays. Choose $D$ effectively so $`(j+2)^D`$ strictly exceeds the evaluator bound including setup for all positive $j$. Store any early result. Enter the accepting halt only on the first final signal with a positive result. There are no continuations of that halt. The accepting times are precisely

```math
 t=\tau(j)=2j+3+(j+2)^D\quad\text{with }W_\chi(j).
```

Apply the square and graph constructions. The signature of $`\chi`$, number of tapes and clock all enter the finite alphabet and sentence. Only the arm length and finite checks grow with that alphabet. The graph degree never exceeds three.

## What the bound preserves

Put $`L_\chi(j)=2c(\tau(j)+1)^2`$. The exact positive spectrum of the compiled sentence is

```math
 \left\{\sum_{\ell=1}^m L_\chi(j_\ell):
    m\ge1,\quad j_\ell\ge1,\quad W_\chi(j_\ell)\text{ for every }\ell\right\}.
```

Indeed each extracted square contributes one indicated term and disjoint unions realize every such sum. In particular, a successful image size produces a doubled size which is outside the single-square image, since twice a positive square is never a square. The exact image guarantee from [the earlier translation](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/inspection.md#one-bounded-algorithm-across-descriptions) would be false for this construction.

For a positive unary horizon $J$ ask **one** balance question through $`L_\chi(J)`$. A disagreement through $J$ gives a single square within this bound. Conversely a nonempty sum within the bound has an individual term within it. Strict increase implies that term comes from a disagreement size at most $J$. A zero horizon has no positive witness. Complement the answer to report order invariance.

The description is fixed first. The unary output has length $`O_\chi((J+2)^{2D})`$ and can be written in that time. For example, count the input in binary, perform the fixed-degree integer arithmetic and decrement the result from its low end per mark written on another tape. The total number of traversed trailing zeroes is bounded by the geometric sum over bit positions. Neither compiling the description nor writing the bound requires knowing the inspector's exponent.

## Reverse translation at any fixed cap

Take any $`\theta`$. In the full least fixed-point language guard that the input relation is irreflexive and symmetric on a nonempty domain. Also exclude any vertex with $`\Delta+1`$ pairwise distinct neighbors, using the extra names of full first-order logic. Replace every $`F(x)`$ by $`x=z`$ for a fresh $z$ to obtain an order-independent test $`T(z)`$.

Use the [two-subsequence test](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity) in the auxiliary order. Let $U$ consist of the points satisfying $T$ and $V$ of the remaining points. Their first, last and next predicates are first-order, excluding earlier, later or intermediate points of the relevant subsequence. Generate a positive binary least fixed point by

```math
 (\mathrm{First}_U(x)\land\mathrm{First}_V(y))\lor
 \exists u\,\exists v\,(R(u,v)\land\mathrm{Next}_U(u,x)\land\mathrm{Next}_V(v,y)).
```

Each stage matches successive equal ranks as long as they exist on both sides. Require a matched pair of last points. This fails for an empty side and otherwise tests equality of the two lengths independently of the order. Finally require $T$ at the first vertex of the whole order.

On a qualifying graph both sides are nonempty. Choosing the first vertex on either side witnesses order disagreement. All other inputs give constant false. Thus this reverse translation preserves each exact size and the identical inclusive bound. The bound costs linear time to copy. Use the complement of the full invariance bit.

## Scope of the comparison

The two directions address [symmetry and the endpoint](https://github.com/amcnamara/research-complexity/blob/a39c41da02e5b478889a4b68f39e01fbb754b73a/programs/uniformity-logic/OBLIGATIONS.md) using one deterministic computable algorithm across descriptions, polynomial for each fixed description. The only effective degree required in the compilation is for evaluating a given formula. To pass from the inspector to bounded-semantics model checking, combine inspection with ordered evaluation. In reverse ask that model checker about the formula and its negation on an empty-relation structure of the bound size, and take the disjunction. These conversions are polynomial per fixed vocabulary for explicit domains. By [Chen and Flum, Definitions 5–6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), the degree-three inspector exists exactly if there is a p-optimal proof system for TAUT. No conclusion on existence or on a class separation follows here.

If connectedness is an **external promise** on candidate graphs, the degree-three equivalence still holds. An individual witness square with modular successors gives a connected graph. A qualifying connected graph still supplies a summand. In reverse, add the order-independent connectedness guard by starting with all diagonal pairs and closing reachability under one further edge by a positive least fixed point, requiring every pair reached. This promise differs from forcing connectedness by the first-point formula itself.

The global and exact questions differ from this bounded claim.

* Without a bound, existence in degree three is undecidable across descriptions by applying the square rule directly to a blank machine simulating a hardwired instance and accepting upon halting. That alone would not give the bounded simulation.
* For each compiled sentence the exact spectrum above is ultimately periodic, with no effective period or threshold asserted. If nonempty let $a$ be its least member. Each residue represented modulo $a$ contains every number in that residue from its first representative onwards, by adding copies of $a$. The same conclusion holds for the **isolate-free part** of the exact spectrum of any fixed first-point sentence under a fixed degree cap. In the [duplication proof](doubling.md) the unmarked additional copy can be any isolate-free graph under the cap. The replies use only its degree bound, existence of neighbors and absence of edges to the marked graph. Consequently the sum of any two sufficiently large isolate-free balanced sizes is another such size, by applying the argument on each summand. Apply the same residue argument to the sizes above the cutoff. An arbitrary finite initial segment does not affect eventual periodicity.

[Verification scope, sources and reproduction](evidence.md).
