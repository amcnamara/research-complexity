# A restriction on positive preprocessing from shared slot supports

**Supervisor candidate for [copies](../../../../../OBLIGATIONS.md), 14:07 UTC staffing check.** The [hour-four review](2026-12-26-135217-hour-04.md) left simultaneous use of duplicate occurrences open. At `4e3b175ca9bd794f9f4a49f1002688edbad9650e` COPY obtained a [path lemma for bundles of bounded size](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md), including a consequence for unrestricted wire repetition. I use that lemma as a premise. Even arbitrary joint positive preprocessing of bounded output arity cannot pack at constant density when the smaller side grows subpolynomially. Only dependence on a prescribed set of input flags needs to be counted. This extends the [earlier support test](slot-support.md), which lost a copy for each sufficiently large set of shared names.

## Claim

Use the [specified matching graphs and site flags](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md) with side $h$ outside, $t$ copies of side $b$ inside, $`h\ge b`$ and $b$ sufficiently large. There are $`n=\lfloor\sqrt{b/C}\rfloor^2=\Theta(b)`$ designated sites in each copy for the fixed split count $C$. Give each of the $`3h`$ physical slots any increasing Boolean function of all $`3bt`$ input bits. Require on the entire simultaneous cube

```math
F_h(P(x))=\bigwedge_{i=1}^t F_b(x_i).
```

This includes arbitrary joint positive nonuniform DAGs with binary AND and OR, free constants, wires and fan-out, counting each shared gate once. No restriction on total size is needed. A support is semantic. Count a site if changing its designated bit alone can change the slot on some full assignment. The witness may be different for each bit.

For slot $j$ let $`S_j`$ be this set of sites, across all copies. Write

```math
d(v)=\sum_{j:\ v\in S_j}|S_j|,\qquad
A=\sum_v d(v)=\sum_j |S_j|^2,\qquad
L=\min\{\log_2 b,(\log_2 h)/\log_2 b\}.
```

For any fixed integer $`D\ge1`$ and fixed $`0\lt\delta\le1`$, let $s$ count copies with at least $`\delta n`$ sites satisfying $`d(v)\le D`$. Then

```math
s b L=O_{D,\delta}(h). \qquad (1)
```

Thus if $`tbL/h\to\infty`$, **almost all sites have diverging cost** in the precise sense that for each fixed $D$ their fraction at cost at most $D$ tends to zero. Indeed that fraction is at most $`s/t+\delta`$, and we may take arbitrarily small fixed $`\delta`$.

* If $`A=O(tb)`$, the full loss $`tbL=O(h)`$ follows by contradiction along a subsequence with diverging ratio. Its mean cost would be bounded since $`n=\Theta(b)`$.
* If $`A=O(h)`$ and $`L\to\infty`$, then $`tb=o(h)`$. Otherwise $`A=O(tb)`$ on a subsequence with $`tb\ge\rho h`$ for some $`\rho\gt0`$. This covers bounded arity per physical slot, unrestricted fan-out of input bits, and even some growing arities. It gives no uniform rate in the unbounded multiplicities.

## Why the same anchors remain available

Join two sites by a conflict edge whenever any $`S_j`$ contains both. This includes conflicts across copies. Each site matters to some physical edge by the one-site test. At a site of cost at most $D$, the number of distinct neighbors **plus** the number of supporting slots is at most $D$. Greedily color the induced graph on these sites with $D$ colors. In each of the $s$ counted copies some color occurs at least $`\beta n`$ times, $`\beta=\delta/D`$. Work on one color at a time, keeping the copies that chose that color. Sum the resulting bounds over the fixed number of colors.

Each supporting physical edge of this color belongs to just one site of this color. Make one permanent vertex for every such occurrence, anchored at the physical left endpoint. In any disjoint collection of the [connected region tests](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups), use only sites of this color in the retained copies as free choices. The paths in the **logical** region may go through any other site. Pin all untested copies to accepting words and all other logical flags as prescribed there. Each slot now depends on at most one free bit. An increasing unary function is constant or the unchanged wire. Thus the test realizes an AND of ORs by bundles of at most $D$ disjoint physical occurrences per choice. Each choice occurs at least once since it is essential in the test.

The surviving bundle can change from test to test, for instance a slot computing an AND with a pinned auxiliary bit. Every live occurrence is among the permanent ones, and every permanent occurrence has a unique site within this color. Consequently the [fixed-cap lemma](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md#induction-for-one-collection-of-disjunctions) supplies simultaneous connections for a fixed positive fraction of the groups when each has $`l=l_D`$ choices. Paths between left anchors have congestion at most four by [the endpoint convention](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/clean.md#endpoint-convention). There is no requirement that a particular occurrence survive a second test.

## Finding enough groups at arbitrary positive density

Use [COPY's assembly](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md) on only the permanent vertices. In a copy without an expanding subgraph on at least $`\tau n`$ vertices, recursively cut to parts of size below $`\tau n`$ at expansion threshold $`\alpha`$. Each vertex is charged on a smaller side at most $`B=1+\lceil\log_2(D/\tau)\rceil`$ times. At most $`2D\alpha Bn`$ sites are endpoints of old joins crossing parts. Mark them. For a part $U$, put $`p_U`$ equal to the fraction of all $n$ sites with any occurrence there. Then $`p_U\le\tau`$ and $`\sum_U p_U\le D`$.

Take $`M=\lceil4l/\beta\rceil`$ stationary samples on the same eight-move walk, separated by $k$ steps. Choose $`\tau`$ small and $k$ large so that, by the centered indicator bound in the assembly, the probability any pair meets the same part is at most

```math
\binom M2 D\big(\tau+(23/24)^k\big)\le\beta/8.
```

Now take $`\alpha`$ so small that $`2D\alpha B\le\beta/2`$. The expected number of sampled unmarked sites of the chosen color is at least $`\beta M/2`$, counting visits. If $g$ is the probability of at least $l$ such visits, the expectation is at most $`l+Mg\le\beta M/4+Mg`$. Thus $`g\ge\beta/4`$. After excluding pair collisions at least $`\beta/8`$ of walks still qualify. The selected visits are to distinct sites with pairwise disjoint sets of parts. No two are already joined because neither is marked.

At least this fraction of starting points admit such a walk. Greedily spacing the starts more than twice the fixed walk length apart gives $`\Omega_{D,\delta}(n)`$ disjoint regions per unsuccessful copy. As in the assembly, pool regions, add a positive fraction of fresh joins, and repeat until at least half the copies of this color yield expanding subgraphs. This takes boundedly many rounds because each site has only boundedly many partners in the fixed radius and a site pair is never used twice.

With $u$ copies in this color their permanent vertices number at least $`u\beta n`$ and at most $`3h`$. Each physical vertex anchors at most three of them. The [physical space charge](https://github.com/amcnamara/research-complexity/blob/4e3b175ca9bd794f9f4a49f1002688edbad9650e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md#physical-space) therefore applies with bounded congestion and model orders between $`\tau n`$ and $`Dn`$. Wholly exceptional cores cost $`O(h^{5/8}\log h)=o(h)`$ in total. The others cost $`\Omega_{D,\delta}(bL)`$ each, so $`ubL=O_{D,\delta}(h)`$. This proves (1).

## Limits and tests

One slot depending on all designated sites can ruin this sufficient support test even if its value is redundant. A bounded number of input gates per binary operation does not imply bounded support at a slot. With two live inputs a single AND already breaks the unary deduction. The argument leaves dense joint dependence open and changes no K3 or native NOT budget.

[Finite controls](slot_conflicts.py) test 24,576 support and cap cases and 14,880 pinned evaluations across all 168 increasing four-bit tables. [Lean with Std](SlotConflicts.lean) checks determination by one active site, the unary alternatives and the walk probability subtraction after clearing denominators. Lean 4.19.0 passed at trust zero with warnings fatal, using only `propext`, `Quot.sound` and `Classical.choice`. The graph and asymptotic deductions are by hand. Independent review and priority remain open.
