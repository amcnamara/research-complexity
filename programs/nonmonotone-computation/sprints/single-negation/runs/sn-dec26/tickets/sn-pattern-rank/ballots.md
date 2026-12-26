# Which inputs preserve the rank obstruction?

Use nonuniform exact circuits with free inputs, constants, wires and fan-out. Each physical binary AND, binary OR and unary NOT costs one, including complements at inputs. $`S_k`$ minimizes total size at allowance $k$ on the **original inputs**. For a different problem below, $`J_k`$ minimizes size on **supplied summaries**, with correctness required only on attainable summaries. All minimizations allow arbitrary depth and reuse.

Let $E$ be a nonempty bipartite pattern without isolated vertices, $t$ its edge count, $r$ its maximum packing size, $`q=\lceil\log_2(r+1)\rceil`$ and $`M=2^q-1`$. Let $P$ minimize the joint positive gate cost of the $M$ nontrivial threshold positions of any [admissible mark rank](forcing.md), allowing constant and repeated outputs.

## Both lists and their cost

Put an independent $m$-bit block at every vertex. Start with a nonconstant increasing seed $`f=H(\cdot,\neg G)`$ with $b$ binary gates and one NOT. Write $`A=H(\cdot,0)`$ and $`B=H(\cdot,1)`$. For an edge $`e=(i,j)`$ let $`P_e=x_i\land y_j`$ and $`V_e=x_i\lor y_j`$. Define

```math
\begin{aligned}
h(x,y)&=A(x\lor y)\lor f(x\land y),\qquad
T=\bigvee_{(i,j)\in E} h(x_i,y_j),\\[0pt]
U&=\bigvee_{e\in E}A(V_e),\qquad
D=\{e:G(P_e)=1\},\qquad C=\{e:B(P_e)=1\}.
\end{aligned}
```

The identity from [the earlier comparison, (7)](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/patterns.md#a-common-rank-for-overlapping-edges) extends to **every** admissible rank,

```math
T=U\lor [R(D\cup C)\gt R(D)].                                     \qquad (5)
```

When $U=0$, acceptance means some $`e\in C\setminus D`$. Every such $e$ is apart from all of $D$. Indeed a cross with any $`a\in D`$, including a shared endpoint, would give an edge join above both meets. There $f$ and $G$ would hold by monotonicity, forcing $A=1$. Thus acceptance forces a strict rise, while on rejection the rank inputs coincide.

Compute both full lists with two copies of a minimum circuit and use a binary search over $`z=2^q`$ possibilities for $R(D)$. At each level AND the active flags with the corresponding split thresholds, OR these terms and complement once. The resulting two signs select both children by AND with each parent flag. Exactly one flag per level is true. At leaf $i$ use its flag AND $`[R(D\cup C)\ge i+1]`$, then OR all terms with $U$. Split and child gates cost at most four binary gates per internal node. Leaf tests and the final OR cost at most $2z$. Out-of-range cuts are constants. Hence

```math
S_q(T)\le t(2m+2b+2)+2P+6z+q.                                    \qquad (6)
```

The first term includes meets, joins, both frozen runs giving $`G(P_e), B(P_e), A(V_e)`$, $t$ unions and the OR for $U$. A joint implementation can share across lists. A lower bound for a single cut applies to the entire DAG, with no factor of two inferred.

For a matching of $t$ isolated edges take $`R(D)=|D|`$. Maintain the cuts for the first $j$ bits by OR of the previous cut and the current bit AND the previous cut one place lower. This costs at most $`t(t+1)`$ gates per full list. For a complete bipartite graph $r=q=1$ and OR suffices at cost $t-1$. More generally a disjoint union of $c$ complete bipartite components has $r=c$. Count nonempty components using $`t-c+c(c+1)`$ gates per list. These controls allow exponentially many packings.

## Realizing the marks with a fixed ballot

Let $`\Delta`$ be the maximum degree of $E$. Color edges so that distinct edges of the same color are apart. Greedy coloring with $`s=2\Delta^2`$ colors suffices. Every edge incompatible with $`(i,j)`$, including itself, has an endpoint among the neighbors of $i$ or $j$, accounting for at most $`2\Delta^2`$ edges in all.

For a family of bounded degree one can use a common upper bound for the degree throughout. Use a block $`(a,z_1,\ldots,z_s)`$ with $`m=s+1`$. Put

```math
G=\bigvee_{\ell=1}^s z_\ell,\qquad
A=a\land G,\qquad B=a\lor G,\qquad
H(\cdot,u)=A\lor(B\land u).
```

Here $`f=H(\cdot,\neg G)=a`$, using $`s+3`$ binary gates and one NOT in the supplied implementation. The following two inputs will be useful.

1. For any desired $D$, mark both endpoints of each edge in $D$ in its color coordinate. Leave all other bits zero. This is a projection of the independent marks since each vertex sees at most one edge of each color. A meet has a common color exactly on $D$. A spurious common color would mean that two distinct edges of that color share an endpoint or have a cross. Thus the summary $`(U,D,C)`$ is $`(0,D,D)`$ and $T=0$.
2. For $e$ apart from all of $D$, additionally set $a$ at both endpoints of $e$. No join sees both a set $a$ and a color, since that would violate apartness. Only $e$ has both $a$ bits. The summary is $`(0,D,D\cup\{e\})`$ and $T=1$.

In particular, even if separate functions $`R_1,R_2`$ in $`[0,M]`$ are allowed in the two slots of (5), correctness on actual inputs forces

```math
R_2(D)\le R_1(D)\lt R_2(D\cup\{e\})\le R_1(D\cup\{e\})
```

for every such addition. With positive threshold circuits on independent marks, both functions are increasing, hence both face the lower bound. The projection in case 1 also forces increasingness and the same costs if the positive circuits work directly on ballots and output functions of their designated mark sets. In [the hard instances](forcing.md#setting-the-budget) take $`\sigma\le d-2`$ and use case 2 on a designated padding edge outside the projection. The threshold $da$ is hard in **both** lists even on that one slice where the mark sets always differ. A free wire can switch the two distinguished $a$ bits together to produce either outcome.

## Every circuit on the summaries

Give the circuit $U,D,C$ and allow *any* computation on them, including arbitrary guards reading all three. Charge all gates after this interface. Correctness is required on all summaries attained by the preceding ballot. Write $`J_k`$ for this minimum, with infinity for infeasibility. Then

```math
J_{q-1}=\infty,\qquad P\le M J_q,\qquad J_q\le 2P+6z+q.             \qquad (7)
```

Since $`D\subseteq C`$ on these inputs, the upper bound uses (5) on $D,C$ directly. For the lower bound take **any** such circuit with $k$ NOTs and size $B_0$. Read the inputs of the NOT gates in topological order as a binary integer $W$, first bit most significant. On comparable inputs the first differing guard can only rise, since the prefix freezes all preceding NOT outputs. With equal words the final output can only rise. This holds even if the two inputs are the only promised points on their interval.

Consequently $`R(D)=W(0,D,D)`$ is increasing. Along the chain

```math
(0,D,D)\ \le\ (0,D,D\cup\{e\})\ \le
(0,D\cup\{e\},D\cup\{e\})                                      \qquad (8)
```

the output is $0,1,0$ for every apart addition. The word must rise strictly on the second step. Adding all edges of a maximum packing now forces $`2^k-1\ge r`$, hence $`k\ge q`$.

For a fixed threshold $i$ of $W$, replace each NOT output by the complement of the corresponding digit of $i$. Keep one copy of the resulting positive circuit. Starting with one and reading the frozen guards backwards, OR into the answer at a zero digit and AND at a one digit. The first difference is evaluated with a correct prefix and decides the comparison, even if the word for $i$ is never attained. This is the even-cut calculation of [Fathi, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). At most $k$ binary gates replace the $k$ NOTs, so each cut costs at most $`B_0`$. Substitute $`(0,D,D)`$ by wires. Taking all $M$ cuts gives (7). For the hard patterns just **one** such cut suffices for the entire lower bound from (4).

The argument also allows extra input signals, provided the rejecting inputs remain increasing in the marks, the two comparisons of (8) persist and the rejecting input as a function of $D$ has a joint positive circuit costing $K$. Then each forced cut costs at most $`B_0+K`$. For instance one may expose the individual color bits, and $A,B,G$ on every vertex, meet and join. On all three inputs $A$ vanishes everywhere. In the last step a color replaces the two set $a$ bits. It preserves $B$ at those vertices, on their incident joins and on the distinguished meet. All $G$ values can only increase. On the rejecting projection $K=O(tm)$ suffices. Giving the individual $a$ bits breaks the second comparison.

## One deletion and the full input

In [the padding step](forcing.md#setting-the-budget) let $`t_0`$ be the unpadded edge count. Increase $Q$ if necessary, taking the least value also satisfying $`2^Q-1\ge t_0`$. Use the same formula for $p$. Then $`q=Q`$, $`r=M-\sigma`$, the size bound (2) persists, and

```math
t=t_0+M-d(a+b-1)-\sigma\le 2M\lt 2^{q+1}.
```

Here $a,b$ in the padding formula count verifier groups. With one more NOT count the bits in $D$ and $C$ instead of using a packing rank. Indeed $`T=U\lor[|C|\gt |D|]`$ on attainable summaries. The prefix recurrence and the same flag calculation give

```math
J_{q+1}\le 2t(t+1)+6\cdot 2^{q+1}+q+1.
```

Thus **one deletion from $q+1$ to $q$** costs superpolynomial size on these summaries under arbitrary circuit redesign. This follows already from the dense matching theorem. With the sparse theorem it costs $`2^{\Omega(t)}`$. Both use bounded degree, constant block length and $`\Theta(t)`$ raw bits. The summary computation itself costs $O(t)$ there. Comparable attainable summaries have a decrease in (8), precluding any increasing extension on those coordinates.

On **all original inputs** the answer is increasing and has

```math
h(x,y)=\big((a_x\lor a_y)\land (G(x)\lor G(y))\big)
        \lor(a_x\land a_y),\qquad S_0(T)\le (2s+4)t-1.
```

Per edge pay $`2(s-1)`$ gates for the two $G$ values, five gates for the displayed combination and one position in the final OR. Hence this same example is easy before and after the deletion on raw inputs. The disjoint extraction [inequality (5) in the parent](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/patterns.md#restricting-an-arbitrary-redesigned-circuit) still gives $`S_{q-1}(T)\ge S_0(h)\ge S_0(f)`$ under unrestricted redesign, by keeping $`2^{q-1}`$ induced pairs, zeroing all other vertices, applying disjoint OR extraction and then tying the blocks. For this seed the last term is zero. For general seeds the price in (6) can be prohibitive. Neither the necessity of using the supplied summaries nor a hard positive seed with an affordable source follows from the rank obstruction.

## Many spare values at bounded degree

Fix $d=32$ in [the projection](forcing.md#from-two-verifiers-to-a-single-threshold). Make $k$ disjoint copies of the **unpadded** pattern. Feed them all by the same public word by free reuse. The maximum packing sizes add over components. The two witness sizes in (4) also add, using copies of the respective witnesses. Write $`t_0`$ for the new combined unpadded edge count. Choose any integer $`0\le\sigma\le32k-2`$ and take $Q$ least with

```math
M=2^Q-1\ge\max\{t_0,32k(a+b-1)+\sigma+1\},\qquad
p=M-32k(a+b-1)-\sigma .
```

Add $p$ disjoint pairs once. As before $q=Q$, $`M-r=\sigma`$ and $`t\le2M`$. Now $`32ka`$ is forced, even on adding one designated padding mark. There are $`32k-\sigma`$ forced cuts without this last mark. The degree stays bounded, so the **same** constant-length ballot and both sides of the summary comparison apply.

For example use $`\sigma=16k`$. All logs in the table are binary and $n$ is the number of vertices on each shore of the matching host.

| Matching input | Number of copies | Pattern size | Spare values | Forced positive size |
|---|---|---|---|---|
| Complete host | $`k=n^2`$ | $`\Theta(n^4)`$ | $`\Theta(\sqrt t)`$ | $`2^{t^{1/12-o(1)}}`$ |
| Sparse theorem | $k=n$ | $`\Theta(n^2)`$ | $`\Theta(\sqrt t)`$ | $`2^{\Omega(\sqrt t)}`$ |
| Sparse theorem | $`k=\lfloor 2^{n/\log n}\rfloor`$ | $`\Theta(kn)`$ | $`\Theta(t/(\log t\log\log t))`$ | $`t^{\Omega(\log\log t)}`$ |

For the last row $`\log t\sim n/\log n`$ and $`\log\log t\sim\log n`$. Even with this much slack the size exceeds every polynomial. This argument requires a uniform exponent over nonuniform patterns. It imposes no uniformity on how a rank is chosen and makes no claim for constant fractional slack.

## Including an arbitrary seed in the same test

The cost obstruction can coexist with a difficult diagonal. Take any increasing one-NOT seed $`f_0=H_0(w,\neg G_0(w))`$ on $l$ bits with $`b_0`$ binary gates and cofactors $`A_0,B_0`$. Assume $`G_0(0)=0`$. Otherwise $`G_0`$ is constant one and we can take a dummy zero guard and the positive output $`A_0`$ in both cofactors. Append $w$ and a switch $c$ to each color block. With $`g=\bigvee_\ell z_\ell`$ put

```math
\begin{aligned}
G&=G_0(w)\lor g,\\[0pt]
A&=(a\land G)\lor(c\land(A_0(w)\lor g)),\\[0pt]
B&=(a\lor G)\lor(c\land B_0(w)),\\[0pt]
f&=A\lor(B\land\neg G)=a\lor(c\land(f_0(w)\lor g)).
\end{aligned}
```

The formula follows by considering $g=1$ and $g=0$. It is increasing and $`A\le B`$. Using $`H=A\lor(B\land u)`$ realizes these cofactors with one NOT in the seed. The two frozen runs of the old circuit supply all its required positive values including the guard. Count $`m=s+l+2`$ and at most $`2b_0+s+9`$ binary gates in the new seed. At $`w=0,c=0`$ we recover the entire lower-bound test. At $`a=g=0,c=1`$ we recover $`f_0`$. The summaries still have $`D\subseteq C`$ everywhere. Substituting the circuit for the summaries into the count comparison and using induced pairs for the opposite direction gives

```math
S_{q+1}(T)\le t(2m+2b+2)+2t(t+1)+6\cdot2^{q+1}+q+1,\qquad
S_{q-1}(T)\ge S_0(f_0),
```

where $b$ is the binary count of the new seed. At the **intermediate** allowance $q$ the summary restriction is expensive even if $`f_0`$ is easy. An unrestricted lower bound there would need to survive access to all original coordinates. The two-step comparison alone cannot supply it.
