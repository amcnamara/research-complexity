# A common direction vector can require a hard monotone separator

**Negative answer to the polynomial question.** We give a reduction in both directions, with linear additive cost in the witness lengths. The pivotal set can be connected by single-bit changes. The reduction forces **one specified output** of every valid vector on a fixed raw restriction, even permitting unrestricted shared DAG redesign.

Use the [sprint model](../../../../SPRINT.md), extended to count all outputs of a direction vector jointly. Words are sets of coordinates. For a positive continuation $`H(x,z)`$ write $`W=\{x:H(x,0)=0,\ H(x,1)=1\}`$. A positive vector $T$ has zero set $`Z(x)=\{i:T_i(x)=0\}`$ and must satisfy

```math
x\in W\quad\Longrightarrow\quad x\cap Z(x)\in W,\quad x\cup Z(x)\in W .
\qquad (1)
```

The set map $Z$ reverses inclusion on the whole cube. Let $`Q(H)`$ be the minimum joint binary size, infinite if there is no such vector. The [earlier incidence condition (19)](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/directions.md#existence-of-a-common-vector) is equivalent to finiteness. In particular, given (1), choose $`\tau(x)`$ minimal below the intersection and $`\sigma(x)`$ maximal above the union, both in $W$. For $`x\subseteq y`$ in $W$,

```math
\tau(y)\subseteq Z(y)\subseteq Z(x)\subseteq\sigma(x).
```

This proves the direction of that equivalence needed for our examples.

## The two costs

Use data $u$ of length $m$ and two separate witness arrays $P,N$ of $`\ell_+,\ell_-`$ pairs of bits respectively, both lengths positive. Let $`s=\ell_++\ell_-`$. A pair has one position for each bit value. For either array $B$ let $`C_B`$ require every pair nonempty, and $`D_B`$ detect some double occupancy. A code is **exact** when every pair has one bit present.

Let $`V(u,P),F(u,N)`$ be positive circuits of total binary count at most $v$. Define

```math
Y=\{u:\exists P\ \text{exact},\ V(u,P)=1\},
\qquad
X=\{u:\exists N\ \text{exact},\ F(u,N)=0\}.
```

The second circuit detects failure of a negative witness. Thus $Y$ is upward closed and $X$ downward closed. Write $M$ for the minimum positive size of a separator $J$ accepting $Y$ and rejecting $X$. No output is prescribed elsewhere. If they meet put $`M=\infty`$. If disjoint a separator always exists by taking the upward set $Y$.

**Theorem.** There is an explicit positive $H$ with the following bounds.

```math
n=m+2s+9,\qquad h\le v+4s+93,\qquad
M\le Q(H)\le M+2s+28 .
\qquad (2)
```

In particular, finiteness holds exactly for disjoint pairs. Only the separator on the left receives a partial specification. The circuit $H$ is a total positive DAG. All raw assignments enter the definition of $W$.

## Nine extra bits

Use tags $`j,a,b,c,i,p,r,w,t`$. Only $i$ is shared by the two graphs. A two-letter string denotes an undirected edge.

| Graph | Tags | Edges |
|---|---|---|
| Left | $`j,a,b,c,i`$ | $`ji,ja,ab,bc,ca`$ |
| Right | $`p,i,r,w,t`$ | $`pi,ir,rw,wt,tr`$ |

On either graph a tag set is allowed if it is a subset of an edge. This includes the empty set. Let $`E_L,E_R`$ detect a disallowed set on the respective graph. These are positive. Define

```math
\begin{aligned}
B&= C_P\land (D_P\lor V)\land (D_P\lor j\lor a\lor b\lor c)
       \land (p\lor i\lor r\lor w\lor t),\\[0pt]
A&= D_N\lor(C_N\land F)\lor E_L\lor(C_N\land E_R),\\[0pt]
H(x,z)&=A\lor (B\land z).
\end{aligned}
\qquad (3)
```

Hence $`W=\{B=1,A=0\}`$. The tests $A,B$ themselves need not be ordered. The actual cofactors are $`A,A\lor B`$.

The four array tests cost $`4s-4`$ gates together. A disallowed set contains a nonedge or a triple, so each graph costs at most $`5+2\cdot10+14=39`$. Charge 12 further gates for $B$, five for $A$ and two for the output. This gives the bound on $h$ in (2).

## Why every vector gives the separator

We use one elementary forcing rule on the tags. Suppose that, with all other bits fixed, three singleton rows $a,b,c$ and the three two-tag columns $ab,bc,ca$ are pivotal. Suppose each of those rows and columns must retain at least one of its displayed tags in its intersection with $Z$, and every singleton can have at most one further tag of its graph in its union with $Z$.

Each column retains at least one endpoint, so by order reversal the opposite singleton must include that endpoint in its zero set. Each singleton has room to include at most one neighbor. The three distinct edges consume all three available choices. Thus at each singleton its zero set excludes every outside neighbor. This argument applies to either triangle and permits arbitrary choices of the other outputs.

Evaluate $T_i$ at the projection

```math
\pi(u)=(u,\ P=\mathbf1,\ N=\mathbf0,\ \text{tags }jp).
\qquad (4)
```

This is a pivot for every raw $u$. Only constants have been substituted.

**On $Y$.** Fix any exact accepting $P$ and leave $N$ empty. Hold tag $p$ on and the other right tags off, including $i$. On the left the singletons $`a,b,c,j`$ and the columns $`ab,bc,ca,ja`$ are pivots. In an intersection no double in $P$ can be created, so the left nonempty requirement applies. Every union must pass the left graph test. The forcing rule excludes $j$ from $Z$ at singleton $a$. Hence the column $ja$ must retain $a$. At singleton $j$ the zero set then contains $a$. Its union cannot also contain $i$. Thus $`T_i=1`$ there. Increasing $P$ to all ones gives $`T_i(\pi(u))=1`$.

**On $X$.** Fix any exact $N$ with $`F=0`$ and leave $P$ full. Hold tag $j$ on and $a,b,c$ off. The right singletons $`r,w,t,i,p`$ and columns $`rw,wt,tr,ir,pi`$ are pivots. Every intersection retains a right tag. The union keeps $N$ covered, so the right graph test applies. At singleton $r$ the rule excludes $i$ from $Z$. The column $ir$ must therefore retain $r$. Singleton $i$ has $r$ in its zero set, so cannot include $p$. It follows that the column $pi$ must retain $i$. Lowering $N$ to empty and removing tag $i$ gives $`T_i(\pi(u))=0`$.

This proves the lower bound for every vector separately. Restricting a single output costs at most the joint size. No inference from a count of choices or from an assumed optimizer is needed.

## Joint construction for any separator

Use a positive separator $J$ of size $M$. Give each data position the output $D_P$, every position in $P$ the output zero, and every position in $N$ the output one. The remaining **positive outputs** are

```math
\begin{aligned}
T_j&= D_P\lor a\lor b\lor c, & T_p&= C_N\land(i\lor r\lor w\lor t),\\[0pt]
T_a&= D_P\lor b\lor i,        & T_r&= C_N\land(p\lor w),\\[0pt]
T_b&= D_P\lor j\lor c\lor i, & T_w&= C_N\land(p\lor i\lor t),\\[0pt]
T_c&= D_P\lor j\lor a\lor i, & T_t&= C_N\land(p\lor i\lor r),\\[0pt]
T_i&= a\lor b\lor c\lor r\lor w\lor t\lor(p\land J).
\end{aligned}
\qquad (5)
```

Compute $`D_P,C_N`$ once for $`2s-2`$ gates. The four left outputs cost at most 11 more, the four right outputs 12 and the shared one seven. Inputs, constants and fan-out are free. This proves the upper price in (2) if the vector works.

**Verification on an arbitrary pivot.** It suffices to check $B$ at the intersection and $A$ at the union by positivity. The intersection keeps all of $P$. When $`D_P=0`$ it also keeps all present data bits. Thus the positive witness requirements survive. The union keeps $N$ unchanged. When $`C_N=1`$ the negative witness shows $`J=0`$, hence $`D_P=1`$ since exact $P$ would force $`J=1`$. The union then adds no data, so the negative witness requirements survive.

It remains to check the two tag requirements at each end. All conditions below refer to the original pivot.

* When $`D_P=0`$, we have $`J=1`$. On the left rows $`j,a,b,c`$ the left zero tags are respectively $`ja,ab,bc,ca`$. In the first row $i$ is excluded because some right tag outside $i$ is present. On columns $`ja,ab,bc,ca,ji`$ the left zero tags other than $i$ are respectively $`a,b,c,a,j`$. Only $ji$ may additionally have $i$ in its zero set. This gives a nonempty intersection away from $i$ and an allowed union.
* When $`D_P=1`$, the left intersection has no tag requirement. The union can add only $i$ on the left, and only if $`a,b,c`$ are absent. This preserves the left test.
* When $`C_N=1`$, we have $`J=0`$. On the right rows $`p,i,r,w,t`$ the right zero tags are respectively $`pi,ir,rw,wt,tr`$, except that at $p$ the bit $i$ can be suppressed by $`a,b,c`$. On columns $`pi,ir,rw,wt,tr`$ the right zero tags are respectively $`i,r,w,t,r`$. When $i$ is present the left test already excludes $`a,b,c`$. The right intersection is nonempty and the union is allowed.
* When $`C_N=0`$, the right union has no tag requirement. The intersection retains every present right tag other than $i$. If only $i$ is present on the right then $`a,b,c`$ are absent on the left, so (5) retains $i$ too.

This proves (1) on every pivot. In particular, the witness condition in the question holds whenever the input pair is separable.

## Connectivity and the single-output question

From any pivot fill $P$ with ones and empty $N$, one bit at a time. Filling preserves $B$ and does not affect $A$. Emptying preserves the failure of $A$ and does not affect $B$. After those moves the data are free, the left tag set is allowed and the right tag set is nonempty. Add $p$, delete all other tags, then add $j$. This stays pivotal, since $p$ is outside the left graph. Thus all pivots connect to (4), and the entire data cube in (4) is pivotal.

For any positive guard $G$ giving a total increasing output $`H(x,\neg G(x))`$, on comparable pivots $G$ is constant since both $G$ and its opposite there are increasing. Connectivity gives **one constant replacement** for that guard on all pivots. Consequently the original decision has positive size at most $h$ regardless of (2). The obstruction concerns the common vector across restrictions and guards. It leaves the unrestricted one-NOT comparison open.

Even the whole-cube condition for the earlier replies can be easy here. In the [earlier formula (1)](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/pivots.md#one-output-and-one-wire), use constant preferences for one on $P$ and all right tags including $i$, and zero elsewhere. At any pivot all missing bits of $P$ may be inserted and every present bit of $N$ may be deleted. The simultaneous image therefore has $P$ full and $N$ empty. Every present right tag remains, so the right side is nonempty. On the left we may delete tags and add only $i$, and only if its individual insertion was legal, preserving the left graph test. Thus the image stays pivotal. By the earlier whole-cube criterion this costs at most $`nh`$ positive gates for the replies. The lower bound in (2) requires the intersection and union tests, equivalently success on every face.
