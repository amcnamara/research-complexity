# A degree obstruction without a table-rank assumption

**GRID · formal · candidate.** For bands of bounded span and polynomial total extension dimension the excess degree is at least $`\Omega(kr)`$ on the square of side $r$. This rules out every cap $k$ with $`k/r`$ unbounded at degree $`d+O(d)`$, including for mixtures of horizontal and vertical bands. It leaves a gap for slowly growing $k$. The argument uses the full grid to choose a test adapted to the band geometry.

## Model

Use the nearest-neighbor square grid $G$ with $`d=r^2`$ vertices, $`Q=q+2`$ labels on each edge, $`\log_2 q\ge d^3`$ and field $`\mathbb F_2`$. The input is a Boolean table $`X_v`$ for each vertex, one bit per tuple on its incident edges $`E(v)`$. Thus $`Q\le N\le dQ^4`$ input bits suffice, and polynomial sizes in $N$ and $Q$ are equivalent. At most $`k\ge1`$ bits may be enabled in each table, with blanks allowed. The output is exactly

```math
 Z(X)=\sum_{\alpha\in [Q]^{E(G)}}\prod_v X_{v,\alpha|_{E(v)}}.
```

Take a binary arithmetic DAG with free affine leaves, constants and reuse. Write $D$ for its formal output degree after all cancellations, with no intermediate cap. Its **actual function on all Boolean inputs**, including outside the promise, must have the expression

```math
 P(X)=\bigoplus_\nu \lambda_\nu\left(\prod_j f_{\nu j}(X)\right),
 \qquad R=\sum_\nu [F_\nu:\mathbb F_2].
 \qquad (1)
```

Each $`F_\nu`$ is a finite extension of the binary field and $`\lambda_\nu`$ is binary linear. Each factor is an arbitrary function into $`F_\nu`$ of tables within $`L+1`$ consecutive rows or $`L+1`$ consecutive columns, for positive integer span $L$. Orientations can vary even in the same product. Correctness is required only on the sparse promise. This is [the earlier expression (4)](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md) with its condition (5) deleted. In particular no cost or rank bound on the individual factors is used. Separate bounds on the gates used to compute them can restrict the model further.

## Reused expansion and a new way to bound its terms

Choose $m$ disjoint simple paths, with terminal sets of starts and ends such that no possible band sees a start and an end. Let $I$ be the internal vertices. Index a matrix by label vectors $`a,b\in[Q]^m`$. Pin the tuple at each start and end to carry the prescribed $`a_p,b_p`$ on the path edge for its path $p$. At an internal vertex $v$ retain only the $Q$ equal-label tuples on its two path edges, with independent bits $`x_{v,u}`$ for $`u\in[Q]`$. Prescribe a common default label on every other edge. Each vertex outside $I$ has its unique prescribed tuple multiplied by an independent bit $`y_v`$. The grid answer is

```math
 {\bf1}_{a=b}\prod_{v\notin I} y_v
          \prod_{p=1}^m\prod_{v\text{ internal to }p}x_{v,a_p}.
```

Use the [sparse filter identity (8)](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#how-degree-limits-the-number-of-tables-that-need-correction). For clarity, reduce positive powers in the restricted output to first powers. The degree remains at most $D$. In a block $v$ let $`J_v`$ retain monomials using a positive number of bits there and let $`H_v`$ retain those using more than $k$. Both operations here include evaluation at all ones in that block. The first is the sum of dense and blank evaluations. The second is a linear functional of its own block's truth table by Boolean subset inversion. Explicitly, the coefficient on a support is the XOR of evaluations with all subsets of that support enabled. This also shows that all coefficients having at most $k$ bits per vertex are correct. The diagonal entry forces $`D\ge d`$.

On a multilinear polynomial the product of the filters $`J_v+H_v`$ keeps local weights from one to $k$ and evaluates at all ones. Put $`h=D-d`$. Expansion gives

```math
 \mathrm{Id}_{Q^m}=\sum_{\substack{A\subseteq I\\[0pt]k|A|\le h}} M_A,
 \qquad
 M_A=\left(\prod_{v\in A}H_v\right)
     \left(\prod_{v\notin A}J_v\right)P .
 \qquad (2)
```

The cap on $A$ uses the degree of the **whole** output. A surviving monomial needs all $d$ vertices and at least $k$ additional bits at each vertex in $A$. Only now do we expand (1) and each $`J_v`$ as a sum of two evaluations. There are at most $`2^{2d}`$ choices of $A$ and dense or blank settings combined.

For one such choice and one product in (1), retain just the terminal indices and the unfixed tables in $A$ as arguments. Terms seeing no table in $A$ are scalar or depend on only one terminal side. Set these terms aside as row or column multipliers. Join two vertices of $A$ if a remaining factor uses both. Attach to each connected component $C$ all start and end indices in factors that meet $C$, writing their sets as $`S_C,T_C`$. One terminal index may occur at several components.

Each remaining factor meets just one component. Contraction with the independent functionals $`H_v`$ gives a product of functions of $`(a_{S_C},b_{T_C})`$, one per component. This holds even if an $`H_v`$ uses many settings and the dependence on that table is arbitrary. Each function is a sum of at most $`Q^{\min(|S_C|,|T_C|)}`$ separated products by listing its smaller terminal side. Multiplying these expansions, including the row and column multipliers, bounds the rank by $`Q^w`$ over $`F_\nu`$ for

```math
 w=\sum_C \min\{|S_C|,|T_C|\}.
```

The linear projection costs a factor at most $`[F_\nu:\mathbb F_2]`$ in binary rank by expanding the left factor of each separated product in a binary basis. Thus with $`w_*`$ the maximum $w$ over the choices in (2), summands and masks,

```math
 m\le \log_Q R + 2d\log_Q 2 + w_* .
 \qquad (3)
```

This bound uses only which terminals share factors with the unfixed tables. In particular one large connected component with access to every terminal could cost the full $m$.

## Forcing a gap for every choice of high filters

Assign every path vertex a height in $`[0,T]`$, starts at zero and ends at $T$. Suppose every band sees path vertices of height difference at most $B$, where $`0\lt B\lt T`$. If $`T\gt B(|A|+1)`$, the ordered heights of $A$ together with zero and $T$ have a successive gap greater than $B$. No component can then touch both terminal sides, so $`w=0`$. This argument allows the gap to move with $A$. It follows from (3) that

```math
 m\gt \log_Q R+2d\log_Q 2
 \quad\Longrightarrow\quad
 h\ \ge\ k\left(\left\lceil T/B\right\rceil-1\right).
 \qquad (4)
```

**One direction.** For exclusively horizontal bands take all $r$ vertical paths of length $`T=r-1`$ and row height. Here $`m=r`$ and $`B=L`$. The same applies with coordinates exchanged for exclusively vertical bands.

**Both directions.** Take $m$ lanes indexed by $`i=0,\ldots,m-1`$ in a narrow diagonal region. Set $`T=r-2m+1`$ and use zero-based coordinates. A lane starts at $`(0,2i)`$. At each step $`t=0,\ldots,T-1`$ it runs

```math
 (t,t+2i)\ \longrightarrow\ (t,t+2i+1)\space
 \longrightarrow\ (t+1,t+2i+1).
```

Its end is $`(T,T+2i)`$. The last column is at most $`r-1`$ and all lanes are vertex-disjoint, since the column minus the row belongs to $`\{2i,2i+1\}`$. At every path vertex this offset lies between zero and $`2m-1`$. Row height therefore has variation at most $L$ in a horizontal band and at most $`B=L+2m-1`$ in a vertical band. The values of all tables outside the paths are fixed in each mask, so they cannot short-circuit this bound.

If $`R\le Q^c`$ for fixed $c$, take $`m=\lfloor c\rfloor+2`$. Then (4) applies for all large sides, since $`2d\log_Q 2=o(1)`$. For bounded $L$ this gives $`h=\Omega(kr)`$ even allowing arbitrary reuse, directions and table functions. When $`k\ge Q`$ all displayed bits can be one on a promised input. Direct terminal separation gives $`R\ge Q^m`$ without (2), for every feasible choice of $m$ with $`B\lt T`$. The main argument needs only the sparse domain.

## A stronger consequence with limited access to terminals

Use any separated path family with $`m=\Omega(d)`$, such as the [two-direction placement of short paths](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#one-test-for-all-band-positions) for fixed $L$. If, for each summand, each internal vertex occurs in factors seeing at most $b$ distinct start indices in total, then $`w\le b|A|`$. Indeed summing the start incidences over vertices covers every pair of a component and one attached start. The analogous end bound also works. Thus for $`b\ge1`$,

```math
 h\ge \frac{k}{b}\left(m-\log_Q R-2d\log_Q 2\right).
 \qquad (5)
```

For instance if both coordinate spans of every factor are bounded by $L$, all starts seen together with a single vertex lie in a box of side $`2L+1`$ centered there. Taking $`b=(2L+1)^2`$ gives $`\Omega(kd)`$ at fixed $L$ and polynomial $R$, even for arbitrary highly nonlinear functions of several interior tables. The hypothesis counts terminal access, without bounding dependence on the other interior tables. A bound only on the number of occurrences of a vertex in a product allows one occurrence to see an entire row.
