# An equivalent question for global Hamming-weight comparisons

**SUPPORT · circuit · hand reduction both ways.** This concerns only the case when every negated signal tests the total number of enabled ports against a constant. For this case, a sublinear budget on one family already has a consequence about **all** binary vector configurations. The reduction does not use a circuit lower bound.

## Precise quantifiers

For $n$ independent bits, choose $n$ vectors $`a_i`$ and a target $`\tau`$ in any finite-dimensional binary vector space. The increasing predicate accepts when the enabled vectors span the target. There is **one** column per input bit. Equal vectors are allowed. Define $`H(n,d)`$ as the largest, over all these choices and all intervals of at most $d$ consecutive Hamming weights, of the least binary AND/OR circuit size agreeing with this predicate on that interval. Behavior elsewhere is free. Restrict to the span of the $n+1$ vectors, so dimension at most $n+1$ suffices. Constants and wires are free and physical gates may be reused.

The following two statements are equivalent.

1. Along **some sequence** of simple four-regular graphs of orders $`v\to\infty`$ with edge expansion bounded away from zero and one charge, the two closed promises have exact separators of size at most $`P^a`$ for one fixed exponent $a$, with $`o(P)`$ NOTs applied only to global weight comparisons, $P=16v$. Use the full [cost convention](thresholds.md#model-and-estimate).
2. Along **some sequence** of $`n\to\infty`$ there are integers $`d_n\to\infty`$ and one fixed exponent $b$ such that $`H(n,d_n)\le n^b`$.

There is also an all-orders version. If the host orders in the first statement are polynomially dense, i.e. for some fixed $B$ every sufficiently large $x$ has a host order in $`[x,x^B]`$, the second holds at **all** sufficiently large $n$. Conversely, that stronger second statement gives separators as in the first on **every** sufficiently large four-regular host with odd charge, without requiring expansion. In particular this gives them on a polynomially dense expanding family. The sparse-sequence formulation alone gives no bound on the intermediate sizes.

An equivalent form of statement 2 on the given index set of orders $n$ is

```math
\exists b\ \forall d\ge1\ \exists C_d\ \forall n:
\qquad H(n,d)\le C_d n^b .
```

One direction absorbs finitely many exceptions for each fixed $d$. In the other choose a nondecreasing sequence of finite constants bounding $`C_1,\ldots,C_d`$ and take the largest $`d\le n`$ with that bound at most $n$ whenever one exists. This gives a diverging width at exponent $b+1$. No uniform algorithm for the constants is asserted. The fixed-width bound with exponent **depending** on $d$ from [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) does not give this quantifier order.

## Preserving weight with movable offsets

For any one of the hosts, let

```math
1\le n\le c v^{1/20}
```

for a small fixed $c$ and sufficiently large $v$. Every such span predicate admits substitutions into the host taking every true input above a raw positive and every false input below a raw negative. Moreover there is a common integer $a_0$ for the configuration such that **for every** $`u\in\{0,\ldots,v\}`$ we can choose a substitution taking each source word $x$ to weight

```math
a_0+u+|x|. \qquad (4)
```

First take nonconstant predicates. The construction allows zero columns.

Use the [affine projection of binary span predicates](https://github.com/amcnamara/research-complexity/blob/21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md#a-projection-of-sparse-binary-span-programs) with the flag fixed to one. The system consists of

```math
\sum_{i=1}^n a_i y_i=\tau,\qquad
y_i\in\{0\}\ \text{if } x_i=0,\qquad
y_i\in\{0,1\}\ \text{if } x_i=1 .
```

Each bit $x_i$ controls exactly one unary permission, including at a zero column. There are $`O(n^2)`$ variable occurrences. Split each variable by a subcubic tree of equalities with a half-edge per occurrence and each nonempty row equation by a subcubic tree of parity constraints. Put its right side at one node and zero at the others. Sum the equations for necessity and fill the internal tree bits from leaves inward for sufficiency. Join matching half-edges and use one vertex per unary permission. A single incidence on an equality tree has free choice. This gives a simple subcubic graph on $`O(n^2)`$ vertices since each variable occurs at most once in each equation. Drop empty tautological equations.

For clarity, this size fits without invoking a separate minor theorem. By [the region lemma](regions.md) use one region per graph vertex plus a spare, at most $`v^{1/10}`$ regions, adding extra regions to reach three if needed. For each edge use a center at the triple of its endpoints and the spare, keeping just the two endpoint arms. Inside each region join at most three attachment points by paths to their median, internally disjoint except there. For two attachments take one as representative, for one take that point, for zero take any vertex. Repeated attachments can be the representative. This gives internally disjoint routes with distinct first edges at each representative. Transport the indicated relations to the representatives and use equality of the two bits at internal path vertices. Only edges on chosen routes participate.

Fix spare incidences to address zero for the moment. At each vertex enable exactly the tuples satisfying its local relation on participating edges with all spare coordinates zero. Outside the model there is just the all-zero tuple. Every host port is constant except **one port per input** at its unary vertex, and that port equals $x_i$. True instances contain a raw positive by a common address solution. All local relations have at least one constant enabled tuple. For nonconstant predicates no zero row has right side one.

On a false instance the equations on participating edges alone are inconsistent. Some binary sum has left side zero and right side one, by a linear functional separating the right side from the column space. Locally this yields a consequence $`s_w\cdot y=b_w`$ at each vertex, with common coefficient $`s_e`$ at the two ends of each edge and $`\sum_w b_w=1`$ modulo two. Set $`s_e=0`$ on all unused edges. Choose edge constants $`p_e`$ of boundary $`c_w+b_w`$, where $`c_w`$ is the actual host charge. This is possible on the connected host since the boundary sum is even. Bob uses $`p_e+s_e j`$ at address $j$. This witnesses rejection. In particular the witness **ignores the spare addresses**, even though the initial positive construction fixed them to zero.

At each vertex at least one edge is spare by the subcubic routing and host degree four. Choose a constantly enabled tuple there and duplicate it with just one spare address changed to one. The duplicate was zero and cannot be a variable port. It can independently be set to one as extra padding. Every positive witness still fits, and every negative witness just constructed still covers it. These extras need not come from any one globally consistent address assignment. This uses both closures. Choosing any $u$ of the $v$ extra positions proves (4).

For constant predicates one can instead take a constant yes or no word with $n$ free coordinates whose variation preserves the answer, along with another $v$ free coordinates for offsets. For yes start from a raw positive. For no start below a raw negative consisting of all ports except those at a single exceptional vertex, using constant tables corrected by an even boundary. In both cases $`n+v`$ free positions fit for large $v$.

## Removing and reinstating the cuts

Fix an interval of at most $d$ source weights, and use (4). A global cut can be nonconstant on the translated interval for at most $`d-1`$ integer choices of $u$. Thus for every $`k(d-1)\lt v+1`$ there is a common offset for which none of the $k$ comparisons changes over the interval. Cut the NOTs to those constants and substitute the wires. We obtain the finite implication

```math
H(n,d)\le s\qquad
\left(n\le c v^{1/20},\quad k(d-1)\lt v+1\right). \qquad (5)
```

The offset may depend on the predicate and interval. The size cap is common to all. Taking $`n=\lfloor c v^{1/20}\rfloor`$ and $`d=\min\{n,1+\lfloor v/(k+1)\rfloor\}`$ proves statement 2 from statement 1 with polynomial rescaling. In the dense case take any $n$ and choose a supplied $v$ between $`(n/c)^{20}`$ and $`(n/c)^{20B}`$. The same formula works and $`P^a`$ is still polynomial in $n$.

Conversely, for $`P\le n`$ use [the vertex version of the total span extension](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension). The column at tuple $z$ of vertex $w$ is $`c_w e_*+\sum_{e\ni w} e_{e,z_e}`$, and the target is $`e_*`$. A matching address choice sums to the target. A Bob table witness with coefficient one at the target and table entries at the other coordinates annihilates all enabled columns. These checks extend to both closures. Add $`n-P`$ zero columns and fix their inputs to zero, which preserves Hamming weight. Partition the $`P+1`$ weights into consecutive intervals of width at most $d$. Use one supplied monotone circuit per interval and [share the cuts](thresholds.md#global-weight-intervals). The cost is

```math
k=\left\lceil(P+1)/d\right\rceil-1,\qquad
s\le O(P^2)+ (k+1)H(n,d).
```

Use $`n=P`$ in the all-orders case. For the subsequence case choose $`P=\Theta(n)`$ below $n$ at available expanding orders. For example, apply [the four-regular completion](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md#completion) to a perfect matching on $`2\lfloor n/128\rfloor`$ vertices. It needs three attachments per vertex to a cubic expander of matching total order, so $`P=128\lfloor n/128\rfloor`$. The cited cut argument uses only the attachment counts, and permits this disconnected initial matching. Put one charge anywhere. This proves both converse statements.

## Consequence for further tests

A lower bound against every sublinear global comparison budget on all unbounded sequences would follow from proving that for every exponent $b$ some **fixed** width $d$ costs more than $`n^b`$ eventually for these one-column predicates. Conversely, failure of statement 2 implies exactly this by choosing an increasing subsequence with $`H(n,d)\le n^b`$ for successive $d$ if it were false. The all-orders upper question has the corresponding quantifiers with arbitrarily large hard orders. A lower bound only at width proportional to $`\log n`$ leaves both questions open. This test does not assume that arbitrary parallel NOTs are global comparisons, nor that arbitrary repeated labels in a span program preserve weight.
