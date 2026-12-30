# A single inequality can pay both prices in full

**Adverse example.** On the original [weighted grid](../common-zero-columns/payments.md) at `9bc3d91b6bd208b052e71659a319eaf1ab943443`, take **any supplied** exact pair. There is an addition costing $`O(D)`$ inequalities per side with each of the following properties.

* One slot can take **both entire budgets** on the first prefix, simultaneously over every selector and ordinary length, at two distinct weight prices sharing an optimizer. Its average load in the parent's sense is $`\Theta(n^2)`$.
* A fractional choice gives $`\Theta(D)`$ independent active readings of load $`\Theta(n^2)`$ on almost every tested row. Once this positive support is fixed, even signed reassignment in (18) of the parent must retain them. The readings can take arbitrarily close to the entire payment on their own lengths at both prices.
* The very same lift and column assignment also allow positive rows with all these particular slots unused. Thus a restriction to fixed active supports would lose a freedom of the actual problem.

Here $`t,r,p,q`$ are proportional to $n$. The two choices proving the first and second assertions are distinct. They use different rows of one common lift. The underlying auxiliary table is just a selector penalty and an array of single-item interval sums. This argument assumes no cheap starting lift and pays for all additional slots. The [long-interval control](intervals.md) and this one are separate additions.

## The first prefix at every selector

Use the same common long template, all short tags, all original selectors and the restrictions of [the transfer](intervals.md#transferring-one-small-nonnegative-table). Now allow **every** array $`\mu\in[p]^{r\times q}`$, and all the independent weights $X$ in [the specified box](budgets.md#which-columns-are-fixed). For every selector take the panel with the first free anchor alone on, any ordinary category or $`d_1`$, and either no item or one item on. Include all these actual words in the original moment coordinates.

Besides the selector penalty the only nonzero slacks are on ordinary length $l$ with one item $j$ on. After division by the final step the entry is

```math
 a_{lj}=H_j(\mu_{lj})-H_j(1)=\sum_{2\le a\le\mu_{lj}} X_{aj}.         \qquad (12)
```

Indeed $`A_l(1)=0`$. The other items are optimal at zero, and the two entries at reference length $`d_1`$ tie. On the chosen selector these are the **actual** slacks at the chosen optimizing translate, with no subtractive correction. One flipped word accounts for the entire difference (2).

Use selector indicators and $`x_{lj}`$, the indicator of ordinary length $l$ with just item $j$ on, as the columns in (11). Selector prices pay only the penalty of the preceding restrictions. Use prices (12) on the $x$ coordinates, multiplying by the step. All $x$ prices are zero before this refinement. This costs $t+rq$ slots. Apply the transfer, with the same extra segment for coincidences. It gives a full identity after adding the same two polytopes to both terms. There is one preimage for every distinct sum, including losing translates. The listed panel and earlier prices need no knowledge of the unknown original negative winners.

In the homogenized lift append redundant nonnegative coordinates by equations

```math
 c_j=\sum_l x_{lj},\qquad
 z_{kj}=\sum_l B_{kl} x_{lj},\qquad
 B_{kl}=(1-\eta)\mathbf1\{k=l\}+\eta/r,\quad 0\lt\eta\le 1/(8p).
                                                                        \qquad (13)
```

Pay one additional inequality for each. Each row and column of $B$ sums to one. The total extra cost including the transfer is at most $2D+4+t+2rq+q$ per side. These constraints do not alter either projected set. They allow different exact positive payments on the **same** lifted columns.

## First choice of prices

At each weight row set $`m_j=\min_l a_{lj}`$. Use $`m_j`$ on $`c_j`$ and $`a_{lj}-m_j`$ on $`x_{lj}`$, with zero on the $z$ coordinates. This is an exact nonnegative replacement, simultaneously for the whole price family. If all tags for one item are two, that one $`c_j`$ pays precisely $`X_{2j}`$ at each ordinary length in every selector refinement. Take two distinct weights varying this price inside the same negative optimizer patch. The same slot pays both entire slacks at the same losing sum. In fact (3) attains its overlap upper bound for **all** scales there. Any shared original negative optimizer of two different tag arrays also works with the prescribed endpoint of the addition. For example with the singleton original negative term this holds for all tags, without any claim of small original positive size.

If some length has tag one, then $`m_j=0`$. The slot is free to vanish even when another length has a positive entry. Going from all twos to tag one at the tested length itself gives three ties followed by four and forces zero overlap on that test. Alternatively retain the same tags and change only the positive allocation. At one row use $`m_j`$ as above and at a second use any fraction of it, including zero, returning the rest to the individual prices. All slacks and ties stay the same. Thus neither common activity nor the disappearance of a coefficient at an otherwise positive entry is an invariant.

## A fractional choice on the same columns

Call $j$ eligible at $`\mu`$ when every $`\mu_{lj}\ge2`$. At ineligible items use the original $x$ prices. At eligible items instead use only the following $z$ prices, where $`\bar a_j`$ is the mean over lengths,

```math
 b_{kj}=\frac{a_{kj}-\eta\bar a_j}{1-\eta}.                              \qquad (14)
```

All are strictly positive since $`a_{kj}\gt1/2`$ and $`\eta\bar a_j\lt3/16`$. Their mean is $`\bar a_j`$, so $`\sum_k B_{kl}b_{kj}=a_{lj}`$. The same identity holds on the whole auxiliary lift by (13). This changes no assumptions on fibers or on prices outside the specified rows. In particular it does not make a new allocation for the second member of a comparison. On an eligible item the diagonal term at length $l$ pays at least $`a_{lj}-\eta\bar a_j`$. Its fraction is at least $`1-3p\eta`$. Take $`\eta`$ as small and positive as desired. Each other positive slot at that item also pays strictly at this length. Inverse rescaling of any slot preserves all these amounts.

## What survives signed reassignment

Use the parent's [definition of load (19)–(20)](../common-zero-columns/payments.md#counting-payments-after-reassignment). At each grid choose one price patch and optimizing translate per array as in the transfer. At a cell $`(l,j)`$ with tag one choose all other items zero. All four words in (2) then belong to the panel and tie. Make arbitrary legal choices at the remaining cells. Denote the resulting vectors by $`u^\lambda_{lj}`$, where $`\lambda`$ is the array giving the ties. For each tested $`\mu`$ allow **any** signed map on its positive slots that sends these vectors to

```math
 P_j(\mu_{lj})-P_j(\lambda_{lj}),                                      \qquad (15)
```

where $`P_j(h)`$ has ones in the first $h$ positions of column $j$ and zero elsewhere. Such maps exist at generic rows by the parent price-patch argument. They can also be obtained here by varying the prices in a fixed open patch. All new allocations on a fixed array are linear in $X$, since the minimum in the first choice uses the smallest tag. Old multipliers require no regularity.

Consider just $`\lambda`$ with all entries one. All four columns at each cell use an identical old lifted point and segment point. The selector indicators cancel. On the $x$ coordinates the result is exactly a unit at $`(l,j)`$. It gives a unit on $`c_j`$ and the $l$-th column of $B$ on the $z$ coordinates for $j$. All other auxiliary inequalities, including box constraints, have zero price in our tested rows. A slot positive at $`\mu`$ vanishes on every $`u^\mu_{lj}`$ individually by the four ties.

* For the first choice and eligible $j$, take a length minimizing $`a_{lj}`$. Its individual slot has zero price. Only $`c_j`$ can supply entry $`(2,j)`$ of (15), so its multiplier there is one. This same coordinate pays on the changes $`u^\lambda_{lj}-u^\mu_{lj}`$ at **all** ordinary lengths.
* For the fractional choice and eligible $j$, the corresponding multipliers $`w_k`$ on $`z_{kj}`$ must satisfy $`\sum_k B_{kl} w_k=1`$ for every $l$. The matrix acts by one on constants and $`1-\eta`$ on their zero-sum complement. Hence every $`w_k=1`$. Every one of these slots pays on **all** lengths since every entry of $B$ is positive. They are independent on the span of the mixed vectors by the same invertibility, separately for each item.

For uniform independent tags, eligibility has probability $`\beta=(1-1/p)^r`$ bounded away from zero. Consequently each indicated slot has load $`tr\beta=\Theta(n^2)`$ for the fractional choice, or for $`c_j`$ under the first choice. This is the sum over selectors and lengths averaged over arrays, also allowing any distribution of the outer labels. No independence between prices at distinct selectors is needed. In a single array the eligible item count is binomial with mean $`q\beta`$ and variance at most $q$. Thus with probability $`1-o(1)`$ the fractional choice forces $`\Omega(rq)=\Omega(D)`$ independent active readings with that load under every allowed signed reassignment on the fixed positive supports. Distinct slots here have distinct column readings. Splitting interchangeable copies would not supply this independence.

Returning to the direct $x$ prices turns off every displayed $z$ and $c$ slot. The original lift can also carry other necessary work. The construction achieves only order $D$ independent readings of this kind and gives no bound on how the full order $`D\log D`$ from the parent can be served. In particular it does not show that minimum representations share these particular slots or that a common summand cannot be removed.
