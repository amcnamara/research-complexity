# Holding the ladder fixed and changing feedback

The [limited menu](construction.md) has a different price from either endpoint on this same graph. Keep the word, timing of the question, noise, maximum path charge and report unchanged. Let $`T_1`$ use just a fixed list and $`T_2`$ allow an arbitrary second list selected from the first replies. With $`U=\sqrt{3L\ln L}`$ and $`c=\log_3(2/\sqrt3)`$, we obtain the following additional author bounds.

```math
\lim_{n\to\infty}T_1/m
=\frac{2L-\tfrac12\log_3 L}{2c}+O(1),\qquad
\lim_{n\to\infty}T_2/m
=2L+(1+o(1))U .
\qquad (16)
```

The expansions are as $`\eta\downarrow0`$. Only the second-order lower bound for unrestricted two lists will need the full [earlier binary batch lemma](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/batch.md#what-two-lists-cost-for-one-hidden-sign) at `c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28`.

## One fixed list

In [the parity test](converse.md#a-parity-test-with-independent-posterior-signs), condition initially only on tapes and the revealed rung and anchor truths. With fixed counts the expected biases still multiply, now averaging all replies. Thus (6) and (7) hold with $`g_{\ell i}`$ replaced by the fixed-count Bayes error $`p(k)`$ at each crossing. This is $`\Pr(S_k\lt0)+\Pr(S_k=0)/2\asymp3^{-ck}/\sqrt{1+k}`$ by the central binomial masses.

Put $`K_0=(2L-\tfrac12\log_3 L)/c`$. For counts $`k\lt K_0`$, we have $`p(k)/\eta^2\gtrsim3^{c(K_0-k)}`$. Outside overflow, taking logs as in (9) gives

```math
K_0\le k+O\big(1+\ln(1/w_i)+w_i p(k)/\eta^2\big).
```

Inside overflow charge $`K_0`$ outright. By (7) this costs only $`O(nL\ln B)=o(m)`$ overall. The other errors sum to $`O(m)`$ as before. This proves the first lower bound.

Use [the same preliminary fit](construction.md#the-two-lists) with $`t=\lceil(K_0+C)/2\rceil`$, one vote per interior rung and no second list. A horizontal mistake requires a pair of span $j$ with $`S_{2t+j}\le0`$. The tail is at most $`A3^{-c(2t+j)}/\sqrt{2t+1}`$. Sum over at most four partners per span and all crossings of a row. Choosing $C$ large makes the error at most $`\eta/32`$ including strong failures. Compression and the limit argument are unchanged.

## Two lists without the menu bound

For a lower bound pick a uniform ladder and crossing in the original [suffix experiment](converse.md). With the extra truths we have one fair sign. As in that experiment, its first count is chosen before its replies. Nonincident measurements have laws independent of this sign given the design and history. Equivalently reveal all other signs initially to the hypothetical test, leaving the original strategy unchanged. The crossing posterior at each leaf remains the same. Consider a modified binary experiment only to apply the earlier lemma.

If the selected crossing has $`s_i\lt B/L^2`$ or its first history is in $`D_{\ell i}`$, append $`\lceil3L/c\rceil`$ independent direct copies to its second batch. The selection of these extra copies requires no second-reply information, since overflow uses the **conditional expected** risks. The expected increase is $`O(L(L^{-2}+\ln B/B))=o(1)`$ by (7). In these cases the new copies alone have error at most $`\eta^3`$. Elsewhere $`w_i\ge L^{-4}`$ and the mean risk contribution is $`O(L^4/B^2)`$ by (7) divided by $`B-1`$ and rescaled. This gives average Bayes risk $`O(\zeta)`$ with $`\zeta=\eta^2L^4`$.

Apply [equation (1), two batches](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/batch.md) with this $`\zeta`$ as the small error parameter. Its nominal log is $`2L-4\log_3 L`$, and its moderate deviation term is asymptotic to $U$. Thus

```math
T_2/(n(B-1))+o(1)\ge4L+(2-o(1))U .
```

The extra copies belong solely to the binary comparison, and their expected cost has been included. For just the leading term one can also use the [spaced suffix argument](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/converse.md#which-alternative-words-to-test). Flip the same suffix on both rows, project to top-row errors and count both horizontal edges at the chosen crossing. The suffix still has one unknown location. The bounded divergence budget on top-row errors and the likelihood identities there give $`4L-O(1)`$ reads per crossing on average, now even for arbitrary sequential sampling.

For the matching two-list upper fix $`\xi\gt0`$. Use the pair procedure with

```math
t=\lceil 2L+(1+\xi)U\rceil,\qquad r=\lceil\sqrt L\rceil,\qquad h'=2L+3\log_3 L ,
```

taking $r$ votes on each interior rung and using threshold $`h'`$. Use the same strong counts and span cutoff $D$ as before. Each pair now has $`2t+rj`$ scores at span $j$. For an unrequested error of span at most $D$, (11) and $`\mathbb E 3^{-S_k}=1`$ give probability at most $`3^{-h'}`$ per candidate. Even $`O(D)`$ partners cost $`o(\eta^2)`$. For longer spans the second term of (14) still suffices. A preliminary error near a fixed edge costs $`O((D+1)3^{-2ct})`$ by (12), exponentially small in $L$.

For requests in the correct neighborhood, let $`k=2t`$, $`z=k/2-h'`$ and $`\theta=4z/(3k)`$. Write $`M(\theta)=\tfrac34e^{-\theta}+\tfrac14e^\theta`$. Then $`\ln M(\theta)=-\theta/2+3\theta^2/8+O(\theta^3)`$ and

```math
\Pr(S_{k+rj}\le h')\le
e^{\theta h'} M(\theta)^k M(\theta)^{rj},\qquad
\ln\!\big(e^{\theta h'}M(\theta)^k\big)
=-2z^2/(3k)+O(k\theta^3).
```

Since $`z\sim(1+\xi)U`$, the first factor including $`M(\theta)^k`$ equals $`L^{-(1+\xi)^2/2+o(1)}`$. Moreover $`r\theta\to\infty`$ and $`M(\theta)^r\to0`$. The geometric sum over all spans costs a bounded factor. The mean fresh reads per site are $`o(U)`$ after multiplying the request probability by $`g=O(L)`$. Here $`r=o(U)`$ as well.

Use no grouping. Cap the second total at the ceiling of $n$ times the largest expected fresh cost of one ladder over its truths plus $m$ extra reads. This decision uses only first replies. Bounded independent counts across ladders again give abort probability at most $`\eta/32`$ at fixed slack for large $n$. The same report fits. Let $`\xi\downarrow0`$ after taking the limits to conclude (16).

## Asking early

With the index known in advance put $`s=B+1`$ and $`L_s=\log_3 s`$. A shortest path plus its anchor uses at most $s$ distinct quantities. The [early two-batch argument](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md) gives the maximum read cost divided by $s$ as

```math
2L_s+(2+o(1))\sqrt{(3/2)L_s\ln L_s}
```

for either two-list model. For the upper bound, request strong second votes on a subset of this path as in that argument, with an empty list on abort. The number of second lists even across all indices is at most $`m2^s`$, eventually within the menu for each fixed slack. One report bit suffices. For the lower bound choose the opposite corner. Make bits constant on each diagonal of fixed row plus column, and other ladders zero. The corner answer is the XOR of $s$ independent fair bits, the upper left bit and the successive diagonal differences. Each useful observation is a copy of one such bit. These are exactly the hypotheses of the earlier parity lower bound. This matches the early path scale of the [spaced example](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/construction.md#when-the-observer-knows-the-index-first) even though the late model has many overlapping cuts.
