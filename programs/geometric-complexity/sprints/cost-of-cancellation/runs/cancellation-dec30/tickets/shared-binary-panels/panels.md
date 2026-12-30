# A common binary face for singletons and pairs

Use [the all-price identity (6)](../exceptional-width/count.md) and the minimal-face quotient of [equations (22)–(24)](../row-cone/faces.md) at `2da38e12f8b1fa59c4adc2679d29a33748f60474`. The target for this note is the **actual binary image** $`C_n`$ of the singles and unordered pair products. No relaxation is used in this note.

## 1. What must be shared

Take an arbitrary nonempty polytopal addition $H$. The system consists of nonnegative products whose sum on price $w$ and point $`y\in C_n+H`$ is

```math
             h_{C_n+H}(w)-w\cdot y =\sum_{j\in J} a_j(w)z_j(y)+\sum_{\ell=1}^e c_\ell(w)t_\ell(y).
```

Relabeling the physical labels permutes the good coefficient functions $`a_j`$. The $e$ other functions are unrestricted. Keep one column per visible sum across **all** prices and chains. Fixed convex extensions from vertices suffice. Each inequality is charged once regardless of reuse. Free equations and unbounded fibers are permitted. Duality on a lift gives the identity, with the coefficient action an additional premise.

Use $n=2M$ labels in ordered pairs, one reference group $r$, $N$ data groups, auxiliary groups specified below and room for spare groups. The even subsequence suffices for the controls. For a binary word write $`N_i`$ for the count in group $i$ and $`S_i`$ for first bit minus second. A paired word has every $`N_i=1`$. Use $`V_{ij}`$ for the four-entry alternating price reading $`S_i S_j`$. For $`i,j\ne r`$ read logical bits and products by

```math
        z_i=(1+V_{ir})/2,\qquad Z_{ij}=(1+V_{ir}+V_{jr}+V_{ij})/4 .
```

Here a price in an affine reading stands for its evaluation. On paired words these are the true bit and product. All logical words occur. Every quadratic formula below drops constants and reduces bit squares before this substitution. In particular a word that is reused by different tests carries the very same physical products, including products omitted by those tests.

Use the primary grid $q(p)$ from [the four-row test](../row-cone/faces.md). Singles have price one, internal pairs $-2$ and cross pairs $`p_\ell`$ at cyclic group distance $`\ell`$ with $`|p_\ell|\lt1/(4D)`$, $D=n(n+1)/2$. All and only paired words win. After seeing $H$, choose a base and one positive step per distance in an open box of constant maximizing face of $H$. This exists by comparing finitely many affine scores and allowing identical scores. Include the base and grid, and the four translates for each comparison of two data groups or a data group and $r$. No other translates are needed for the rank argument.

## 2. A simultaneous quadratic price

Choose any nontrivial split of the data into selectors $A$ and payload $B$ of sizes $t,m$. Write $`u=\sum_{i\in A} z_i`$ and $`s=\sum_{j\in B}z_j`$. At every selector independently assign the ranks $`\pi_i(j)`$ from one to $m$. Let

```math
      O_\pi=\sum_{i\in A,j\in B}(2\pi_i(j)-1)Z_{ij}.
```

Represent $`h=\sum_{a=0}^{l-1}2^a h_a`$ with $`l=\lceil\log_2(N+1)\rceil`$ extra bits, and use another bit $`g_{ab}`$ for each $`a\lt b`$. These are ordinary logical labels in the binary image. When testing several splits at once one may use separate counter labels for each, leaving unused counters free. Set

```math
 \begin{aligned} G&=\sum_a4^a h_a+2\sum_{a\lt b}2^{a+b} g_{ab},\\[0pt]
 E_B&=(h-s)^2+\sum_{a\lt b}\big(h_a h_b-2(h_a+h_b)g_{ab}+3g_{ab}\big). \end{aligned}                                                        \qquad (38)
```

The summands are nonnegative integers. The product penalty is the classical Rosenberg substitution, as given by [Anthony, Boros, Crama and Gruber, page 5](https://personal.lse.ac.uk/anthony/Quadratization_web.pdf#page=5). Zero error forces $h=s$, $`g_{ab}=h_ah_b`$ and $`G=s^2`$. Even with arbitrary bits $`0\le G\le(2^l-1)^2\le4N^2`$. Thus $uG$ is a **quadratic** expression on the actual inputs. With $`C=100N^3`$ use the loss

```math
        F_\pi=C E_B+(u-1)(u-2)+O_\pi-uG .                             \qquad (39)
```

If $`E_B\ne0`$ the loss is positive. Otherwise it is $(u-1)(u-2)$ plus a sum, over the active selectors, of the nonnegative quantities

```math
                   \sum_{j\in S}(2\pi_i(j)-1)-|S|^2 ,                \qquad (40)
```

where $S$ is the **same** selected payload set. The first $s$ odd numbers sum to $`s^2`$, and no other $s$ positions give equality. Exactly one or two selectors must be on at a winner. Each active order must have $S$ as a prefix. This characterizes the whole winning set, including empty and full payloads and every common prefix of unequal orders.

For comparison, also use the bare losses for $k=1,2$ whenever $`t\ge k`$,

```math
                   F_{\pi,k}= C(u-k)^2+O_\pi-k s^2 .                  \qquad (41)
```

These leave **all** counter bits free. A wrong count loses at least $`C-2N^2`$. At the right count the very same sum of (40) remains. Hence the singleton and pair winners of (39) are winners of the corresponding separate tests too.

All children have price

```math
           q(p^0)+\epsilon L+\delta\big(K W_A-F\big) .                \qquad (42)
```

Here $F$ denotes the linear part of the relevant loss, and $`L,W_A`$ are prices constant zero on paired words, independent of the profile. They can initially be zero. The accompanying control gives a particular choice of these prices and a fixed positive $K$. Use positive common steps small enough, in order, on the finite vertices of each summand and all these tests. This preserves earlier strict losses and optimizes the remaining prices on the earlier faces. All parameters may depend on the addition. The panels are fixed before the row functions or their column representations.

## 3. The same translations and the actual rank charge

For a reference order $`\tau`$ choose **one** $`h_\tau\in H`$ maximizing the child (39) in (42). Add it to every realizing physical word of every winning singleton and double. These sums optimize that child and the original primary grid. Choose spare bits consistently. The translated column stays the same on every competing price, including (41), irrespective of optimality there. For general $H$ there is no inference that its translate is still maximizing on another child. If a common maximizer exists there, the same sums witnessing either test can be reused on both.

Write $`d_{ij}(\pi)=2\delta(\pi_i(j)-\tau_i(j))`$. The change of full slack on the singleton step adding $j$ to the prefix of $`\tau_i`$ is $`d_{ij}(\pi)`$. For two common prefixes $`S\subseteq S'`$ of $`\tau_i,\tau_k`$ the double change is

```math
                       \sum_{j\in S'\setminus S}(d_{ij}(\pi)+d_{kj}(\pi)). \qquad (43)
```

Indeed subtract the reference price, which is tied on these columns. The support value and common added point cancel. Only the rank coefficients change. For example, two different selectors can skip many intermediate common prefixes, in which case (43) gives just a sum. Stacking these changes with all the singleton changes gives **exactly the singleton rank**. If all reference orders agree and $`t\ge3`$, the doubles alone give that rank. At each position take the readings for pairs $ik,ia,ka$ with distinct indices and combine them with coefficients $1/2,1/2,-1/2$ to recover $`d_{ij}`$. This is a joint linear identity on one array. It assigns no independent rank to overlapping panels.

For clarity, let $`\mathcal C`$ be an equal support class of exceptional row coefficients at the children (39) for one split. Define $`r_\tau`$ on the joint singleton and double changes as in [the complete panel bound (37)](../row-cone/redesign.md). First restrict exceptional changes to the primary grid, the indicated translates and all these children, modulo price-linear functions. Then quotient by the summed signed transfer spaces (22) of all the panel columns over the class. These spaces allow every reassignment in the minimal faces, including arbitrary simultaneous changes of old and new factors that cancel as functions on **all** prices.

With $`|J|=o(n^3)`$ and $T$ good slots supported on a given unordered label pair, the result is

```math
       \dim\mathop{\mathrm{aff}}\nolimits\{\pi:\pi\in\mathcal C\} \le r_\tau+2(t+1)T,\qquad \#\{\tau:r_\tau\le k\}\le 2^e m^{k+2(t+1)T}.                     \qquad (44)
```

Here are the details of the transfer. The [support argument](../broken-symmetry/descent.md#3-spend-the-original-pair-multiplicity) at `99aafda93981300a3951a9304f5c920f38526d2a` uses [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) to give supports of size at most two and $`T\binom n2\le |J|`$. In a combination killed by the quotient, move the signed transfers to make the good change price-linear. Every good entry allowed on those faces satisfies the primary zeros. For a tested group pair at distance $`\ell`$, exchange one end of each group and further toggle the two original groups in the four ways with signs $+,-,-,+$. By [the four-row identity (24)](../row-cone/faces.md), for a good change $`-w\cdot v`$ one has

```math
             (2+p_\ell)V_{ij}\cdot v=\sum_o a_o(p) Z_o,
```

with fixed signed slot contrasts $`Z_o`$ and at most $T$ vectors of within-group coefficients $`a_o`$. This uses only these four translates and primary tightness. Subtraction along the price axes leaves $`V_{ij}\cdot v=0`$ except at at most $T$ distances, uniformly for every such change. Indeed any exceptional axis must belong to the span of the within-coefficient difference vectors.

The exceptional side, including each permitted signed change, vanishes at every child of the class by tightness and equal supports. The good change therefore vanishes at the reference child. The difference to any competing child is

```math
       -\frac{\delta}{2}\sum_{i\in A,j\in B}(\pi_i(j)-\tau_i(j))(V_{ij}+V_{jr}).
```

The $`V_{ir}`$ terms cancel by constant rank sums. There are at most $2(t+1)T$ varying edges at exceptional distances. Thus the kernel of the quotient maps under the full changes into the span of that many coefficient vectors. Rank-nullity, (43), and counting rows by pivot coordinates as in (37) give (44). For $`t,m=\Theta(n)`$ a fixed fractional deficit on a representative per class would imply $`e=\Omega(D\log D)`$. The joint test gives no additional rank by summing double readings.

## 4. A genuine obstruction to unrestricted sharing of optimizers

On $`4a-1\le N`$ data labels choose every selector set of size $a$ $A$ and one arbitrary profile per split in (41) with $k=1$. Use columns from data words of weight $a$ $B'$ in that pool and any consistent physical realization, with the counter bits fixed. On disjoint pairs the target slack divided by $`\delta C`$ is at least $`1-N^2/C`$. On singleton intersections it is at most $`2N^2/C`$.

If one added point optimizes all those prices, the exact nonnegative table on those translated columns needs $`2^{\Omega(a)}`$ slots. Apply the [clipped rectangle estimate (2)](../expanded-probes/columns.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f` to the normalized slacks. Its left side is bounded below by $`(7/8)(1-N^2/C)-2N^2/C\gt1/2`$. The input is [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10). More generally if $q$ added points suffice, partition the rows by a chosen maximizing point and use the corresponding translated columns in each part. Zero-pad and add the $q$ factorizations of width $b$ to get $`qb\ge 2^{\Omega(a)}`$.

This is a necessary cover size, including for outer displays exact on these tests and containing every tested sum. For polynomial $b$ it also forces $`\Omega(N)`$ negative inequalities by counting vertices when $`a=\Theta(N)`$. It does not rule out one maximizing translate for any **prescribed pair** of splits tested on two independent sets of switch coordinates. The control will realize precisely that distinction.

[Finite checks](panels.py) exhaust the block reading on three selectors and three payloads, and compare the two counts on one word across every pair of nontrivial splits of five data labels. See `counter`, `common` and `recover` in [Shared.lean](Shared.lean) for the penalty and the two change identities.
