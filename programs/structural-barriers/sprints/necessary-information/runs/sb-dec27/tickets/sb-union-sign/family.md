# Whole-family sums at the last row

**Candidate hand proof.** A family with four independent cosets, using exactly the one-or-two-position rule of [the preceding partition](../sb-finite-counts/six.md#include-the-neighboring-unions), has negative sum at **seven omissions**. The fixed three-coset families in that note themselves have nonnegative sums for every omission count. They contribute zero above six. Those triples alone do not partition all possible unions at larger counts. We give the distinction explicitly, then compute the sign for an arbitrary number of independent cosets.

The parent revision throughout is `df119fd2fc0e330fb09f51723a5083789e7e2e12`. The adjacent test is [equations (2) and (4)](../sb-finite-counts/omissions.md#the-coefficient-test) there. A violation at this stage concerns one sufficient Fourier comparison.

## Contributions and realizability

Let $X$ be a spanning prefix of $N-1$ rows with $K$ columns over $\mathbb F_2$. The remaining row is uniform. As in the parent, take the last-row comparison after coloop removal. Label each prefix position by the corresponding coordinate vector modulo the column image of $X$. Then

```math
h(S)=|S|-\mathrm{rank}(\text{labels in }S)
```

is the deficiency in the rank of the fixed rows outside $S$. Indeed it is the dimension of the words in the image supported on $S$. A unit word would give a zero label, excluded here. A nonempty support $W$ of a word of that image is fixed in the entire comparison.

Conversely a list of nonzero labels spanning a space of dimension $l$ gives a realizable prefix. Use a basis of the kernel of the matrix of labels as the columns of $X$, so $K=N-1-l$. A set $W$ with zero label sum then specifies a frequency. All our examples have $K\ge1$. Counts $N-d$ and $N-d+1$ are feasible if $d\le l+1$. A center of size $K$ can sample a row basis in this prefix and succeed. Every one of these fixed choices has positive probability. The other receivers' masks are still independent uniform subsets conditional on their sizes. There is no conditioning of those masks on particular omitted positions in the comparison.

Use the integer units of [the parent table](../sb-finite-counts/six.md#include-the-neighboring-unions), scaling both factors by two. For a fixed omission count $j$ put

```math
A_j(S)=2\mathbf1_{\{W\subseteq S,\ |S|=j,\ h(S)=1\}},
\qquad
B_j(V)=2\mathbf1_{\{|V|=j-1,\ h(V)=0\}}
+2\mathbf1_{\{|V|=j,\ h(V)=0\}}
+\mathbf1_{\{|V|=j,\ h(V)=1\}} .
```

These are the last-row terms. A deficiency of one is completed with probability one half when that row is received. At deficiency zero the last row can also be omitted. Write

```math
G_d(U)=\sum_{S\cup V=U}
\left(A_d(S)B_{d-1}(V)-A_{d-1}(S)B_d(V)\right). \qquad (1)
```

All choices use the same labeled positions. The sets $S,V$ may overlap. A sum of (1) is four times the corresponding unscaled cross difference.

## Which families are being compared

As in the parent, fix independent $x,e$, their plane $E$, and the specific plane positions below. Use $q$ distinct cosets linearly independent modulo $E$. The original families use $q=3$. Allowing $q$ to vary preserves the rule and disjointness, and tests the extension to unbounded omissions.

| Row | Labels on $W$ | Additional fixed plane positions |
|---|---|---|
| A | $x,x$ | $e,e,e$ |
| B | $x,x$ | $e,e,e+x$ |
| C | $x,e,e+x$ | $e,e$ |

Include every union made by adding **one or two positions from each of the chosen cosets**, using all positions available in that coset in the prefix. No other positions enter the union. Each family has a fixed set of represented cosets. At fixed $W$ in rows A and B the additional plane positions are the unique triple modulo $\langle x\rangle$ outside $W$ with equal projection. The majority label gives $e$. In row C the plane is fixed by $W$ and the two additional positions determine $e$. The two possible choices of $x$ in row C give the same colors. Thus membership still determines the family even with variable $q$. Unions of other shapes remain outside these families.

Every union here has label rank $q+2$. For $d\gt q+3$, both $A_d$ and $B_d$ vanish on all its subsets. In particular increasing $d$ while **fixing exactly three cosets** gives zero at $d\ge7$, even if the ambient prefix has much larger rank.

## One union in closed form

Let $p$ of the $q$ choices be pairs and $n=q-p$ be singletons. A pair has a label difference in $E$, possibly zero. Let $b$ count pairs with difference in $`\{x,x+e\}`$ and $c$ those with difference in $`\{e,x+e\}`$. Put $a=q+3-d$. If $a\lt0$ or $2a\gt n$ the contribution is zero. Otherwise

```math
G_d(U)=2^p\binom n{2a}\frac{\binom{2a}a}{a+1}
\begin{cases}
3(2-b) & \text{A},\\[0pt]
8-2p+c-b & \text{B},\\[0pt]
2-b & \text{C}.
\end{cases} \qquad (2)
```

Here is a derivation. Mark fixed omissions in $S$ by $u$ and in $V$ by $v$. When $h(V)=0$ the weight in the polynomial for $B$ is $2(1+v)$, where the extra $v$ counts omission of the last row. At $h(V)=1$ the weight is one. Count only configurations with $h(S)=1$ containing $W$, leaving the factor two for $A$ outside.

With at most one position on each side per outside coset, covering its chosen positions gives the symmetric polynomial

```math
P=(u+v+uv)^n(2uv)^p .
```

Allowing both positions of a specified pair in $V$, and at most one in $S$, replaces $2uv$ by $v^2(1+2u)$. Thus the multiplier is $v/(2u)+v$. The reverse change gives $u/(2v)+u$. The difference of the two positions acts as an extra plane label for the side using both, since the cosets are independent modulo the plane.

Factor out $u^3v^2P$ and put $t=d-3$. On a remaining multiplier $H$ take

```math
\mathcal L(H)=[u^t v^t]\,(PH)-[u^{t-1}v^{t+1}]\,(PH).
```

The contribution is twice this difference. Symmetry gives $\mathcal L(v)=0$, $\mathcal L(v/u)=-\mathcal L(1)$. In $P$ the first diagonal coefficient is $2^p\binom n{2a}\binom{2a}a$, since exactly $a$ singletons are exclusive to each side. The adjacent coefficient has ratio $a/(a+1)$ by replacing those numbers by $a+1,a-1$. When the first is infeasible both vanish. This gives the common factor in (2) as $\mathcal L(1)$.

### Rows A and C

In A, $S$ must contain exactly one of the three extra $e$ positions. Two would introduce a second relation in $S$, and zero would force a second relation in $V$. Thus $V$ has the other two, and cannot also take the first. In C the three positions of $W$ already span the plane with one relation in $S$. Thus $V$ must take the two extra $e$ positions and cannot also take the $e$ in $W$. In both cases $S$ has full plane rank, and $V$ has one dependence and the line of $e$. In addition to the basic choices in $P$, $V$ can use just one further independent plane direction. This is either one of the two available positions projecting to $x$ modulo $e$, or a double choice from one of the $b$ mixed pairs. For each plane choice in $S$ the multiplier is

```math
1+2v+b(v/(2u)+v).
```

Its difference is $(1-b/2)\mathcal L(1)$. There are three plane choices in A and one in C. This proves the two formulas.

### Row B

There are three possibilities for the extra plane positions taken by $S$, since two would give an additional dependence modulo $x$.

* Taking $e+x$ forces both copies of $e$ into $V$. The preceding multiplier changes $2v$ to $3v$ since the selected $e+x$ can also enter $V$. This still gives $(1-b/2)\mathcal L(1)$.
* Taking one $e$ forces the other and $e+x$ into $V$, an independent plane basis. This gives $2(1+v)$ before further choices. One further plane position from $S$ or a double in any outside pair creates one dependence. Thus the multiplier is $2(1+v)+3v+p(v/(2u)+v)$, giving $(2-p/2)\mathcal L(1)$ for **each** of two choices.
* Taking none forces all three into $V$, with a dependence and full plane rank. No other plane contribution to $V$ is possible. The plane part of $S$ has only the line of $x$, so it can take both positions of one pair among the $c$ whose difference is outside that line. The multiplier is $(v/u)(1+c(u/(2v)+u))$, giving $(-1+c/2)\mathcal L(1)$.

The sum, including the factor two, is exactly the middle formula in (2).

## Sum over actual positions

For a chosen coset $i$ let $l_i$ be its population. Let $u_i$ count positions of one color modulo $\langle e\rangle$, and $v_i$ of one color modulo $\langle x\rangle$. Define

```math
\beta_i=\frac{2u_i(l_i-u_i)}{l_i^2},\qquad
\gamma_i=\frac{2v_i(l_i-v_i)}{l_i^2},\qquad
\pi_i=1-1/l_i .
```

Choose $2a$ marked singleton slots $J$ to implement the factor $\binom n{2a}$. For unmarked slots, give each singleton weight one and each unordered pair weight two, realizing $2^p$. Thus the total weight in a free slot is $l_i+2\binom{l_i}2=l_i^2$. Under that law the probabilities of contributing to $b,c,p$ are precisely $\beta_i,\gamma_i,\pi_i$ respectively. In particular repeated labels still contribute distinct choices. A marked slot has weight $l_i$.

The whole family sum is zero for $a\lt0$ or $2a\gt q$. Otherwise, putting $I$ equal to the slots outside $J$, it is

```math
\frac{\binom{2a}a}{a+1}
\sum_{|J|=2a}\left(\prod_{i\in J}l_i\right)\left(\prod_{i\in I}l_i^2\right)
\begin{cases}
3(2-\sum_{i\in I}\beta_i) & \text{A},\\[0pt]
8-\sum_{i\in I}(2\pi_i+\beta_i-\gamma_i) & \text{B},\\[0pt]
2-\sum_{i\in I}\beta_i & \text{C}.
\end{cases} \qquad (3)
```

The number of free slots is $q-2a=d-3-a\le d-3$. Each $\beta_i\le1/2$, and $2\pi_i+\beta_i-\gamma_i\le5/2$. For at most three free slots every sign is nonnegative. This includes the literal triple families for **all** $d$ and the variable-size families for $d\le6$.

## Negative families

**Seven omissions.** Use row B with $q=4$ and independent coset representatives $z_1,\ldots,z_4$ modulo the plane. In the first three cosets take two positions each of labels $z_i,z_i+x$. In the fourth take three of the first and two of the second. The list has 22 positions and label rank six, giving $N=23,K=16$. For $d=7$ we have $a=0$. The four costs $2\pi_i+\beta_i-\gamma_i$ are $2,2,2,52/25$. The sum over all $10^3\cdot15=15000$ unions is

```math
4^6\,5^2(8-6-52/25)=-8192.
```

Hence seven is the first negative omission count for this extension. The preceding claim of minimality is only for these plane patterns and independent cosets.

**A two-position control and reversal.** Use row A and exactly one position each of labels $z_i,z_i+x$ per coset. At $d=q+3$ the sum over $3^q$ unions is $3\cdot4^q(2-q/2)$. At $q=3,4,5,6$ this gives $96,0,-1536,-12288$. The $q=5$ example has $N=16,K=8$. Even allowing all nonempty subsets in each represented coset makes no change to these examples, since each contains just two positions.

[family.py](family.py) evaluates (2) and (3) and checks them against the [parent subset program](../sb-finite-counts/omit.py). It tests 1635 individual table entries for $1\le q\le4$ and $3\le d\le q+3$. For the displayed examples it counts choices by position, grouping identical differences only after forming the choices, and sums the parent values. The checks include three additional examples away from $d=q+3$. These calculations check the proof and do not establish a negative probability difference.
