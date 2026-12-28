# Two first lists and the same later rule

Write $`h=n/8`$ and let $D$ denote the direct record of $`2h`$ pairs. Use either [code for that record](labels.md). The first label selects a set $U$ of ladders on which to use the cheaper first design. Its size is fixed across labels. The only failure we will permit in this designation is that some member of $U$ is outside the endpoint set $`S(D)`$, an event the observer can recognize from the two labels at selection.

## Designation before paid reads

* **Joint code.** The first group number in (3) identifies $`S(D)`$. Take $`U=S(D)`$, exactly half the ladders. Coverage is certain. The first design ignores any other information carried by this number. In particular it need not determine the partners.
* **Direct disclosure.** Take all $`n/4`$ endpoints of the first $h$ pairs and, in the inherited order on the $`q=3n/4`$ remaining ladders, a prefix of length $`a=\lfloor(\gamma-\beta)q\rfloor`$ with $`\gamma=1-\sqrt{2/3}`$ and $`0\lt\beta\lt\gamma`$. Use the direct second label to learn the next $h$ pairs. They cover the residual prefix exactly when at most $`h=q/6`$ residual pairs touch it. Indeed the least-unmatched rule processes every pair touching a prefix before any pair disjoint from it.

Conditional on any first direct record, the residual matching is uniform. Write $X$ for the number of pairs incident to the prefix. Counting internal pairs gives

```math
\mathbb E X=a-\frac{a(a-1)}{2(q-1)},\qquad
\frac{\mathbb E X}{q}\longrightarrow
(\gamma-\beta)-\frac{(\gamma-\beta)^2}{2}\lt1/6,\qquad
{\rm Var}(X)=O(q). \qquad (14)
```

For the variance, each of the $`\binom a2`$ possible internal edges has probability $`1/(q-1)`$. Overlapping edges have nonpositive covariance and for disjoint edges the covariance is $`1/((q-1)(q-3))-1/(q-1)^2=O(q^{-3})`$. Since $X$ equals $a$ minus the number of internal edges, the variance bound follows. Chebyshev therefore gives a coverage failure probability at most $`\eta/32`$ for sufficiently large $n$ at fixed slack and $`\beta`$. Stop after the paid first list on failure. Send a fixed legal report on every abort.

## A single menu for all labels

We specify the inputs to [the earlier construction (20)–(21)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/optimum.md#a-fixed-first-list-for-the-direct-label). Write $`b_0=B-1`$, $`r=\lceil L\rceil`$, $`b=\lfloor b_0/r\rfloor`$ and $`g=\lceil4L/\log_3(2/\sqrt3)\rceil`$. Split crossings into $b$ blocks, all of length $r$ except the last which takes the remainder as well. Use $g$ first votes on each anchor and every block boundary rung. Take the following repetitions of **each** horizontal edge,

```math
t_j=\left\lceil(a_jL+100\log_3 L)/2\right\rceil,\qquad
j=V\ \text{in }U,\qquad j=I\ \text{elsewhere}. \qquad (15)
```

At selection both labels together specify $D$. On coverage success, for each pair in $D$ use $`t_V`$ of the votes on each horizontal edge of both members and XOR the two hints. Their flip cancels. For an endpoint outside $U$, discard the surplus $`t_I-t_V`$ votes while still paying for them. All ladders outside $`S(D)`$ have $`t_I`$ votes and use the single-ladder rule. The latter needs only the individual crossover and independence from that ladder's paid noise. We never reveal the choice of design to the reader.

In detail, use the [block fit and request rule](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md). Fit both rows minimizing disagreement with votes subject to their boundary rung constraint. A unit is either a disclosed pair or one remaining ladder. Compare its combined fitted top displacement to its combined hint. Request the entire unit on disagreement or if some block displacement can be changed with score loss at most $`wL`$. Otherwise request blocks with such loss at most $`xL`$. Use the [visible or independent row](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) respectively. Buy $g$ fresh votes on each horizontal edge requested and use the strong votes in place of those fits. Integrate from the anchors and boundary rungs to estimate the word. The exact late side information can be ignored.

Set $`H=\lfloor m\sqrt\eta/(16L)\rfloor`$. Before seeing **either** label, include every list naming at most $`\lfloor n/L\rfloor`$ whole ladders and at most $H$ further blocks. Use a fixed address order with the prescribed repetition count. This contains the empty list for stops. Each pair request counts as two ladders. The menu names no partners and has binary log size at most

```math
n+H\log_2({\rm e}nb/H)\le\lfloor m\sqrt\eta\rfloor . \qquad (16)
```

Indeed $`H\le nb/2`$, $`\log_2({\rm e}m/H)\le2L`$ and $`n=o(m\sqrt\eta)`$ in the stated regime. Stop before any second reads on cap overflow. With $`s_n=|U|/n`$, every path including aborts costs at most

```math
2nb_0(s_nt_V+(1-s_n)t_I)
+ng(b+2)+g(2b_0\lfloor n/L\rfloor+4rH).
\qquad (17)
```

The last two terms are $`O(m)`$. In particular there is no charge proportional to the number of possible first lists. We bound the actual joint cost including the discarded replies on each path.

## Pointwise error and precision

Fix a word, site and matching on which coverage succeeds. Before imposing caps the [unit estimates (9)–(10)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-cost-of-hidden-simultaneous-mistakes) give error $`o(\eta)`$ for the estimated site. Each unit requests whole replacement with probability $`o(1/L)`$. Each block contributes at most $`O(L^{-8}\sqrt\eta)+O(B\eta^4)`$ to the expected number of individual requests. These estimates hold for any membership in $U$ consistent with coverage since all surplus votes are ignored. The means are below half the caps eventually. Group both singles of each undisclosed true pair together for the variance bound. Distinct true pairs give independent contributions bounded at each fixed slack. Thus overflow costs at most $`\eta/32`$ probability for large $n$, uniformly in the successful matching and word. No local estimate is conditioned on passing those caps.

Use the [one masked and cyclically shifted Hamming cover](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-late-report) on the entire estimate with independent public coins. Its relative radius is $`1/3-\eta/4`$. Its padded index fits the fixed floor $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$. The additional error at each fixed site is at most that radius. Neither a flag nor a label is transmitted. Summing coverage failure, overflow, local error and this radius gives at most $`3\eta/32+1/3-\eta/4\lt1/3`$. This is a bound for every word and site fixed before the randomness.

By (15) and (17), $`T/m\le(s_nv+(1-s_n)i)L+O(\log L)`$. For the joint code $`s_n=1/2`$. For the direct code take $`\beta=1/L`$, fixed during growth in $n$. Then $`s_n=1/4+3\gamma/4-O(1/L+1/n)`$. Combining with [the lower bounds](converse.md) yields, for an absolute constant $K$, every sufficiently small $`\eta`$, then every sufficiently large multiple of eight,

```math
\left|T_{\rm joint}/m-c_{\rm joint}L\right|\le K\log_3 L,
\qquad
\left|T_{\rm dir}/m-c_{\rm dir}L\right|\le K\log_3 L . \qquad (18)
```

The same direct bracket holds for the best late channel following exact direct early information. These estimates compare the leading coefficients using either inner lower or upper limits. They leave convergence of each unscaled fixed-slack price open.
