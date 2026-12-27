# Exact half on bipartite cubic graphs captures bounded order inspection

**Candidate theorem.** The following two questions are equivalent for the existence of one deterministic algorithm on all descriptions running in polynomial time in the unary horizon per fixed description.

1. Given an ordinary two-variable first-order sentence $`\theta`$ over equality, adjacency and a unary singleton $F$, and $`1^B`$, is there one labelled simple undirected **bipartite** graph with every vertex of degree exactly three, of some size $`1\le n\le B`$, for which exactly half the starts make $`\theta`$ true?
2. Given a least fixed-point sentence $`\chi`$ with an auxiliary linear order and $`1^J`$, is there a relational structure through size $J$ on which two orders give different answers?

In the first question $`F=\{x\}`$ designates the first vertex. The graph stays unchanged for all choices of $x$. The parts and labels supply no predicates. In the second question the orders use the **same relation tables**. Both existential tests reject zero. Complement the disagreement answer once to obtain [full bounded order inspection](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#full-target).

## Why two exits suffice

A [single attached branch](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/arms.md) is impossible. Its internal degree sums in the two parts would differ modulo three. Also, equal-length arms returning to the same hub across one joining edge would close an odd cycle. [Two exits per detour](units.md) deals with both obstructions. Give consecutive adjacent sites a second route through one or two copies of $`K_{3,3}`$ minus an edge. Use three arms at each of two hubs per cell. Keep both outgoing permutation arms at $X$ and both incoming ones at $Y$. The two other arms join these hubs inside the cell. The position of the sole long unit on an arm codes the direction or letter. Each arm has $`k=q+5`$ units for $q$ letters.

The [translation lemma](decoder.md) realizes finite local rules on labelled cells with two permutations. A local rule tests labels and equality at endpoints of fixed walks. All checks expand to unary sets and singleton tests using two reusable variables. Each short unit has four eligible positions among eight, each long unit seven among fourteen, and just one hub votes. Each cell costs

```math
 C=48k+38.
```

In any simple cubic input deleting vertices on four-cycles for the proof leaves the checked paths intact. A common position identifies one checked cell. Thus at most half the vertices can vote. At equality every position is covered, every eligible vertex votes and the rule holds everywhere. The named hub roles then yield a global bipartition. Conversely any rule model on $`c\ge1`$ cells gives a simple bipartite cubic graph balanced at size $cC$. This equivalence of sizes applies even to permutation fixed points, overlaps of the two permutations and disconnected models.

## From arbitrary order disagreement

Let $`W_\chi(j)`$ denote disagreement at exact size $`j\ge1`$. Use the [blank timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) and [reviewed cost convention](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#forward-sizes-and-cost). The following details specify the dependence of the new graph size on the horizon.

A nondeterministic verifier on unary $j$ guesses the relation tables once and two lists of vertices of this carrier. Check that each list is a permutation. Evaluate $`\chi`$ with each order and test for unequal answers. For fixed vocabulary the tables are polynomial in $j$. Enumerate assignments for subformulas. A positive fixed point of arity $a$ has at most $`j^a`$ strict increases from empty followed by a final comparison. Counting all body evaluations, nesting, tape scans, setup and validation gives an effective polynomial time bound by syntax induction.

A blank machine has a fixed finite number of one-sided tapes, starting at zero, with simultaneous moves of at most one. Guess $j$ by writing a left delimiter, at least one mark, the rest of the $j$ marks and the right delimiter simultaneously on all length and timer tapes. Move left on writing the right delimiter, return across the marks and stay one step at the left delimiter. This costs $`2j+3`$ transitions. An infinite guess cannot accept.

Signal the first timer on every verification step. A timer moves toward the opposite delimiter per signal. On the signal reading that delimiter it stays, reverses and signals the next timer on that same transition. Simultaneous turns are finite control. Turns are separated by $`j+2`$ signals, including the first turn from the initial delimiter. Use $`D\ge1`$ timers so $`(j+2)^D`$ strictly exceeds the verifier bound for every positive $j$. For a bound $`A(j+2)^e`$ choose $`D=e+b`$ with $`b\ge1`$ and $`3^b\gt A`$. Save early answers, enter accepting halt only at the first output of the last timer on success, and allow no further steps. The possible accepting times are exactly

```math
 t=\tau(j)=2j+3+(j+2)^D,\qquad j\ge1,\quad W_\chi(j).
```

### The square rule

Use [the published finite rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) with this machine. Here are the checks that prevent the joins of an arbitrary balanced graph from admitting an unintended size.

* Require the two permutations to commute. Mark first columns by a bit preserved by vertical steps, and first rows by a bit preserved by horizontal steps. Cut steps entering the respective marks for selected comparisons. In a joint orbit the vertical permutation transports the marked horizontal cycles to each other and conversely. For either direction all its cycles have cuts or none do.
* Use one sign per cell, allowing $`(-,-),(-,0),(0,+),(+,+)`$ along uncut horizontal steps. Forbid $`+`$ at first columns and $`-`$ at last columns. Reverse the signs for the row boundaries and uncut vertical steps. Each cut segment has exactly one zero, each uncut cycle none. This excludes cuts in just one direction.
* To exclude a completely uncut orbit use digits $1$ through $6$, multiplier pairs $`(p,s)=(2,1),(1,3)`$ constant along uncut horizontal steps and left and right carries in $`\{-1,0,1,2\}`$ agreeing across uncut horizontal joins. On an uncut time step require $p$ times the digit minus $s$ times the next digit to equal right minus left carry. In an uncut orbit row sums telescope, so the next positive row sum doubles or divides by three. Finiteness would give $`2^u=3^v`$ for $`u+v\gt0`$. For finite squares [floor differences](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#extraction-and-realization) give admissible digits and carries for every side.
* Both kinds of cuts now occur. Backward distances to the preceding marks, including zero at a mark, identify a corner and coordinates uniquely by commutation and preservation. Distances to the next cuts there give the rectangle dimensions. These rectangles partition the cells even when the joined sides of different rectangles are shifted. Counting zeros by rows and columns forces squares.
* [History checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#computation-inside-a-square) use a common indexed transition on each nonfinal row, a symbol and head bit per tape per column, and an accepting halt exactly on the last row. Check blank initial data, initial heads in column zero, states, reads, writes, copying and head arrivals including stays. Forbid movement past the ends. Induction gives an accepting run. Conversely a run of $t$ steps visits only columns zero through $t$ and fills a square of side $`t+1`$.

Every check uses a finite alphabet and fixed walks. The proof depends only on the local rule interface, so its use here incurs the new constant $C$ and no other graph padding.

### Exact spectrum and one inclusive query

Let $q$ be the resulting alphabet size and put $`L_\chi(j)=C(\tau(j)+1)^2`$ with $C$ as above. The positive balance spectrum of the compiled sentence on bipartite cubic graphs is exactly

```math
 \left\{\sum_{i=1}^{m} L_\chi(j_i)\ \middle|\space
 m\ge1,\quad j_i\ge1,\quad W_\chi(j_i)\text{ for every }i\right\}.
```

Indeed a balanced graph is exhausted by cells satisfying the local rule, hence pays for all the extracted squares. Conversely each accepting square admits the construction and disjoint unions give all nonempty sums with repetitions. These sums matter. The area of two equal positive squares is never a single square.

For $`J\ge1`$ query the one compiled sentence through $`B=L_\chi(J)`$. An index $`j\le J`$ with $`W_\chi(j)`$ supplies its single term in range. A nonempty sum in range contains a term in range, whose index is at most $J$ by strict increase. No search for an unknown first disagreement is needed.

Charge the entire compiler, including the machine, local rule, constants and all expansions to two names, on every invocation. This is an effective finite cost for each fixed $`\chi`$, independent of $J$. Unary input counting, arithmetic and writing the query take $`O_\chi((J+2)^{2D})`$ time. Count in binary and write the output by repeated decrements from the low end, writing a mark on another tape per decrement. The total scanning of trailing zeros and returning is linear in the number of decrements by summing over powers of two. Input counting has the same bound using trailing ones. The resulting call is polynomial per description, since its sentence is fixed and its unary size polynomial. The effective $D$ bounds the explicit verifier. No procedure for obtaining a degree from the putative inspector is used.

## From balance back to disagreement

For arbitrary $`\theta`$ the [reverse translation](reverse.md) replaces $`F(u)`$ by $`u=z`$ with fresh $z$, defining an order-independent test $`T(z)`$. Guard nonempty simple cubic inputs and forbid a diagonal pair in the positive least fixed point of odd walks. This enforces bipartiteness without a named side. In the auxiliary order pair the success and failure subsequences of $T$ by equal rank, using another positive binary least fixed point. Require a matched pair of last elements. Finally test $T$ at the first element of the order.

The guard and rank comparison are independent of the order. On a qualifying balanced graph either truth value can be first. On every other input the sentence is constantly false. This gives equivalence on the very same relation at every exact size. Copy the unary horizon unchanged in linear time plus fixed compilation. The [small example](reverse.md#a-sixteen-vertex-test) also shows why the odd-walk guard matters on arbitrary descriptions.

## Consequence

This extends the [earlier comparison](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/result.md) in a different direction. No additional girth requirement is imposed and the construction uses four-cycles. At the [program endpoint](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#implication) this retains the existence question for a p-optimal proof system for TAUT by [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). An invariance inspector followed on success by ordinary ordered evaluation gives their checker. Conversely invoke the checker on the sentence and its negation on one structure of the bound size with empty input relations and take the disjunction. Both reject if invariance fails, and otherwise exactly one succeeds. All structure preparation and evaluation cost polynomial time per fixed description.

Existence of that checker remains open. The result compares **arbitrary** deterministic algorithms in the stated model, with no restriction requiring the algorithm itself to be symmetric or definable. [Evidence, formal scope and replay](evidence.md).
