# A legal sequence with polynomial cost in the current size

**Control for the quantifier.** The [reviewed HOST source](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md) itself admits the following path to the hard target. The first table descriptions are polynomial in $N$. At *every* step a producer can be linear in the current size, all rows compatible with no missing products, and the table width polynomial in the current size. Alternatively the table width can be one throughout with at most quadratic current producer size. The final size is still $`N^{\Theta(K/(p+1))}`$ under the [reviewed premises](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md). Thus the distinction in [the iteration bound](prices.md) occurs on a real family. The construction uses the permission to change producer and language in [the transfer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#certifying-the-history). It says nothing about keeping the default language fixed.

## Nested implementations of the same bit

Write $`L=\lfloor\log_2 N\rfloor`$, $`p=\lfloor\log_2 L\rfloor`$, $`K=2^p`$. Use HOST's exact partition construction. Its core has $M$ bits, its graphs have $`V\le2M`$ vertices in the core, and the remaining $N-M$ bits are conjoined. There are $`K^2`$ intervals initially, of width $`D=\lfloor L/(8(p+1))\rfloor`$, with $`M+1\le K^2D`$, $`M=O(L^3)`$ and $`M\ge2`$ eventually. Keep the core and the function fixed throughout. At stage $`j=0,\ldots,p`$ use

```math
h_j=2p-j,\qquad B_j=2^{h_j},\qquad D_j=2^j D.
```

Here $`B_j`$ counts weight intervals. Compile the clipped positive tests on these intervals by the **same** rectangular recursion as [HOST's signed evaluation](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md#signed-evaluation) using [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). Keep all repeated nodes of this implementation. Bisection uses threshold multiples of $`2^{h_j-t-1}D_j`$ at round $t$ starting at zero. This number is $`2^{2p-t-1}D`$, independent of $j$. Consequently the first $`h_j-1`$ NOTs and all gates feeding them are already the prefix for stage $j+1$. Merging neighboring intervals is exact, including short or empty terminal intervals. The new answer is positive in raw variables and retained NOT outputs. In particular we have an implementation on precisely the wires allowed at each deletion.

Let $`\widehat S_j`$ be total size with the $N+2$ offset of [the price account](prices.md#sequences-including-fresh-designs). The explicit [HOST count (3)](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md#paying-for-the-nots) gives uniformly in $j$

```math
\widehat S_j=\Theta(N+B_j M^{D_j+2}),\qquad
\widehat S_{j+1}=O(\widehat S_j^2). \qquad (9)
```

Indeed each tree has $`M^{D_j}`$ leaves costing $`2M^2+1`$ each. Internal nodes cost $`O(M^3)`$ each with count at most $`M^{D_j}/(M-1)`$. The remaining charge is $`O(N+B_j+M^2)`$. For the quadratic comparison, $`B_{j+1}=B_j/2`$ and $`D_{j+1}=2D_j`$. Also $`\widehat S_j=O(\widehat S_{j+1})`$. Each tree has depth $`O((D_j+1)M^3)`$ by successive depth levels, including the signed computation at each node. The active flags add $`O(M^2+B_j+h_j)`$ depth and the final conjunction adds at most $N$. Total depth is $O(N)$ since $`D_j\le KL`$ and all the core parameters are polylogarithmic.

**Stop paying for large trees.** Use also the explicit zero-NOT upper from [the same HOST comparison](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md). Each of $6(K-1)+1$ components on $`e=\Theta(KL/(p+1))`$ edge bits can use its own positive DNF, then one conjoins the component values and fresh bits. Call the offset size of this option $`Z\le N^{O(K/(p+1))}`$. Balanced binary gates give depth $O(N)$, since the DNF on one component has at most $`2^e`$ terms. The reviewed lower bound also gives $`Z\ge N^{\Omega(K/(p+1))}`$.

Use the original tree circuit at zero. At the first $j+1$ with $`\widehat S_{j+1}\ge Z`$ switch to the positive option. If necessary include the retained prefix and conjoin the true factors $`u_i\lor g_i`$ so its NOTs still have consumers, where $`u_i=\neg g_i`$. The common prefix costs $`O(M^2+K^2+p)`$ gates. In all later deletions drop the last such factor and retain the rest. If there is no switch, finish with the tree implementation. This yields an actual sequence $`S_j`$ with

```math
S_j=O(S_{j+1}),\qquad S_{j+1}=O(S_j^2),\qquad
\log_N S_p=\Theta(K/(p+1)). \qquad (10)
```

In particular an unrestricted quadratic bound from one implementation to its successor is possible along a path on this family at every large length. The existence and pricing of this explicit path do not assert a conversion from an arbitrary input implementation.

## Two certificates for an actual step

**Width one.** Let $P(x,u)$ be the next answer on the retained wires, so $P=f$ on all realizations. It agrees with the high cofactor wherever the last guard is low. Use it as the producer, conjoining the retained-history factors. Take every proof. Each nonempty proof matrix has only one nonempty row type. The answer $J$ equals $f$ outright, so the old continuation can be discarded. This gives $w=1$, $t=0$, $`b=O(S_{j+1})`$. The positive gates of $P$ are charged, including all copies. The prefix stays in place. This option meets all three [necessary orders (6)](prices.md#three-necessary-prices) up to constants on the logarithmic scales and in the product of exponents. In detail $`S_j+P_j=O(S_{j+1})`$ for the step charge $`P_j`$ in that account. The sum of logarithms of the multiplicative prices differs from the telescoping log ratio by at most $`O(p/\log N)`$ in base $N$. The product of the log ratios differs by a factor at most $`(1+O(1/\log N))^p=1+o(1)`$. The additive bill is between $`N^{\Omega(K/(p+1))}`$ and $`N^{O(K/(p+1))}`$.

In fact **the first deletion alone** can have both width one and linear producer size on the supplied source. From $`M+1\le 2^{3(p+1)}`$ and $`8(p+1)D\le L`$ one gets $`\log_2(B_1 M^{2D+2})\le3L/4+O(p)`$. Thus $`\widehat S_1=O(N)`$, so the first merger is cheaper than $Z$ for large $N$. This witness concerns the permission to choose a producer.

**Linear producer with polynomial width.** There is also a way to charge a short producer and put the size dependence in the language. Here are the details since applying the one-step theorem to an unrestricted new implementation without pricing its description would be circular.

Let $P$ be any positive target on $n$ available inputs with $s$ binary gates and depth at most $d$. The inputs include retained signals when needed. Denote $R=n+s+2$. The following construction gives a producer of size $`O(n+d+\log R)`$ whose unrestricted value is one, and a language on its proofs whose enabled-proofs bit is $P$, using at most $O(R)$ row types per physical gate and no product repairs. It uses shared children and a language chosen with knowledge of the target. It gives no method of finding $P$.

1. Let $`U_0`$ be a balanced tagged OR of the $n$ inputs and one. Its proofs name a leaf. Make an identifier by conjoining $`\lceil\log_2 R\rceil`$ choices of the form $`1\lor1`$. Keep both tags of the OR, and retain the gates even when constant. Give the gates of $P$ distinct identifiers. Use the same identifier circuit throughout.
2. For $`\ell=1,\ldots,d`$ put

```math
U_\ell=U_0\ \lor\ \bigl(\text{identifier}\ \land\ (U_{\ell-1}\land U_{\ell-1})\bigr).
```

Both inputs in parentheses read the **same physical wire**. A proof fills their occurrences independently. A valid leaf declares the selected input or one. A valid internal proof declares the gate named by its identifier. At level $`\ell`$ require that gate to have depth at most $`\ell`$ in $P$. The physical gate combining the identifier with the pair determines the level. This test keeps a shallow true branch of an OR from declaring its parent before the parent is available. At an AND it must supply valid child proofs declaring exactly the two predecessors in order. At an OR it must supply two valid proofs both declaring the same chosen predecessor. A zero has no proof. Select exactly the proofs declaring the output of $P$.
3. An enabled valid proof of any declared wire certifies its truth by induction. Conversely any true wire of depth at most $`\ell`$ has an enabled valid proof at $`U_\ell`$. At an OR duplicate the proof of one true predecessor. The predicate of interest at the root is therefore exactly $P$.
4. A proof at $`U_\ell`$ can affect membership of a completed proof only through its declared wire or invalidity. At a gate pairing two children, only ordered pairs requested by a parent gate can have nonempty rows. There are at most $2s$ such pairs counting repetitions. At the identifier conjunctions there are at most $`2^{\lceil\log_2 R\rceil}\le2R`$ partial strings, and at the leaf ORs at most $n+1$ choices. At the gate combining identifier with children the declared parent suffices. These statements apply to contexts **over all occurrences together**. In a context with one hole the other occurrences are fixed. Substitution preserving this local information preserves acceptance up to the root. Thus the number of nonempty distinct rows, hence the prime row count, is $O(R)$ everywhere. Shared input leaves and constants have at most one proof apiece.

To use the construction on our actual source, conjoin $`U_d`$ with its honest high cofactor and the retained-history factors. These extra positive gates have size $`O(S_j)`$ and their proofs impose no language test. Use separate gates for them, except for the common leaves. The unrestricted producer agrees with the required cofactor on realizations because $`U_d=1`$. The selected bit is $J=f$, since the cofactor is always at least $f$ and $P=f$ on realizations. Each ignored auxiliary proof has the same row as any other at its gate. The complete construction has

```math
b_j=O(S_j),\qquad w_j=O(S_{j+1})=O(S_j^2),\qquad t_j=0 .
```

Here depth $d=O(N)$ and $`n\le N+2p`$. Use the declared upper cap proportional to $R$ in (5). It covers even a direct realization of $P$ and the retained prefix. Equivalently compute the enabled declaration bits by reusing the single truth wire of each available gate of $P$ once its depth is reached, using zero before that. The allowed redesign can take precisely the next implementation in (10). We use neither a bound on the time to infer the labels nor an assumption that the generic compiler literally emits this simplified list. The unrestricted positive target is specified and paid for. The all-row compiler also gives a polynomial price in **current** size by (5).

Thus there is a compatible path with even the linear producer restriction. It requires a new language at each stage, which may already encode the next expensive answer. This construction allows repeated use of both children and arbitrary gate labels. It gives no verdict on a restricted class of decomposable producers or on the default test of the supplied DAG.
