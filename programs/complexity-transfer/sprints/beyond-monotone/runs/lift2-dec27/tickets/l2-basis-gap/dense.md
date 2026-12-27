# A fixed set of exchange positions can be given in advance

**SUPPORT · circuit · unconditional hand reduction.** In the [fixed sparse matrix test](exchanges.md#exact-model) write $`B(n,g)`$ for the least binary monotone size. Put $`d=g+1`$. The following reduction leaves a scalar question with **independent** enabled columns at both endpoints. On the fixed sparse matrix itself we can even prescribe the full space of restrictions of the $d$ negative relations to a common block of constantly enabled columns. Every nonzero relation uses exactly half that block. The unique positive target expression must use one prescribed half. There is also a separate large public supply of outside columns for exchanges. The cost to pass to this restriction has one polynomial exponent for $`2^d\le n/2`$.

## Two independent sets

Take $`q\ge h\ge1`$ and a matrix $A$ with $q$ binary columns in dimension $h$, target $`\tau=e_1`$. Write $`b_A(g)`$ for the least binary AND/OR cost to accept all size $h$ bases and reject all size $`h+g`$ sets of rank $`h-1`$ missing $`\tau`$. Inputs are column indicators. Wires, constants, depth and fan-out are free. Only these two sets of answers are required.

In dimension $`h+d`$ fix the last $d$ coordinates as a subspace $F$ and fix $`t=(\tau,e_1)`$, writing $`e_1`$ in the second factor for its first unit vector. For any list of $q$ columns give the following two promises.

* Accept an independent $h$-set spanning a complement to $F$ **containing** $t$.
* Reject an independent $`(h+d-1)`$-set spanning a hyperplane **containing** $F$ and missing $t$.

Let $`I(q,h,d)`$ be the worst minimum size for this scalar test. Then

```math
I(q,h,d)\le\max_A b_A(g),\qquad
b_A(g)+1\le 4(q+1)2^d\big(I(q,h,d)+1\big). \qquad (1)
```

Indeed projection modulo $F$ sends the two endpoints to the old ones. Conversely lift column $`a_i`$ to $`(a_i,T_i)`$ with $T$ a binary $`d\times q`$ matrix. For each negative $Y$ the space $`W_Y`$ of relations on $Y$, extended by zeros to the full list, has dimension $d$. For a uniform $T$ the map $`T|_{W_Y}`$ is invertible with probability

```math
\prod_{i=1}^d(1-2^{-i})\ \ge\ (1-1/2)(1-1/4)(1-1/4)\gt1/4 .
```

The last factor bounds the tail by one minus the sum. Fix $`4(q+1)`$ choices covering all negatives, using $`2^q(3/4)^{4(q+1)}\lt1`$. For each choice also try all $`2^d`$ shifts

```math
T'_i=T_i+u\lambda(a_i),\qquad u\in F,\qquad\lambda(\tau)=1
```

for one fixed linear form $`\lambda`$. No relation changes its image. Thus for each negative there is a choice of $T$ where **every shift** gives independent columns. Their span contains $F$, since the relations map onto it. The projection misses $`\tau`$, so the span misses $t$. On a basis $X$ each lift already spans a complement. Its unique expression $x$ for $`\tau`$ downstairs satisfies $`T'x=Tx+u`$. For **each** $T$ exactly one shift puts $t$ in that complement. Take the OR over shifts, then the AND over choices. Each copy sees the same input wires. For $r$ copies this charges exactly $`r-1`$ additional binary gates, no complements or input-dependent choices. This proves (1). Without the target condition on complements no shifts are needed.

## A common block on the sparse matrix

Use $`m=2n`$, $`M=2m(2m-1)`$ and $`A_*=[I_M\mid U]`$, $`U=I_M+D`$ as in the [pinned problem](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md). Assume $`1\le g`$, $`2^d\le n/2`$. Set

```math
s=\lfloor n/2\rfloor,\qquad l=2^d\left\lfloor n/(2\cdot 2^d)\right\rfloor .
```

Take the $U$ columns of all vertices in the first $l$ incoming trees, including roots. Call these positions $E$. Label the trees by all $`a\in\mathbb F_2^d`$ in lexicographic order, repeated $`l/2^d`$ times. Define $`J(z)`$ on $E$ by giving every position in a tree labelled $a$ the bit $`a\cdot z`$. Take positions $O$ to be the identity columns at outgoing leaves indexed by the last $s$ outgoing roots and the last $s$ incoming roots, all $`s^2`$ pairs.

Restrict the endpoint demands of $`B(n,g)`$ as follows. Both inputs contain $E$ and omit $O$.

* On a basis require acceptance only if the expression for $`\tau_*`$ restricts on $E$ to $`J(e_1)`$.
* On a negative require rejection only if the space of relations restricts on $E$ to **exactly** $`\{J(z):z\in\mathbb F_2^d\}`$ and every column in $O$ lies outside its hyperplane.

Denote this minimum by $`B_{\rm pub}(n,g)`$. No relation, exchange, expression or normal is requested as an output. For $`q\le s`$,

```math
I(q,h,d)\ \le\ B_{\rm pub}(n,g)\ \le\ B(n,g). \qquad (2)
```

Here is the programming for the first inequality. Replace a column $`(a_i,T_i)`$ of the independent test by $`(a_i,J_0(T_i),0)`$, where $`J_0`$ keeps just one bit per tree of $J$. The ambient blocks have sizes $`h,l,s`$. Add $l$ always enabled columns $`(0,e_j,0)`$ and $s$ always enabled columns $`(\tau,0,e_j)`$. Use target $`(\tau,0,0)`$. Factoring out the added columns recovers the original projection modulo $F$. These pivots increase weight and projected rank by $`l+s`$. In any relation or target expression their last $s$ coefficients must vanish, and the preceding $l$ coefficients are exactly $`J_0(Tx)`$ for the source coefficients $x$. On the negative endpoint the source is independent upstairs and spans $F$ inside its hyperplane. Thus $T$ maps the projected relations bijectively onto $F$. On the positive endpoint $`Tx=e_1`$ by the condition on $t$.

Place the $h$ source rows first, the $l$ rows next and the $s$ dummy rows last among the $m$ outgoing roots. Place the $l$ pivots at the first incoming roots, then the dummy columns, then the $q$ variables. These fit before the last $s$ incoming roots since $`l+2s+q\le m`$. At those last roots program columns equal to one on all dummy rows and zero elsewhere, **always disabled**. Pad the rest by zeros. All active outgoing row identities are disabled, with unused ones enabled. Each incoming root has its identity enabled and its $U$ bit as specified. All outgoing root $U$ bits are low. At internal vertices use the [retained-leaf substitution](exchanges.md#transferring-an-auxiliary-matrix-to-the-actual-inputs). In this use of the substitution the basis identities of the active rows are simply extra bits set low. Eliminating the $`M-h-l-s`$ fixed independent columns leaves exactly the displayed matrix on the active rows. Weight, rank and target therefore have the required endpoint values.

In the elimination, each incoming internal vertex has a selected $U$ column and its row equation identifies that coefficient with the coefficient at its parent, up to the incoming root. This is true for both homogeneous relations and the target expression, since the target has zero internal entries. Hence $`J_0`$ becomes $J$ on the entire block. For a negative, its normal normalized at the target takes value one on every dummy row by the enabled columns $`(\tau,0,e_j)`$. At a retained outgoing vertex the selected $U$ column forces its normal value to equal its parent's. Every indicated leaf in $O$ was retained by the disabled dummy entries, so its identity has normal value one. This proves (2) using a single wire substitution. The programming depends on the column list, never on an unknown input word.

Combining (1) and (2), for the **original** $`B(b,g)`$ one may take $`q=2M(b)`$, $`h=M(b)`$ and obtain

```math
 B(b,g)+1\le 4(2M(b)+1)2^d(B_{\rm pub}(n,g)+1)
 \qquad (2M(b)\le\lfloor n/2\rfloor).
```

The quadratic change of index matters. In particular this comparison preserves existence of a fixed polynomial exponent at $`g(b)=\lceil\log_2\log_2 b\rceil`$ for all sufficiently large $b$. Use $`n=128b^2`$ for the displayed comparison. If the supplied gap at $n$ is larger, first add a number of extra zero columns to the source list equal to the difference of the gaps. The copy count uses this larger list length, still at most $`\lfloor n/2\rfloor`$. Set them low, extending every negative by these zeros for the proof of rejection by monotonicity. No monotonicity in the **public** parameter $d$ is assumed.

## The adversarial exchanges that survive

The size of $E$ is $`l(2m-1)\ge M/16`$. Every nonzero projected relation has exactly half this weight, and injectivity follows from the equality of the two dimensions. Each unit label occurs at $`|E|/2^d`$ positions. For a negative choose **any one** position of each unit label. The $d$ evaluations there are independent on its relation space. Deleting these positions leaves $`M-1`$ independent columns. Adding **any** position of $O$ gives a basis. This yields at least

```math
 s^2\left(|E|/2^d\right)^d
```

different bases for every such negative, even though one suitable deletion set is known in advance. These bases must all be accepted in the original scalar task. They need not be among the restricted positives in (2). If one keeps **every** basis on the positive side, (2) still holds, and the direct reduction from $`b_A(g)`$ then needs just $`4(q+1)`$ copies with no shifts. The public information identifies genuine exchanges but does not supply the separator.
