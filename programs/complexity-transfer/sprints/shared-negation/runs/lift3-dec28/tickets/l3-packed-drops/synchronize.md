# One word range for all the paths

**Candidate · circuit.** The [ordered experiment](packing.md) allows the products and all paths to change after the circuit has been fixed. We construct one full circuit whose covered positive labels lie in a single short interval. This bounds even the **cardinality of the union of integers** consumed by full drops between covered positives, irrespective of overlap. The same count covers disjoint certified drops with just one controlled endpoint. The method supports different ranks on the same raw inputs, with no layout name supplied.

## Combining local decisions

Use a common height $`H\ge1`$. At a leaf let a positive network compute the thresholds of an integer $`t\in[0,H+1]`$. On $`1\le t\le H`$ require a circuit that gives the correct decision on the two original closures when supplied both rails of the true index $t-1$. All its gates including guards must be AND and OR, with the index the only extra input. On an incorrect index no promise is made. A rank valid only with positive support $B$ and absence of a positive violation $E$ can use

```math
 t=\begin{cases}
 H+1 & E=1,\\[0pt]
 1+r & E=0,\ B=1,\\[0pt]
 0 & E=B=0,
 \end{cases}
 \qquad 0\le r\lt H .
```

Each positive cut at $j$ is $`E\lor(B\land[r\ge j-1])`$ for $`1\le j\le H+1`$. Other placements of the extreme values work whenever all cuts are positive and correctness holds at every interior value.

Connect the leaves by **any fixed binary DAG of maxima and minima**. Compute every cut at each node by the corresponding OR or AND. Let $T$ be the resulting root rank. The single selector will use only that rank. Suppose it gives $`d=T\in[1,H]`$. Evaluate all leaves at the same $d-1$, then combine their answers $`A_i`$ as follows at each binary node with child ranks $`t_i`$.

```math
 A_{\max}=\bigvee_i([t_i\ge d]\land A_i),\qquad
 A_{\min}=\bigwedge_i([t_i\ge d+1]\lor A_i).                      \qquad (6)
```

If a node has rank $d$, at a maximum only tied children can contribute, and at a minimum only tied children can veto. At least one child ties and induction gives the correct decision for every tied child, including under shared use. Values at other nodes are immaterial. This proves that **every interior root value is covered**, even when different inputs use different leaves and when both the ranks and the gates at the tied leaves disagree off the promise. A single inconsistent guess need not behave monotonically in the guessed index.

For example, take positive supports $`B_i`$ and positive violations $`E_j`$ and a possibly different local computation for each feasible pair $`B_i=1,E_j=0`$. For each $i$ take the minimum over $j$ of $H+1$ on violation and the interior local rank otherwise. Gate **all** its cuts by $`B_i`$, giving zero when inactive. Take the maximum over $i$. This handles the entire union of supports intersected with the union of upper domains. At least one support and one unviolated upper domain suffice. The testing burden is to cover **all compatible cross pairs**, including when a support and a top came from different proposed products. No requirement of additive padding along chains of comparable inputs enters (6).

## Full physical circuit and label set

Use $`[T\ge H+1]`$ as first NOT input. The second is its complement AND $`[T\ge1]`$. The second input is one exactly in the interior. On this branch select $T-1$ by the padded binary tree of height $`r=\lceil\log_2 H\rceil`$ with unused leaves on the right. The actual selector NOT inputs give the high-to-low digits of $T-1$. On the other branch use **any** full source of size $s$ and $k$ NOTs. At each of $`h=\max(k,r)`$ suffix positions OR the two proposed producers gated by the branch bit and its complement. Use the shared NOT output in the two circuits, retaining the given order of the old source. Zero producers fill unused positions. Induction on the active branch proves that its actual inputs and final output are correct, even for arbitrary internal sharing. Select the output by the branch bit. This gives

```math
 k'=2+h,\qquad s'\le s+S+O((A+1)(H+1)+k+1).                   \qquad (7)
```

Here $S$ counts all distinct positive gates in the leaves including thresholds and any preprocessing, with index rails supplied. $A$ counts all leaves and internal nodes including any support gates treated as selections. Indeed there are $H+1$ cuts per node, and the selector uses $O(H)$ binary gates and gives one-hot flags for $d$. For each child form both tests in (6) by AND with the corresponding flags and OR. This costs $O(H)$ per incidence. The DAG has at most $2A$ child incidences regardless of sharing. The suffix needs a constant number of gates per position. There is no evaluation of the source for each rank and no physical cost for unused input wires.

Choose once and for all **leading** zero padding on the interior suffix. All actual interior labels are now

```math
                        2^h+T-1,\qquad 1\le T\le H.             \qquad (8)
```

For any number of products and paths, let $`\mathcal I`$ collect any of their certified or full intervals between consecutive covered positive endpoints, allowing arbitrary intervening negative witnesses. By monotonicity each upper end is at most the old positive label and each lower end is at least $`2^h`$. Hence

```math
 \left|\bigcup_{I\in\mathcal I} I\right|\le H-1.
```

This holds simultaneously even if the choice of the next product inspects all previous paths and all raw inputs. It also holds if both endpoints of each **certified** interval are interior but the old top is elsewhere. With just the saved lower endpoint interior, any disjoint packing has at most $H$ members, since equal lower endpoints share the first charged integer. With either endpoint interior, at most two intervals of a packing escape the displayed span, one crossing each side. A label on a different branch cannot be counted as a new level between two interior labels. Nothing bounds intervals wholly on the source branch by this calculation.

Taking $`H=O(P/\ell)`$ excludes every unbounded gain from pooling on these domains. For $`H=O(PG/\ell)`$ it excludes any proposed factor $g$ with $G=o(g)$, including the midpoint when $`G=o(\sqrt\ell)`$ and the linear target when $`G=o(\ell)`$. At $`H=\Theta(PG/\ell)`$ the interior alone costs $`\ell-L+\log_2 G+O(1)`$ NOTs. The full route preserves $`2^k=o(P)`$ whenever $H=o(P)$, subject to (7). The [known width-seven source](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` gives a full unconditional example with $`O(P^6)`$ source gates and logarithmic $k$, without a growing saving. All conclusions hold along any subsequence with these assumptions.

## How this differs from scoring prefixes

A separate choice of **trailing** zeros instead yields labels $`2^h+2^{h-r}(T-1)`$. Disjoint packing with interior lower endpoints is still at most $H$, even though the numerical union can be much longer. For **any** pooled set of distinct such endpoints, every nonnegative prefix score through depth $j$ has total divided by its positive uniform mean at most $`2^j+4\cdot2^r`$. Indeed a prefix of depth $i$ occupies at most $`1+2^{k'-i}/2^{h-r}`$ endpoints. Sum this bound with the prefix weights. In particular a disjoint packing does not restore a growing prefix gain at $`2^j=O(P/\ell)`$ and $`H=O(P/\ell)`$.

One must fix the implementation before choosing the products. On the leading-zero circuit, all covered endpoints agree through $2+h-r$ bits. A long path may well have a high prefix score there. More generally, a path with total full-drop union length $U$ spans exactly $U$ integers between its extreme labels. It meets at most $`1+\lceil U/2^{k'-j}\rceil`$ bins of depth $j$. For a single prefix capturing the most labels its score is at least

```math
           \frac{(m+1)2^j}{1+\lceil U/2^{k'-j}\rceil}.
```

Thus the literal length of a union, the maximum disjoint count, and short-prefix concentration are distinct resources. For both paddings the count bound is global and deterministic, with zero conditioning cost.
