# Allowing repeated labels and an unknown matching together

DENSE · [faces](../../../../../../OBLIGATIONS.md). Author results in the [direct edge family](order.md#1-prices-and-contacts). Let $G$ be a prescribed simple graph on the $N$ physical labels and $`g=|G|`$ its number of edges. Use $P$ for the graph of all actual opposite pairs, including opposite constants. Fix the body **before** choosing the labeling or the winning point.

| Conditions on the labeling | Lift inequalities | Patterns per point |
|---|---|---|
| $`P\subseteq G`$ | $`O(N^2+Ng)`$ | $`O(N^2+Ng)`$ |
| A fixed split separates both $G$ and $P$, $`P\setminus G`$ is a matching, each bit occurring with both signs has at most $k$ labels in total | $`O(N^2+Ng)`$ | $`O(kN^2+Ng)`$ |

Take $`k\ge2`$. In the first line there is no split or multiplicity condition, even for a bit with one sign occurring once and the other occurring a linear number of times. In the second, the locations of the repeated bits and the identities of the matching edges are unknown. Neither line restricts unopposed copies. The rules apply to the one labeling used at the common point. The pattern count is simultaneous over arbitrary independent tight backgrounds and all positive pattern masses, including ties and arbitrary splitting over representatives. Thus both costs meet the requested orders for $`g=O(N\log N)`$ and, in the second line, $`k=O(\log N)`$.

Both constructions fail with cubic count outside their respective promises. We give actual contact certificates there as well.

## 1. Any prescribed graph, with unrestricted multiplicities

Put $`-1\le q_{ij}\le1`$ on physical edges and require

```math
 \sum_{i\lt j} (q_{ij})_+\le g+N,\qquad
 q_{ij}\le 1/3\quad(ij\notin G),\qquad
 q(e)\le 1\quad(e\text{ contains an edge of }G),                    \qquad (1)
```

where $`q(e)`$ sums the three edge entries. Use a nonnegative upper variable for each positive part. At most $`g(N-2)`$ triples need an explicit test. The other triples already have value at most one. Charging just the **positive** parts matters.

For $`P\subseteq G`$ put one on every opposite pair, minus one on two labels of the same sign of the same bit, zero elsewhere. Treat the two constants as two signs of a single additional class, distinct from the free bits. Every tight triple has reading one. Indeed if all three labels are on one class, two edges contribute one and the third contributes minus one. Otherwise the opposite pair alone gives one. All nontight triples have nonpositive readings.

Write $`t_a`$ for the number of copies of bit $a$ counting both signs. On a pattern on three distinct bits choose any two of them $a,b$ with $`t_a t_b\le N`$, when possible. Between these classes replace all zero entries by

```math
                       s_i s_j p_{ab}/3 ,
```

where $`s_i,s_j`$ are the label signs and $`p_{ab}`$ is the product required by the pattern. Every tight triple retains value one, by cancellation at opposite endpoints. The added positive budget is at most $`N/3`$. Every representative of the pattern, including a global reversal, gets value $`1/3`$. Thus a common winner must have value at least $`1/3`$ on the normalized pattern mass of this law, since its tight reading is at most one and the pattern mass is positive. At least one physical edge from that pattern has $`q_{ij}\ge 1/9`$.

There are at most $`9(g+N)`$ such physical edges. Each can occur on at most $`2N`$ patterns since it specifies the pair of bits and the sign product. A pattern with no eligible pair has at least two bits with more than $`\sqrt N`$ labels each. There are fewer than $`\sqrt N`$ such bits, giving at most $`2N^2`$ further patterns. This proves the first line for any feasible common point.

## 2. A sparse set of exceptions to a dense split

Now fix two sides. Let $G$ have only cross edges. Use signed $`z_i`$, a nonnegative matrix $X$ on cross edges outside $G$, and readings $`-1\le q_{ij}\le1`$. Impose

```math
 \begin{aligned}
 |z_i|&\le 1/8,\qquad \sum_i|z_i|\le k/8,\qquad
 \sum_j X_{ij}\le 1+2z_i,\\[0pt]
 q_{ij}&\le z_i+z_j &&\text{on one side},\\[0pt]
 q_{ij}&\le X_{ij}-z_i-z_j &&\text{across sides outside }G,\\[0pt]
 q(e)&\le1 &&\text{on triples containing an edge of }G .
 \end{aligned}                                                       \qquad (2)
```

The row sum includes each incident entry of the undirected cross matrix. Linearize the absolute values as in [the split proof](split.md). All other triples automatically have value at most one. A homogeneous triple has value at most $`6/8`$. For a mixed triple the bound follows from the capacity at the minority label.

Let the labeling have the second line's properties. Call a bit paired if both signs occur, unpaired otherwise. Each paired bit has all copies of a sign on the same side. This follows from all opposite pairs crossing the split. The opposite graph $P$ is unrestricted inside $G$.

**Competitors.** Use $z$ constant across each paired bit and zero at constants. We will only need one nonzero bit at a time. Give opposite pairs reading one. Give two labels with the same sign of the same paired bit reading minus one, and do likewise on a paired constant class. On all remaining pairs use $`z_i+z_j`$ on a side and $`-z_i-z_j`$ across sides. Use $`X_{ij}=1+2z_i`$ on the matching $`P\setminus G`$, zero otherwise.

These choices are feasible for any such $z$ in its budget. All tight triples have reading one, since the two interactions with a third class cancel. This also handles constant pairs. A nontight triple has entries at most $`1/4`$. In addition, at $`z=0`$ any **one** cross pair on two distinct unpaired bits may be given reading one. Use a unit of $X$ for this if the edge is outside $G$. Neither endpoint is on an opposite pair and no triple can contain both that edge and an opposite pair. The explicit triple tests still hold.

**One common preimage.** Fix any feasible preimage of the common point. To bound its readings put $`Y=X`$ outside $G$ on cross pairs and

```math
                       Y_{ij}=(q_{ij}+z_i+z_j)_+\quad(ij\in G).
```

Every cross entry is at most $`Y_{ij}-z_i-z_j`$. We have

```math
             \sum_{i,j\text{ across}}Y_{ij}\le 5(N+g)/4
```

counting each cross pair once, by the left capacities and the entry bound on $G$. Write $`Z_a`$ for the total $`|z_i|`$ on a bit $a$ and $`Y^*_{ab}`$ for the total $Y$ between bits $a,b$.

Take any usable law with pattern bits $S$, and let $`\nu`$ be its normalized pattern part. As in [the partial matching proof](split.md#2-the-contribution-a-pattern-must-obtain), $`h_i`$ denotes homogeneous incidence, $`m_i`$ minority incidence, $`\sigma_i=h_i-m_i`$ and $`w_{ij}`$ pair frequency, all on $`\nu`$. Now use the maximum $M$ of

* $`|\sum_{i\text{ on }a}\sigma_i|`$ for each paired bit $a$,
* $`|\sigma_i|`$ for each label on an unpaired bit,
* $`w_{ij}`$ for each cross pair on two unpaired bits, and zero.

The competitor can achieve at least $`M/4`$ on $`\nu`$. Use $`z=\pm1/8`$ on all copies of one paired bit, or just one unpaired label, with the appropriate sign. This is where the bound of $k$ on **paired** multiplicity is used. On any pattern triple the reading from these choices is twice the signed level sum when homogeneous, and minus twice the minority level when mixed. For the last type of maximum use the extra unit edge. Since all tight readings equal one for the competitor, (2) gives

```math
      M/4\le q(\nu)\le
              2\sum_i z_i\sigma_i+
                \sum_{i,j\text{ across}}Y_{ij}w_{ij}.                \qquad (3)
```

**Why aggregation works.** Write $H_0$ for the total homogeneous mass. We claim $`M\gt0`$ and, for labels on distinct bits $a,b$ of the pattern with third bit $d$,

```math
 |\sigma_i|\le (1+t_b+t_d)M\quad(i\text{ on }a),\qquad
 w_{ij}\le(3+t_d)M\quad(i,j\text{ across on }a,b).                    \qquad (4)
```

* If all three bits are unpaired, the desired bounds are immediate from the definition. A mixed atom gives a positive cross entry. Otherwise there is a positive homogeneous incidence.
* If all three bits are paired, the signs determine the three sides up to reversal and $`M=1`$. If exactly two are paired, the unpaired bit fixes the reversal. The other two sides are now fixed. If they differ, there is no homogeneous mass. If they agree, those two bits can never be in the minority, so $`H_0\le M`$. Each paired bit's incidences have a single weak sign. Hence $`|\sigma_i|\le M`$ everywhere, and $`w_{ij}\le m_i+m_j\le2M+H_0`$ across sides. Zero $M$ would rule out both types of atoms.
* If only $a$ is paired, its side is fixed, say left. The left copies of either unpaired bit can never be minority. Each homogeneous atom uses one left copy of each, so $`H_0\le \min(t_b,t_d)M`$. Total minority mass at the paired bit is at most $`H_0+M`$ by its aggregate coefficient. This bounds the absolute individual coefficients there too. On a cross pair from $a$ to $b$ the label on $b$ is on the right and cannot have homogeneous mass, so its minority mass is at most $M$. Thus the pair has weight at most $`H_0+2M\le (t_d+2)M`$. Exchange $b,d$ for the other cross pairs touching $a$. The unpaired cross pairs are covered by definition. Again zero $M$ is impossible.

In particular this argument allows cancellation between positive and negative incidences of the **same** paired bit on different physical copies.

Divide (3) by $M$ using (4). For each pattern the resulting bound is

```math
 \frac14\le
  2\sum_{a\in S}\left(1+\sum_{b\in S\setminus\{a\}} t_b\right) Z_a+
  \sum_{\{a,b\}\subset S}(3+t_d)Y^*_{ab},                              \qquad (5)
```

where $d$ is the third bit in the pair sum. Over all patterns at the point the coefficient of each $`Z_a`$ is at most $`8(\binom{N-1}{2}+N^2)`$, since $`\sum_b t_b\le N`$. The coefficient of each $`Y^*_{ab}`$ is at most $`16N`$. Using the common preimage's budgets gives the second line. The result concerns the actual support, regardless of ties among fractional choices.
## 3. Tight saturation has a sharp limitation

Under the labeling with every physical label on a different free bit, every pure triple is usable and distinct triples give distinct patterns. In particular if one point wins on **all** tight triples for another labeling with $p$ opposite pairs, then

```math
                             H\ge p(N-2)/2 .                         \qquad (6)
```

Each opposite edge occurs on $`N-2`$ such triples, and at most two opposite edges can occur on a triple. The relabeling has no opposite pairs and is itself allowed in both lines. Thus at counting order a common winner on the whole tight simplex can only be promised when $`p=O(N\log N)`$. For example with $s$ copies per sign of $`N/(2s)`$ bits there are $`Ns/2`$ opposite pairs. Take $G$ to be exactly this union of complete bipartite graphs. The first bound has the right order, and so does the second with $`k=2s`$. This is an obstruction to **one common winner across the tight simplex**. A body may change winners within that simplex.

## 4. Adverse laws outside the promises

For (1) let $`g=O(N\log N)`$. At large $N$ remove labels of degree above $`N/32`$ in $G$. This removes only $`O(\log N)`$ labels. Choose $`\lfloor N/2\rfloor`$ remaining labels as a bank, half with each constant up to rounding. Use a positive law on all mixed-constant triples in this bank avoiding $G$. Every non-$G$ edge in the bank has at least two distinct completing labels, since at least $`N/4-O(1)`$ labels are opposite its first endpoint and at most $`N/16+2`$ are excluded. Any different edge can occur in at most one completion. Thus a generic law makes all these edge frequencies positive and mutually distinct, and all $G$ entries zero.

There are more than $`3(g+N)`$ such bank edges. Set $`q=1/3`$ on the $`3(g+N)`$ largest and zero elsewhere. This is feasible. It wins on **every** actual law keeping those entries above all the others. Indeed only positive parts can increase the reading, each selected entry is capped at $`1/3`$, and transferring their total shortfall to other entries cannot compensate it, by the budget and the order gap.

On the remaining labels use one matched pair per free bit, ignoring a spare label if needed. Add a sufficiently small positive fraction of the uniform outside matched law and make the [four-atom changes](order.md#5-two-copies-suffice-to-restore-a-cubic-count) there separately for all patterns, at a common small scale. All singletons are fixed across the changes. The bank edges still strictly lead. Thus a common point admits a cubic number of patterns under unrestricted labeling, even though the bank obeys a strict order off $G$.

For (2) take the larger side of the split alone. There every entry is bounded above by $`z_i+z_j`$, and these bounds can be attained simultaneously for any allowed $z$ by setting all cross entries to minus one and $`X=0`$. These choices also meet every explicit triangle test. The support on this side depends only on singleton frequencies. Again a positive matched law on this side and all its four-atom changes have a common winner. This gives cubic count without the split promise regardless of $G$.

The two examples settle these constructions. The issue for unrestricted design is to handle unknown dense possibilities for the opposite pairs while permitting the tight optimizer to vary. No inference to a joint upper bound is made here.
