# A loss of one part in the bit length still captures bounded order inspection

**Candidate under symmetry and the endpoint.** The following problems admit a uniform inspector together or neither does.

1. Given an ordinary two-variable first-order sentence over equality, adjacency and one first-point singleton, and a unary horizon, ask for a labelled simple undirected graph of maximum degree at most three of some positive size $n$ through that horizon. On the **same graph**, the number of distinct choices of first vertex for each truth value must be at least

```math
 \max(1,\lceil n/2\rceil-\lfloor n/L(n)\rfloor),\qquad
 L(n)=\lceil\log_2(n+1)\rceil=\lfloor\log_2 n\rfloor+1 .
```

2. Given a least fixed-point sentence with an auxiliary order and a unary horizon, ask whether it agrees across every pair of orders of each relational structure through that horizon.

A uniform inspector means one deterministic algorithm polynomial in the unary horizon for each fixed description. Neither polynomial nor degree has to be recovered from the description. Both translations fix their output descriptions before seeing the horizon. The forward use of the first inspector has a rounded bound and a positive-answer filter. The reverse use of the second preserves exact sizes and complements the decision. The existence of an inspector remains open.

## Main idea

A [periodic patch](patches.md) defeats every fixed dimension of the earlier computation grid. For a never-accepting machine the fraction of missed votes on a torus of side $w$ can be as small as $`O(1/w)`$, well within the new allowance. The new rule charges a baseline shortfall even for correct computations.

Consider $m$ sites, each normally costing $`C=2^c`$ graph vertices. A terminal of a time sequence costs $`C/R`$ missed votes relative to half, with $`R=2^{60}`$. Other sites normally pay none. The local checks control how many sites can share that charge.

* [Logarithmic transition bound](entropy.md). One time step combines $`2^R`$ copies of an auxiliary graph into a zig-zag product. A potential on fractional partitions charges $R$ bits per source. It bounds the total even for overlapping sets of sources and targets, arbitrary failed sites and no distinguished first layer.
* [Two counts on the same sites](local.md). The first bound contributes $`r\log_2 r`$ for $r$ time positions left over after accounting for the transitions. A binary forest contributes $`r\log_2(m/r)`$ by marking one descendant per level of each complete tree. Local receipts bound all filler sites. With $d$ failed sites, $a$ good terminals and $`A=2^{20}`$ the result is

```math
 a\le r\le a+d,\qquad
 Rm\le r(c+\log_2 m)+64A L(n)d .
```

* [Rounding and graph construction](graph.md). A computation root removes two vertices without losing a vote. If there is no accepting computation, at most $2d$ roots are possible. Their entire saving is insufficient. Failed sites lose all votes and $`R/3\gt64A+2`$. With no failures, the strict inequality $`\log_2 n\lt L(n)`$ rules out an unmarked success. Conversely an accepting computation can use one root on an intact graph of size $`2^{R2^t}-2`$ for every sufficiently large multiple $t$ of $R$. The true count then meets the required threshold exactly.

This proves a global implication for the compiled machines and a quantitative family of positive realizations. The next step is needed to obtain the bounded algorithm.

## From an order question to one graph query and a filter

For the input sentence $`\chi`$ let $`W_\chi(j)`$ mean disagreement on two orders of one size-$j$ structure. Compile a blank nondeterministic machine on finitely many one-sided tapes. Guess a positive unary $j$, one table for each input relation on $`[j]`$ and two lists of vertices. Check both lists are permutations and evaluate $`\chi`$ twice using the same tables. Accept at a distinguished halt exactly on disagreement. An unfinished guess cannot accept.

For every completed guess of $j$, a computable nondecreasing polynomial $`P_\chi(j)`$ bounds the time through acceptance or rejection for the prescribed table and list lengths. Charge initialization, guessing, scans and all tuple evaluations. A positive fixed point of arity $q$ has at most $`j^q`$ strict additions before the stability check. Unroll these cost bounds recursively through nested subformulas. The machine uses simultaneous instructions, never moves left of zero and moves each head by at most one cell per step. Only the upper bound on its accepting times for each $j$ is used.

Compile the graph sentence for this machine, including the constants, finite search for masks, choice of $c$, tail lengths and all finite walks, independently of the horizon. On positive unary horizon $J$, let $`v=P_\chi(J)`$. Use the least positive multiple $t$ of $R$ with

```math
 h=2^t-(c+t)/R\ge1,\qquad
 m=2^{R2^t-c}\ge 6(v+1)^2 .
```

Ask the graph inspector once through $`N=Cm-2`$. If a disagreement exists through $J$, the corresponding computation fits by the size bound in [the computation field](graph.md#the-computation-field), so this query must succeed. If the sentence is globally invariant, the machine has no acceptance and **every** graph query fails by the vote count.

On a negative reply return invariant. On a positive reply enumerate structures and orders for $`1\le j\le J`$ in increasing size, stopping at the first disagreement. Return the actual bounded decision. This is the [positive-only search argument](https://github.com/amcnamara/research-complexity/blob/b8d2de8a7880f92fca1fda41fb673d8995b85342/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/grid.md#from-a-logarithmic-detector-to-full-bounded-inspection). If the scan ever runs for this description, there is a finite first disagreement $`j_*`$. Its cost, including unsuccessful scans for $`J\lt j_*`$, is bounded by the cost of the finite scan through $`j_*`$ plus polynomial time for handling the bound. No hardwiring or computation of that constant is required. The construction does not assert that the rounded graph bit alone decides every horizon.

### Charged costs

The first multiple with $`h\ge1`$ is fixed by the description. Above it, the preceding multiple misses the size inequality, hence

```math
 N+2 \lt \left(6C(v+1)^2\right)^{2^R}.
```

This is polynomial per fixed description, with very large constants. One can count the unary input, increment $t$ by $R$ and compare binary sizes until the threshold is reached. The output length is then written in full, for example by decrementing a low-end binary counter at amortized constant cost per mark. Even charging polynomial time in $`N+J+1`$ for all arithmetic suffices. Add the fixed effective compilation cost, one run of the given inspector on a fixed description, and the cost of the conditional scan. Their sum has the required per-description polynomial bound. No practical bound on the compiler or the search constant is intended.

## From any graph question back to full inspection

In full least fixed-point logic guard the input relation by nonemptiness of the universe, irreflexivity, symmetry and absence of four distinct neighbors of one vertex. Replace each occurrence $`F(x)`$ in the input sentence by $`x=z`$ with a fresh parameter $z$. This gives an order-independent unary test $T$. Require both $T$ and its complement to be nonempty.

Use the auxiliary order. First, last and successor in a definable list, including a lexicographically ordered tuple list, are first-order definable from the order and membership. A positive least fixed point matches equal ranks of two lists by starting with their first elements and closing under simultaneous successor. It ends when either list ends. This gives a length comparison by requiring the left list empty or its last entry matched.

* Match $T$ against its complement. From the unmatched entries take the odd positions $Q$ by starting at the first and closing under two successor steps. Writing $b$ for the size of $T$, this gives $`|Q|=\lceil |n-2b|/2\rceil=\lceil n/2\rceil-\min(b,n-b)`$.
* Form a list $I$ of exactly $`L(n)`$ entries. On zero-based ranks define truncated addition by a positive fixed point starting at triples $`(x,0,x)`$ and advancing the second and third coordinates by one together. Starting at rank zero, close under $`x\mapsto2x+1`$ when defined, by addition followed by successor. These are precisely the ranks $`2^i-1`$ below $n$, so their number is $`L(n)`$.
* Compare $`Q\times I`$ with the universe. The length bound is exactly $`|Q|\le\lfloor n/L(n)\rfloor`$. Conjoin $T$ at the first vertex of the whole order.

All earlier tests give order-independent bits from their cardinalities. A qualifying graph admits either final truth value by placing a vertex of the respective sign first. On any other input the sentence is constantly false. This gives the same positive sizes and the same unary horizon in reverse, at a fixed effective setup cost and linear cost to copy the horizon. Complement the invariance bit. At horizon zero the existence question is false and invariance holds, since the empty structure has only one order.

## Scope

Bounded inspection together with ordered evaluation decides bounded-semantics model checking. Conversely evaluate that semantics for a formula and its negation on one structure of the bound size with all relations empty, and take the disjunction. Both uses cost polynomial time per fixed vocabulary and description. Hence [Chen and Flum, Definitions 5–6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) also give equivalence to existence of a p-optimal proof system for TAUT. There is no decision here on that existence question.

The [evidence and replay notes](evidence.md) record the receiver comparison, sources, independent-review boundary and the division between mathematical proof, finite tests and Lean checks.
