# Exact half on cubic graphs captures full bounded inspection

**Candidate theorem.** The following questions are equivalent for the existence of one deterministic algorithm polynomial in the unary bound for each fixed description.

1. Given an ordinary two-variable first-order sentence $`\theta`$ with equality, adjacency and a unary singleton $F$, and $`1^H`$, is there a labelled simple undirected graph of positive size $`n\le H`$ on which **every vertex has degree three** and exactly half the starts satisfy $`\theta`$?
2. Given a least fixed-point sentence $`\chi`$ with an auxiliary linear order, and $`1^J`$, is the truth of $`\chi`$ independent of the order on every finite relational structure through size $J$? This is the [full inspection target](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#full-target).

A start $x$ means $`F=\{x\}`$ on one unchanged graph. The labels supply no predicates. Every vertex is first in equally many permutations. In the second question the two orders of a counterexample use the **same** relation tables. Both translations below exchange a positive balance answer with **failure** of invariance, so deciding invariance takes one complementation. Empty structures never give disagreement. Neither compiler receives a size bound as input. No algorithm producing the inspector's exponent is assumed.

## What replaces degree variation

The [earlier construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md#replacing-the-global-layout) uses leaves to mark the directions of permutations and an unbranched tail for votes. Making all degrees three removes its tests for leaves and forward steps.

[The cubic construction](diamonds.md) realizes the same local rules. Chains of diamonds transmit a direction even though a two-variable formula need never distinguish the middle twins. A marker has a short closed branch with a terminal distance encoding the arm. Along a voting tail, the pattern of neighbors in the same distance layer locates a hub. Requiring two additional steps beyond that pattern prevents a false hub at the closed end. With $q$ labels, $`k=q+9`$ and $`C=64k+128`$ vertices per cell, exactly $`C/2`$ positions are available for votes. Checked cells in an arbitrary cubic input are identical or disjoint. Equality forces complete coverage and a successful check at every cell.

## Forward compilation

Let $`W_\chi(j)`$ denote order disagreement on some structure of size $`j\ge1`$. Build a blank nondeterministic machine with a fixed finite number of one-sided tapes, heads initially at zero, simultaneous moves by at most one position, and an accepting halt without continuation.

On unary length $j$ the verifier guesses the input tables and two lists of vertices, checks the lists are permutations, evaluates $`\chi`$ on the tables with each order and succeeds just on different answers. Table lengths are polynomial for the fixed vocabulary. Evaluate every subformula by enumerating its assignments. A positive fixed point of arity $a$ needs at most $`j^a`$ strict increases from empty and one final equality check. Charge the recomputation at each stage, nested evaluations, tape scans and initialization. This gives an effective polynomial bound on all verifier branches.

Use the [published timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) with the [reviewed cost convention](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#forward-sizes-and-cost). Guess positive $j$ by writing a left delimiter, $j$ marks and a right delimiter on the input and timer tapes together. Move left when writing the right delimiter, return across the marks and stay one step at the left delimiter. This takes $`2j+3`$ transitions. An infinite guess cannot accept.

During verification signal the first timer every transition. Each timer moves on a signal towards the opposite delimiter, then on the signal when reading it stays, turns around and signals the next timer on that very transition. A product control handles simultaneous turns. One turn takes $`j+2`$ signals. Choose $`D\ge1`$ timers effectively so $`(j+2)^D`$ strictly exceeds the verifier bound, including setup for every positive $j$. Save early answers. Accept only on the first signal out of the final timer, and only on success. The possible accepting times are exactly

```math
 t=\tau(j)=2j+3+(j+2)^D,\qquad j\ge1,\quad W_\chi(j).
```

## Which sizes occur

Apply the [finite square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) to this machine. This step is unchanged at the cell level. To specify what the cubic decoder must implement, here are the hypotheses and the size argument.

* Two permutations $`h,v`$ commute. Mark first columns by $X$ preserved by $v$ and first rows by $Y$ preserved by $h$. Ignore comparisons across selected cuts entering the respective marks. On uncut right steps the permitted sign pairs are $`(-,-),(-,0),(0,+),(+,+)`$. Forbid $`+`$ in first columns and $`-`$ in last columns. Use reversed signs for vertical steps and the respective row boundaries. Each cut segment has exactly one zero and an uncut cycle has none. In a joint orbit the vertical permutation transports horizontal cycles and their marks, and conversely. Thus exactly one direction having cuts is impossible.
* For the possibility of no cuts, use digits from $1$ to $6$, multiplier pairs $`(p,s)=(2,1),(1,3)`$ constant along uncut horizontal steps, and left and right carries in $`\{-1,0,1,2\}`$ matching at uncut horizontal joins. Off vertical cuts require $`p d(u)-s d(v(u))`$ equal to right minus left carry at $u$. In an uncut orbit summing along a horizontal cycle forces the next positive row total to double or divide by three. A return to the same cycle would equate a positive power of two and a positive power of three, or a positive power of one of them and one. For finite squares, [floor differences](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#extraction-and-realization) give admissible digits and carries for every side.
* There are now cuts in both directions in each orbit. Backwards distances to the last marks give unique coordinates from a corner by commutation and mark preservation. This yields disjoint rectangles, including when joins across the seams are shifted. One zero per row and per column forces squares. Use a common indexed transition across each nonfinal row, symbols per tape at each column and head bits. Check initial blank data and heads at the first column, shared state, reads and writes, copying away from heads, and head arrivals from adjacent positions or by staying. Forbid moves beyond the sides. Require an accepting halt exactly at the last row. [History induction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#computation-inside-a-square) gives precisely sides $`t+1`$ for accepting times $t$, since the first $t$ steps never need columns beyond $t$.

These checks use only a finite alphabet and fixed walks to compare labels and endpoints. Let $q$ be the resulting alphabet size. Compile the cubic sentence with the corresponding $C$. Put $`L_\chi(j)=C(\tau(j)+1)^2`$. Its exact positive balance spectrum on cubic graphs is

```math
 \left\{\sum_{\ell=1}^m L_\chi(j_\ell):
 m\ge1,\ j_\ell\ge1,\ W_\chi(j_\ell)\text{ for all }\ell\right\}.
```

Indeed every balanced graph is covered by cells satisfying the rule and so pays the total cost of its squares. Conversely a single accepting computation gives a square, and disjoint unions realize every nonempty sum. The allowed repeats matter. Twice a positive square cannot be a square, so two copies already give a size outside the single-square image.

For $`J\ge1`$ make **one** query through $`H=L_\chi(J)`$. A positive disagreement size $`j\le J`$ gives its square within this bound. A nonempty sum within the bound contains a term within it. Since both $`\tau`$ and the square cost strictly increase on positive inputs, its $j$ is at most $J$. At zero return no disagreement. This verifies all successive horizons, without searching for a first failure size.

Compilation, including every finite formula expansion, is computable and charged once per invocation. On fixed $`\chi`$ it costs a constant. Counting the unary input in binary, doing the fixed-degree arithmetic and writing the unary output cost $`O_\chi((J+2)^{2D})`$ time. For example, decrement the binary result from the low end while writing one mark on another tape per decrement. The total work scanning past trailing zeros and returning is linear by summation over bit positions. Applying the putative inspector to its fixed description and polynomial-length query still takes polynomial time per $`\chi`$. The choice of $D$ depends on the effective evaluation bound only.

## Reverse translation

For any allowed $`\theta`$, replace $`F(x)`$ by $`x=z`$ for a fresh $z$, giving the order-independent test $`T(z)`$. Use one binary input relation and guard nonemptiness, irreflexivity, symmetry and **exactly three** neighbors per vertex. The latter is first order in the full target by naming three distinct neighbors and requiring every neighbor to be among them.

In the auxiliary order list the vertices satisfying $T$ and the vertices failing $T$ as subsequences $`U,V`$. First, last and next in each are first-order comparisons excluding an earlier, later or intermediate member of that subsequence. Use the [reviewed comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity), a binary positive least fixed point with defining body

```math
 (\mathrm{First}_U(x)\land\mathrm{First}_V(y))\lor
 \exists u\,\exists v\,(P(u,v)\land\mathrm{Next}_U(u,x)\land\mathrm{Next}_V(v,y)).
```

Starting empty, each strict stage matches the next equal ranks. Require the two last vertices to be matched. This rejects an empty subsequence and tests equal positive sizes independently of the order. Finally conjoin the guard, this comparison and $T$ at the first vertex of the entire order. On a balanced cubic graph either truth value may be placed first. On any other structure the conjunction is constantly false. This gives equivalence at **each exact size** in reverse and preserves the unary bound, with linear copying cost plus fixed compilation. Complement the invariance bit to decide balance.

## Consequences and limits

* The same inclusive equivalence holds if **connectedness** is additionally required. A single square with modular successors gives a connected cubic graph, as each cell is connected and the grid joins connect all cells. A connected balanced graph still supplies at least one square. In reverse conjoin a reachability guard, starting with the diagonal and closing pairs under one more edge by a positive least fixed point. This observation does not assert that the exact spectrum of connected witnesses is the full set of sums.
* [Degree exactly two](comparisons.md#degree-exactly-two) has a uniform algorithm by words of cycles. [Two twelve-vertex examples](comparisons.md#an-instance-on-twelve-vertices) explain why unmarked counting alone cannot test the required property of a supplied cubic graph.
* The [program endpoint](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#implication) is [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). The bounded inspector followed on success by ordinary ordered evaluation gives their model checker. Conversely check the sentence and its negation on one structure of the bound size with all input relations empty, and take the disjunction. Both fail if invariance fails, and otherwise exactly one succeeds. Preparing that structure and the evaluations are polynomial per fixed description. Thus the cubic question retains the same requirement as existence of a p-optimal proof system for TAUT. Whether such a checker exists remains open.

[Evidence, limitations and replay](evidence.md).
