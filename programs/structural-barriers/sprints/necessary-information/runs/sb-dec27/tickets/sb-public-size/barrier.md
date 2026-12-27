# A circuit barrier for comparing the best message

**Scope.** This tests the specific [pair construction](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md) and the comparison of **all** view tests in [its transfer inequality (4)](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md). The comparison has a stronger consequence than agreement for every fixed message. Even its final polynomial error bound would force a large multiparty communication lower bound on the coloring. A polynomial circuit for the supplier alphabet together with this estimate would give a language in $`\mathrm{P}/\mathrm{poly}`$ outside nonuniform $`\mathrm{ACC}^0`$. No such coloring is assumed to exist here. The argument places no corresponding requirement on other constructions or on a proof limited to the actual table lists.

## What a view can test

Use large powers of two $N$, weight $w=N$, $`k=N^2`$ slots, $`J=[N]^2`$, blocks in $`F=\mathbb F_2^{10N}`$ and a balanced Boolean coloring $`c:F^k\to\{0,1\}`$. Write $`E(S)`$ for the ordered pairs of distinct elements of $S$. The supplier has a set $S$ of size $`N/4096`$ and a binary linear map $R$ from $`[k]\times J`$ bit arrays to $`F^J`$ with

```math
D_j=(R(e_{v,j})_j)_{v\in[k]},\qquad c(D_j)=[j\in E(S)].
```

Here $`e_{v,j}`$ denotes a unit vector. For slot $u$ and observer set $G$, the view is $`W=R|_{H_{u,G}}`$ with

```math
H_{u,G}=\left\{z:\sum_{l\notin E(G)}z_{u,l}=0\right\}.
```

Fix $S$ and one $`j\in E(S)`$. In the real law $R$ is uniform among compatible maps. In the reference law every diagonal has color zero, again with the uniform law. Thus $`x=D_j`$ is uniform conditional on color one and zero respectively. For **every** $G$ the view at slot $u$ supplies $`x_{-u}`$, because $`e_{v,j}\in H_{u,G}`$ whenever $`v\ne u`$. This works with the original random $G$ meeting $S$ at a singleton.

Take Boolean functions $`b_{u,m}`$ of the tuple omitting slot $u$, with $m$ in a menu of at most $`2^p`$ messages, and define

```math
B(x)=\max_m\frac1k\sum_{u=1}^k b_{u,m}(x_{-u}),\qquad
\Delta(B)=\mathbb E[B\mid c=1]-\mathbb E[B\mid c=0].
```

Using exactly these functions on the view ignores the rest of $W$ and the choice of $G$. Consequently even the **one-sided** final transfer with error $`\delta`$ requires

```math
\Delta(B)\le\delta
\qquad (1)
```

for all such menus. No passage through empirical samples is needed for this necessary condition. The pinned proof used $`p\le N`$ and $`\delta=N^2 2^{-2N}+N^{-1/4}+\exp(N\ln2-2N^{3/2})`$. Its chain application only needs $`p\le N/2^{16}`$. The obstruction below applies at that smaller cap too.

## Lifting a union of cylinder intersections

Partition the slots into $t$ groups of sizes differing by at most one, $`2\le t\le k`$, and put $`b=\lfloor k/t\rfloor`$. A cylinder in group $i$ has a membership test ignoring that whole group. Suppose $A$ is any union of $L$ intersections, one cylinder per group per intersection. If $`L+1\le2^p`$, there is a menu attaining

```math
B(x)=\frac{b(t-1)}k+\frac bk [x\in A].
\qquad (2)
```

Use one message per intersection. In group $i$, choose $b$ slots to run the test for its cylinder. They can do this since each has access to all the other groups. Remaining slots vote zero. A message gains $bt$ votes exactly when all its tests pass, and at most $`b(t-1)`$ otherwise. Add one input-independent message with exactly $`b(t-1)`$ votes. This proves (2) pointwise, including on rejected inputs. [Menus.lean](Menus.lean) checks local access and the maximum calculation.

In the number-on-forehead model with these $t$ groups, each party sees all groups except its own. A deterministic blackboard protocol using $d$ bits, including the output if it has to be written, has an accepting set of the indicated form with $`L\le2^d`$. Indeed for one accepting transcript each party can test the consistency of all its own bits using the proposed prefixes. All tests pass exactly on that transcript's cell. See also [Lee and Shraibman, v2, Definition 1 and Fact 2](https://arxiv.org/pdf/0712.4279v2#page=7).

For a randomized protocol with error $`\eta\lt1/2`$ under the uniform input law, fix the coins at at most that mean error. Balance gives $`\Pr[A\mid c=1]-\Pr[A\mid c=0]\ge1-2\eta`$. Combining (1) and (2) yields

```math
2^d+1\le 2^p\quad\Longrightarrow\quad
\delta\ge \frac{\lfloor k/t\rfloor}{k}(1-2\eta).
\qquad (3)
```

This proof also applies directly to a small nondeterministic cover of the positive class. The additive baseline in (2) prevents incorrect transcripts that nearly pass from affecting the result.

For example take $`t=\lfloor N^{1/5}\rfloor`$, $`p=N/2^{16}`$ and $`\eta=1/3`$. The right side is at least $`1/(6t)`$ and exceeds the pinned error eventually. Thus a coloring passing the comparison requires $`\Omega(N)`$ bits of randomized multiparty communication even at this growing party count. This conclusion uses only the final estimate, without its much smaller per-column error.

## Circuit consequence

Assume that (1) holds for this budget and error along the family. Consider a depth-two circuit on the $`n=10N^3`$ coloring input bits, with a symmetric output of fan-in $L$ over conjunctions of at most $r$ literals. Choose $`t\gt r`$. Each conjunction misses a group and can be assigned to one such party publicly. Each party writes the count of its true assigned conjunctions. From the total, the symmetric output is known. The cost including the output is at most

```math
d=t\lceil\log_2(L+1)\rceil+1.
\qquad (4)
```

This is the standard simultaneous-message simulation, as discussed in [the introduction of Simultaneous Multiparty Communication Complexity of Composed Functions](https://arxiv.org/pdf/1710.01969#page=2). With $`t=\lfloor N^{1/5}\rfloor`$, it contradicts (3) for $`r=\log^{O(1)} n`$ and $`L=2^{\log^{O(1)} n}`$. By [Beigel and Tarui, On ACC, Theorem 1.1 and the depth-two characterization on p. 3](https://www.cs.umd.edu/~gasarch/TOPICS/ryan/acc.pdf#page=3), this excludes nonuniform polynomial-size $`\mathrm{ACC}^0`$ for the coloring.

In the natural bit encoding of the pinned task, a polynomial-size supplier alphabet test gives a polynomial-size circuit for $c$. Fix $S$ with $`j\in E(S)`$, hardwire compatible values for all other diagonals and set all off-diagonal blocks to zero. Leave the $j$ diagonal as input. The supplier membership output is exactly $`c(x)`$. Its size is polynomial also in $n$. On all other input lengths use the constant zero function. Therefore meeting both requirements would exhibit a language in $`\mathrm{P}/\mathrm{poly}`$ outside nonuniform $`\mathrm{ACC}^0`$. This consequence depends on retaining (1) with the stated error. The required coloring remains unproved. A merely constant transfer error need not contradict (3) at growing $t$.

## Nonlinear colors and two messages

Write the Boolean color in multilinear form over the binary field. Suppose each monomial touches at most $`d\lt k`$ distinct slots, regardless of its number of bits within those slots. Assume $`d\ge1`$. With $`t=d+1`$ groups as above, assign each term to one group it misses. Taking parities within the assigned lists gives

```math
c(x)=h_1(x)\oplus\cdots\oplus h_t(x),
```

where each $`h_i`$ ignores group $i$. Every odd pattern of these bits defines a cylinder intersection. Thus (2) gives a gap $`b/k`$ with $`2^{t-1}+1`$ messages. For bounded $d$, even a transfer estimate tending to zero arbitrarily slowly fails.

In fact two messages suffice for a quantitative gap regardless of $d$. Set $`a=\lfloor t/2\rfloor`$. Draw a mask $`s\in\{0,1\}^t`$ uniformly with parity $`a\bmod2`$, and consider the following two messages for this fixed mask.

* For the first, $b$ slots per group vote $`h_i(x)\oplus s_i`$ in group $i$. Unused slots vote zero.
* The second has exactly $ab$ constant votes.

For fixed $x$ let $r$ count the ones after masking. The best score is $`(b/k)\max(r,a)`$. Over the masks the pattern is uniform of parity $`c(x)\oplus(a\bmod2)`$. Hence the average gap and a lower bound on the best fixed-mask gap are

```math
\begin{aligned}
\mathbb E_s\Delta(B_s)
 &=\frac b{k\,2^{t-1}}\sum_{r=0}^t
 (-1)^{r+a+1}\binom tr\max(r,a)\\[0pt]
 &=\frac b{k\,2^{t-1}}\binom{t-2}{a-1}
 \ \ge\ \frac b{2k(t-1)}.
\end{aligned}
\qquad (5)
```

Indeed the constant $a$ contributes zero. Write $`(r-a)_+`$ as the sum of $`[r\ge l]`$ for $`a+1\le l\le t`$. Pascal's identity gives $`\sum_{r=l}^t(-1)^r\binom tr=(-1)^l\binom{t-1}{l-1}`$. Apply it again to the sum over $l$ to obtain the second line. The displayed binomial is central, hence at least the mean of the $`t-1`$ coefficients. Some single deterministic mask attains at least (5). In particular the original per-column target $`2^{-2N}`$ fails for every such coloring, even at $`d=k-1`$. For growing $d$ this alone need not defeat the looser final error.

**Control.** For two equal groups take the XOR of a nonlinear Boolean function on each group, each including one independent linear bit from **every** slot in its group that occurs nowhere else. One can use the product of two additional bits for the nonlinear term in each group. Every omitted-slot marginal is then identical under both colors, so every fixed-message mean agrees. The two groups can test the opposite group's function. Complement one vote type to make the votes agree exactly on color one. Offer the vote pattern and its complement as the two messages. The optimum is one on color one and $1/2$ on color zero. This gives gap $1/2$ strictly from optimizing the message.

These tests can score the full map via the omitted diagonal coordinates. They have no obligation to arise from short reports on independent tables. A violation of (1) removes the all-tests comparison as a proof for that coloring. The communication cost of the pair task needs a separate argument.
