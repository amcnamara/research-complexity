# Quarter disagreement at maximum degree three

**Candidate theorem.** Under the uniform time requirement below, an algorithm exists for question 1 **if and only if** one exists for question 2.

1. Given an ordinary two-variable first-order sentence $`\theta`$ with equality, adjacency and a unary first-point predicate $F$, and $`1^H`$, does there exist a labelled simple undirected graph of maximum degree at most three, of positive size $`n\le H`$, with $`8b(n-b)\ge n^2`$? Here $b$ counts vertices $v$ for which interpreting $F$ as $`\{v\}`$ satisfies $`\theta`$.
2. Given a least fixed-point sentence $`\chi`$ on a relational vocabulary with auxiliary linear order, and $`1^J`$, does its truth agree across all orders on every structure through size $J$? This is [full bounded order inspection](https://github.com/amcnamara/research-complexity/blob/ad702be9e1fd3e2f275d69a0d7feb92ec50c3676/programs/uniformity-logic/STATE.md#full-target).

In each question one deterministic algorithm must handle **all** descriptions, taking polynomial time in the unary bound for every fixed description. Equivalence means that an algorithm for either yields one for the other. The degree of the polynomial need not be computable from a description. Whether these algorithms exist remains open.

On one graph the two independent uniform starts, sampled with replacement, disagree with probability $`2b(n-b)/n^2`$. Each start is equally likely also if the two starts are first vertices of independent uniform permutations. Vertex labels and the remaining order are invisible to $`\theta`$. Both reductions below translate **failure** of invariance to a positive answer, so complement the bit when deciding invariance. Empty structures cannot witness disagreement.

## Why the two earlier arguments need another step

The [degree-three construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md) uses exact half to pay for local checks. Uniform rational allowances cannot equal $`\alpha=(2-\sqrt2)/4`$, the lower cutoff here. A fixed excess can accumulate with the number of cells and pay for a failed test. The [reviewed quarter construction](https://github.com/amcnamara/research-complexity/blob/ec03c2f378501526a9d22c27d0a55b5e2fee0b69/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-quarter/review.md) uses a common global layout with large incidences to control the surplus. Its [exact counts](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/result.md#the-step-that-preserves-zero) do not supply the required degree bound.

Here the margin of a good cell is proportional to either $1$ or $`-\sqrt2`$. The cells arrange themselves in rows that contract the sum of these weights by $`3-2\sqrt2`$ under refinement. The graph can be damaged, with no global rows. The [counting lemma](defects.md) bounds the signed weight of **every subset** of good cells using the number of horizontal edges crossing the subset. It proves that every passing graph has more good roots than failed checked cells. One root therefore keeps a complete computation even if some votes have been lost elsewhere.

* [The degree-three encoding](ports.md) supplies disjoint checked cells and the local rule over a finite alphabet. All labels and links can be read using the first-point singleton and only two reusable names.
* [Expanding rows](hierarchy.md) force the descendants of one surviving root to be whole rectangles. A final rectangle contains an accepting history. Doubling the cell sizes and allowances on its active rows makes the cost strictly increase with the halt time, even at fixed height.
* [Size calculation](hierarchy.md#size-and-margin) gives an explicit $`S(t)`$. For every accepting time $t$ there is a passing graph of size $`S(t)`$. Every passing graph has size at least $`S(t)`$ for **some** accepting time $t$. Extra disconnected components may pass along with a clean history. We make no claim of zero counts at sizes outside the image.

## One query for every forward horizon

Let $`W_\chi(j)`$ mean that two orders disagree on **one** structure of positive size $j$. Compile the following blank, one-sided multitape machine from $`\chi`$ before receiving the bound.

On a unary guess of $j$, guess a table for each input relation on $`[j]`$ and two lists of $j$ vertices. Require permutations and evaluate $`\chi`$ using the same guessed tables with each order. Succeed exactly on different truth values. All table lengths are polynomial for the fixed vocabulary. A positive fixed point of arity $a$ stabilizes from empty after at most $`j^a`$ strict increases and a final equality check. Charge full tuple enumeration at each stage, recursive evaluation of subformulas including nested fixed points, initialization and tape scans even for lookups. The resulting bound on every branch is an effective polynomial.

Use the [exact timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) as in the [degree transfer](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md#forward-translation-and-cost). Write a left delimiter, $`j\ge1`$ marks and a right delimiter on the input and timer tapes together, turn back at the right delimiter, cross all marks and spend one step at the left delimiter. This uses $`2j+3`$ simultaneous steps. An infinite guess never accepts. During evaluation signal the first timer every step. Per received signal each timer moves one position towards the other delimiter until there, then on the next signal stays, turns and sends a signal on that same step. Simultaneous relays use a finite product control. Each relay costs $`j+2`$ received signals. Choose the number $`D\ge1`$ of timers effectively so $`(j+2)^D`$ strictly dominates the evaluation bound, including all further setup for every positive $j$. Remember an early outcome. Enter the final accepting halt when the last timer signals for the first time, provided evaluation succeeded. Thus the accepting times are precisely

```math
 t=\tau(j)=2j+3+(j+2)^D,\qquad j\ge1,\quad W_\chi(j).
```

Compile this machine to the local rule and then the graph sentence. The finite control, alphabet, scale $K$, all walks and the sentence are fixed before $J$ is given. For $`J\ge1`$ ask the graph question once at

```math
 H=S(\tau(J)).
```

Indeed a passing size $`n\le H`$ supplies $`W_\chi(j)`$ with $`S(\tau(j))\le n`$. Strict increase of both maps forces $`j\le J`$. Conversely disagreement at any $`1\le j\le J`$ supplies the graph of size $`S(\tau(j))\le H`$. Return no disagreement at zero. There is no rounded query requiring a second search.

All costs are charged. The finite compilation is computable and constant per $`\chi`$. The [row recurrence](hierarchy.md#size-and-margin) takes $`O_\chi(\log(J+2))`$ iterations on integers of $`O_\chi(\log(J+2))`$ bits. The input can be counted in binary and the resulting bound decremented at its low end on a separate tape, writing one unary output mark per decrement. The total work passing trailing zeros and returning is linear by summing over bit positions. Including ordinary integer arithmetic, the forward query takes $`O_\chi((J+2)^{4D})`$ time to prepare. The inspector runs on a fixed description and this polynomial-length input. Its own polynomial composes with that cost without needing an algorithm to recover its exponent.

## Reverse at the identical size

Use the [reviewed rank comparison](https://github.com/amcnamara/research-complexity/blob/ec03c2f378501526a9d22c27d0a55b5e2fee0b69/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-quarter/review.md#reverse-translation-and-cost), adding the degree guard. Given **any** $`\theta`$, replace $`F(x)`$ by $`x=z`$ with fresh $z$ to form the order-independent predicate $`T(z)`$. Require at least two vertices, symmetric irreflexive adjacency and no vertex with four distinct neighbors. These guards use the unrestricted first-order part of the target language. A singleton cannot meet the threshold.

In the auxiliary order form the following lexicographic lists.

* Left, all ordered pairs, including equal pairs.
* Right, tuples $`(x,y,i,j,k)`$ with $`T(x)`$ and $`\neg T(y)`$, and with the last three coordinates independently chosen from the first two vertices.

First, last and next on either list are first-order definable by excluding earlier, later or intermediate eligible tuples. Generate a positive least fixed point of arity seven on pairs of list entries by

```math
 (\mathrm{First}_L(u)\land\mathrm{First}_R(v)) \lor
 \exists u'\,\exists v'\,(P(u',v')\land\mathrm{Next}_L(u',u)\land\mathrm{Next}_R(v',v)).
```

Here each tuple quantifier abbreviates a coordinate block. Starting from empty, each stage adds the next pair of equal ranks until one list ends. Require the last left tuple to have a match. The left length is $`n^2`$ and the right length is $`8b(n-b)`$, so this is exactly the desired comparison and is order independent, even though the tags vary with the order.

Finally conjoin $T$ at the first vertex. On a passing graph both truth values occur. Place a vertex of either kind first on the same structure to witness disagreement. All other structures give constant false. Thus each exact size transfers in reverse. Copy the unary bound in linear time, paying also for the fixed effective compilation, and complement the invariance answer. At zero the existence question is false.

## Consequence and comparisons

[Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) connect this requirement to a p-optimal proof system for TAUT. To match their semantics, bounded inspection followed on success by ordered evaluation decides their model-checking problem. Conversely check the sentence and its negation on a fixed structure of the bound size with all input relations empty, and take the disjunction. If invariance fails both checks fail. Otherwise exactly one succeeds. Constructing that structure and evaluating on an order have polynomial cost per fixed signature and sentence. The resulting equivalence at degree three gives no verdict on existence of a checker or on a class separation.

[Controls](controls.md) give the same equivalence for every fixed rational minority share strictly between zero and one half at degree three, a uniform algorithm through degree two and the precise comparison with the sublinear minority argument. [Evidence](evidence.md) records prior work, formal scope, finite tests and reproduction.
