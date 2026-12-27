# Comparing a local sum through a table of cover assignments

Write $`X\subseteq\mathbb F_m`$ for a word. Consider one slot $`[P(X)\ge b]`$, with

```math
P(X)=a+\sum_{e}w_e f_e(X\cap S_e),\qquad
w_e\gt0,\quad 1\le |S_e|\le r,\quad b\in\mathbb R .
\qquad (6)
```

Here $r\ge1$ is fixed, the sum is finite, $`f_e`$ is an increasing nonconstant Boolean function, and weights are real. Different indices may have the same support. At each restriction discard zeros, collect constants in $a$ and remove inessential coordinates. Thus $`f_e(\varnothing)=0`$ and $`f_e(S_e)=1`$. We need neither a bound on ratios of coefficients nor a limit on the original number of terms.

## Portions and probabilities

Use [the scaled fractional matching split (2)](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/split.md#a-split-at-any-prescribed-scale) on the **supports** at integer scale $u$. It uses only their incidences and weights. We obtain $`0\le d_e\le w_e`$ and a cover $A$ in the supports. Set $`M=\sum_e d_e`$ and $`B(X)=\sum_e d_e f_e(X\cap S_e)`$. Then

```math
|A|\le ru,\qquad
l_v:=\sum_{e:v\in S_e}d_e\le M/u,\qquad
d_e\lt w_e\Longrightarrow S_e\cap A\ne\varnothing.
\qquad (7)
```

The split allows $`M=0`$. Fix deterministic choices including all orders, independently of the experiment.

Let $`k=\Theta(\sqrt m)`$, $m$ prime. Before the uniform invertible affine map, choose a witness of size at most $k$ using any previous data, including a product background of small fixed density $`\rho\in(0,1)`$. Write $E,R$ for the relabelled witness and background. The latter still has the product law. Set

```math
\tau=\rho^r/4,\qquad \alpha=\tau/(2r),\qquad
D=\left\lceil16r\tau^{-2}\ln m\right\rceil .
\qquad (8)
```

For sufficiently large $u$ up to any fixed power of $`\ln m`$ we have

```math
\Pr[B(E)\gt\tau M]=O_{\rho,r}(1/(mu)).
\qquad (9)
```

This bound is conditional on the data before relabelling. For an OR, charging a term to one preselected point could miss an accepting input. Instead charge **every** point of its support. Sort the loads in (7) decreasingly as $`l_1,\ldots,l_m`$, set $`l_{m+1}=0`$ and write $`A_j`$ for the first $j$ positions. Then

```math
B(E)\le\sum_{v\in E}l_v
=\sum_j(l_j-l_{j+1})|E\cap A_j|,\qquad
\sum_j j(l_j-l_{j+1})=\sum_e |S_e|d_e\le rM .
\qquad (10)
```

For $`q=\lfloor\alpha u\rfloor`$ the part below $q$ is at most $`q l_1\le\alpha M`$. If every later prefix has at most $`\alpha j`$ hits the rest is at most $`\alpha rM`$. Their sum is at most $`\tau M`$. Apply [the rich prefix bound (1)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md#a-rich-prefix-of-the-witness) with density parameter $`8\alpha=\rho^r/r`$. This gives (9), uniformly in the witness and the chosen order. It uses [Stevens and de Zeeuw v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) just as in [the preceding incidence check](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/split.md#controlling-the-bounded-degrees-on-an-adaptive-witness). Only the fixed prefix fraction has changed.

On the product side,

```math
\begin{aligned}
u\ge D&\ \Longrightarrow\ \Pr[B(R)\lt\tau M]\le m^{-32},\\[0pt]
\text{any scale}\quad&\exists\text{ increasing test }J\text{ on at most }rD\text{ support positions},\\[0pt]
&\Pr[J(R)=1]\ge2\tau,\qquad
\Pr[J(R)=1,\ B(R)\lt\tau M]\le m^{-32}.
\end{aligned}\qquad (11)
```

For $`M=0`$ take the true test. Otherwise expose exactly the positions with $`l_v\gt M/D`$. Their number is at most $`rD`$ by (10). Let $`\mu`$ be the conditional mean of $`B(R)`$ at that exposure. This is increasing in the exposed bits. Its expectation is at least $`\rho^r M=4\tau M`$ by the event that all bits in each support are present, and $`0\le\mu\le M`$. Thus testing $`\mu\ge2\tau M`$ succeeds with probability at least $`2\tau`$. At every exposure each remaining bit changes $B$ by at most $`l_v`$, with squared bounds summing to at most $`rM^2/D`$. The [bounded differences estimate](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/density.md#two-background-bounds) gives lower deviation by $`\tau M`$ with probability at most $`\exp(-2\tau^2 D/r)\le m^{-32}`$. At scale at least $D$ the exposure is empty. These estimates are unconditional in the final experiment. They require no independence between $E$ and $R$.

## Split the residual by exact intersections

At a node at depth $i$, starting at zero, use (7) with

```math
u=s_i=D^{(r+1)^i}.
\qquad (12)
```

For each term of positive residual weight group it by $`I=S_e\cap A`$, which is nonempty. For every occurring $I$ **and every** $`H\subseteq I`$ form one child

```math
P_{I,H}(X)=\sum_{\substack{e:\ S_e\cap A=I\\[0pt] d_e\lt w_e}}
(w_e-d_e) f_e\big(H\cup (X\cap(S_e\setminus A))\big).
\qquad (13)
```

The child includes all constants created by this assignment. It ignores $A$, and its arity falls by at least one. The true scores satisfy

```math
P(X)=a+B(X)+\sum_I P_{I,X\cap I}(X),\qquad
H\subseteq H'\subseteq I\ \Longrightarrow\space
P_{I,H}(X)\le P_{I,H'}(X).
\qquad (14)
```

For example, the branch of $`p\lor z`$ at $`p=0`$ must still contain $z$. Factoring out $p$ would delete that contribution. Equation (14) sums once per group even if several cover points touch a term.

Repeat (13) down to constants. A node has at most $`\sum_{j=1}^r 2^j\binom{rs_i}{j}=O_r(s_i^r)`$ children. The product of earlier bounds gives at depth $i$ at most

```math
O_r\left(D^{r\sum_{a=0}^{i-1}(r+1)^a}\right)
=O_r\left(D^{(r+1)^i-1}\right)
\qquad (15)
```

nodes per slot, since $`i\le r`$. Let $Z$ be the union of the covers of **all** nodes for that slot. Constants need no cover. Multiplying (15) by $`rs_i`$ for $`i\lt r`$ gives

```math
|Z|\le K=O_r(D^{2(r+1)^{r-1}-1}).
\qquad (16)
```

Take a deterministic common upper bound $K\ge D$. For a fixed number of rows across $`O(m)`$ slots, simultaneously at all nodes,

```math
B(E)\le\tau M\le B(R)
\qquad (17)
```

except with probability $`o(1)`$. The upper error by (9) and (15) is $`O(1/D)`$ per depth after summing. The lower error by (11) is at most $`m^{-31}(\ln m)^{O_r(1)}`$ up to fixed factors. No union over subsets of $Z$ occurs. All assignment children were counted in (15).

## A monotone bound from a possibly decreasing table

Use the same $Z$ for the entire tree. At each node replace $`a+B`$ by $`a+\tau M`$ and keep the assignment rule. Thus for $`Y\subseteq Z`$ define

```math
T(Y)=a+\tau M+\sum_I T_{I,Y\cap I}(Y),\qquad
U(Y)=\max_{H\subseteq Y}T(H).
\qquad (18)
```

At constants $T$ is just the constant. Under (17), for **every** $`N\supseteq R`$ we have

```math
P(E)\le T(E\cap Z)\le U(E\cap Z),\qquad
U(N\cap Z)\le P(N).
\qquad (19)
```

For the upper bound use (14) at $E$ recursively. The assigned bits of $`E\cap Z`$ agree with those of $E$ in every group. For the lower bound prove by induction that $`T(H)\le P(N)`$ for every $`H\subseteq N\cap Z`$. At a node pay the first part by monotonicity of $B$ and (17). Each child contributes at most

```math
T_{I,H\cap I}(H)\le P_{I,H\cap I}(N)
\le P_{I,N\cap I}(N).
\qquad (20)
```

The first step uses the induction hypothesis on the **chosen** branch with the full $N$ still present. The second uses monotonicity in the assigned bits of the **true** child scores in (14). In particular we have not erased any background bits to enforce the smaller assignment. Sum (20) and take the maximum. The maximum in (18) is increasing since its set of choices grows. Neither the table nor this maximum is built in the positive supply.

## Why both precautions matter

* The raw table can decrease. Take $`r=3`$, $`q=D^4`$ and distinct bits $`p,z,y_1,\ldots,y_q`$. Use $`P=\epsilon p+\sum_{i=1}^q(y_i\lor(p\land z))`$ with $`0\lt\epsilon\lt\tau`$. For large lengths these positions fit. In the [greedy split](https://github.com/amcnamara/research-complexity/blob/832d2e807d0c0bb2495e82f0fe7d956a94c3f8b8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/split.md#a-split-at-any-prescribed-scale) put the singleton first. At the terminal request parameter the singleton saturates $p$ and no other vertex is used. Thus the root has zero portion and cover $`\{p\}`$. On the zero branch the $q$ singletons at scale $`s_1=q`$ can all be taken in the portion, reaching mass $q$ exactly. On the one branch there is the constant $`\epsilon`$ and a star of pairs $`y_i\lor z`$. At scale $q$ the star has zero portion with cover $z$ and the first endpoint. When both are absent the remaining $`q-1`$ singletons are covered completely at scale $`s_2=D^{16}`$. Consequently $`T(\varnothing)=\tau q\gt\epsilon=T(\{p\})`$. Choosing the full portion at equality is allowed by (7). This is a deterministic example of the tables prior to any sampling.
* All depths can matter for deletion. With $`P=\epsilon p+(p\lor z)`$, $`0\lt\epsilon\lt1`$, quota one, the same root rule covers just $p$. The zero branch covers $z$ at the next depth. Take $`E=\{z\}`$ and $`R=N=\varnothing`$. All portions vanish, so (17) holds, yet deleting $z$ loses the bit. A test confined to root labels would miss it. Ordering all of $Z$ puts $p$ ahead of $z$ and requires its presence for this replacement.
