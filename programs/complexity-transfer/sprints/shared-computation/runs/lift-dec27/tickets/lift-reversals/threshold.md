# Two simultaneous reversals suffice on the four-occurrence product family

**Decision.** The least number of jointly feasible reversed ports permitting polynomial search is **two**, assuming the external inputs of the [linear product lower bound](https://github.com/amcnamara/research-complexity/blob/2d2007f1d19360a774cab8338d975a820f031717/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/linear.md). The two-port example has **exactly five physical nodes**, unconditionally. Three ports can even force a single common answer. This is a minimum over promises. Many pairs still leave hard instances.

## Promise and labels

Keep [WIDTH's original construction](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#preserving-the-exact-width-with-four-occurrences) $R(N)$, with singleton charge at port zero of $(0,0)$, all copies and helpers, grouped triples and the stated final padding. Write $`h=8q^2`$ for the raw vertex count. There are $`12q^2`$ edges. Each has four copies with two original occurrences apiece and four directed cycle links. For a link $`u\to v`$ label its clauses as follows, using private $t,a,b,c,d$ distinct at every link.

| Label | Clause | Falsifying word in displayed order |
|---|---|---|
| $I$ | $`\neg u\lor v\lor\neg t`$ | $101$ |
| $P$ | $`t\lor a\lor\neg b`$ | $001$ |
| $Q$ | $`a\lor b\lor\neg c`$ | $001$ |
| $R$ | $`b\lor c\lor\neg d`$ | $001$ |
| $S$ | $`b\lor c\lor d`$ | $000$ |
| $T$ | $`t\lor\neg a\lor\neg d`$ | $011$ |
| $U$ | $`t\lor\neg a\lor d`$ | $010$ |

Use [the product ports](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/receivers.md). Each variable $x$ takes value $`x_A x_B`$ from one private bit on each side. For a clause, each party tests all the ones of its falsifying word and its assigned subset of the zeros. A suffix of letters $A,B$ assigns its zeros in displayed order. A reversal means **both** tests fail. A list of reversals promises precisely the intersection of these independent side conditions. It is a rectangle, with every other bit free. The list is fixed and known. It imposes no transcript, uniqueness of a reversal, or truth of any other clause. Every violated occurrence is a legal output, including any helper label.

We count every physical node of a binary rectangle DAG once, including terminals. Children may overlap and enlarge and nodes may have several parents. Each terminal must give one valid answer throughout its rectangle. A common failed clause on a rectangle also has a single forward port there. Indeed both sides are one throughout on its required ones, and one side must be identically zero on each required zero by crossing. This relabeling needs no queries. Nothing in the promise already designates such a forward port.

## A sharp pair

Choose $PAA,QAA$ of one link. All-zero private strings witness feasibility. Bob's first test is just $`b_B=1`$ and the second just $`c_B=1`$. Thus $b=c=0$ on the **entire promised rectangle**. The failure predicates of $R,S$ reduce to $d=1,d=0$ respectively. Query $`d_A`$. At zero report $S$. At one query $`d_B`$ and report $S$ at zero or $R$ at one. Both internal nodes and all three sinks are rectangles obtained by fixing just those bits within the promise. This proof needs no assumption on the other helpers, copies or edges. Reversing $RAA$ as well forces $`d_B=0`$ and makes $S$ a single common output. [Pair.lean](Pair.lean) checks feasibility, the individual rectangle implications and the two nested splits.

For optimality, suppose a DAG has fewer than five nodes. Choose a vertex not named by any copied original sink, possible since $`h\ge72`$. Set all edges so every other vertex passes, by the spanning-tree filling rooted at that vertex. Keep copies equal and both private bits of each equal to the chosen edge value. Put both sides of all other helpers and all padding at one. At the chosen link give both parties $t=a=1,b=c=0$ and leave $`d_A,d_B`$ arbitrary. This lies in the promise. All grouping clauses still pass since only one private $c$ is zero. Links are valid. Of all labels used by the DAG only $R,S$ can fail on this restriction, with the answers just described. The three zero-product cells require at least two $S$ sinks by crossing $(0,1)$ with $(1,0)$. The cell $(1,1)$ needs a further $R$ sink. Three reachable sinks require at least two internal nodes by counting incoming and outgoing edges. This proves the minimum even with arbitrary helper outputs.

## Why one never suffices under the lower-bound premise

For clarity, the [single-port transfer](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/receivers.md#knowing-one-reversed-port) works for every individually feasible label. Start with equal copies of each edge's two private bits and all auxiliary bits one.

* On a copied original with a required one, zero both sides of that edge and all its copies. If all positions require zero, each party has a nonempty assigned group. Pick one edge per party, give its owner one and the other party zero, and duplicate those bits. Both products are zero.
* For $I$ zero both sides on the entire edge group of $u$. For $P,Q,R,T,U$ zero both parties on respectively $b,c,d,a,a$ of the chosen enforcer. Each change misses a required one and leaves every enforcer clause true.
* For $S$, a grouped all-positive clause, or an all-positive padding clause, all ones already reverse every feasible port. Indeed each party must test at least one zero. This choice leaves every such clause satisfied.

The zero-edge choices simply remove up to two raw edges with no charge change. All auxiliary clauses hold identically, and every copied original output identifies a defective vertex on the remaining graph. The two maps are local and require no extra nodes. Pull back the full promised root, each binary cover and every sink. All nonempty sinks retain uniform validity even at merges. With no promise use the same map without any deletions.

In particular the [linear bound with deletions](https://github.com/amcnamara/research-complexity/blob/2d2007f1d19360a774cab8338d975a820f031717/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/linear.md#copies-games-and-reversed-promises) gives, for the stated fixed layout scale $L$, sufficiently large $q$ and the singleton charge,

```math
\log_2 s\gt\lfloor q/L\rfloor^2/36864-2=\Omega(N),
\qquad N=288q^2+3r\lt576q^2.
```

This imports the spectral estimate, layout argument, rational degree and full Index theorem in the cited product analysis. The release is an external premise without a local rebuild. There is no claim that a polynomial search for the pair contradicts the [supervisor's raw-star threshold of three](https://github.com/amcnamara/research-complexity/blob/2bcec6518a970bcfea5bb1be709df8788046ab58/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/reverse-ports.md). The two private labels used in the example appear only after the occurrence conversion. No bound on the information in a protocol transcript or on unrestricted circuits follows.
