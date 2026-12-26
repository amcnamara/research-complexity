# No limit on the number of narrow conjunctions

**Extension.** In [the shared-list theorem](shared.md), each physical edge can additionally accept any union of conjunctions of width at most

```math
s=\left\lfloor\frac{\log_2 m}{8\log_2\log_2 m}\right\rfloor . \qquad (8)
```

Width counts distinct input positions in a term. The narrow terms need no bound on their number or their total list size. The actual circuit must still be positive of polynomial size, with sharing allowed. In particular **all unions of pairs** satisfy the same graph bound $`bm\le Q/4+o(Q)`$. The earlier result for two terms of arbitrary width and this result for many terms of bounded width can be applied together, even on one edge.

A short representation will only be used in the proof. It may turn extra edges on. We need it to dominate the original on the positive probe and to imply the original on the negative probe. A small error probability on just an unconditioned negative would be insufficient, because the actual negative depends on which positive witness was selected.

## Reduction to few relevant physical edges

Use the ordered part, additional list (7), and extra narrow terms as three alternatives. Drop empty-term edges from the count as constants. Use the two [set-aside rules](shared.md#two-kinds-of-edges-already-true-on-the-negative) before changing any terms, including **all** original narrow terms in the second rule. Only internal terms can be used on the sparse positives. The parameters remain $`u=\lceil12\log_2 m\rceil`$, $`M=\lceil m^2p^{-u}\rceil`$ and $`L=\lceil4k/p\rceil`$. We have $`s\le u`$.

Keep the original [word lists and positive probes](shared.md#which-cliques-to-count), now listing words of original internal narrow terms as well. The filter excluding long additional terms refers just to the list (7). The argument omitting words with more than $`m^3`$ distinct internal terms of sizes two through $k$ is applied **only** to that additional list. No such filter is used for narrow terms. On every good word at most $`D_0=m^2(L+M)`$ non-set-aside physical edges can pass on any permitted positive probe on that word. More precisely these edges are all drawn from one fixed list of size at most $`D_0`$ for the word. As before, the usable physical edges over all these cliques number at most $`(1/4+o(1))Q`$. Fix a constant $`C\ge3`$ with $`D_0,M\le m^C`$ eventually.

## Shortening a family on one edge

For one non-set-aside edge consider just its internal narrow terms $`\mathcal F`$. They are supported one term at a time within fewer than $M$ different words. Write $`F(X)`$ for accepting if $X$ contains a term. Set

```math
h_0=\lceil 8(s+C+3)\log_2 m\rceil,\qquad \lambda=64h_0/p .
```

Produce a deterministic family $`\widehat{\mathcal F}`$ of at most $`1+\sum_{t=1}^s\lambda^t`$ terms, with the following properties for a product mask $R$ of density $p$.

```math
\begin{aligned}
& F(X)\le\widehat F(X)\quad\text{for every } X,\\[0pt]
& \Pr_R\big[\exists X\supseteq R:\widehat F(X)=1,\ F(X)=0\big]
 \le (1+M(m+1)^s)\,4^s2^{-h_0}.
\end{aligned}\qquad (9)
```

First remove duplicates and terms containing smaller terms. If the current antichain has more than $`\lambda^t`$ members of size $t$, take a uniform such member $Z$. Maximize $`\lambda^{|A|}\Pr[A\subseteq Z]`$ over sets of size at most $t$. The empty set scores one and a full member scores less. A maximizer $A$ is therefore a proper subset of a member. Conditioned on $`A\subseteq Z`$, each given nonempty $d$-set is contained in $`Z\setminus A`$ with probability at most $`\lambda^{-d}`$ by maximality.

We use [the product sampling bound](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate), also proved for [the comparison gates](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md#product-sampling). Such a law on sets of size at most $s$ has a member contained in $R$ except with probability $`4^s2^{-h_0}`$. For clarity, take $`h_0`$ independent masks of density $`z=p/h_0`$. Their union is dominated by $R$. Carry a subset of each original set, with its original probability mass, so that this subset together with masks already used contains some original member. At size bound $v$ retain mass at least $`1-2^{-v-1}`$.

For a fresh mask $U$ and a carried set $B$, if a carried set $`B'\subseteq U\cup B`$ has $`|B\cap B'|\lt v`$, one can carry $`B\cap B'`$ next. Otherwise $B$ has size $v$ and is the unique distinct carried set in $`U\cup B`$. For each fixed image of this union all possible failing labels therefore have total original mass at most $`\lambda^{-v}`$. For each fixed $B$ forcing $B$ into the mask multiplies its point probabilities by at most $`z^{-v}`$. Summing by images, the mean mass of failures is at most $`(\lambda z)^{-v}=64^{-v}`$. For $`v\ge1`$ with probability at least $`3/4`$ one may discard failures of mass at most $`2^{-v-1}`$ and reduce the bound by one. Otherwise ignore the mask. This preserves the mass invariant. With $a$ masks left the failure probability is at most $`4^v2^{-a}`$ by induction, using a factor at most $`1/4`$ for no decrease and the full induction bound for a decrease. At zero there is a hit.

Now insert $A$ and remove supersets. On any mask containing a member of the conditional family of differences, every $`X\supseteq R`$ containing $A$ already contained a term of the old family. Thus outside the stated error event the step preserves acceptance in both directions on the **whole upper interval** above $R$. On every input it can only increase acceptance. Each insertion is a strict increase, since the antichain had no member contained in $A$. No inserted set can be inserted again. Every new term is empty or contained in one of the original words with a narrow term. At most $`1+M(m+1)^s`$ steps are possible. All choices are made independently of the mask. A union bound proves (9).

## Applying the shortened lists together

Shorten the internal narrow family of every non-set-aside edge. We have $`\lambda=O_p((\log m)^2)`$ and hence

```math
1+\sum_{t=1}^s\lambda^t \le m^{1/4+o(1)}=o(k/\log m). \qquad (10)
```

Use these terms alongside list (7), absorbing any new singletons into the ordered part. A new empty term makes this part constant one. Thus (7) holds for all the remaining extra supports together, even counting a shortened support again on each edge. Keep the **original** usable edge set for choosing the lost position. Use the **updated** orders to choose the position and request earlier gains, exactly as in [the joint charge](shared.md#charging-an-ordered-part-and-avoiding-exceptions). The geometry depended only on original acceptances, so the first $L$ places of the updated orders need not agree with the original lists.

This fixes word $i$ before sampling. For the at most $`D_0`$ non-set-aside edges on its original list, (9) holds without failure on all supersets of all $`R^\phi`$ except with probability at most

```math
D_0 m^2 (1+M(m+1)^s) 4^s 2^{-h_0}=o(1).
```

Each permuted mask has the product law. We thus lose only $`o(1)`$ from the positive probability joint choice. An estimate of this size per edge would not justify taking a union over the whole graph of $Q$ edges.

Take an **original** passing clique on $P$. Set-aside edges pass on $N$ as before. Each other edge is on the fixed list for $i$, and passes in the shortened representation on $P$ by domination. The ordered swap or persistence of an extra term gives acceptance in that representation on $N$. Since $`N\supseteq R^\phi`$, (9) restores the original edge there. All edges of the original clique pass together, a contradiction. This proves the extension. The shortenings are comparisons of edge functions. They neither duplicate the physical graph nor require a circuit to decide which representation to use.
