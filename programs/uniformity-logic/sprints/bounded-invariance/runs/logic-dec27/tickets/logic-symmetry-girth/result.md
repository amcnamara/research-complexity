# Exact half on cubic graphs with a girth requirement

**Candidate result.** For every fixed integer $`g\ge3`$, exact balance through a unary bound on simple cubic graphs of girth at least $g$ is equivalent to [full bounded order inspection](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#full-target) for the existence of a single deterministic algorithm polynomial per fixed description. For the growing requirement $`d(n)=\max(3,\lceil\log_2(n+1)\rceil)`$ there is an unconditional algorithm. Its [finite search](growing.md) needs only positive orders below $`2^{2r+4}`$ for quantifier rank $r$.

For balance the input is an ordinary two-variable first-order sentence $`\theta`$ with equality, adjacency and a unary predicate $F$, and a unary bound $H$. Ask for **one** labelled simple undirected graph with $`1\le n\le H`$, every vertex of degree exactly three, meeting the girth requirement, for which precisely half the interpretations $`F=\{x\}`$ give truth. Labels give no extra predicates. Each vertex is first in equally many permutations. The graph stays fixed for all starts.

For full inspection the input is a least fixed-point sentence $`\chi`$ with auxiliary linear order and a unary bound $J$. Ask whether any two orders on the **same** relational structure give the same truth value, on every structure through size $J$. We translate balance to the **failure** of invariance and conversely. The algorithms use one complementation when deciding the positive invariance question. Reject balance and disagreement at bound zero. There is no order disagreement on the empty structure.

## What survives a fixed girth requirement

The [cubic result](https://github.com/amcnamara/research-complexity/blob/6bccf8a91ff0ad0fd379e548d16a485af53ca1d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-regular/result.md) uses [chains of diamonds](https://github.com/amcnamara/research-complexity/blob/6bccf8a91ff0ad0fd379e548d16a485af53ca1d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-regular/diamonds.md), each containing triangles. This already violates girth four. The replacement realizes the same finite local rules at an exactly computable cost per cell.

* [Branch construction](caps.md). A cap has all degrees three except a root of degree two for attachment by one edge. A full binary tree with distant switches of edges among its leaves realizes the largest possible cap at height $`h=g+3`$ and also supplies a shorter cap at height $`h-1`$. Including the attachment site, let $`V=2^{h+1}`$ be the maximum long size and $P$ the minimum short size. The latter is computable by a finite search at fixed $g$.
* [Reading directions](arms.md). A cell has two hubs with three arms each. The first long cap on each arm identifies its role or letter. The remaining length allows the formula to test continuation in distance layers from the current point. The point may start anywhere inside a voting cap. In malformed inputs, removing all small sides with just one exit leaves a path through each checked site. A shared site identifies the same hub, so distinct checked cells are disjoint.
* [Equality case](caps.md#calibrating-the-votes). For an alphabet of $q$ letters take the least $`m\ge3`$ with $`Vm\ge q+h+g+9`$, and put $`a=Pm`$, $`b=Vm-1`$. Each arm has $a$ long and $b$ short sites. Long sites and their caps may vote except for $`3P-1`$ specified site vertices. The cost is

```math
 C=2+6aV+6bP=2\bigl(6aV-(3P-1)\bigr).
```

A smaller long cap or a larger short cap can only increase the deficit of votes from half. Exact half forces coverage by checked cells, attainment of every size extremum and successful voting at every eligible vertex. The cells therefore satisfy the rule everywhere, with one label and two permutations. Conversely each finite rule model of $`c\ge1`$ cells yields exact balance at size $cC$. All choices of constants, rule tests and unary formulas are effective before the bound is supplied.

## Compiling disagreement

Let $`W_\chi(j)`$ mean that a structure of size $`j\ge1`$ witnesses disagreement. Reuse the [timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) and [cost argument](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#forward-sizes-and-cost) with the following conventions.

A blank nondeterministic machine works on finitely many one-sided tapes with heads initially at zero and simultaneous moves of at most one. After guessing unary $j$, its verifier guesses one table per input relation and two lists of the same carrier, checks that both lists are permutations, evaluates $`\chi`$ in the two resulting orders and tests for different answers. The vocabulary and arities are fixed. Tuple enumeration handles each first-order step, and a positive fixed point of arity $s$ makes at most $`j^s`$ strict increases followed by a final test. Charge every evaluation of its body including nested fixed points, tape scans, preparation and validation. Syntax induction gives an effective polynomial time bound for **this verifier** on all branches.

Write one left delimiter, $j$ marks with at least one required, and a right delimiter on the length and timer tapes simultaneously. Move left when writing the right delimiter, return over all marks and stay one step at the left delimiter. This takes $`2j+3`$ transitions. An infinite guess never accepts. During verification deliver one signal each step to the first timer. Each timer moves toward the opposite delimiter on a signal, then stays, reverses and signals the next timer when reading that delimiter on a signal. Turns propagate on the same step by finite product control. A turn costs $`j+2`$ signals. Take $`D\ge1`$ timers so $`(j+2)^D`$ strictly dominates the verifier bound for all positive $j$. For a bound $`A(j+2)^e`$ take $`D=e+b'`$ with $`b'\ge1`$ and $`3^{b'}\gt A`$. Retain an early answer until the first output of the last timer. Only success then enters an accepting halt with no outgoing step. Possible accepting times are exactly

```math
 t=\tau(j)=2j+3+(j+2)^D,\qquad j\ge1,\quad W_\chi(j).
```

### From the clock to a local rule

Apply the [square construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). Its premises matter because the formula never receives a grid order or an assurance about how the joins close.

1. The two permutations commute. Mark first columns by a bit preserved by vertical motion and first rows by a bit preserved by horizontal motion. Cut the steps **entering** those marks in their respective directions for selected comparisons only. Each joint orbit has either cuts on every horizontal cycle or none, by commutation and preservation. The vertical statement is the same.
2. Give each cell one sign. On uncut horizontal steps allow $`(-,-),(-,0),(0,+),(+,+)`$. Forbid $`+`$ at a first column and $`-`$ at a last column. Apply the tests with signs reversed vertically. Each cut segment has exactly one zero and an uncut cycle has none. Thus an orbit with cuts in just one direction is impossible.
3. To exclude an orbit without cuts, use digits $1$ through $6$, multiplier pairs $`(p,s)=(2,1),(1,3)`$ constant along uncut horizontal steps, and left and right carries in $`\{-1,0,1,2\}`$ matching across those steps. Off vertical cuts require $p$ times the digit minus $s$ times the next row digit to equal right minus left carry. In the absence of cuts, summation over a horizontal cycle cancels the carries. Its positive digit sum doubles or divides by three on transport to the next cycle. A finite return would require $`2^i=3^j`$ with $`i+j\gt0`$. For realization with cuts the [floor differences](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#extraction-and-realization) provide admissible digits and carries for every side.
4. Backward distances to the preceding marks, including zero at a mark, recover a unique corner and coordinates by commutation. The rectangles thereby partition the cells even if the joins across cuts shift their alignment. Counting zeros by rows and columns forces squares. The [history rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#computation-inside-a-square) puts a common indexed transition on each nonlast row, with a symbol and head bit per tape in each column. Check blank initial data, initial heads in the first column, states, reads, writes and copying elsewhere. Check head arrivals from adjacent columns or by staying, forbid movement past the ends and require accepting halt exactly in the last row. Induction gives a computation. Conversely $t$ steps stay in columns zero through $t$, so an accepting computation fills a square of side $`t+1`$.

All tests use labels and equality of endpoints of fixed walks. This gives an effective finite alphabet for the [translation lemma](arms.md#local-rule).

## Exact costs and the inclusive question

Put $`L_{\chi,g}(j)=C(\tau(j)+1)^2`$. On cubic graphs of girth at least $g$ the exact positive balance spectrum of the compiled sentence is

```math
 \left\{\sum_{\ell=1}^{s}L_{\chi,g}(j_\ell)
 \ \middle|\ s\ge1,\quad j_\ell\ge1,\quad W_\chi(j_\ell)\text{ for every }\ell\right\}.
```

Every balanced graph pays for all its squares. Conversely take the disjoint union of the intended realizations for any such list, with repetitions allowed. Two copies of a single positive square already have a combined area that cannot be a single square, so a restriction to one summand would lose actual sizes.

For $`J\ge1`$ use **one** query through $`H=L_{\chi,g}(J)`$. A disagreement at $`j\le J`$ supplies a single term within the bound. A nonempty sum at most $H$ contains a term at most $H$, and strict increase of $`L_{\chi,g}`$ forces its index to be at most $J$. Thus the complete inclusive answer is correct at every bound.

Each compilation is charged on each invocation. For fixed $`g,\chi`$ this includes a finite constant for cap search, machine construction, local rules and expansion to two names. Counting unary input, fixed-degree binary arithmetic and writing the unary query take $`O_{\chi,g}((J+2)^{2D})`$ time. For linear writing cost in the output length, decrement from the low end of a binary counter and return there, writing a mark on another tape at each decrement. The sum of lengths of trailing zero runs is bounded by summing the number of multiples of each power of two up to the initial counter. Binary counting of the input uses the analogous bound. A putative balance algorithm runs on a **fixed** compiled sentence and a polynomial-length query. No exponent for that algorithm has to be computed.

## Reverse direction at the very same sizes

Start with any allowed $`\theta`$ and fixed $g$. Work over one binary input relation and an auxiliary order. Use a first-order guard in the full target for nonemptiness, irreflexivity, symmetry, exactly three distinct neighbors at every vertex and no simple cycle of length $3$ through $`g-1`$. For the degree condition quantify three distinct neighbors and require all neighbors to appear on the list. For each forbidden length exclude a tuple of that many pairwise distinct points with the cycle edges. At $`g=3`$ the exclusion list is empty.

Replace each $`F(u)`$ in $`\theta`$ by $`u=z`$ for a fresh variable $z$ to obtain an order-independent $`T(z)`$. In the auxiliary order take subsequences $U$ of successes and $W$ of failures of $T$. First, last and next within either part use first-order comparisons restricted to that part. Use the [rank test](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity), a positive binary least fixed point with body

```math
 (\mathrm{First}_U(x)\land\mathrm{First}_W(y))\lor
 \exists u\,\exists v\,\bigl(R(u,v)\land\mathrm{Next}_U(u,x)
                           \land\mathrm{Next}_W(v,y)\bigr).
```

Each strict stage from empty adds the next pair of equal ranks. Require a matched pair of last vertices. This tests equality of the two positive sizes independently of the order and fails for an empty part. Conjoin the guard, this test and $T$ at the first element of the entire order. On a qualifying balanced graph one can place either a success or a failure first. On every other structure the conjunction is false for all orders. Hence balance gives exactly order disagreement on the same relation at every size, and conversely. Copy the unary bound linearly, paying also for the fixed compiler.

## Scope

These are two effective translations for every fixed $g$, also uniform if $g$ is part of the fixed description. The resource is one deterministic algorithm on all descriptions, with a polynomial per description including setup and output and no bound-dependent advice. For [growing girth](growing.md) the tree argument gives a direct algorithm. This contrast does not establish that a fixed-girth algorithm is impossible. There is no requirement of connectedness or a prescribed exact witness order in the decision question here.

At the [program endpoint](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md#implication), [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) relate the corresponding model checker to a p-optimal proof system for TAUT. Inspection followed on success by ordinary ordered evaluation gives the checker. Conversely apply the checker to the sentence and its negation on a single structure of the bound size with empty input relations and take the disjunction. Both checks fail when invariance fails, and otherwise exactly one succeeds. Preparing the structure and evaluating are polynomial per fixed description. Thus the fixed-girth question retains that existence question. It remains open.

[Evidence, formal coverage and replay](evidence.md)
