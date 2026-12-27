# Sharing restricted outputs by their linear span

**Candidate for context.** On a supplied circuit, one can replace complete assignment tables by bases of Boolean restrictions. One can also choose extra restrictions to merge paths. The cost depends on ranks **during** interpolation. An explicit shared gate below has $`2\cdot3^n-1`$ different requested outputs, yet a polynomial circuit suffices to recover the root this way. Even the best single variable order for the root has exponential prefix rank.

## Two table costs

Use the binary arithmetic DAG, syntactic scopes $V_v$, product overlaps $O_v$ and incoming sets $D_v$ of [BASELINE.md](../../../../../../BASELINE.md) at `e6cdacf44cc920e48bc3516375ea41f61ba6613d`. Arithmetic is over $`\mathbb F_2`$. Only binary additions and multiplications cost gates. Reuse, inputs and constants are free. Write $F_v$ for the Boolean function at gate $v$. The goal is a circuit for its root's unique multilinear representative, with syntactically disjoint inputs at every product. All equalities of functions here are exact on the whole Boolean cube.

Let $A_v$ be the union of the sets in $D_v$, and put $B_v=A_v\cup O_v$. Along each root path, a variable lost from the scope can never reappear. Thus $A_v$ is the union of strict ancestor overlaps intersected with $V_v$. The three counts at $v$ are

```math
 |D_v|,\qquad W_v=\sum_{S\in D_v}2^{|S|},\qquad M_v=2^{|A_v|}.
```

Distinct paths may give the same set. We have $`W_v\le 3^{|A_v|}`$ by the three possibilities absent, fixed zero, fixed one. The baseline additionally pays for fresh overlaps, using an upper bound of $`4\sum_v\sum_{S\in D_v}2^{|S\cup O_v|}`$.

For the union alternative, compute a table at $v$ on all assignments to $B_v$. Each incoming wire from a user $p$ needs the smaller set $C=B_p\cap V_v\subseteq A_v$. Let $E_v$ collect these distinct requests, with just the empty set at the root. An upper bound is

```math
 \sum_{v\ \mathrm{internal}}2^{|B_v|}
 +3\sum_v\sum_{C\in E_v}\big(2^{|B_v|}-2^{|C|}\big).
```

Indeed interpolate from $B_v$ down to each $C$ in any order. Pairing rows for a bit $x$ costs three operations via $p_0+x(p_0+p_1)$, and each pairing reduces the row count by one. Each internal table entry then uses one operation on projected child entries. The product scopes are disjoint since $B_v$ covers $O_v$. Multiple users requesting the same table reuse it. This accounts even for projections at leaves, which can instead be supplied free. Filling a union and then using it as if it were already the requested partial restriction would miss the interpolation.

Neither count dominates. For $`H=\sum_{i=1}^n x_i y_i`$ shared in $`\sum_i x_i H`$, the contexts at $H$ are exactly the incomparable singletons in $`X=\{x_1,\ldots,x_n\}`$. Hence $W_H=2n$ and $M_H=2^n$. The entire baseline costs $O(n^2)$ since every descendant has at most $n+1$ contexts of size at most one. The single-branch example below realizes all subsets and gives the reverse exponential gap.

## A bound for a chosen schedule

A state $(v,S)$ with $S\subseteq V_v$ refers to **all** assignments to $S$. Start at the root with nothing fixed. For each reached state choose one rule. Use a single copy of each state, even if many users request it.

* Stop at an input or constant.
* **Split** on any $x\in V_v\setminus S$, requesting the one state $`(v,S\cup\{x\})`$. This is permitted even at sums and before the overlap demands it.
* **Join** the original two children $a,b$ when $O_v\subseteq S$, requesting $`(a,S\cap V_a)`$ and $`(b,S\cap V_b)`$.

Requests are acyclic since they descend the source or increase the fixed set at the same gate. Record the rank

```math
 r(v,S)=\dim_{\mathbb F_2}\mathop{\mathrm{span}}\nolimits
 \{ F_v|_{S=\alpha}:\alpha\in\{0,1\}^S\}
```

in the space of functions on the remaining variables. This is the row rank of the corresponding truth table flattening. Define $c(d)=\max(d-1,0)$. With $r$ the rank at the current state, $d$ the successor rank of a split and $a',b'$ the requested ranks of a join, the following sum suffices in binary gates.

```math
 L=\sum_{\mathrm{splits}}r\big(2c(d)+3\big)
   +\sum_{\mathrm{joins}}r\big(c(a')+c(b')+1\big).
```

In particular $q$ states of maximum rank $R$ cost at most $qR(2R+3)$ gates, regardless of the number of paths or assignments. One can take the minimum with both table bounds.

**Proof.** Choose a basis consisting of actual rows at each state. For zero rank take the empty list. For each basis row build its multilinear representative, confined syntactically to $V_v\setminus S$. The input case is free. A requested linear combination of $d$ stored rows costs at most $c(d)$ additions, since coefficients are bits and the empty sum is zero.

At a split, the two restrictions of each chosen row are rows of the same successor. Form the two combinations, then interpolate. The successor excludes $x$ syntactically, so the new multiplication is disjoint. At a join, the assignment indexing a chosen row restricts to an assignment at each child. Form those two combinations and apply the source gate once. At products the two scopes remaining after restriction are disjoint. Choosing **actual rows** matters here, since an arbitrary vector in the parent span need not be a single product. This induction builds only the combinations actually used, charging every such use even across different parents. The product and interpolation rules maintain multilinearity and the required values. Comparing both restrictions recursively proves uniqueness. At the root the sole row is either zero or itself the chosen basis.

The bound is nonuniform. A schedule, the binary coordinates of each used row in its successor bases and the leaf choices suffice. Per split these coordinates take $2rd$ bits and per join $r(a'+b')$ bits. State labels and basis assignment indices take $O(q(1+R)(N+\log(s+q+2)))$ bits for $N$ variables and $s$ source nodes. Wire lists for the constructed circuit take $O((L+1)\log(N+L+2))$ bits. No efficient rank computation, basis discovery or verification of arbitrary supplied coordinates is assumed. A linear dictionary spanning all rows at a fixed state needs at least its rank in entries. That dimension bound does not count how many gates are needed to build those entries.

**Redesign boundary.** Minimize $L$ over *all* presentations of the same Boolean function and their schedules. This equals its minimum syntactically multilinear gate count. The construction proves one inequality. For the reverse, take an optimal disjoint-product circuit and join everywhere at the empty set. Each rank is at most one and each join costs at most one. Thus a formal lower bound for this representative obstructs cheap schedules, while inferring a Boolean lower bound would still need a cheap schedule on some presentation whenever the Boolean circuit is small.

## Exponentially many different outputs at one shared gate

Let $n\ge3$ be odd. Partition the edges of the complete graph on $n+1$ vertices into $n$ perfect matchings $\mathcal M_i$. For instance on residues modulo $n$ plus infinity, match infinity with $i$ and pair $i+j$ with $i-j$ for $1\le j\le(n-1)/2$. Each finite pair has a unique midpoint. With independent bit blocks $X,Y$ of size $n$, vertex bits $Z$ and a further bit $t$, set

```math
 P_i=\prod_{\{a,b\}\in \mathcal M_i}(1+z_a z_b),
 \qquad H=\sum_i(x_i+y_i)P_i.
```

This part uses $O(n^2)$ disjoint-product gates. Each $P_i$ has a quadratic monomial no other $P_j$ contains, so these functions are independent by multilinearity. For each bank $B=X,Y$ with bits $b_i$, run a separate chain from the **same** $H$,

```math
 U_0=H,\quad T_0=tH,\qquad
 U_i=U_{i-1}+b_i T_{i-1},\quad T_i=T_{i-1}+b_i U_i.
```

Use the sum of the two final $U_n$ as output and omit unused final registers. Each update product overlaps in just $b_i$. Going backwards from either register one can skip the index by the direct summand or include it by the product (from $T_i$ then use the direct summand of $U_i$). Both initial registers lead to $H$. Thus $D_H$ consists of all subsets of either bank, with the empty set counted once. The two maximal contexts are incomparable.

```math
 |D_H|=2^{n+1}-1,\qquad W_H=2\cdot3^n-1,\qquad M_H=4^n .
```

All $W_H$ rows, viewed on the common cube by ignoring fixed variables, are different. The coefficient functions of the free selectors identify the fixed set since each missing selector loses its nonzero $P_i$. For that set, the fixed ones are determined by the selector-free part, using independence of the $P_i$. Every row has degree at least three since an entire bank remains free. Consequently any circuit **simultaneously outputting all these rows** needs at least $W_H$ binary gates even with free reuse. With just the $X$ branch the same argument gives $W_H=3^n$ but $M_H=2^n$. Every overlap is then in $X$, so even the entire union construction costs $O(n^2 2^n)$.

**Cheaper root computation.** Join at the root, then split on the entire corresponding bank at each chain output before descending. Join everywhere else. Each descendant of a chain receives only the bank intersected with its scope. The shared part sees at most two such sets per node. This gives $O(n^2)$ states.

At a partial split on $k$ bank bits, $H$ ranges in a space of dimension at most $k+1$, generated by its zero restriction and the $k$ affected $P_i$. Each complete update acts on the register pair by identity for zero and by $`(u,v)\mapsto(u+v,u)`$ for one. The latter has order three. For the remaining free bits the coefficient of $H$ in the final register is therefore one of three fixed functions of those bits and $t$, according to the fixed weight modulo three. Multiplying the generators by those three functions bounds the rank by $3(k+1)$. This is a span argument on functions, with no multiplication of overlapping scopes in the compiled circuit.

With the entire bank fixed, each register or update product is a multiple of the restricted $H$ by an element of the span of $1,t$. Its rank is at most $2(n+1)$. Each subgate forming $H$ is affine in the conditioned bank and has rank at most $n+1$. Subgates of the $P_i$ see no restrictions and are shared across both branches. There are only $O(n)$ states outside those subgates, so the displayed gate bound is $O(n^3)$. At $H$ itself the two bank spans have dimension $n+1$ each and intersection exactly the span of the $P_i$, as seen by comparing selector coefficients. This describes the common information even for incomparable contexts.

## Why one order and endpoint ranks both fail

In any variable order cut after half of $Z$ has appeared. Of the $`(n+1)^2/4`$ crossing vertex pairs, some matching contains at least $`(n+1)^2/(4n)`$. Setting $X=0$, $Y$ to the unit vector for that matching and $t=1$ gives $H=P_i$ and the full output $P_i$ as well. Indeed the first register in the second branch becomes $H+tH=0$. These settings select a submatrix regardless of the positions of the selectors. Fix both endpoints of every noncrossing edge to zero. On the remaining bits the matrix is a tensor product of copies of

```math
 \begin{pmatrix}1&1\\1&0\end{pmatrix}.
```

Each factor has binary rank two, hence the rank is at least $`2^{(n+1)^2/(4n)}`$. In particular a single ordered matrix product for the full output needs exponential width, since cutting it factors the matrix through that width. The local construction avoided imposing a common order on the $P_i$.

Finally present the cheap function $H$ as $H\cdot H$ with a repeated child. The product overlap is its full scope. Endpoint ranks at the empty and fully fixed sets are one. Any schedule above must split at the product until all inputs are fixed. On the cube its function is $H$, so every such chain encounters the same exponential intermediate rank. Its charge is exponential even though dropping the square gives the original $O(n^2)$ circuit. This also rules out relying only on ranks at the originally propagated sets and their full overlap extensions for **this schedule bound**.

## Attribution and scope

The split operation is the evaluation-dimension construction for ordered branching programs applied locally. See [Anderson, Forbes, Saptharishi, Shpilka and Volk, CCC 2016, Definition 2.3 and Theorem 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol050-ccc2016/LIPIcs.CCC.2016.30/LIPIcs.CCC.2016.30.pdf#page=11). Here the rows are Boolean restrictions throughout. Multilinearity gives invertible interpolation on two points per bit, so there is no large-field requirement. The comparison here concerns where those chains can stop, join and be reused across a supplied arithmetic DAG. The argument is self-contained. Priority and independent verification of these extensions remain open. The opening review of the baseline covers a different statement.
