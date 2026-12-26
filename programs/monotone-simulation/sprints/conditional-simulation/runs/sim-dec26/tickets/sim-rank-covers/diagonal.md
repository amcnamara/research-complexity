# The directional cover and the scalar budget

**Candidate for reuse.** With arbitrary positive rank thresholds, even width-one guards give an existence question equivalent to the growing scalar saving on native HALF-CLIQUE. This equivalence holds for the family **without any ordinary size assumption**. The main step uses a graph with optional edges to remove the equality test from the receiver. With the stated hypothetical ordinary size the receiver also works at the identical length. Neither argument assumes a prescribed priority or a completed word.

## Model and same-length price

Use $`n=\binom v2`$ original labelled edge bits, $`h=\lceil v/2\rceil`$ and $F$ the presence of an $h$-clique. Sizes are exact nonuniform DAG sizes, charging each binary AND, binary OR and unary NOT once, including input negations. Wires, constants and fan-out are free. Positive circuits have no NOT. All logarithms are binary.

Let $`0\le R(x)\lt K`$ be nondecreasing in the input bits. All $`E_i=[R\ge i]`$ must be supplied by one positive circuit of total size $S$, with constant endpoints. A list of $M$ entries $`(i,T,j)`$ uses a conjunction of the raw edges of $T$ at rank $i$ to enable the integer $`0\le j\le n`$. Repetitions are allowed. Only the list for the actual rank matters. Write $`w=|x|`$. The two requirements are

```math
\begin{aligned}
 F(x)=1 &\ \Longrightarrow\ \exists (R(x),T,j),\quad T\subseteq x,\quad j\le w,\\[0pt]
 F(x)=0 &\ \Longrightarrow\ \forall (R(x),T,j),\quad T\subseteq x\ \Longrightarrow\ w\le j.
\end{aligned} \qquad (1)
```

The minimum enabled name suffices, with an empty set allowed on a no. In particular, for a **fixed** rank and list of supports, the best label for $`(i,T)`$ is the largest weight of any no at rank $i$ containing $T$, or zero when there is none. Thus (1) is feasible precisely when each yes has a listed term contained in it that no strictly heavier no of that same rank contains. This uses nonuniform labels and makes no assumption about finding them.

Put $`D=\sum |T|`$. Assume a fixed $A$ with ordinary size $`s\le n^A`$ eventually for the same family. At the same length use [the parent's equation (4)](https://github.com/amcnamara/research-complexity/blob/cb736ab5cc9200e17e66eda2d403d9d80becb609/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-live/pricing.md#a-weight-is-enough). Each layer has a positive copy $`C_j`$ of the source, correct at weight $j$. Count prefixes on all bits and on the lists omitting one bit, sharing across all layers. At weight $j$ the threshold for $j$ other ones gives the omitted bit's complement. Propagate both signs of every source gate, exchanging signs at NOTs. All layers and threshold tables together cost at most $`2(n+1)s+2n^2+2n(n-1)^2`$ gates. Define

```math
D_j=[w\ge j+1]\lor([w\ge j]\land C_j),\qquad
G_i=\bigvee_{(i,T,j)}\left(\bigwedge_{e\in T}x_e\land D_j\right).
```

At rank $i$, (1) gives $`G_i=F`$ including ties. Charge at most $`2(n+1)`$ binary gates for all $`D_j`$, then $`D+2M`$ for the lists. The positive answer cuts are $`E_{i+1}\lor(E_i\land G_i)`$, adding at most $`2K`$ gates. A balanced bisection of the ranks uses at most $`4(K-1)`$ binary gates and $`\lceil\log K\rceil`$ NOTs. At each depth OR the node flags masked by the corresponding midpoint tests, invert once, and split each active flag with the two signs. Preserve finished leaves. Mask the answer cuts by the leaf flags and take their OR at cost $`2K-1`$. Thus one polynomial for $S,M$ and one fixed $A$ pay for everything, since $`D\le nM`$. No multi-output exposure of the selected set is required.

## A diagonal that eliminates the tie

Let $F'$ on the receiver bits admit positive restrictions $`y_0(x)\le\cdots\le y_m(x)`$ into the larger instance with

```math
F(y_t(x))=F'(x),\qquad |y_t(x)|=w_0(x)+t .
```

Assume the integer $`m\ge K`$. Take $`a=\lfloor m/K\rfloor`$ and put $`r_i(x)=R(y_{ai}(x))`$ for $`0\le i\le K`$. Use the **last** index

```math
\rho(x)=\max\{i:r_i(x)\ge i\}.
```

Zero qualifies and $K$ does not. Since $`r_{\rho+1}\lt\rho+1`$ and the sequence is nondecreasing,

```math
r_\rho=r_{\rho+1}=\rho,\qquad
[\rho\ge i]=\bigvee_{s=i}^{K-1} [r_s\ge s]. \qquad (2)
```

This is a finite-chain greatest fixed point. The qualifying indices need not form a prefix. The suffix ORs use only the diagonal thresholds. In particular, the selection does not compare ranks against one another with hidden NOTs.

At $`\rho=i`$, use the guards for $i$ on $`y_{ai}`$ and the ordinary positive threshold $`[w_0+ai\ge j]`$ in place of $`D_j`$. A yes is covered. On a no, each enabled guard remains true on $`y_{a(i+1)}`$ at the **same rank**. Its name must satisfy $`j\ge w_0+ai+a`$. Hence even a cutoff anywhere from $`w_0+ai`$ to $`w_0+ai+a-1`$ is exact. This argument applies verbatim to arbitrary total positive guards with their joint cost charged. The common scalar rank has at most $K$ levels. There is no second list of ranks to invert.

**Native realization.** To receive HC on $u$ vertices, take the larger order $`v=u+2c`$ with $`c\ge1`$. Join the data completely to a clique of $c$ new vertices. Give the other $c$ vertices no edges to this pool. The $`m=\binom c2`$ edges within those other vertices are optional, filled along a fixed chain. A clique of size $`h=c+\lceil u/2\rceil`$ must lie in the pool and is possible exactly for a yes data word. Thus $`w_0=|x|+\binom c2+cu`$. For $v=3u$ there are $`m=\binom u2`$ slots. Even $`c=o(u)`$ suffices when $`\binom c2\ge K`$ at the larger order. One may also use optional edges from the other vertices into the new clique by keeping those other vertices independent.

**Price.** All $K$ diagonal tests cost at most $`KS`$ by substitution, then $K$ suffix gates. The raw-term receiver uses each entry at just its designated padding, for $`D+2M`$ gates. All shifted cutoffs use one table on the data, costing at most $`2\left(\binom u2\right)^2`$ binary gates, with out-of-range thresholds constants. Add $`2K`$ for answer cuts and the preceding bisection and output charges. With arbitrary shared positive guards of joint size $P$, use at most $`KP+2M`$ in place of $`D+2M`$. All costs are polynomial at a single fixed degree for bounded order ratio and polynomial $S,M,P$. The rank bound (2) needs only the promised answers and the monotonicity of the relevant guards between the two restrictions. External behavior on other ranks is unrestricted.

## Why arbitrary ranks are the core difficulty

Conversely take any exact circuit of size $s$ with $q$ NOTs. The integer transcript $r$ of the NOT **inputs**, in topological order with the first bit most significant, is nondecreasing. At the first differing input all earlier NOT outputs agree, so the difference can only be upward on comparable words. On a tied transcript the output is nondecreasing. Use

```math
R=2r+F,\qquad 0\le R\lt 2^{q+1}.
```

Every threshold of $R$ has a positive circuit of size at most $s$. Freeze NOT outputs to the complements of the comparison word. Fold the frozen inputs to the NOTs backwards, starting at one for an even cut and the frozen output for an odd cut. OR at a guessed zero and AND at a guessed one. The first differing bit decides, with equality passing the initial bit. Each NOT is replaced by at most one binary gate. This is the [transcript comparison used in the parent](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/proof.md#what-has-to-share-the-rank).

At every odd rank give each raw edge its own width-one term with name zero. A yes has an edge for $`h\ge2`$, and a no is at an even rank with no entries. This is at most $`n2^q`$ entries with total rank price at most $`2^{q+1}s`$. One empty term per odd rank also works if permitted. No priority rule is consulted.

It follows for native HC at all sufficiently large triangular lengths that the following existence statements are equivalent.

1. Polynomial size with a growing saving from $`\lceil\log n\rceil`$ NOTs.
2. Polynomial-size positive thresholds for a common $`K=o(n)`$ rank and a polynomial list satisfying (1) with width-one terms.
3. The same with arbitrary positive guards of total polynomial size.

Indeed a growing saving is equivalent to $`2^q=o(n)`$. For the third-to-first implication use (2) at $v=3u$. A hypothesis on an arbitrary subsequence need not cover those lengths. The same-length receiver applies if ordinary size is assumed. No ordinary upper bound or growing saving has been shown. In particular ruling out sublinear ranks here even for width one and no bound on the fixed polynomial degree would also rule out the scalar growing saving. A restriction on how the thresholds themselves are computed has to be stated separately.
