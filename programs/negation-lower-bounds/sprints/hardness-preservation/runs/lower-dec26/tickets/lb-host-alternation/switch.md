# Fixed alternatives cannot give the simultaneous certificate

**HOST · family · method obstruction.** The next case from [the adjacent test](https://github.com/amcnamara/research-complexity/blob/e642dad1b6411e67b512f135e548d5fa10ac57af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/result.md#boundary-of-the-result) allows an AND of requirements. Each requirement is an OR of independently selectable branches. Each branch is a conjunction of mixed clauses as before. We show two failures on the actual seed.

* An entire active AND may need **all** remaining image positions, even after paying for the background. The former small-certificate conclusion for one branch cannot apply to that AND.
* Even allowing any number of fresh additions, **no** selection of alternatives at the original word has to survive a single deletion. This can happen when the **answer** survives every deletion with one fresh addition.

These are separate from a lower bound against switching alternatives at the new input. All constructions below are exact on the cube, use only raw OR clauses, and fit one ambient polynomial degree over **all** addresses. Binary AND and OR cost one per gate, sharing is free, and no NOTs are used.

## Counting within the allowed layers

Use $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, and the [fixed image predicate and parameters](https://github.com/amcnamara/research-complexity/blob/7209ab43ff79c7d27b4b482eb0ad2ce4bfc67c3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/exchange.md#parameters-and-access). Let $`T_p(X)=[|X|\ge p]`$. We allow an arbitrary subset of the $m$ bits as the domain of a count. Split into at most $`b=\lceil m^{1/3}\rceil`$ groups, each split into at most $b$ blocks of size at most $b$. For group counts $`x_i`$ and group sizes $`s_i`$,

```math
T_p=\bigwedge_{\substack{0\le a_i\le s_i\\[0pt]\sum_i a_i\lt p}}
\bigvee_i [x_i\ge a_i+1].
```

Indeed if total weight is too small, its own count vector witnesses failure. Otherwise no vector of smaller total can dominate it. Within group $i$ each displayed threshold is an OR over block quota vectors of total at least $`a_i+1`$, bounded by the block sizes, of the AND of the corresponding block thresholds. The actual vector witnesses acceptance, and any successful quotas imply acceptance. Finally on $e$ bits a threshold at $j$ for $`1\le j\le e`$ is an AND of the ORs on all $`(e-j+1)`$-sets. Empty ANDs and ORs mean true and false. Collapse adjacent operations of the same kind. The four layers from the top are AND, OR, AND, OR, precisely the required form.

Even paying separately for every occurrence in the expansion, the size per count is at most $`m^{O(1)}(m+1)^{2b}2^b`$. This is $`2^{O(m^{1/3}\log m)}=n^{o(1)}`$ since $`m=\Theta(L^2\ell^3)`$. All $`m+1`$ totals and all single-position omissions still have that bound. The use of block counting is standard. Compare [The Composition Complexity of Majority, §1.2, p. 19:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.19/LIPIcs.CCC.2022.19.pdf#page=3). We give the quotas to check the polarity, order of the layers and price here.

Already one requirement can lack a small blocker. On $`s=\lfloor L^{3/2}\rfloor`$ bits, two subdivisions suffice for an OR of CNFs, using $`\lceil\sqrt s\rceil`$ blocks and at most $`2^{O(\sqrt s\log s)}=n^{o(1)}`$ gates. At any input with $`a\le s/2`$ ones there, the count at $`a+1`$ rejects. Every zero certificate has size at least $`s-a`$, since leaving any further zero free allows acceptance. This exceeds $`k=\Theta(L\ell^{3/2})`$. One list of counts covers every such $a$. In particular on any background of size below $`m/4`$, partition into complete $s$-sets and a remainder. Some complete set has at most half ones eventually. This example defeats a uniform blocker estimate for the new ORs, which would need size $`o(m/k)`$ in the previous [tree argument](https://github.com/amcnamara/research-complexity/blob/0ea64814656fbc378e1ccecc730281f30c638f5c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/schedule.md#choosing-the-image-after-the-backgrounds).

## All losses can require a switch

For $`1\le p\le m`$ implement the **same count** by

```math
T_p(X)=\bigwedge_{v=1}^m \left(x_v\lor T_p(X\setminus\{v\})\right).
\qquad (1)
```

If $`|X|\lt p`$, choose any absent $v$ to see failure. If $`|X|\ge p`$ every conjunct passes. In the field indexing, relabel positions by $`1,\ldots,m`$. Distribute $`x_v`$ into every outer requirement in the count on the remaining bits. Each such requirement gets one extra singleton branch. This fits the same price even if repeated separately for all $`p,v`$.

Take **any** input of weight exactly $p$. For every present $v$, some requirement in its omitted count is false before the extra singleton branch is added. Thus **every** selection of one true branch per requirement must use $`x_v`$ there. Even if one keeps *all* originally true branches in that requirement, none survives deleting $v$ with any additions away from $v$. Yet every exchange with at least one fresh position has weight at least $p$, so every requirement passes again.

This applies on the entire [moving image schedule](https://github.com/amcnamara/research-complexity/blob/0ea64814656fbc378e1ccecc730281f30c638f5c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-adjacent/schedule.md#moving-through-true-words). Write $`X=P\cup K`$ with $K$ the remaining image points outside the current background. At its true words $`|K|\ge k/4`$. With $`p=|X|`$, even a **semantic** certificate for (1) on $`P\cup J`$ with $`J\subseteq K`$ requires $`J=K`$ by the count. The active requirements also force the literal switches just proved. This is a simultaneous list fixed before choosing the backgrounds or image. For the slow rank $`\lfloor |X|/\lceil L\rceil\rfloor`$, its actual even cuts have this behavior at their starting weights. There is no need to question the availability of cheap evens. The remaining difficulty is the odd comparison that distinguishes true and false words at nearby weights.

## Verification

[Quota.lean](Quota.lean) checks the two vector criteria and the scalar switch. Its axiom reports use `propext`, `Quot.sound` and, only for the scalar step, `Classical.choice`. [The finite control](quota.py) expands the layers on up to nine bits, using smaller fixed block sizes, and tests every count including the boundary constants. Run `python3 -B quota.py`. It checks 10238 counts, 4097 forced choices and 14846 exchanges with a successful switch. The gate bound and application to the seed are hand arguments.
