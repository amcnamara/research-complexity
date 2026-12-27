# Counting simple graphs with contrary starts

**Yes.** A single fixed ordinary two-variable sentence with equality, a simple undirected graph and just the first point of a varying traversal gives a $`\#\mathrm P_1`$-complete count of labelled graphs admitting disagreement. The reduction uses one polynomial-time unary query and polynomial-time arithmetic. The ordered-pair count is polynomial per sentence. For the hard example the graph count is zero exactly at sizes one and two.

Candidate for [symmetry](../../../../../../OBLIGATIONS.md). The proof needs neither edge orientation nor diagonal marks. It concerns exact counts. No time lower bound for deciding invariance follows.

## What changes under projection

On $`[n]`$, $`n\ge1`$, keep a single irreflexive symmetric edge table $E$ fixed. Let $F$ be the predicate for the first point of a genuine directed spanning successor $T$. It can be written as $`F(x)=\neg\exists y\,T(y,x)`$. This is the only access to $T$. Every point is a possible start, independently of the graph. Write $`b_G`$ for the number of starts giving true on graph $G$. Then

```math
 S_\theta(n)=\sum_G [0\lt b_G\lt n],
 \qquad
 D_\theta(n)=2((n-1)!)^2\sum_G b_G(n-b_G).
```

The first output counts each labelled graph once if it admits contrary answers. The second counts ordered pairs of actual traversals on the same graph, with either one true. There are $`(n-1)!`$ tails per start.

**Membership.** For any fixed sentence in this fragment guess exactly the $`\binom n2`$ edge bits, in fixed pair order. Deterministically evaluate the sentence with each possible singleton $F$, accepting once if both bits occur. Subformula tables over at most two assigned names take polynomial time. Thus $`S_\theta\in\#\mathrm P_1`$ on positive unary inputs. No choice of a traversal or witness enters the branch count.

## How to read two orders in a simple graph

Use the [switch and layout](layout.md) and [incidence lemma](incidence.md) in the [general transfer](transfer.md).

1. Restrict to graphs with exactly one isolate and some nonisolated vertex. Let $`U(n)`$ be their computable labelled count. At the isolate return false. At other starts return true if a check fails. Outside this class always return false. The difference $`U(n)-S_\theta(n)`$ counts graphs passing at **every** nonisolated start.
2. Two paths of consecutive lengths identify a common center from every nonisolated start. Shorter paths of distinct lengths mark three data sets and Boolean values. The tests that define them are ordinary unary formulas in two names. No colours, guessed constants or counting quantifiers occur.
3. Two bipartite incidence blocks on a common row set encode the orders by strict inclusion of neighborhoods. A column start detects duplicate columns. A row start detects incomparable or identical rows and reads both immediate-neighbor relations relative to itself. At all row starts check the bits for quantified subformulas. They are uniquely forced.
4. For a source on $m$ points with two genuine orders and their successors let $`A_\varphi(m)`$ count the true second orders given the natural first order, including any assignments to source unary predicates. With $r$ the fixed number of input and subformula bits, the graph size and count are
   $`n=s_r+3m`$ and $`U(n)-S_\theta(n)=n!\,A_\varphi(m)`$,
   where $`s_r=2+\sum_{d=3}^{r+7}d`$. The difference is zero elsewhere. Reading back the center, paths, first row order and two column lists recovers every label. There is no factor from isomorphic copies, coincident assignments or reversing the ends.

## One fixed description

Use the [exact two-order construction](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) and its [fixed-count application](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/pairs.md). The [review at the pinned version](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md) covers the indexed history correspondence and size map. The [unary clock argument](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md) gives the following composition.

Take a fixed unary interpreter whose accepting-branch count is universal for $`\#\mathrm P_1`$. This step is also [Kuželka, v1, Theorem 1(ii), p. 2](https://arxiv.org/pdf/2609.32959v1#page=2). For any $f$ in the class and input length $j$, obtain a positive polynomially bounded tally length $u$ at which the count equals $`f(j)`$. One blank machine guesses $u$ by writing its marks, simulates the interpreter and waits deterministically on success until

```math
 t=2u+3+(u+2)^d.
```

The exponent $d$ is fixed from the interpreter's time bound. The guess has one finite realization per length. The timer is strictly increasing so a different guessed length cannot add an accepting branch at $t$. The source uses two copies of each cell of a $`(t+1)`$ by $`(2t+1)`$ rectangle and a fixed block length $K$. Its indexed accepting histories are in bijection with true second orders at $`m=2K(t+1)(2t+1)`$ for one fixed first order. In particular repeated instructions are distinguished by their indices and the orders of the auxiliary block points are forced.

Fix this pure source, then its graph sentence once and for all. Query once at

```math
 n=s_r+6K(t+1)(2t+1),\qquad
 f(j)=\frac{U(n)-S_\theta(n)}{n!}.
```

Only the tally map to $u$ depends on the source function. The query is writable in polynomial time in $j$ for that function. The [inclusion-exclusion formula](layout.md#the-switch) for $`U(n)`$ has $n$ terms and uses $`O(n^2)`$ bits even before cancellation. The factorial takes $`O(n\log(n+1))`$ bits. Subtraction and exact division have polynomial bit cost. A zero source count gives **full** support within the switch class at the queried size.

## Pairs, zero and orientation

For $`D_\theta`$, evaluate the exclusive or on the same simple graph with two unary singleton predicates as the two starts. Count those labelled models, then multiply by $`((n-1)!)^2`$. This is the [ordinary two-variable pair calculation](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/result.md#three-different-complexity-statements) with the diagonal fixed false and **one bit** on each unordered pair.

In detail, take types consisting of singleton memberships and bits for quantified occurrences. After normalizing to existential quantifiers, forbid all witnesses for a false bit. For each true bit impose a witness by inclusion-exclusion, marking a subset of true bits at each vertex, forbidding their witnesses and attaching a minus sign per mark. At a vertex test the outer Boolean value and all diagonal prohibitions. For two different vertices test the prohibitions at both ends with each possible edge bit. The number of choices depends only on the two decorated types. Closed occurrences can be checked at every point. After cancellation only the unique correct occurrence bits survive, by induction on nesting.

Sum over type populations with singleton totals one. Use the multinomial count of label assignments and multiply the pair counts over the numbers of pairs of each type combination, with the signs above. Fixed dimension gives polynomially many population vectors, and even the unsigned totals need only $`O_\theta(n^2)`$ bits. This is a uniform algorithm polynomial in unary size per sentence.

For all such sentences $`S_\theta(n)=0`$ iff $`D_\theta(n)=0`$. For the constructed sentence the guard fails at one and two points. At each $`n\ge3`$ the disjoint union of one isolate and a clique on $`n-1`$ vertices passes the guard and fails the layout. There are $n$ choices of the isolate. Thus $`S_\theta(n)\ge n`$ there, and this count cannot encode all tally counts parsimoniously. The loopless directed case also follows by conjoining $`\forall x\forall y\,(E(x,y)\leftrightarrow E(y,x))`$. Every symmetric table represents exactly one simple graph and every other table has constant false output.

The same counts can be supported entirely on connected graphs. In the sentence replace every edge test by $`x\ne y\land\neg E(x,y)`$ at the original arguments. Simple complementation is a bijection on labelled graphs and preserves the start. Each contributing graph now has a universal vertex, so it is connected. This observation also explains why removing only the isolated vertex by complementation would leave a graph with disconnected complement.

[Evidence, comparison and replay](evidence.md) distinguish the prior results, finite checks and Lean coverage. Independent review of the new transfer and its priority remain open.
