# Why raising the normalized product can cost a full logarithm

Use [the array](array.md), including the fixed permutations, the event $E$ and $`k=4b=4s^2`$. All results below apply to both the complete grids and the graph without four-cycles. The partitions considered here are **new** partitions of all $P$ labels, with arbitrary intersections.

Fix $`d\ge1`$, $`C\ge1`$, $`\epsilon\gt0`$ and $`\rho\gt0`$, all constant. In $d$ new partitions with part size at most $`Ck`$, write $`B_j(i)`$ for the part containing $i$ in partition $j$. The cost of a collection is the sum of its part sizes. A label qualifies if
```math
\prod_{j=1}^d\frac{|B_j(i)|}{4Ck}\ge k^{-1+\epsilon}. \qquad (3)
```
At a pivotal deletion a zero certificate is a set of absent labels sufficient to keep the conjunction low under all completions. Say the system succeeds on an accepted word if $`\rho P`$ distinct qualifying pivotal labels each have a zero certificate at deletion covered at cost at most $`Ck`$. **Each deletion may use its own collection of parts**.

**Claim.** Uniformly over the new systems, for large sizes,
```math
\Pr(\text{success}\mid E)\le \exp(-\Omega_\rho(R\ln k)). \qquad (4)
```
Constants in the size threshold can depend on all the fixed parameters. In particular replacing the given support covers by more suitable partitions satisfying [the earlier hypothesis](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/overlap.md#statement) can cost a logarithmic term of the very order one wants to save. The statement includes applying that hypothesis just to a subset of the requirements breaking at the designated deletions.

## A counting lemma on the probe stars

For fixed $`0\lt\eta\le1`$ there are constants $`L,A`$ depending only on $`C,d,\eta`$ with the following guarantee. Call a part tiny if its size is less than $L$, medium from $L$ through $`As`$ inclusive, and large above that. Let $Z$ be **any fixed** subset of at least $`\eta b^2`$ first-copy labels each lying in at most one medium part across the partitions. For some direction, rows or columns, there is a fixed subset $`D\subseteq Z`$ and a number $`\gamma\gt0`$ depending only on $`\eta`$ with the following property. Put $`T_e`$ equal to the union of the probe stars of variant $e$ in that direction. Outside a list of at most $`m+O_{C,d,\eta}(b)`$ variants, where $`m=\lceil b(\ln u)^2\rceil`$,
```math
|D\cap T_e|\ge\gamma b,\qquad
\left|D\cap T_e\cap\bigcup_{B\in\mathcal F}B\right|\le\gamma b/16 \qquad (5)
```
for **every** collection $`\mathcal F`$ of non-tiny parts of cost at most $`Ck`$. The exceptional list is determined before the word is seen.

To prove this put $`\gamma=\eta^2/72`$, $`\tau=\gamma/(128C)`$, $`\xi=\tau^2/14`$, $`A=1/\xi`$ and $`L=\lceil 6d/(\eta\xi^2)\rceil`$. In a medium part $B$, at most $`1/\xi`$ original rows and $`1/\xi`$ original columns can each contain more than $`\xi |B|`$ of its labels. At most $`\xi^{-2}`$ labels in that part are in both such a row and such a column, by simplicity. Discard these labels over all medium parts. The total loss is at most $`dP\xi^{-2}/L\le\eta b^2/3`$. In a large part every star contains at most $`s\le\xi |B|`$ labels. Assign each remaining label of $Z$ a direction with small intersection for its one possible medium part, arbitrarily if it has none. At least $`\eta b^2/3`$ labels get the same direction eventually. Take these for $D$. In particular, for every non-tiny part $B$ and every star $S$ in this direction,
```math
|D\cap B\cap S|\le \xi |B|.
```

The stars with at least $`\eta s/6`$ labels of $D$ have density at least $`\eta/6`$. Property 2 of [the lists](array.md#fixing-the-lists) shows all but at most $m$ variants hit at least $`\eta s/12`$ such stars. This gives the first inequality in (5) with $`\gamma=\eta^2/72`$.

Fix a non-tiny part $B$. Weight the stars by $`w_S=|D\cap B\cap S|/|B|`$. Their total weight is at most one and their maximum weight is at most $`\xi`$. Suppose $q$ variants have $`|D\cap B\cap T_e|\ge\tau |B|`$. If $`n_S`$ counts these lists through $S$, then
```math
q^2\tau^2\le \left(\sum_S w_S n_S\right)^2
\le \sum_S w_S n_S^2\le q+7\xi q^2 . \qquad (6)
```
The last step counts ordered pairs of lists, using property 1. Thus $`q\le 2/\tau^2`$ for large sizes. Sum the sizes of such heavy parts over all variants. The result is at most $`2dP/\tau^2`$. Except on $`O_{C,d,\eta}(b)`$ variants, heavy parts contribute at most $`\gamma b/32`$ of this size per variant. Other parts in any one allowed collection contribute at most $`\tau Ck=\gamma b/32`$ labels of $`D\cap T_e`$. This completes (5).

## From probes to deletion certificates

Apply (5) to the qualifying first-copy labels. We can assume there are at least $`\rho b^2`$ of them, since only $`o(P)`$ second-copy labels can be pivotal. For $`\epsilon\ge1`$ the product is too small, so assume $`0\lt\epsilon\lt1`$ and take $`\eta=\min(\rho,1)`$. Every qualifying label has all part sizes at least $`4C k^\epsilon`$. Two parts of sizes at most $`As`$ would give a product at most $`(As/(4Ck))^2=o(k^{-1+\epsilon})`$ since the other factors are at most one. Thus the chosen $Z$ meets the lemma and **no tiny part can contain a label of $D$**.

For a fixed nonexceptional variant at least $`\gamma b`$ first-copy labels are in $`D\cap T_e`$. Say this variant is deficient at the word if fewer than $`\gamma b/4`$ of those labels are zero. Outside an event of probability $`\exp(-\omega(b\ln b))`$, fewer than $`c b`$ nonexceptional variants are deficient, for any fixed $`c\gt0`$. Indeed for a specified selection of $`\lceil cb\rceil`$ variants the sum of occurrences is at least $`c\gamma b^2`$. Each label occurs at most $u$ times, since we use a single direction. The number of zero occurrences is a weighted sum of independent fair indicators. The sum of squared weights is at most $u$ times the sum of weights, so the lower tail is bounded by $`\exp(-\Omega_{c,\gamma}(b^2/u))`$. This follows by multiplying the centered exponential moments $`\cosh(tw/2)\le e^{t^2w^2/8}`$ for weights $w$. Sum over at most $`2^{bu}`$ selections. No independence across variants has been assumed.

A regular pivotal deletion breaks just its own active variant, by [the mass proof](array.md#actual-deficit). A zero certificate must force that very variant low. Indeed the maximum completion preserving the specified zeros dominates the deleted word, on which all other requirements are high. Thus the certificate forces every probe threshold of the active variant low. In a regular probe star it needs at least $`s-t_j+1`$ zeros and hence omits at most $`O(s^{3/4}+u)`$ of that star's original zeros, even if the deletion belongs to the star.

The probes here need not all be regular. To control the irregular ones, it suffices to bound the number of variants that meet many of them. This requires a separate estimate because the word can select the variants. Suppose $`\lceil cb\rceil`$ variants each meet at least $`\gamma s/16`$ irregular probe stars in the chosen direction. At least $`c\gamma bs/(16u)`$ distinct stars must be irregular. A given star is irregular with probability at most $`2\exp(-\sqrt s/2)`$, independently within one direction. A binomial union bound at this many stars has log probability at most
```math
-\Omega_{c,\gamma}(bs\sqrt{s}/u)=-\omega(b\ln b).
```
Indeed the log of the choice count per selected star is $`O_{c,\gamma}(\ln u)`$ and $`\sqrt{s}=u`$. This also works with the fixed choice of $D$ and direction.

Outside these exceptional word events, a nonexceptional variant that is neither deficient nor meets that many irregular stars requires at least
```math
\gamma b/4-\gamma b/16-O(s(s^{3/4}+u))\gt\gamma b/16
```
original zeros from $`D\cap T_e`$ in any such certificate. This contradicts (5).

## Charging the list

Take $`c=\min(\rho/10,1/100)`$. Apart from the negligible events already estimated, success requires at least $`4cb`$ distinct active variants, each with one certified regular deletion. This follows by discarding the $`o(P)`$ irregular or private pivotal labels and using at most $b$ labels per bundle. Fewer than $`cb`$ variants of each of the two word-dependent kinds can escape the argument. Thus at least $`a=\lceil cb\rceil`$ active variants lie in the **fixed** exceptional list of size $`O_{C,d,\rho}(b(\ln u)^2)`$. Choose these variants with distinct bundles, at cost $`\exp(O_{C,d,\rho}(b\ln\ln u))`$ by the binomial coefficient bound.

For each of them the rank and private defect are now prescribed, costing at most $`C_1/(u\sqrt b)`$ per bundle. At $E$ at least $`(1/2-o(1))b`$ bundles in total have to hit some rank and its defect by (2), including the prescribed ones. Each additional specified bundle costs at most $`C_1/\sqrt b`$. The necessary tests are independent across bundles. Sum over $`2^b`$ possible sets of additional bundles and divide by the mass (2). The log of the conditional probability is bounded above by
```math
-a\ln u+o(b\ln b)=-\Omega_\rho(R\ln k),
```
using $`\ln u=(\ln b)/4`$. This proves (4).

## What can be chosen adaptively

A fixed list of $N$ systems costs $`\ln N`$ by a union bound in (4). More generally take $X$ uniform on $E$ and choose a system $J$ by any rule depending on $X$ with success probability $`\theta`$. Under the product of the marginals of $`X,J`$ the same test succeeds with probability at most $`\exp(-c_1 R\ln k)`$. Taking relative entropy on the two outcomes gives
```math
I(X;J)\ge \theta c_1 R\ln k-\ln 2 .
```
This charges producing a system for the original certificates. It does not bound adaptive restrictions that actually change what remains to be certified. In this example exposing the private bits first is legitimate. Given them, the first-copy bits remain fair and independent under the original product law. The highest index with a private defect and low probes need not yet be known. The unconditional count (2) explicitly pays for all possible indices and uses only the necessary rank and defect tests. No assignment of a likely index on an unknown word is free.
