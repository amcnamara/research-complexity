# A power saving from complementing a matching of pairs

**SIGN · reuse · candidate, conditional on the sparse seed below.** There is a constant $`\delta\gt0`$ and there are infinitely many even lengths $N$ with an increasing total Boolean function on $N$ essential inputs having both properties below.

* An exact circuit of size $`O(N)`$ has just one NOT. Its argument is the OR of $`N/2`$ two-bit ANDs on a partition of the inputs into pairs.
* Any distribution of positive circuits correct with probability at least $`2/3`$ on each input has size cap greater than $`N^{1+\delta}`$. This includes every exact positive circuit.

The model is nonuniform, with binary AND and OR, unary NOT, free wires, inputs and constants, and unrestricted depth and fan-out. Count every gate once, including the switch and its NOT. Denote minimum exact positive size by $`M(f)`$ and minimum cap in the second bullet by $`R(f)`$. The distribution is independent of the input.

The [upper bound](proof.md) is quadratic for linear sources. Thus the saving can be a power even when a polynomial simulation is guaranteed. The exponent here can be very small. We do not claim a quadratic lower bound.

## Premise and comparison

Assume that for all sufficiently large $n$ divisible by three there is an increasing total bit $`h_n`$ on $n$ inputs with ordinary size $`n^{O(1)}`$ and

```math
M(h_n)\ge 2^{cn} \quad\text{for some fixed }0\lt c\lt1. \qquad (1)
```

This is the sparse matching premise of [SHARE's price comparison](../neg-share-eliminate/price.md) at `c42c36dba7b491b442d17b753dddfdd876e92b11`. The external [degreeThree_lower_bound, lines 81–94](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L94) supplies a nonuniform bipartite host at each side length $`n/3`$. Use three slots per left vertex for its available edges, ignoring empty slots. Ordinary matching has polynomial circuits with the host hardwired. A positive slot circuit decides the subgraph promise by wiring slots to the indicated edge bits or zero. Including input nodes and constants costs another $`O(n)`$, absorbed by decreasing the exponential constant. See [HOST's audit](../neg-host/audit.md) and [build receipt](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. We import this premise and did not rebuild it here.

[Fathi, Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) and SHARE compare a hard bit with clipped children along weight intervals. SHARE gets a nearly quadratic price with a majority guard. Replacing a majority gate by a positive computation inside the NOT would violate the independent-pair restriction. Here we split **one small block at a time**, lift one interval by coloring supports, and charge the possibly exponential number of colors only when the path **leaves** that block.

## One split

Write $x$ for the support on a block of $b$ coordinates and $y$ for the other bits, with $n$ original inputs altogether. Let $`P(x,y)`$ be increasing, zero for $`|x|\lt a`$. Fix $`0\le a\lt t\le b`$, with $`t-a=d`$. The children are

```math
\begin{aligned}
U(x,y)&=[|x|\ge t]\land P(x,y),\\[0pt]
L_r(x,y)&=[|x|\gt r]\lor([|x|\ge r]\land P(x,y)),
\qquad a\le r\lt t .
\end{aligned}
```

The upper child continues in this block. Each lower child settles its block weight at $r$.

For each $r$ color its $r$-subsets so that two distinct members of the same color have union of size at least $t$. A cell consists of one weight and one nonempty color class. Greedy coloring uses at most

```math
D_b=\sum_{j=0}^{d-1}\binom b j^2 \qquad (2)
```

colors per weight. Indeed a forbidden neighbor is obtained by replacing $`1\le j\lt t-r\le d`$ elements. There are $`\binom r j\binom{b-r}j`$ choices. The term at zero pays for one more color than the maximum degree. No efficient coloring algorithm is required in this circuit model.

**Ports.** Retain the raw inputs $`x,y`$. Introduce a distinct independent pair of ports for each of the following entries, labeled by two subsets of the block.

1. For each cell include each unordered pair of distinct members $`S,T`$, oriented arbitrarily and labeled $`(S,T)`$.
2. For every $t$-subset $Q$ include the entry labeled $`(Q,Q)`$.

Even two identical labels use independent input bits. There are at most $`4^b+2^b`$ pairs. Every label union has size at least $t$. Let $C$ be the OR of the two-port products, and call a pair active when its product is one. The **encoding** of an original word keeps its raw bits and assigns each port with label $S$ the conjunction $`[S\subseteq x]`$. Thus $`C=[|x|\ge t]`$ on encoded words. The encoding is used only for the lower bound. The source's NOT inverts $C$ directly.

**Positive branches.** On arbitrary inputs let $`x^+`$ be $x$ enlarged by the two labels of every active pair. For each member $S$ of a cell, turn on its tag when $`S\subseteq x`$ and **all** ports labeled $S$ are one. Empty conjunctions are true. In cell $v$ let $`x_v`$ be the union of tagged members, and let $`p_v`$ indicate that at least one tag there is on. Write $`r(v)`$ for its weight. Define

```math
\begin{aligned}
A &= U(x^+,y),\\[0pt]
B_0 &= \bigvee_v\left(p_v\land L_{r(v)}(x_v,y)\right),\\[0pt]
B &= A\lor B_0, \qquad F=A\lor(B\land\neg C). \qquad (3)
\end{aligned}
```

All inputs of both branches are positive functions of the same word. The only negative signal is shared. The live flag $`p_v`$ makes the rule work also for empty supports.

**Full-cube correctness.** When $`C=0`$, a live cell has exactly one tagged member. Two tags would activate their common pair. Then $`x_v`$ is this member, is contained in $x$, and has weight $`r(v)`$. Acceptance through this cell implies $`P(x_v,y)=1`$, hence $`P(x,y)=1`$. At every larger word with a conflict, the enlarged raw block contains this $x$ and has weight at least $t$. Consequently $A$ accepts there. The other comparisons follow from positivity of each branch and of $C$. This proves total monotonicity including assignments with arbitrarily many inconsistent ports.

**Recovery.** On the encoding, $`x^+=x`$. At or above $t$ the answer is $P$ by $U$. Below $t$ a true word must have weight at least $a$, so the member $`S=x`$ itself occurs and is tagged. Its cell accepts. Conversely any accepting cell certifies $P$ as above. Thus the diagonal recovers $P$ everywhere. No monotone decoder of the original input that also preserves the guard on all words is required.

**Cost.** Let $`Z=n^{O(1)}4^b`$ be a fixed integer upper bound large enough to cover all wiring computations besides the children, the encoding computed separately, and the number of lifted inputs. For instance one can take $`100(n+1)^3 4^b`$. There are at most $`2^b`$ members in total. One tag uses a conjunction of its raw bits and its port list, and each port belongs to at most one list. Computing the cell unions takes at most $b$ incidences per member, the raised block at most $b$ per active-pair indicator, and the encoding at most $b$ gates per port. The conflict products are shared. With one copy of the upper child and one copy per cell of the appropriate lower child, a source cap including the NOT is

```math
S=Z+M(U)+\sum_{r=a}^{t-1} c_r M(L_r),
\qquad c_r\le D_b. \qquad (4)
```

Here $`c_r`$ counts the cells of weight $r$. Each copy may itself use arbitrary sharing. The same function of $n$ and $b$ bounds the costs at every node.


## Why some split saves a power

Write $`H_2`$ for binary entropy. Choose fixed integers $`k,L\ge3`$ large enough that

```math
2/k\lt c/4,\qquad 2H_2(1/L)\lt c/4.
```

Take $n$ growing through multiples of $`3kL`$, and set $`b=n/k`$, $`d=b/L`$. Use $k$ disjoint blocks of size $b$. The bounds are

```math
Z=2^{2n/k+O(\log n)},\qquad
D_b\le b\,2^{2bH_2(1/L)}.
```

For the latter, each binomial coefficient up to $d$ is bounded by $`2^{bH_2(1/L)}`$, by using the binomial distribution of parameter $`1/L`$.

Start at $`h_n`$. In a fresh block start with $`a=0`$. Split at $`t=a+d`$ as above. Each lower child moves to the next block. The upper child stays in the current block with $`a=t`$ until it reaches $`a=b`$, which fixes the last weight and moves on. Before each split the parent is zero below $a$ in that block. The final upper child at $b$ is exactly clipping to weight $b$. The tree has depth at most $`kL`$, at most $`(b+1)^k`$ leaves and polynomially many nodes since $k,L$ are fixed. Each path incurs a factor $`c_r`$ from (4) at most **once per block**.

Every leaf has polynomial positive size uniformly in its weight vector. In one block, taking upper children then the lower child at $r$ clips the incoming function to weight $r$, setting it to zero below and one above. On the product of the selected layers, implement every negative literal by testing whether the other bits of its own block have at least the selected weight there. Compute both signs of each gate of the ordinary circuit for $`h_n`$ in topological order with shared wires. Finally apply the block clippings in their original order. These are positive threshold tests of polynomial size, for example by prefix counting. If a block weight differs from the selected one, its clipping overwrites the previous value, exactly as in the leaf definition. This also handles weights zero and $b$.

For any split, substitute the positive encoding into a pointwise randomized positive circuit for $F$. This gives size at most $`R(F)+Z`$ on the **original** $n$ bits. A majority of $`O(n)`$ independent draws can be fixed correct on every one of these $`2^n`$ inputs, by the bounded-error tail bound and a union bound. Positive majority takes $`O(n^2)`$ gates. Hence

```math
M(P)\le O\big(n(R(F)+Z)+n^2\big). \qquad (5)
```

Set $`\gamma=c/(4kL)`$. Suppose every split satisfies $`R(F)\le 2^{\gamma n}S`$ with its own cap (4). Equation (5) bounds the parent by (4) times a common factor $`n^{O(1)}2^{\gamma n}`$. Expand down the tree. Each leaf cost and each additive $Z$ is multiplied by at most $`kL`$ such factors and by at most $k$ color counts. Summing polynomially many terms gives

```math
\begin{aligned}
M(h_n)&\le n^{O(1)}2^{kL\gamma n}D_b^k Z,\\[0pt]
\log_2 M(h_n)&\le
\left(kL\gamma+2H_2(1/L)+2/k\right)n+O(\log n)
\lt cn
\end{aligned}
```

for sufficiently large $n$, contradicting (1). In particular no assumption on how minimum sizes vary from one child to another is needed. Some split has

```math
R(F)\gt 2^{\gamma n} S\ \ge\ S^{1+\gamma/2}. \qquad (6)
```

Indeed $`S\le 2^{2n}`$ eventually, since all children on $n$ bits have positive DNF size $`O(n2^n)`$ and there are at most $`2^b`$ cells. Also $`S\ge Z`$ grows and covers the lifted input count. The function witnessing the gap can vary with $n$ and the selected split.

## Linear sources with every input paired and essential

Write $z$ for all inputs of this $F$. Adjoin $S$ fresh bits $p$ and two selectors $`u,v`$. Use

```math
(u\land F(z))\lor
\left(v\land\left(\bigvee_i z_i\lor\bigvee_j p_j\right)\right).
```

Here the last OR reads every original and fresh bit, excluding the selectors. Retain the original conflict pairs. Give each unpaired bit, including both selectors and all fresh bits, its own new partner. Extend the OR of conflicts inside the single NOT to include all new pairs. OR the disjunction of **the new partners** into the final output. If any partner is one, the output is one. With all partners zero the displayed expression holds. This proves total monotonicity and keeps the exact source linear in the new length $`N=\Theta(S)`$.

All original and fresh bits matter by taking $`u=0,v=1`$ with partners zero. Each partner matters with both selectors zero. The second selector matters with a fresh bit one and the first selector zero. The first matters on a true word of $F$ with the second selector zero. Such a word exists by (6). Restricting partners to zero and $`u=1,v=0`$, with fresh bits fixed, recovers $F$. Any positive circuit distribution restricts with the same cap and pointwise guarantee. Thus (6) yields the stated result, for example with $`\delta=\gamma/4`$, at infinitely many even lengths.

## Verification boundary

[Lift.lean](Lift.lean) proves uniqueness on conflict-free words, soundness of a live cell, the effect of an active pair, branch monotonicity, total monotonicity and recovery for abstract supports. Its hypotheses require the two-label characterization of high inputs, separation of distinct members of a cell, coverage of low true words, and monotone children agreeing on their own cells. The construction and coloring above supply those hypotheses. The finite coloring estimate, size analysis, tree, averaging, external premise and padding are hand arguments. See [checks and comparisons](checks.md). Independent review and priority remain open.
