# Nonzero total transfer to a fixed tied comparison

There is a way to name the same suppliers without any pivot convention. This gives a lower bound even at polynomial budgets far above counting size. The charge measures a signed coefficient at a *gap*, which can survive even when [all strict output influences vanish](bypass.md).

Fix a homogeneous scalar graph exact on neighborhoods of the tested centers, with $`G`$ physical binary maxima. Use the notation and genuine ambient winners of [the order test](congestion.md). Here $`t,p\ge1`$, $`q\ge2`$ need not be balanced. Use any nonempty set $`F`$ of orders with a common open patch and one generic $`X_0`$. We only use that the genuine differences span after $`J`$ and that the tied gap rows vanish on $`W_u`$. An all-price graph with finite uniform error satisfies these conditions after taking the homogeneous limit.

## Which sources survive?

At $`u`$ let $`T`$ be all ties. Inject a scalar **after** a strict maximum $`j`$ on the way to all its consumers. For a later tie $`i`$ read the coefficient at its slot difference on a fixed linear resolution, summing all signed paths. Keep strict choices as they are and resolve ties in any way. Count $`j`$ once in $`Z_u`$ if at least one of these coefficients is nonzero. This $`Z_u`$ is a set of labels, distinct from the interval matrix of (2).

* For each $`j\in Z_u`$ there is one fixed receiving tie such that this coefficient has the **same nonzero value under every resolution**. In any fixed topological order take the first tie with nonzero coefficient. The set $`Z_u`$ is independent of the order, tie bits and orientation of the maxima. It includes sources strict on either slot. It is the same set on all genuine incident continuations, including continuations to different winners.
* Upon supplying a set $`Q`$ of true strict signs and making the complete substitutions (19), the new set is exactly $`Z_u\setminus Q`$. In particular omitting strict labels outside the set cannot change any of the charges. Every surviving charge witnesses a real signed transfer in the original graph.
* For $`d=t(q-1)`$ and $`a=tp`$, the physical count satisfies

```math
                    \sum_{u\in F} 2^{-|Z_u|}
                           \ \le\ 2^a\binom Gd .                         \qquad (27)
```

No minimum-cost hypothesis, independent random samples, or extra sign observations are used. In particular for every $`b\gt0`$, except on at most a $`2^{-b}`$ fraction of $`F`$,

```math
                 |Z_u|\ \ge\ \log_2|F|-a-\log_2\binom Gd-b .             \qquad (28)
```

## Resolving ties and changing other strict slots

Use normalized gaps $`s=Lw+Nh`$, $`h=[s]_+`$, as in [the parent (3)–(4)](../surviving-interactions/transfer.md) at `4091a321146c974759784d3e4f61485855327764`. The raw matrix here is $`L`$, and $`N`$ is strictly lower triangular. The slot not passed through a hinge is an affine bypass whose downstream effects are included. For any binary word $`\sigma`$, write $`D_\sigma`$ for its diagonal and

```math
   S^\sigma=(I-ND_\sigma)^{-1}L,\qquad
   R^\sigma=(I-ND_\sigma)^{-1}N .
```

The first gives gap slopes, the second the post-maximum transfers in the statement. Indeed a unit added after taking a maximum is a unit added to its hinge reading since the other slot is passed linearly. The recurrence on gap increments from this injection is $`x=ND_\sigma x+N_{:j}`$. In the original two-slot description exchanging slot names merely changes the sign at a reversed receiver and relabels the choices on the paths.

For any other word $`\tau`$ we have

```math
 \begin{aligned}
 R^\tau-R^\sigma &= R^\tau(D_\tau-D_\sigma)R^\sigma,\\[0pt]
 S^\tau-S^\sigma &= R^\sigma(D_\tau-D_\sigma)S^\tau .                    \qquad (29)
 \end{aligned}
```

These follow by subtraction of the recurrences. First vary only the bits on $`T`$. For fixed $`j`$, through the first nonzero tied entry of $`R^\sigma_{:j}`$ inclusive, the first difference vanishes. Each intermediate index must be an earlier tie with a nonzero entry of that column. If there is no such first entry, the whole tied column stays zero. This proves the invariance, including when formal tie choices are incompatible with any true open cell. For actual strict substitution the recurrence with an injection at a remaining label solves the same triangular system as before on remaining coordinates. No paths through eliminated labels are dropped. This proves the deletion rule.

Next let $`\tau`$ be **any** word agreeing with the true bits only on $`Z_u`$. It may give wrong bits at all other strict labels. Compare with the word $`\sigma`$ taking the true strict choices and the bits of $`\tau`$ on $`T`$. In the second identity in (29) all rows indexed by $`T`$ on the right vanish, since any changed bit is outside $`T\cup Z_u`$. Thus $`S^\tau_T=S^\sigma_T`$.

These rows annihilate $`W_u`$ by the common patch. To see this for $`\sigma`$, the ties persist there and give identical slots. Their $`J`$ images span dimension $`d`$ because every genuine gradient difference lies in the span of the tied rows. On a direction in their common kernel induction gives the same linear readings for every compatible resolution. Apply this to each before-minus-through right pair, whose raw $`C`$ coefficients are unit vectors. This last argument uses actual incident gradients throughout. The possibly wrong $`\tau`$ is used only to count row spaces. It is never substituted as a claimed activation of the scalar graph.

## How many orders can the same rows certify?

Fix $`d`$ rows $`M`$ with independent $`J`$ images. Write $`B_l`$ for their $`d`$ by $`t`$ coefficient matrix in the selector-left variables for left label $`l`$, and $`C_j`$ similarly in the selector-right variables for right label $`j`$. Thus

```math
              [\,C_1-C_2\ \cdots\ C_{q-1}-C_q\,]
```

is invertible. For fixed $`l`$ the subspaces $`K_j=\ker(C_j-B_l)\subseteq\mathbb R^t`$ have direct sum inside $`\mathbb R^t`$. In fact if $`v_j\in K_j`$ and $`\sum_j v_j=0`$, then $`\sum_j C_j v_j=B_l\sum_j v_j=0`$. Express the left side as
$`\sum_{j=1}^{q-1}(C_j-C_{j+1})\sum_{k\le j}v_k`$.
All partial sums must vanish, proving the assertion.

For $`M W_u=0`$, the equation in the $`(l,j)`$ weight column fixes $`(C_j-B_l)A^j_{:l}(u)`$, since the other terms are the fixed raw weight column and $`B_l\mathbf1`$. The threshold vector is binary and lies in one translate of $`K_j`$. An affine space of dimension $`e`$ has at most $`2^e`$ binary points by projection to $`e`$ independent coordinates. Across all $`j`$ there are at most $`2^t`$ choices for this left label since $`\sum_j\dim K_j\le t`$. The thresholds determine the positions. Across all left labels there are at most $`2^a`$ orders. This argument even allows arbitrary fixed rows, independent of any graph.

Take a uniform formal binary word of length $`G`$. For order $`u`$ the probability of agreement on $`Z_u`$ is $`2^{-|Z_u|}`$. Whenever it agrees, some $`d`$ of its raw comparison rows meet the preceding requirements. For the same word, the union over these subsets covers at most $`2^a\binom Gd`$ orders. Take expectations to obtain (27), and restrict the sum to small sets to obtain (28). In fact this proves the same bound for the **minimum number of true strict bits** sufficient to guarantee such a certificate for *every* completion, even allowing the certifying rows to depend on the completion. All the bits in $`Z_u`$ suffice. The argument does not require every one of those bits individually.

## Size and sharing

For $`q=p+1`$ balanced and the full grid, $`d=a`$. At $`G\le a n^{1-\xi}`$ with $`0\lt\xi\lt1`$, we get $`|Z_u|\ge(\xi-o(1))a\log_2 n`$ except on a $`2^{-a}`$ fraction by taking $`b=a`$. At $`G=O(a\log n)`$ the coefficient improves to $`1-o(1)`$. The same estimates hold on [the canonical family (23)](ordered.md) by its small logarithmic loss.

For a sharp leading count with **any polynomial** $`G`$, set

```math
  q=\lfloor n/(\log_2 n)^2\rfloor,\quad
  t=\lfloor(n-q)/2\rfloor,\quad p=n-q-t .
```

Now $`a=(1/4-o(1))n^2`$, $`d=O(n^2/(\log n)^2)`$ and $`\log_2\binom Gd=O(n^2/\log n)`$. For any $`F`$ missing $`O(n^2)`$ bits of the full grid, (28) with $`b=a`$ gives, except on at most $`2^{-a}`$ of $`F`$,

```math
                 |Z_u|\ \ge\ (1/4-o(1))n^2\log_2 n .                     \qquad (30)
```

These are distinct strict physical labels with a nonzero signed transfer on **every** genuine continuation to their respective fixed receiving ties. Neither the charges nor the receivers have to be recomputed as the winning endpoint changes. The number of receivers can be much smaller than the number of sources.

Here are two cross-split consequences.

1. On an arbitrary polynomial graph sample joint orders with full-grid uniform marginals on at most $`n!`$ ordered splits. The probability that any split fails (30) is at most $`n!2^{-a}`$. In particular, in **any** graph with $`G=(1/4+o(1))n^2\log_2 n`$ if one exists, a $`1-o(1)`$ fraction of labels each serve a $`1-o(1)`$ fraction of the splits. Indeed the total number of missing incidences is $`o(mG)`$, so apply the square root of that relative loss as a cutoff. The constant-factor version gives (3) for this charge without using the parent's window bound.
2. For the equivalent representation (24), the unbalanced sizes still work. The only counting change in (23) is the collision estimate for two selector profiles. Condition on the first row and all but $`q`$ specified entries of the second. Matching the histogram fixes the remaining multiset, with probability at most $`q!/(q+1)^q=2^{-\Omega(q)}`$. The missing-position and duplicate-column estimates remain valid, giving a total exception $`2^{-\Omega(q)}`$ before choosing canonical representatives. All scale tests, guards and sort costs still use $`O(D\log n)`$ since $`p\ne q`$, $`q\ge2`$ and the role count is fixed. The canonical set loses only $`O(n\log n)`$ bits. Thus if $`g`$ is polynomial, take the **same** $`u`$ in this set and apply (30) to the locally minimum $`B`$ itself. On **all $`n!`$ ordered splits**, exactly the same strict labels of $`B`$ transfer with the same nonzero coefficient to the same respective first ties inside $`B`$. This follows from [the identification (19)](common.md) and the fact that no later test can feed $`B`$. The input permutation does not change any of its internal post-maximum coefficients. All these labels are individually necessary on each family in the sense of (24). The failing center for a slot fix may differ from the selected $`u`$. For superpolynomial costs the finite estimate (28) still applies with the actual $`h_H`$ in place of $`G`$.

## Relation to interval sources

For a single $`j\in Z_u`$ one can see the transfer in the interval notation exactly. Supply all other strict choices. Orient $`j`$ positively. In the surviving graph, with all tied outgoing bits zero, its column in the full set of tied equations for windows of length one is $`R_{T,j}`$ from the corresponding resolution. It is nonzero by (29). In full ambient variables the remaining strict gap has nonzero slope, since the homogeneous row evaluates to a strictly positive value at the center. Thus on this enlarged raw space the one remaining column is necessary for that correction. With just $`(X,B,C)`$ increments the same follows if that slope survives the pullback. This observation uses a different large supplied set for each $`j`$. It does **not** put all these labels into one interval minimum, and in (20) we keep the parent's actual small supplied-set condition.

The [earlier record bound](../scalar-records/records.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` counts words compatible with the input. Here a word can use arbitrary incorrect strict choices off the charged set. The paired [linkage argument](../path-overlap/paths.md) at `d595ed4ce80757cff5f9c23e3901fcc1180b1510` uses changes between two prices. The [single execution](../scalar-records/execution.md) at the first pin forces many nonzero ordered pairs, allowing overlap between their suppliers. Here the number in (30) is a union over receiving ties at one price. This is still the counting order and places no upper bound on sharing.

[Receiver.lean](Receiver.lean) checks the two finite-sum implications of (29) in `firstReceiver` and `preserveRow`. [receiver.py](receiver.py) checks 2,059 ternary records with ties in a signed seven-label recurrence, 63,664 formal words on the resulting subcubes and 472 records with a direct edge canceled in total transfer. In 15,448 of the checks a later tied coefficient changes. The first stays fixed. A separate check with $`t=1,q=3,p=4`$ enumerates 256 choices of selector-left columns and 256 orders for each. The maximum fiber reaches the bound $`2^a=16`$ in 81 fixtures. These are linear algebra calculations. The matrix identities, graph interpretation, probability bound and role-size applications are hand proofs.

[Columns.lean](Columns.lean) checks directness in `directKernels` using $`C_j-C_q`$ for $`j\lt q`$ instead of successive differences. This is the same independence by invertible triangular summation of the consecutive block columns. It also proves the unnormalized binary subcube count in `subcubePrice` from the per-word cap, by injecting arbitrary bits on the unpaid coordinates and interchanging the two sums. The real probability version divides both sides by $`2^G`$.
