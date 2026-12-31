# One short list passes a large family of polynomial rank inequalities

**DIMENSION · author result.** [Dictionary](pair.md) · [Linear input](rank.md) · [Averaged result](powers.md) · [Lean check](Menu.lean)

There is a single dense real dictionary under the cubic cap on which some grid query costs $`\Omega(u^2)`$. Nevertheless **one actual set of indices** of size

```math
 O\big(u(r+\log m)\big)
```

passes any given family of $`m\ge1`$ polynomial rank inequalities of degree at most $`1\le r\le u/512`$ for all queries. The polynomial matrices can have arbitrary finite sizes. Each inequality can keep all outputs and all cancellations within each exact support. Use the original pairing with the probes in [rank.md](rank.md), for sufficiently large $u$.

Here is the precise test. A polynomial matrix $P$ takes a tuple of $k$ real square matrices of size $u$ and returns a rectangular matrix. It can have a constant term. In the polynomial identity

```math
 P\left(\sum_i D_i\otimes v_i\right)=\sum_T P_T(v),\qquad
 D_i\otimes v_i=((v_i)_j D_i)_{j=1}^k ,
```

collect monomials with distinct label set exactly $T$. Put $`c_T(P)=\max_v \mathrm{rank}\, P_T(v)`$. A list $S$ answering $a$ must satisfy for every output matrix $`Z=(z_1,\ldots,z_k)`$

```math
 \mathrm{rank}\,P(H(a,Z))\le\sum_{T\subseteq S}c_T(P),\qquad
 H(a,Z)=(az_j^\top)_{j=1}^k. \qquad (1)
```

Indeed the decoder provides vectors $`v_i`$ zero outside $S$. Apply rank subadditivity to the displayed identity. We show that for any $m$ such tests of degree at most $r$, possibly with different numbers of copies and chosen after seeing the dictionary, a set $S$ of the stated size satisfies (1) for every test and **every** real $`a,Z`$. This includes families designed for just one fixed hard query.

Consequently, even **intersecting** all $m$ constraints with integral selection cannot force $`\Omega(u^{3/2})`$ by this method when $`r+\log m=o(\sqrt u)`$, or $`\Omega(u^2/\log u)`$ when $`r+\log m=o(u/\log u)`$. This holds even when a common equation of degree $`u^3`$ for the actual short-list locus is available, as it is here by [compression](compression.md). The previous [averaged obstruction](powers.md) handles mixtures of arbitrary size, with a different quantifier on lists.

## Rank mass on sets of distinct labels

For each test, write $`P=\sum_{d=0}^r P^{(d)}`$ in homogeneous parts. Charge the constant term to the empty set. For each positive degree with nonzero maximum target rank, choose $`a,Z`$ attaining

```math
 R=\max_{a,Z}\mathrm{rank}\,P^{(d)}(H(a,Z)).
```

This exists because ranks take finitely many integer values. Work on one such component at a time. Write $`H=H(a,Z)`$ and polarize $`P^{(d)}(X)=F(X,\ldots,X)`$ with symmetric multilinear $F$. Use the fixed probe decoders $`Y_i=D_i\otimes v_i^*`$ for this $Z$ and the common weights $`\lambda_i`$ of [the linear input](rank.md), as in [the derivation of (3)](powers.md). Write

```math
 M=\sum_i\lambda_i=48(3u-1),\qquad
 b=\max_i\lambda_i\le 51/u.
```

We need only that for every linear matrix map $A$ on tuples,

```math
 \mathrm{rank}\,A(H)\le\sum_i\lambda_i\mathrm{rank}\, A(Y_i). \qquad (2)
```

For $`|T|\le d`$ define

```math
 w(T)=\frac{\mathrm{rank}\, F((Y_i)_{i\in T},H,\ldots,H)}{R},\qquad
 W_t(S)=\sum_{\substack{T\subseteq S\\ |T|=t}} w(T).
```

Supply enough copies of $H$ to make $d$ arguments. Thus $`W_0=1`$. If $`W_d(S)\ge1`$ the $d$-element supports already cover the required rank $R$. In fact for $`|T|=d`$,

```math
 \lim_{x\to0} x^{-d} P_T((xv_i^*)_i)=d!\, F((Y_i)_{i\in T}).
```

Every label has positive exponent and only the permutations of these $d$ distinct labels survive at the lowest possible degree. Rank at most $`c_T(P)`$ is a closed condition by minors. Hence $`R w(T)\le c_T(P)`$. Different degrees use disjoint collections of supports. If every component reaches its own target, subadditivity over degrees proves (1), including for inhomogeneous tests.

## Progress with a common reading

Suppose $`1\le t\le d`$ and $`W_{t-1}(S)\ge1\gt W_t(S)`$. Write $`A_0=W_{t-1}(S)`$ and $`\Delta_i=W_t(S\cup\{i\})-W_t(S)`$. We claim

```math
 \sum_i\lambda_i\min(1,\Delta_i)\ge 1/2. \qquad (3)
```

Fix $`T\subseteq S`$ of size $`t-1`$. In the linear map replacing one of the remaining $H$ arguments in $F$, restrict the output to a square minor witnessing rank $`Rw(T)`$ at $H$. Applying (2) to this smaller map and dividing by $R$ gives

```math
 w(T)\le\sum_i\lambda_i\min\{w(T),w(T\cup\{i\})\}. \qquad (4)
```

For a repeated label use just the rank cap $`Rw(T)`$ from the chosen minor. For a fresh label also bound by the unrestricted rank. The zero case needs no minor.

Sum (4) over $T$. For $`i\in S`$ the total contribution from $`i\in T`$ is at most $`(t-1)bA_0`$. The other contributions with $`i\in S`$ total at most $`tbW_t(S)`$, because each $t$-set in $S$ occurs once for each choice of its last label. Thus the loss to indices already chosen is at most $`(2t-1)bA_0\le A_0/2`$. For each $`i\notin S`$ the sum of the minima over $T$ is at most both $`A_0`$ and $`\Delta_i`$. Divide by $`A_0\ge1`$ to obtain (3). In particular this step has no factor depending on the size or rank of a polynomial matrix.

## Simultaneous selection

Start at the empty list. For a component of degree $d$ let $t$ be the first layer with $`W_t(S)\lt1`$. Use potential

```math
 \Phi(S)=3^{d-t}(3-W_t(S)),
```

or zero if all layers have reached one. All layers are nondecreasing under inclusion. With one additional index $i$ the potential drops by at least $`3^{d-t}\min(1,\Delta_i)`$. This follows directly if the layer stays unfinished. If it finishes, the next potential is at most $`3^{d-t}`$ and the old one exceeded $`2\cdot3^{d-t}`$.

Under the common weights $`\lambda_i/M`$, the average decrease is at least $`\Phi(S)/(6M)`$ by (3). Sum over at most $mr$ components. Some single label gives at least that relative decrease on the sum. The initial sum is at most $`mr3^r`$, and every nonzero summand exceeds two. After at most

```math
 \left\lceil 6M\big(\log(mr)+r\log 3\big)\right\rceil
```

steps with natural logarithms, the sum is at most one by $`1-x\le e^{-x}`$, so it is zero. Stop earlier if already zero. An index already in the set gives no progress and need never be chosen. This proves the size estimate.

## Sharp distinction in quantifiers

This set satisfies the **inequalities**. It need not answer even the one hard query. For example if $`E_a`$ is missing from its span, a linear functional killing that span and nonzero on a missing output gives an immediate scalar violation of (1). Thus allowing a new test after seeing each candidate list can recover the exact problem. A common polynomial vanishing only on the query locus also need not factor through (1). The conclusion bounds the degree and number of tests needed by one specific inference. It supplies no upper or lower improvement for $`T(u)`$.

[Menu.lean](Menu.lean) proves (3) from (4) under the stated numerical conditions, including both counts of previously used labels and the exact increment identity. Use $`n=t-1`$ and extend $w$ by zero beyond size $d$. Its three declarations use only `propext`, `Classical.choice` and `Quot.sound`. The rank comparison, polarization and final potential argument are by hand. The starting moment comparison is credited to [Lakhani and Mukhopadhyay, Lemma 3.3](https://eccc.weizmann.ac.il/report/2026/185/revision/1/download/#page=12). Priority for the application and finite family argument is unresolved.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Menu.lean")
node graph/github_math.cjs "$d/menu.md"
```
