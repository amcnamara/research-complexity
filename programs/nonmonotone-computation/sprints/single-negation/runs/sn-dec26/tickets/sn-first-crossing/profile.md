# The optimum at each NOT budget on the same EVEN graph

Use the exact language from [the reviewed construction](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) at every sufficiently large length $N$. Each edge is an independent bit. The output is one when every component of the spanning subgraph of selected edges has even order. Adding edges merges components, so the output is increasing. Use the [exact gate model](reduction.md). Put

```math
\begin{aligned}
L&=\lfloor\log_2 N\rfloor,\quad r=\lfloor\log_2 L\rfloor,\quad K=2^r,\quad R=K/(r+1),\\[0pt]
D&=\lfloor L/(8(r+1))\rfloor,\quad T=6(K-1)+1,\quad
e=\lfloor(K^2D-1)/T\rfloor,\quad M=Te.
\end{aligned}
```

Let $g$ denote EVEN on the **whole** $e$-bit [seed graph](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md) at this length. The target $F$ is the AND of $T$ disjoint copies of $g$ and $N-M$ individual bits. Every input is essential by the matching witnesses in the review. Here $`e=\Theta(KL/(r+1))`$ and $`M=O(L^3)`$. No graph is changed as $q$ changes.

## One seed suffices to price all budgets

For a nonnegative integer $w$, write $`C_w`$ for the least $C$ for which there is **one** increasing integer rank $`u:\{0,1\}^e\to\{0,\ldots,w\}`$ with every cut $`[2u+g\ge j]`$ computable by a positive circuit of at most $C$ gates. Each cut may use a different circuit. This inverts the budget in [Fathi v1, (6), Lemmas 7–8, Theorem 9 and Proposition 11, pp. 8–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). In particular $`C_0=S_0(g)`$. For each $`0\le q\le 2r`$ put

```math
B=2^q,\qquad w_q=\left\lfloor\frac{B-1}{T}\right\rfloor,\qquad
P_q=2T(2B+2)^3+8B+q.
```

With $`w=w_q`$, the two-sided comparison is

```math
N-e+C_w\ \le\ S_q(F)\ \le\ N-M+T(2w+1)C_w+P_q . \qquad (5)
```

Thus, uniformly through all intermediate budgets,

```math
\log_N S_q(F)
=\max\{1,\log_N(1+C_{w_q})\}+O(r/L). \qquad (6)
```

The finite charge is linear in the cost of a cut. Indeed $`T(2w+1),P_q`$ are polynomial in $K$, and $`N-e\ge N/2`$. Bounds (5) and (6) require no hardness premise. They compare independent minima, with no fixed choice of the rank from one budget to the next.

### Lower comparison, including the input charge

Take any $q$-budget circuit, prune it to the output, and read the inputs to its NOTs in topological order as an unsigned integer $v$, first bit most significant. Pad on the left with zeros up to $q$ bits. It is increasing by the first different guard and lies in $`[0,B-1]`$.

Set the individual bits and all blocks high. Leave earlier blocks at previously chosen yes inputs and later blocks high. Before varying the next block let the rank be $h$. Over this block the output is exactly $g$ and the rank is at most $h$. If some yes input drops the rank by at least $w+1$, take it and continue. There cannot be $T$ such drops since $`T(w+1)\gt B-1`$. At a stopping block every yes input has rank at least $`a=\max(0,h-w)`$. On that block take $`u=\max(0,v-a)`$. It is increasing, bounded by $w$, and for every $`j\ge1`$,

```math
[2u+g\ge j]=[2v+g\ge 2a+j].
```

Ranks below $a$ have answer zero. At and above $a$ this is just translation.

Fix the other $N-e$ inputs **before** computing the selected cuts. The following count works for any restriction to a nonconstant answer. Mark the fixed raw inputs and, recursively, gates all of whose operands are marked. If $b$ binary and $h'$ unary gates are marked, these nodes and the fixed inputs send at least $`N-e+b+h'`$ wires in the pruned DAG, since none is the output and every raw input mattered. Of those wires $`2b+h'`$ end at marked gates. Every remaining one hits a distinct unmarked binary gate with exactly one marked operand. Each such gate reduces to a constant or a wire. The marked gates and these boundary gates therefore save **at least** $N-e$ gates. Free constants may be left unmarked. Keep every unmarked NOT, even if it becomes redundant.

All marked NOT inputs are fixed digits. Embedding the surviving digit word into the original positions with those constants preserves lexicographic order. Thus any threshold of the original $2v+g$ becomes a threshold of twice the surviving word plus the answer, possibly constant. For each cut, freeze surviving NOT outputs to the complements of its comparison digits. Start at the frozen output for an odd threshold and one for an even one. Sweep backwards with OR at digit zero and AND at digit one. The first differing guard decides and all earlier agreements pass it through. This costs at most the remaining gate count because each canceled NOT pays for its comparison. These positive cuts on the stopping block prove the left side of (5). The same marking argument gives exactly $`S_q(F)=N-M+S_q(\bigwedge_{i=1}^T g_i)`$ by fixing just the individual bits and by conjoining them for the reverse bound.

### Upper comparison, including all sharing

Buy the $2w+1$ nontrivial threshold positions of each seed score $2u+g$, counting even the possibly constant positions. Combine two scores $a,b$ by the operation

```math
2\big(\lfloor a/2\rfloor+\lfloor b/2\rfloor\big)
+((a\bmod 2)\land (b\bmod 2)).
```

This is increasing in each integer. A parity fall costs at most one while the quotient contribution increases by two. The combined score stores the sum of the ranks and the AND of the answers. Every score is at most $`2Tw+1\le2B-1`$. Form each parent threshold by OR over all pairs of lower bounds whose combined value passes it, using two child cuts in an AND per pair. Exact values witness completeness. Monotonicity gives soundness. Share all child wires. With at most $2B+2$ choices per position, the new gates cost at most $`2(2B+2)^3`$ per merge and there are fewer than $T$ merges.

Bisect the final rank in $`[0,B-1]`$ using even cuts for the midpoints. For the active node at each depth select its comparison by an OR of gated comparisons. Negate that selected bit once and feed both signs to child flags. Only one flag stays active. At the leaves select the corresponding odd cut. This costs at most $`4(B-1)+q+2B`$ gates and $q$ NOTs, including the case $B=1$. Add $N-M$ AND gates. This proves (5).

## What one deletion requires on the seed

Integer division gives $`w_{q-1}=\lfloor w_q/2\rfloor`$ for $`q\ge1`$. Indeed $`2^q-1=2(2^{q-1}-1)+1`$ and doubling a remainder then adding one contributes zero or one to the quotient. For any $w$ take a minimizing rank $u$ and write

```math
E_i=[u\ge i],\qquad O_i=[2u+g\ge 2i+1].
```

To realize $`\lfloor u/2\rfloor`$, its even cuts are $`E_{2i}`$. Its odd cut indexed by $i$ is

```math
O_{2i+1}\ \lor\ \big(O_{2i}\land\neg E_{2i+1}\big). \qquad (7)
```

Below those two levels it is zero, on them it is $g$, and above them it is one. Out-of-range high cuts are zero. This is a **total increasing** bit with one NOT and size at most $`3C_w+3`$. With $`D_e`$ as in [the reduction](reduction.md), put

```math
J(c)=\max\{c,D_e(3c+3)\}.
```

Thus $`C_{\lfloor w/2\rfloor}\le J(C_w)`$. For $`s=S_q(F)`$, (5) now yields an inequality using functions on **only one seed**,

```math
S_{q-1}(F)\le
N-M+T(2w_{q-1}+1)J(s-N+e)+P_{q-1}. \qquad (8)
```

If a genuine superpolynomial step starts at polynomial cost on $F$, some adjacent pair (7) on $e$ bits must have superpolynomial positive size in $N$ for **every** rank at the source width with a common polynomial cut cap. Failure of a particular pairing alone gives no such lower bound. The cheaper receiver can choose a different rank.

## Endpoints, the plateau and the missing upper input

Only here use the reviewed finite torus, separation and split premises from [the pinned EVEN review](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md#which-hardness-input-survives-the-enumeration). They imply $`\log_2(1+C_0)=\Omega(e)`$ by restriction to the specified hard component. The upper bound $O(e)$ follows from a positive DNF for the seed. Since $`4K\le T\lt 8K`$ eventually, $`w_q=0`$ for **all** $`q\le r+2`$, and $`w_{r+3}=1`$. Throughout the zero-width range (6) gives $`\log_N S_q(F)=\Theta(R)`$. At the other end the review gives $`S_{2r}(F)\le2N`$ and (5) bounds $`C_{w_{2r}}`$ accordingly.

A concrete sufficient test for **a new family** is the following. Suppose on an unbounded sequence of these seed lengths one can exhibit increasing ranks of width $`w=e^{o(1)}`$ with per-cut size $`2^{O(\sqrt{e\log_2 e})}`$. These are single-seed ranks. The condition supplies a polynomial-size source on $F$ by (5) at $`q=\lceil\log_2(1+Tw)\rceil=r+o(r)`$, since $`\sqrt{e\log_2 e}=\Theta(L)`$. Width zero is excluded by the lower bound. The [short interval argument](crossing.md#when-a-late-crossing-would-suffice) then gives a superpolynomial last-NOT separation with padding. The currently supplied polynomial source only guarantees width $`w_{2r}=\Theta(K)`$, of order $`e^{1/2+o(1)}`$. No subpower width construction is assumed or proved.
