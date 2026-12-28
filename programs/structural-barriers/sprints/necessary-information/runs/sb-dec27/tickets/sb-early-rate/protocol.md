# Turning the cover into paid lists

Use the [boundary code (1)–(6)](cover.md) at $`r=1/2`$. Let $U$ be the half chosen by the first label. By the time of selection the observer knows every edge touching $U$. Write $D$ for that record. Its endpoints contain $U$ and either zero or two other ladders. The labels are computed from the matching, independently of all actual flips and paid noise. There is no uncovered branch. For larger rates use [the identical design with shifted bits](cover.md#moving-bits-earlier).

## First list and actual second rule

Keep the [notation in (7)](necessity.md). Let $`N=B-1`$, $`l=\lceil L\rceil`$, $`b_0=\lfloor N/l\rfloor`$ and $`g=\lceil4L/\log_3(2/\sqrt3)\rceil`$. On each ladder use $`b_0`$ blocks of $l$ column cuts each, putting the remainder into the last one. Take $g$ strong votes at the upper left and at every block boundary rung. Each horizontal edge has the following first count, chosen using only membership in $U$,

```math
t_j=\left\lceil\frac{a_j L+100\log_3 L}{2}\right\rceil,\qquad
j=V\ \text{on }U,\qquad j=I\ \text{outside }U. \qquad (18)
```

At selection, make each edge of $D$ a unit. XOR the two hints to remove the common flip. Use only $`t_V`$ horizontal votes on each member, even when its partner is across the cut. An outside member has $`t_I\ge t_V`$ votes available, and all surplus reads count. Process each remaining ladder singly with the independent-hint rule using its $`t_I`$ votes. It has the required flip marginal independently of its paid noise. Its unknown partner is also processed singly.

Apply [the parent request and estimation rule](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/construction.md#a-single-menu-for-all-labels). Minimize block disagreements subject to the relation between the two fitted row displacements imposed by the boundary rung votes. Inspect the cost increase needed to change a block's top displacement. Request an entire unit on disagreement with its combined hint or a gap at most $`wL`$ in any of its blocks. Otherwise request individual blocks with gap at most $`xL`$. Use [the visible or independent threshold row](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) for pairs or singles respectively. For requested horizontal edges take $g$ new votes each. Use the strong votes in place of the corresponding fits and integrate from anchors and boundary rungs. Late exact parities and further matching information may be ignored.

## Everything fits one menu and one path cap

Before **either** label, list all choices of at most $`\lfloor n/L\rfloor`$ whole ladders and at most $`H=\lfloor m\sqrt\eta/(16L)\rfloor`$ additional blocks, in fixed address order. Count both ladders of any whole pair request. Stop with the empty second list and a fixed report on overflow. No partner identities or half indices occur in the menu. Its log size in bits is at most

```math
n+H\log_2({\rm e}nb_0/H)\le\lfloor m\sqrt\eta\rfloor . \qquad (19)
```

Indeed $`H\le nb_0/2`$, $`\log_2({\rm e}m/H)\le2L`$ and $`n/(m\sqrt\eta)\to0`$ for large $L$ and then large $n$. Every path, even one paying unused first votes, has cost bounded by

```math
nN(t_V+t_I)+ng(b_0+2)
+g\left(2N\lfloor n/L\rfloor+4lH\right). \qquad (20)
```

Exactly $`n/2`$ ladders use each first count. This is why the first term stays the same when there are two crossing edges and $`n/4+1`$ visible pairs. The other terms are $`O(m)`$ since $`g,l=O(L)`$, $`b_0\le N/L`$ and $`L\sqrt\eta=o(1)`$. Dividing by $`mL`$ gives $`C+O(\log L/L)`$.

## Uniform pointwise control

Fix the word, requested site and matching. The designation and the record are now fixed. The [block estimates (9)–(10)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-cost-of-hidden-simultaneous-mistakes) give uncapped site error $`o(\eta)`$, whole unit request probability $`o(1/L)`$ and individual request expectation per block $`O(L^{-8}\sqrt\eta)+O(B\eta^4)`$. The estimates apply unchanged to a crossing pair because the surplus votes are discarded before using either member. The means of both totals are below half their caps for small slack. Group the two undisclosed singles of each remaining true pair together for variance only. Contributions from distinct true pairs are independent and uniformly bounded at fixed slack, so each variance is $`O_\eta(n)`$. The caps grow linearly in $n$ at that slack. Thus the union of the two overflow events has probability at most $`\eta/32`$ for sufficiently large $n$, uniformly in the fixed inputs. We use the uncapped error bound without conditioning on these events.

Use the [one masked and shifted Hamming cover](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-late-report) on the entire estimate, with independent public coins. A padded index at relative radius $`1/3-\eta/4`$ fits $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits for sufficiently large $n$. Its additional error at any fixed site is at most the radius. No abort flag or information about the labels is required. The site error is at most

```math
\eta/32+\eta/32+1/3-\eta/4\lt1/3 . \qquad (21)
```

The two small terms are overflow and uncapped local error. This holds even conditional on the matching and hence under the required averaging. Combining (20) with [the universal lower bound (17)](necessity.md#the-early-label-has-to-contain-information-about-the-matching) proves attainment at the exact half-bit rate.

## Site first control

If the site is given to the observer before any reads, the total leading cost for any split is $`B\log_3 B`$. Use [the parent site-first control](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/timing.md#giving-the-readers-site-to-the-observer-first). For the upper bound ignore the matching labels and take the shorter top-row route with the anchor, an optional rung and the late exact top parity. For the lower test put fair independent successive differences on levels of equal distance from the two top endpoints of the queried ladder, with an independent initial bit. Other ladders are zero. At the farthest bottom site the answer is the parity of $`\lfloor(B-1)/2\rfloor+2`$ noisy signs, while both endpoint parities are constant. The labels, matching and flip vector together are independent of these signs for every allowed channel, so can be supplied as auxiliary randomness in the [two-list parity lower bound](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md). The tape-only menu in that construction fits once $n$ grows at fixed slack. One report bit suffices.
