# How far can failures of positive separation force the transcript?

**Method barrier for adaptive restrictions.** In a polynomial number of steps a proof can repeatedly expose a hard residual and ask for one failed comparison there. Even if each next residual depends on all previous replies and reuses arbitrary coordinates, that rule alone cannot force a superpolynomial size lower bound for EVEN at the prescribed retained budget. The obstruction applies at arbitrary densities and to two-sided recursion. It permits probing exact transcript ranks. The relevant resource is the largest number of charged comparisons that can be joined by order, including comparisons obtained out of path order.

## The rule and its scope

Write $`x\le y`$ for inclusion of sets of high bits in the $N$-cube. Let $F$ be increasing. Use binary AND and OR, paid unary NOTs including at inputs, two shared constants counted once if used, free wires and arbitrary fan-out and depth. A positive test uses zero NOTs. No circuit shape is fixed.

Suppose an **exact** target of size $u$ uses at most $p$ NOTs. In topological order read their input bits as an integer $R$, most significant first, with leading zero padding. Set $`Q=2^p-1`$. Then $`0\le R\le Q`$, $R$ is increasing in the non-strict sense and every threshold of $2R+F$ has a positive test of size at most $u+2$. Freeze the NOT outputs at the complements of the proposed comparison word. Starting from one at an even cut or the frozen output at an odd cut, sweep backwards over the frozen NOT inputs, using OR for comparison bit zero and AND for bit one. The first differing bit has all its predecessors correct and decides the answer. The freed gates pay for the sweep. Even cuts give monotonicity. See [Fathi, Lemma 7 and Theorem 9, pp. 8–10](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) and the [checked extraction](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#direct-extraction-without-choosing-restrictions-per-draw).

Allow the following operations, in any order.

* Name any input. Learn its output and its rank, hence all NOT input bits.
* Choose any sets $`Y\subseteq F^{-1}(1)`$ and $`Z\subseteq F^{-1}(0)`$ with **no** positive test of size at most $S$ accepting all of $Y$ and rejecting all of $Z$. Obtain some $`y\in Y,z\in Z`$ with

```math
R(y)+1\le R(z).
\qquad (1)
```

Learn both inputs, outputs and exact ranks. For $`S\ge u+2`$ the rule is sound. Indeed, if all yes ranks were at least the maximum no rank $q$, the cut at $2q+1$ would separate.

This covers all hard cofactors, arbitrary promises and repeated uses of the same bits. A positive substitution of cost $a$ into a hard predicate works when its hardness exceeds $S+a$ including constants. The sets may themselves be exponentially large. Here the hardness premise concerns arbitrary positive separators on the given sets, even ones that disagree with the target elsewhere. No running time bound is imposed on choosing them. One may branch on the replies, retain every earlier inequality, change direction, use any consequences of coordinate order and revisit previous points. A win by this method must work for **any** legally returned failure. A request for all reversals of one revealed circuit or for a minimizing witness with additional universal inequalities uses more information. The quantifier on the reply is essential.

For example, if every $y$ extends an earlier no input $x$, then (1) forces $`R(z)\ge R(x)+1`$. If every $z$ lies below an earlier yes input $x$, it forces $`R(y)\le R(x)-1`$. These are the moves in the [rising extraction](https://github.com/amcnamara/research-complexity/blob/394af06e7b32732bdc504957785569f8553e7453/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-062058-growing.md) and [descending AND](https://github.com/amcnamara/research-complexity/blob/0c76b2a426fec926ef03a2df8925f0825a223ff8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-forbidden/finite.md#spending-negative-votes-from-above) specialized to exact answers. A quota pivot can use both moves. This formulation permits unrelated later sets.

### Exact invariant

Draw a free arrow for every $`x\le x'`$ and a unit arrow from $y$ to $z$ for (1). With no prescribed point values the minimum possible maximum rank equals the supremum of the number of unit arrows in a walk. Indeed any labels must increase by the walk cost. In the other direction use the largest cost ending at each vertex, allowing the empty walk. A positive cycle gives infinity. Equivalently one needs a list of pairs with $`z_i\le y_{i+1}`$, allowing repetitions. This tests the whole graph of inequalities. In particular two subproofs below $y$ and above $z$ concatenate through the pivot. They need not lie on a single branch of the proof tree. With prescribed point values, add a lower bound and an upper bound at each vertex, taking the defaults zero and $Q$. Maximize starting lower bound plus walk cost. The resulting labels work exactly if none exceeds its upper bound.

## Finite theorem

Suppose $F(x)$ means that a fixed vector $t$ belongs to the span over $`\mathbb F_2`$ of the selected columns $`v_i`$, one per bit. Choose integers $`w\ge1`$ and $`T\ge1`$. There is one online reply strategy against all adaptive choices exposing at most $T$ points including the failure endpoints, for requests with

```math
S\ge S_0=16(T+1)(N+1)^2 2^w.
```

All replies are irrevocable. After any number of those requests a **single** increasing rank on the whole cube obeys every reply and (1), and has maximum at most

```math
2\left(\left\lfloor N/w\right\rfloor+1\right)-1.
\qquad (2)
```

If this fits $Q$, an actual circuit with $p$ NOTs and polynomial size in $`N,T,2^p`$ realizes that rank everywhere and gives the correct output on every exposed point. The circuit can depend on the history. No correctness promise is made at unexposed inputs.

EVEN has exactly this representation, using the two endpoint units for each edge and the all-ones target. Each component needs even order by parity. Conversely pair its vertices and sum the columns along paths joining the pairs. This also proves equivalence with ODDFACTOR in [Babai, Gál and Wigderson, Theorem 2.1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GAL/SPAN/COMBINATORICA/final.pdf#page=5). There is no restriction on degree, connectivity, expansion or initial nullity. The same proof handles arbitrary fixed edge assignments by quotienting out fixed ones and omitting fixed zeros.

### Two local tests

Fix a point $a$. There is a positive test $`U_a`$ accepting **all** yes inputs and rejecting every no input $`x\ge a`$ with $`|x|-|a|\le w-1`$. Quotient the ambient space by the span of the columns in $a$, using bars for classes. Project linearly into $w$ binary dimensions. Every yes remains yes. For a specified no extension in range there are at most $`2^{w-1}`$ possible vectors

```math
\bar t+v,\quad
v\in\mathop{\mathrm{span}}\nolimits\{\bar v_i:i\in x\setminus a\},
```

all nonzero. A uniformly random linear map kills each with probability $`2^{-w}`$, so the probability of a false acceptance is at most $1/2$. Choose $N+1$ independent maps and take AND. By the union bound over at most $`2^N`$ inputs some **fixed** list works. This also handles rank increment at most $w-1$ with no Hamming bound. This existence argument uses no random coins in the finished test.

For each map $D$, store one wire per state $`v\in\mathbb F_2^w`$ and prefix. Start with just state zero true, and set

```math
A_{i,v}=A_{i-1,v}\lor(x_i\land A_{i-1,v+D\bar v_i}).
```

Induction gives membership among sums of selected columns. Read state $`D\bar t`$. All state indices are fixed wire choices. The cost per anchored test including the final AND is at most

```math
C=2N(N+1)2^w+N+2.
```

Dually there is a positive test $`L_a`$ rejecting **all** no inputs and accepting each yes input $`x\le a`$ with $`|a|-|x|\le w-1`$, at the same cost. Here is the dual representation explicitly. For the matrix $V$ with $m$ rows and these columns let

```math
H=\{(V^{\mathsf T}\lambda,t^{\mathsf T}\lambda):\lambda\in\mathbb F_2^m\}.
```

In the quotient by $H$ take target $(0,1)$ and columns $`(e_i,0)`$. Membership on $X$ means some linear functional is one on $t$ and zero on all columns outside $X$. By extending a basis this is equivalent to $`F(\overline X)=0`$. Apply the first construction to this dual function at the complement of $a$, then exchange AND with OR and zero with one. Input variables stay positive. This is the same-size span duality of [Fehr, Theorems 1–2](https://homepages.cwi.nl/~fehr/mypapers/Feh99.pdf#page=3).

### Forcing a safe reply

Let $`b(x)=\lfloor |x|/w\rfloor`$. Before a request let $`A_j`$ contain all previously exposed points of band $j$. For each band form the positive tests

```math
\begin{aligned}
G_j(x)&=\bigvee_{a\in A_j}\big([a\le x]\land U_a(x)\big),\\[0pt]
H_j(x)&=\bigwedge_{a\in A_j}\big([x\nleq a]\lor L_a(x)\big).
\end{aligned}
```

The order tests use an AND over the bits in $a$ and an OR over the bits outside $a$, respectively. Within the band every no has $`G_j=0`$ and every yes has $`H_j=1`$, since comparable points in one band differ by at most $w-1$. A yes above **any** old band point has $`G_j=1`$. A no below **any** old band point has $`H_j=0`$.

Use the following auxiliary lexicographic score, with $j=b(x)$,

```math
P_A(x)=\big(3j+G_j(x)+H_j(x),\,|x|\big).
```

Every cut has a positive test of cost at most $`S_0`$. For a cut at $(3j+i,t')$ with $`0\le i\le2`$, the local test is

```math
[G_j+H_j\ge i+1]\lor\big([G_j+H_j\ge i]\land[|x|\ge t']\big).
```

AND it with the weight cut at $jw$ and OR with the cut at $(j+1)w$. Out-of-range cases are constants. Prefix thresholds use $`2N^2`$ binary gates by the update taking the old cut OR the last bit AND the preceding cut. All cuts of a sum of two bits use AND, OR or constants. Thus even $`2N^2+2T(C+N+2)+10`$ gates suffice. This score is used to **find** the reply. Its range need not fit in $p$ bits and the procedure never reports it as a transcript.

Some pair in the request satisfies $`P_A(y)\le P_A(z)`$, since otherwise the cut at the minimum yes score separates. Necessarily $`b(y)\le b(z)`$. In the equal-band case

```math
G_j(y)=0,\qquad H_j(z)=1,\qquad |y|\le |z|.
\qquad (3)
```

It follows that no earlier point of that band is below $y$, none is above $z$, and $`z\nleq y`$. The last assertion uses distinct answers and the weight tie-break. Without it the chosen pair could itself close a cycle.

### Keeping exact ranks

In band $j$ allow ranks $2j$ and $2j+1$. Call them low and high. Maintain that a high point is never below a low point in its band. Any single point can be assigned high if above an old high in its band and low otherwise, by transitivity. This preserves every previously assigned rank. For a cross-band failure use this rule twice. Even the largest possible yes rank is strictly below the smallest possible no rank. For a same-band failure put $y$ low and $z$ high. Equation (3) makes these assignments consistent. This proves the online assertion with (2), without counting how many distinct coordinates are used. The same assignment rule simultaneously extends to the entire cube.

For clarity, the final rank and output on observed points really can come from the **same** DAG. With $`B=2^p`$, make all rank cuts. At $2j$ use the cut at weight $jw$. At $2j+1$ use the OR of the cut at $(j+1)w$ with the upward closures of high points in band $j$ (which already imply weight at least $jw$). Cuts above range are zero. Take as output the OR of the upward closures of all exposed yes points. This agrees with $F$ at all exposed points by monotonicity. Binary search for the rank with one NOT per depth. For each active-prefix flag compare with the middle cut of its interval. OR the flag-gated comparisons, feed that bit to the next NOT, then form both children at each prefix using the bit and its complement. Induction on depth gives exactly one active prefix and the correct most significant transcript bits, including leading zeros. To keep all NOT gates connected, AND the output with the OR of the final flags. The two constants, weight table, both lists of principal sets, odd cut ORs, prefix comparisons, child flags, unary gates and final output together cost at most

```math
2+2N^2+2T(N+2)+B+4(B-1)+p+B .
\qquad (4)
```

At most $2T$ principal tests cost at most $N$ gates each, with an additional OR per term. A binary tree on $B$ leaves has $B-1$ internal positions. Repeated gates may be shared. The calculation is a consistency check for the exposed evidence. The global target still demands the correct output at **all** $`2^N`$ points.

### Prescribed deletion and quantitative loss

Take a fixed positive integer $c$ and

```math
L=\lfloor\log_2 N\rfloor,\quad
d=\lfloor\log_2 L\rfloor=\lfloor\log_2\log_2 N\rfloor,\quad
p=L-d-c .
```

Take $`w=2^{c+3}(L+1)`$. Then $`2^p\gt N/(2^{c+1}L)`$ and $`2(\lfloor N/w\rfloor+1)\le 2^p`$ for all sufficiently large $N$. Both (4) and $`S_0`$ are polynomial for **every fixed polynomial** bound on $T$. A claimed superpolynomial lower bound obtained by these rules has to exclude every polynomial target cap. Pick one large enough for (4) and to make the separation price at least $`S_0`$. The replies can never force rank overflow. More quantitatively, when every request rules out separation through size $S$, success by overflow requires

```math
T+1\gt \frac{S}{16(N+1)^2 2^w}
```

in the sense that using any smaller or equal exposure bound is defeated. This rules out even a polynomially branching collection of inequalities accumulated along one history. If the proof branches on possible answers, a single consistent history suffices to defeat a forced win. The polynomial exposure cap here is fixed in $N$. If it depends also on a proposed target size, the displayed tradeoff must be checked with that dependence. The rank bound uses only the separation price. The additional circuit consistency guarantee at a specified cap requires room for (4).

The same obstruction applies to a proposed randomized lower bound that must handle point masses and uses only the corresponding failure and order rules. In a point mass all samples have identical transcripts and are correct on the exposed points, with the full gap of one vote per copy. Multiplying (1) and the rank cap by the sample count works simultaneously. This constructs no distribution approximating $F$ on the whole cube.

### Formal coverage

[Progress.lean](Progress.lean) checks the single-pair update `reply` from the filter implications and lexicographic reversal, the probe rule `probe`, the increasing extension `order` and `fixed`, the unit increase `charged` and the walk bound `path`. Its abstract cube assumes the elementary order, weight and band properties. From this directory run

```sh
file="$PWD/Progress.lean"
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```

The repository pin Lean 4.19.0 passed. The four printed reports list only `propext`, `Classical.choice` and `Quot.sound`. The span tests, circuit construction, longest-walk converse, asymptotics and comparisons with earlier work are hand proofs.
