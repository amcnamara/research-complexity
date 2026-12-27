# A quarter of traversal pairs suffices for full bounded inspection

**Candidate theorem.** The answer is yes, including zero at every size outside the image. Use finite simple graphs and an ordinary two-variable sentence $`\theta`$ with equality, adjacency and just a unary predicate $F$ for the first point of a traversal. There is a uniform algorithm polynomial per fixed $`\theta`$ for the following question if and only if there is one for the [full order inspector](https://github.com/amcnamara/research-complexity/blob/275c050f725bd142ac2f40e57cf8ad9b198fd111/programs/uniformity-logic/STATE.md#full-target).

> Given $`\theta`$ and $`1^H`$, does **some** graph of positive size $`n\le H`$ have $`8b(n-b)\ge n^2`$, where $b$ is the number of vertices whose singleton interpretation of $F$ makes $`\theta`$ true?

The full inspector tests independence of a least fixed-point sentence from the auxiliary linear order on every relational structure through a unary bound. One algorithm takes both inputs. Its polynomial for a fixed description may depend on the description with no computable degree bound assumed. The translations below are computable and fix each target description before receiving a bound.

Each vertex begins $`(n-1)!`$ traversals since the varying traversal is an arbitrary permutation independent of adjacency. For two independent uniform traversals on **one unchanged graph**, the disagreement probability is $`2b(n-b)/n^2`$. Reversing the two answers replaces $b$ by $`n-b`$ with the same probability. The comparison is made separately on each graph. A single exceptional start suffices for this threshold at $`n=6`$ and fails at $`n=7`$.

## The step that preserves zero

The [earlier quotient](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/threshold.md) recovers a count by discarding small contributions. Its [column example](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#two-ways-to-recover-this-count) gives positive graph counts even for a zero source. Here the entire contribution at an image size is exactly the number of canonical source models times the factorial of the graph size.

Fix any two-variable sentence $`\varphi`$ on two orders with their own immediate successors and unary predicates. Write $`A_\varphi(y)`$ for its model count on $`[y]`$ with order one natural. The [graph construction](layout.md) gives an effective constant $M$ and sentence $`\theta`$. With $`Y=y+M`$ and $X$ the nearest integer to $`\sqrt2Y`$, put

```math
 N(y)=4(X^2+4XY+2Y^2)-1.
```

Then for $`n\ge1`$ the number of labelled simple graphs passing the quarter cutoff is

```math
 Q_\theta(n)=
 \begin{cases}
 n!\,A_\varphi(y)&n=N(y),\quad y\ge1,\\[0pt]
 0&\text{otherwise}.
 \end{cases}
```

The reason is the following accounting on **arbitrary** graphs. A successful start must recover the same structural positions and roles as all other starts. If there is no parse then $`b=0`$. On a parsed graph let $`x,y`$ count certified groups of two families and $`z\le xy`$ the certified cross pairs. Each group tests its own endpoints of a square product. Even if many groups fail, disjoint witnesses are forced for every ordered pair of certified groups in that family. Let $e$ count vertices beyond the structural positions, certified stars and required squares. With $`X=x+M,Y=y+M`$ the [defect identity](arithmetic.md) is

```math
 n-(4+2\sqrt2)b
 =4(X-\sqrt2Y)^2+8\sqrt2(xy-z)+e-1,\qquad n\gt4b .
```

Thus a missing pair or even one excess point prevents qualification. This covers a failed local check without assuming the intended populations survive the failure. Under full coverage the nearest integer is the unique admissible $X$ for **each** $Y$. Both families are nonempty. Genuine orders and all source checks are then forced, and each labelled placement is recoverable. In particular $N$ is strictly increasing, quadratic for fixed $M$ and computable with integer comparisons. Its image has unbounded gaps. No graph in those gaps passes.

## From order disagreement to the graph question

For a least fixed-point sentence $`\chi`$ with auxiliary order, let $`W_\chi(j)`$ say that at size $`j\ge1`$ two orders of one structure give different answers.

1. Build a fixed nondeterministic evaluator on $`1^j`$. Guess exactly one set of relational tables on $`[j]`$ and two lists representing permutations. Validate the lists and evaluate $`\chi`$ twice on those tables. Accept for different answers. There is an effective polynomial time bound for this evaluator. Table lengths are polynomial for each fixed relational vocabulary. Each positive fixed point of arity $a$ has at most $`j^a`$ strict increases starting from empty. Multiply the bounds for tuple enumeration, iteration and nested subformulas by structural recursion.
2. Use the [exact blank timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions). Guess $`j\ge1`$, writing unary marks with two delimiters on parallel tapes and returning in $`2j+3`$ steps. Then run the evaluator while a fixed number $D$ of timers relay one signal per $`j+2`$ received, passing each signal on the same step as the turn at a delimiter. Store the result of early termination. Accept only at the first final signal, at time $`t=\tau(j)=2j+3+(j+2)^D`$. Choose $D$ effectively to dominate setup and every evaluator branch. An infinite guess never accepts. The accepting times are precisely the $`\tau(j)`$ with $`W_\chi(j)`$.
3. Use the [indexed trace](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#why-the-local-checks-suffice-with-equal-projections) with [direct transition letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders). Its two-order source has a model exactly at $`y=2(t+1)(2t+1)`$ for each accepting time $t$. This includes all cells of both projections, without an extra letter block factor. See the verification of this interface below.
4. Apply the graph construction to that source. Neither the timer nor the graph description takes the eventual horizon as input. The exact positive graph sizes are
   $`L_\chi(j)=N(2(\tau(j)+1)(2\tau(j)+1))`$ for precisely the $j$ with $`W_\chi(j)`$.

For an inclusive bound $`J\ge1`$, ask one graph question through $`L_\chi(J)`$. Strict increase and exact exclusion of all other sizes give the equivalence in both directions. Complement the bit to report invariance. The length is $`O_\chi((\tau(J)+1)^4)`$, polynomial and writable in unary per description. For the compiled sentence a graph horizon below $`L_\chi(1)`$ has no witness. Otherwise take the last image below or equal to the horizon by a polynomial scan, requiring equality to the image if testing exact size. A zero bound needs no query.

### Trace interface

In the first order the deterministic finite control reads a front top row, groups of new front cells paired with old rear cells, and a final bottom rear row. Its letters specify control transitions including the input side and cell. It checks row boundaries and flags, the same transition index throughout a row, tape reads and writes, copying and unit head shifts, initial data and accepting end. The two-letter comparisons of successive configurations require only a bounded window of paired cells. In order one check the control endpoints and compatibility on each immediate step. In order two preserve all same-side comparisons from order one and require alternation beginning with front and ending with rear. On each front-to-rear step compare whole cells, excluding side and control. These are two-variable conditions. Repeated cells do not introduce alternate merges because both projected lists are ordered.

Matching projected cells including row ends now identifies the old row in each group with the preceding front row. Two markers traveling outwards from the origin must first hit their respective borders on the last row. Thus $t$ groups force $`t+1`$ rows, origin at column $t$ and width $`2t+1`$ in each projection. Conversely every actual accepting history fills exactly those cells and admits a unique deterministic scan. This is the [pinned history argument](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#why-one-fixed-source-suffices) applied to the evaluator for $`\chi`$ directly, without a universal input index. The graph step has no lower-size exception.

## From a quarter to order disagreement

Now take **any** first-point sentence $`\theta`$. Use an input binary relation in full least fixed-point logic. Guard that it is simple and undirected, with at least two points. A singleton graph cannot pass. Make a unary formula $`H(x)`$ by substituting equality to a fresh variable $x$ for membership in $F$, avoiding capture. This property of a vertex does not depend on the auxiliary order. The full logic permits the extra variables used here.

Given the auxiliary order, form two definable lists in lexicographic order.

* The first consists of **all** ordered pairs of vertices, including the diagonal.
* The second consists of $`(u,v,i,j,k)`$ with $`H(u)`$ and $`\neg H(v)`$ and with each of $`i,j,k`$ one of the first two vertices. These three coordinates give eight copies of each oriented true-to-false pair.

Their lengths are $`n^2`$ and $`8b(n-b)`$. In each list the first tuple, last tuple and immediate successor within the list are first-order definable by the absence of an earlier, later or intermediate eligible tuple. Define a positive least fixed point of arity seven on a pair of tuples. Seed it with the two first tuples and close it under one simultaneous successor step. Explicitly the generating formula at $`\bar u,\bar v`$ is

```math
 (\mathrm{First}_1(\bar u)\land\mathrm{First}_2(\bar v))
 \lor\exists\bar x\,\exists\bar y\,
 (S(\bar x,\bar y)\land
 \mathrm{Next}_1(\bar x,\bar u)\land\mathrm{Next}_2(\bar y,\bar v)).
```

Induction on stages matches exactly equal ranks as long as both exist. Require the last tuple of list one to be matched to **some** tuple in list two. This condition is false for an empty second list. Its truth is exactly the quarter test in every auxiliary order.

Finally conjoin $H$ at the first vertex of the auxiliary order. On a qualifying graph both kinds of start exist since $`b(n-b)\gt0`$. Two orders of this same graph give the two results. Every failed guard and every nonqualifying graph gives constant false. Thus order disagreement at exact size or through a horizon answers the corresponding graph question with **unchanged** size or horizon. Complement an invariance answer once.

## Consequence and scope

This is a simulation in both directions for the [symmetry obligation](https://github.com/amcnamara/research-complexity/blob/275c050f725bd142ac2f40e57cf8ad9b198fd111/programs/uniformity-logic/OBLIGATIONS.md), with the original endpoint. [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) distinguish a single model checker polynomial per description from an effectively supplied degree. Their [Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) identify the endpoint. The order inspector plus ordered evaluation gives the bounded-semantics checker. Conversely, on the empty-relation structure of the bound size, ask that checker for a sentence and its negation and take their disjunction. Explicit relational encodings and unary cardinalities have polynomial conversion cost for each fixed vocabulary. Thus existence of the required quarter algorithm is equivalent to existence of a p-optimal proof system for TAUT. Neither existence nor nonexistence is proved here.

The [same construction](arithmetic.md#other-fixed-rational-thresholds) works separately for each fixed positive rational threshold below $`1/2`$, weak or strict. In reverse, at $`a/q`$ compare $a$ copies of all ordered pairs to $2q$ copies of true-to-false pairs. Use fixed binary tags over the first two points and restrict to the requisite number of codes. For strict comparison require a successor after the match of the last left tuple on the right. The sentence can depend on the comparison. The earlier [single sentence for many numerical counts](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/threshold.md) had a different guarantee.

Two distinctions are useful. First, global existence over descriptions is already undecidable by the direct trace for a blank machine accepting exactly upon halting. That fact alone gives no bounded conclusion. Second, for the much weaker question of **any** disagreement in this same first-point language, sum the polynomial [ordered-pair counts](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#the-ordered-pair-comparison) through the horizon and test positivity. This gives a uniform algorithm polynomial per description. The quarter test acts separately on each graph before taking existence.

[Prior comparisons, tests and proof status](evidence.md).
