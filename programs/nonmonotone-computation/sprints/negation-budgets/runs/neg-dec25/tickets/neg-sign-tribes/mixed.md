# How row length controls one-NOT elimination

**SIGN · reuse.** We get an exact positive circuit of size $`(n+s)^{O(1)}2^{O(\sqrt n)}`$, and a sharper bound for each list of row lengths. This gives a polynomial simulation on some families where both ways to enumerate the guard boundary cost superpolynomial size. The exponent for the list of row lengths is necessary up to a constant in a universal branch-query model, even with adaptive queries and bounded pointwise error. The necessity statement leaves open whether circuits built by inspecting the source gates can always have polynomial size.

## Parameters

Use binary AND and OR, one unary NOT, free wires, constants and inputs, unlimited depth and fan-out. Count all gates, including the whole guard, in size $s$. The output $F$ is increasing on all $n$ bits. On distinct inputs let

```math
c_{ij}=u_{ij}\lor v_{ij},\qquad
G=\bigvee_{i=1}^m \bigwedge_{j=1}^{b_i}c_{ij},\qquad
2\sum_i b_i\le n.
```

Allow additional data bits. Assume at least one row and all $`b_i\ge1`$, since an empty top OR or empty row makes the guard constant. Call a column occupied if its pair is nonempty. A hole is an unoccupied column. A full row has no holes.

Freeze the output of the NOT simultaneously at all its uses to zero and one. The resulting positive DAGs $`A\le B`$ have size at most $`s-1`$ each. Then

```math
F=A\lor(B\land\neg G).
```

Thus $F$ equals $A$ on high words, where $`G=1`$, and $B$ on low words. The two pure [mask constructions](../neg-share-eliminate/masks.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` use respectively $`\sum_i 2^{b_i}`$ forced completions or $`\prod_i b_i`$ deletions, besides a direct branch test. The first number counts one chosen port in every column of one row. The second counts one empty column per row.

Define the following real parameter, with base-two logarithms and integer $d$.

```math
L(d)=\sum_i\log_2\max\{1,b_i/d\},\qquad
\tau=\max_{d\ge1}\min\{d,L(d)\}. \qquad (1)
```

For this list a positive circuit of size $`(n+s)^{O(1)}2^{O(\tau)}`$ always suffices. We prove this by constructing one template independent of the two supplied branch descriptions. Below we also show that any such template needs at least $`(1-2\epsilon)2^{\tau-1}`$ joint branch evaluations for pointwise error $`\epsilon\lt1/2`$. Hence, along any family of dimensions, a polynomial template exists exactly when $`\tau=O(\log(n+2))`$, for any fixed allowed error below one half.

## The mixed circuit

Choose integers $`0\le d_i\le b_i`$. For row $i$ and set $T$ of columns, let $`x^{i,T,\sigma}`$ be $x$ with the port specified by $`\sigma(j)`$ set to one in every column $`j\in T`$ of that row. Precompute

```math
H_i(x)=\bigvee_{|T|=d_i}
\left(
\bigwedge_{j\notin T}c_{ij}(x)
\ \land\space
\bigwedge_{\sigma\in\{0,1\}^{T}} A(x^{i,T,\sigma})
\right). \qquad (2)
```

Two implications suffice.

* If $`F(x)=1`$ and row $i$ has at most $`d_i`$ holes, take $T$ containing the holes. All forced words are high supersets, so every $A$ accepts.
* If row $i$ is full and $`H_i(x)=1`$, then $`A(x)=1`$. For any successful $T$ choose a present port in every one of its columns. This force leaves $x$ unchanged.

A mask $w$ skips some rows $`S(w)`$ and names one column in each remaining row. Let $`x_w`$ be $x$ with both ports of each named column set to zero. Use a fixed family $`\mathcal W`$ such that every low word has a mask skipping only rows with at most $`d_i`$ holes and naming only holes in the others. The following expression is positive.

```math
F(x)=A(x)\lor\bigvee_{w\in\mathcal W}
\left(B(x_w)\land\bigwedge_{i\in S(w)}H_i(x)\right). \qquad (3)
```

A high true word passes $A$. A low true word uses its covering mask, which leaves the word intact and passes all skipped tests. Conversely, suppose a mask accepts. If $`x_w`$ is low then $`B(x_w)`$ gives $`F(x_w)=1`$, which suffices by monotonicity. If it is high, some full row there must be skipped. That row remains full at $x$, so its test gives $`A(x)=1`$. This case is why a partial deletion is safe even on inputs with many full rows. [Mixed.lean](Mixed.lean) proves the implications and (3) under the cover hypothesis, even with repeated labels.

Compute each $`H_i`$ once for all masks. The total size, with ordinary binary gates to combine the copies, is at most

```math
O\left((n+s+1)\left(1+|\mathcal W|+
\sum_i\binom{b_i}{d_i}2^{d_i}\right)\right). \qquad (4)
```

A single force needs only one frozen copy with some inputs wired to constants. The occupancy checks per set and the skipped-row conjunction per mask each cost at most $`O(n)`$. No product of the two list lengths is charged.

## A simultaneous cover for all inputs

Always skip rows with $`d_i=b_i`$. In each remaining row skip with probability one half, otherwise choose a uniform column. Take these choices independently. A word with at most $`d_i`$ holes in that row can use the skip. A word with more holes has a good deletion with probability at least $`(d_i+1)/(2b_i)`$. Thus every low word succeeds with probability at least $`1/Q`$, where

```math
Q=\prod_{i:d_i\lt b_i}\frac{2b_i}{d_i+1}.
```

Taking $`\lceil(n+1)Q\rceil`$ draws misses any fixed low word with probability at most $`\exp(-n-1)`$. A union bound over at most $`2^n`$ words gives a single fixed family. This proves an exact nonuniform bound, with no coins in (3).

Take $`D=\lfloor\tau\rfloor+1`$. By (1), $`L(D)\le\tau`$. For $`b_i\le2D`$ take $`d_i=b_i`$. Otherwise take $`d_i=\lceil D^2/b_i\rceil`$. There are at most $`\tau`$ long rows since each contributes more than one to $`L(D)`$. On these rows $`b_i/d_i\le(b_i/D)^2`$. Therefore $`\log_2 Q\le3\tau`$.

Each short row in (4) costs at most $`2^{2D}`$ copies. For a long row put $`r=b_i/D\gt2`$. Then

```math
\log_2\left(\binom{b_i}{d_i}2^{d_i}\right)
\le d_i\log_2(2e b_i/d_i)
\le (D/r+1)\log_2(2er^2)=O(D).
```

Indeed $`(\log r)/r`$ is bounded and $`\log_2 r\le L(D)\le\tau`$. This proves the asserted gate bound. Finally, $`\ln r\le r/e`$ for positive $r$ gives $`L(d)\le n/(2ed\ln 2)`$. Taking the smaller of $d$ and this bound gives $`\tau\le\sqrt{n/(2e\ln 2)}`$.

For example take $m$ rows all of length $`b=m\lceil\log_2 m\rceil`$, with $`n=2mb`$. Both pure lists then have log size $`\Theta(m\log m)`$. But (1) gives $`\tau=\Theta(m\log\log m)`$. For the upper estimate split at $`d=m`$. For the lower one take $`d=\lfloor m\log_2\log_2(m)/2\rfloor`$ at large $m$. The upper cost is genuinely smaller for polynomial sources. Padding that same shape to $`n'=2^{\lceil m\log_2\log_2 m\rceil}`$ inputs with arbitrary data gives a polynomial bound in $`n'+s`$ while both pure lists are still superpolynomial in $`n'`$. An unpadded example takes one row of length $`m^2`$ and the remaining $`m-1`$ rows of length $`\lceil\log_2 m\rceil`$. Skip all short rows and try each deletion on the long row.

## Why a universal template must pay this exponential order

A template can read all raw inputs and use any monotone maps for free between sites. A site sends one word and returns both $`A,B`$ values there. A later query and the final bit may use all prior answers. Fix the template or an input-independent distribution of templates without knowledge of the target branches. Require a cap $q$ on sites per draw and correctness with probability at least $`1-\epsilon`$ for each admissible target and each input. For the lower bound even the following linear-size targets suffice.

For each $`X\subseteq Y`$, compare the input $X$ with target $`h_X(w)=[X\subseteq w]`$ to the input $Y$ with target $`g_Y(w)=[w\not\subseteq Y]`$. Supply the ordered branches $`G\land h,G\lor h`$ for the corresponding $h$. They give that target on every input. The required outputs are one and zero. Couple the two runs by a common random seed. If the final outputs drop there must be a first drop on a reply, since all processing is monotone. At that site $`w_X\subseteq w_Y`$ for its two query words. As in the [two-experiment test for pairs](../neg-sign-pairs/calls.md#the-first-drop) at `544c9f0d8f6b05f3f2542536c04be9aace81605b`,

* an $A$ drop requires $`G(w_X)=1`$ and $`w_X\subseteq Y`$, and
* a $B$ drop requires $`G(w_Y)=0`$ and $`X\subseteq w_Y`$.

Fix $d$ in (1). In each row with $`b_i\gt d`$ choose one independent fair port per column to form $Y$. Leave other rows and auxiliary inputs empty. In each used row independently erase a uniform $d$-subset of columns to obtain $X$. For any fixed seed and site, the lower experiment is fixed given $X$, and the upper experiment given $Y$, irrespective of their adaptive histories.

1. For an $A$ drop choose any full row of $`w_X`$ by a fixed rule. If it is unused, containment is impossible. In a used row it must guess a present port at every erased column. Given $X$, the $d$ missing signs in this chosen row are still independent fair bits. The probability is at most $`2^{-d}`$.
2. For a $B$ drop choose one empty column of $`w_Y`$ in each used row. Given $Y$, every one of them must have been erased. The probability is at most $`\prod_{i:b_i\gt d}(d/b_i)=2^{-L(d)}`$.

Average over incident pairs and the seed, and union bound over sites. Pointwise success forces

```math
1-2\epsilon\le q(2^{-d}+2^{-L(d)})\le 2q\,2^{-\min\{d,L(d)\}}.
```

Maximize to obtain the stated bound. For $`b_i=m`$ take $`d=\lfloor m/2\rfloor`$. With $`n=2m^2`$ this gives $`2^{\Omega(\sqrt n)}`$ sites for any fixed error below one half. So even positive recursive use of both branches cannot improve the worst exponential order within the interface.

**Limit.** Here the compared targets differ. Once their descriptions are known, each is itself a small AND or OR. The proof gives no size lower bound for a target-dependent DAG, even one using the same two branches with wiring chosen by inspecting them. It also does not require the site inputs to be restrictions. The separate unrestricted question concerns what can be done using the internal gates.
