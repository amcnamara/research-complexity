# A hidden cut in a clock with two uses per bit

Use the [forced endpoint conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. A mutual edge $x\to y$ satisfies $y=S(x)$ and $x=P(y)$. We require the all-zero source, its specified predecessor and exactly one endpoint besides the source. The first bit of that other endpoint is the answer.

Here is a family with binary tables and **at most two occurrences of each name across both proposals together**. All arities and truth tables are public. Each instance has one directed path and isolates. Two versions of an instance can differ just in the input pair for one XOR. This deletes a suffix of the path, changing the answer. We will choose the names against arbitrary adaptive probes.

## Layout

Fix an integer $k\ge1$ and put

```math
B=2^k,\quad n=256B^4,\quad L=2k+1,\quad
r_i=2i(L+1-i)\ (0\le i\le L+1),\qquad
C=\sum_{i=1}^L r_i=\frac{L(L+1)(L+2)}{3}.
```

The clock has $C$ coordinates $`c_{i,h}`$, with $1\le i\le L$ and $`1\le h\le r_i`$. The first physical bit is $`c_{k+2,1}`$. Then place the other clock bits in lexicographic order and $n$ triples $`(X_a,s_a,t_a)`$ in index order. Use one-based names. Fill with constant-zero positions up to name $8n-1$, then allocate a separate pool of constant-zero positions with names $`8n,\ldots,16n-1`$. These are zeros in **both** maps. The vertex length is

```math
m=16n-1.
```

Indeed $k+1\le B$ gives $`C\le(4B)^3\lt n`$. At any greater width append constant-zero positions after the pool. Every name is in range. Give each of the $2m$ outputs two arity bits, two $`\ell=\lceil\log_2(m+1)\rceil`$-bit name slots and four truth bits. Use sorted essential names, lexicographic tables and zero fill. Thus $`N=2m(6+2\ell)`$ bits at public width. A self-delimiting width adds $O(\log m)$ bits.

## Clock with spare occurrences

Set all successor outputs of level one to one and all predecessor outputs of level $L$ to zero. For each $1\le i\lt L$, let $`p=\min(r_i,r_{i+1})`$. Write $A$ for level $i$ and $D$ for level $i+1$. Use the following rows, with $h+1$ interpreted cyclically on $1,\ldots,p$.

```math
S_{D_h}=A_h,\qquad P_{A_h}=D_{h+1}
\qquad (1\le h\le p).
```

If one side has $e$ extra coordinates, its $j$-th extra output on this link copies coordinate $p-e+j$ of the smaller side for $1\le j\le e$. This is a successor row if $D$ is larger and a predecessor row if $A$ is larger.

**Count before the prefix tests.** Each level sends exactly $`r_{i-1}+r_{i+1}=2r_i-4`$ reads to its neighbours, using zero widths beyond the ends. At a maximum, each copy sends at most one read in each direction. Otherwise write $a$ for the smaller adjacent width and $b$ for the larger one, so $`a\lt r_i\lt b`$. Toward the smaller level only the first $a$ coordinates are read, once each. Toward the larger level all are read once and only the last $`b-r_i=r_i-a-4`$ are read a second time. These last coordinates exist and are disjoint from the first $a$. Consequently every level has exactly four spare occurrences and no coordinate has used more than two. In particular all extra-copy formulas are defined.

For $2\le i\lt L$ change just the first successor row of its link to

```math
S_{D_1}=A_1\land c_{i-1,h}
```

using one spare occurrence at level $i-1$. Below, a request for a clock value takes one of the remaining occurrences at its level. In both allocations use the least available copy index with capacity left, taking prefix requests first and then data requests in row-step order and successor before predecessor. These allocations are public and independent of the hidden positions.

**All clock equations.** In a mutual pair $(x,y)$ consider the $A$ bits of $x$ and the $D$ bits of $y$. The cyclic equations force equality all the way round, since even the changed equality gives a weak inequality in the same cyclic direction. Equivalently the copy equations other than the changed one form a chain through all $2p$ positions. The extra positions copy a member of that chain. The common value can be one exactly when the previous level of the tail is one, or when this is the first link. The last tail level is zero and the first head level is one. Thus the only clock pairs are consecutive prefixes of lengths $u,u+1$ for $0\le u\lt L$, and every such pair satisfies the equations. The clock predecessor at zero is zero.

## Signals whose names can be hidden

Declare $k$ layers of live triples. Layer $d$ has indices $j=0,\ldots,k-d$ for $1\le d\le k$. Assign distinct data positions $`a(d,j)\in\{1,\ldots,n\}`$ to the $`H=k(k+1)/2`$ entries. Write $`Z_{d,j}=X_{a(d,j)}`$ and associate to it threshold $`\tau(d,j)=1+d+2j`$. For layer zero, $`Z_{0,j}`$ denotes a clock read at level $1+2j$ for $0\le j\le k$. There are at most two such requests per level, within the remaining budget.

For each live position use

```math
S_{Z_{d,j}}=Z_{d-1,j}\oplus X_b,\qquad
P_{Z_{d,j}}=Z_{d-1,j+1}\oplus X_{b'}.
```

Each extra index $b,b'$ is a fresh **inactive** data position, reserved as a spare. Spares are all distinct. In an inactive position each of the two data outputs is a **pool XOR**, meaning the XOR of two different pool positions. All pool names used anywhere are distinct, even between outputs. This convention also applies to the guards below. There are at most $3n$ pool XORs and $8n$ positions available. The data and guard requirements together reserve at most $3H+2\lt n$ triple indices.

On a mutual pair, zero positions vanish at both ends. All inactive data do too. Induct from layer zero on the clock pair $u,u+1$. A live row with threshold $v$ reads thresholds $v-1$ on the tail in the successor equation and $v+1$ on the head in the predecessor equation. Its forced values are therefore

```math
y_{Z_{d,j}}=[u\ge v-1]=[u+1\ge v],\qquad
x_{Z_{d,j}}=[u+1\ge v+1]=[u\ge v].
```

Conversely these values satisfy both equations. Neither proposal reads a value computed by another row in the same evaluation.

## A guard that deletes the suffix

For every index $a$ use the [directed guard](../bit-occurrence/proof.md#directed-guards) from `35be748c1f539418f2a954ecfce889e1b1f267cc`, with forbidden predicate $`F_a`$.

```math
S_{s_a}=F_a,\qquad S_{t_a}=s_a,\qquad
P_{s_a}=s_a\land\neg t_a,\qquad P_{t_a}=0.
```

In the **long** version all predicates are pool XORs. In the **short** version replace one predicate, at any index $g$, by

```math
F_g=Z_{k,0}\oplus X_b
```

using a further fresh inactive spare $b$ different from $g$. The guard has its own two coordinates even if its index is used for data. All other records can stay identical, dropping the two old pool names from use at that guard.

Substitution forces $`x_{s_a}=F_a(x)\land\neg x_{s_a}`$. This is possible exactly for $`F_a(x)=0`$, with both guard coordinates zero on both words. Hence the short version permits precisely $u\lt k+1$ since $`\tau(k,0)=k+1`$.

For every permitted time the words just computed agree across successive links. Write $w(u)$ for the clock prefix of length $u$, corresponding threshold bits in all live positions, and zero elsewhere. The entire edge set is

```math
w(u)\longrightarrow w(u+1),\qquad 0\le u\lt T,\qquad T=\begin{cases}2k+1 & \text{long},\\[0pt] k+1 & \text{short}.\end{cases}
```

There are no further edges, including at inconsistent copies. The first word is zero, its predecessor proposal is zero, and the first edge exists with a nonzero head. Every vertex outside the path is isolated. The other endpoint has first bit **one** in the long version and **zero** in the short version. This argument works for every legal allocation of names, with arbitrary extra zero padding.

## Total use count

* Each clock copy has at most two uses even after its prefix and data requests. In the clock outputs there are $`2C-4L+(L-2)=2C-3L-2`$ names, since each end level has width $2L$.
* Each live data coordinate is used by at most one successor and one predecessor in the next layer. The last signal has no such uses and is read at most once by a guard. Each inactive data coordinate and pool name is read at most once. All other zero positions are unread.
* The pair $`s_a,t_a`$ has two and one reads respectively. The four data names and five guard names per triple give a grand total of $`2C-3L-2+9n`$. This counts named positions, with no discount for functionally ignored inputs. In fact every named argument is essential on the full cube.

All changing records have the same two-input XOR table in every instance. The same public clock, copy equations and guard logic apply on every query, even when the supplied bits cannot occur on any edge. Only raw input pairs of XORs can leak a placement. The adaptive argument must still control all such tests.
