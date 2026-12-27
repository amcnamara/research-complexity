# Which pin changes actually matter?

Use [the two section sets](sections.md), with $`H_{i,V}`$ the function on $`(z,w)`$ having table $V$ on the last slice at $z=1$. Write

```math
 \mathcal U_i(d')=\{V:C(H_{i,V})\le c+d'\},\qquad
 \Delta=c-C(G|_{y=0}).
```

The two inputs $`r_1,r_2`$ remain in $w$. Keep the whole $G$ fixed. Distinct outputs on $T$ count once regardless of the circuits or changes producing them.

## A sufficient and a necessary test

The following inclusions use the **absolute** costs of the complete guarded core.

```math
\begin{aligned}
 \mathcal U_1(1)&\subseteq\mathcal R_1\subseteq\mathcal U_1(3),\\[0pt]
 \mathcal U_0(2)&\subseteq\mathcal L\subseteq\mathcal R_0\subseteq\mathcal U_0(3).
 \qquad (10)
\end{aligned}
```

The right inclusions follow from (5). For the left ones, intersect a high witness with $`\neg z\lor x`$ for three more gates, or feed a low witness $`z\land\neg x`$ instead of $z$ for two. Both fit the one-selector budget $`c+4`$. Here $`\mathcal L`$ collects low answers with one selector as in [the five-gate result](tight.md).

By [the ordinary pin-change identity (4)](https://github.com/amcnamara/research-complexity/blob/2595a8fb1d61518078b1fcc7cf44b41b1389c973/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-typical/edits.md#local-operations-without-an-extra-input), $`\mathcal U_i(d')`$ has the following exact description. Start from an ordinary graph for $G$ of cost $`c+j`$. Retain constants, unused gates, wire indices and the output pin. Rewire $h$ disjoint nonempty groups of pins, simultaneously, one source pair per group from

```math
 a\to 1,\qquad 0\to a,\qquad 1\to 0,
 \qquad j+h\le d'. \qquad (11)
```

Each $a$ is a common ordinary source for its group. Respect topological order. Recompute every affected signal. Require $`i\land G`$ off $T$, then collect the table on $T$. Zero operations are allowed for the unchanged high answer. Otherwise $`j\le d'-1`$, in particular $`j\le2`$ in the upper sets of (10).

Indeed, the groups are implemented by $`a\lor z`$, $`a\land z`$ and $`\neg z`$. Conversely delete just the readers of $z$, resolving each of their two cofactors to an earlier source, with retained gates giving themselves on both sides. Each deleted reader contributes at most one nonempty group on retained pins. A nonconstant ordinary output cannot be the raw $z$. This argument works for an arbitrary target on the second side. There is no need to require that every changed gate itself be supported on $T$.

## The price of selecting the other section

Here is an **exact** test closing the two one-selector gaps in (10). For a low answer test $`\mathcal L`$ first, then use the supplement below. For a high answer this test alone decides $`\mathcal R_1`$.

Use an ordinary graph for $`H_{i,V}`$ on $`(z,w)`$ of size $`c+j`$. Change $h$ nonempty disjoint groups of its pins at cost $`j+h\le4`$, in the same sense as in (11). Require that the new output give $G$ on all of $z=0$, and $`(1-i)\land G`$ at $z=1$ off $T$, with no further requirement. Use the row for the target $i$.

| Ordinary value of the selector | Allowed source pairs | Gates paying for the groups |
|---|---|---|
| $0$ | $`a\to1,\ 0\to a,\ 1\to0`$ | $`a\lor x,\ a\land x,\ \neg x`$ |
| $1$ | $`a\to0,\ 1\to a,\ 0\to1`$ | $`a\land x,\ a\lor x,\ \neg x`$ |

The price is exact by deleting the direct readers of $x$, just as for (11), exchanging the two sides in the high row. The dual row pays no extra input inversion. The marker forces $`h\ge1`$, hence $`j\le3`$. Equation (11) prices the function on the ordinary side. For the selector test retain the **whole chosen graph**, including any readers of $z$ and their individual uses. The reader deletion in (11) need not reconstruct all presentations with their original internal pins. Testing only one chosen minimum realization of a function is unjustified.

**The selector changes touch at most twelve pins altogether**, irrespective of the fan-out in the circuit. On either side at most $`2j`$ gate pins carry literal constants, since simplifying constant inputs leaves a graph still computing $G$ on restriction to $z=0$. Neither output pin is constant. Each changed pin is constant on at least one of the two sides. Hence $`4j\le12`$ suffices. The bound concerns these two graphs before simplifying them. Contracting a gate can expose an arbitrary number of consumers of its output.

Consequently the only undecided high prices in (10) are two and three. At exact excess three there is only **one** group, and the ordinary graph is minimum for $`H_{1,V}`$. No constant pin is possible in it. All that can change is a group on one source forced **low**, with at most six pins. At exact low excess three, the analogous one-selector test forces a group on one source **high**.

### Extra low answers at exact excess three

By (8), only the [two separate selector insertions](tight.md#proof-of-the-five-gate-form) need be added. There is a useful further filter. In any witness (7) for an answer outside $`\mathcal L`$, put $`V_{ij}`$ for the answer at $`x_1=i,x_2=j`$. Then

```math
 V_{11}\in\mathcal U_1(1),\qquad
 V_{10},V_{01}\in\mathcal U_0(2),\qquad
 C(H_{0,V_{00}})=c+3. \qquad (12)
```

Setting a selector high bypasses both its OR and its following AND. Setting it low bypasses its OR. This proves the upper prices, and (10) gives equality for the remaining corner. Thus if both smaller sets in (10) are polynomial, an excess of answers from (7) would require many **different fourth corners with the same other three answers**, by division by the polynomial product. The common triple may depend on the row. Merely finding many triples of insertion locations would not suffice.

## Where a single ordinary graph can contribute many answers

For (11) the situations on the two sides of $z$ differ.

* Only $`a\to1`$ can touch many pins on one graph. At most $`2j`$ pins start constant since the starting graph computes $G$. There are at most three operations. Each can choose a source and an arbitrary subset of its uses, including uses of **primary** inputs. If the maximum such fan-out is $`O(L)`$, a given graph gives only polynomially many tables. This gives no bound on the number of inequivalent graphs.
* In the high case, if $d''$ pins change then $`d''\le 2j+2(j+\Delta)`$. At most $`2j`$ start constant, and at most $`2(j+\Delta)`$ end constant since the changed graph restricted to $y=0$ computes $`G|_{y=0}`$. Neither output is constant. Here $`1\le\Delta\le d+a+O(1)=O_\mu(L)`$ by the marker and by adding a multiplexer, the final $Z$ test and $`E_\beta`$ to the $y=0$ restriction. This gives at most $`S^{O_\mu(1+\Delta)}`$ high tables per graph even with unbounded fan-out. The low target vanishes at $y=0$ and gives no such restriction.
* At high excess one, (11) reduces exactly to the unchanged answer or one group on a minimum $G$ forced high. At low excess at most two, two groups forced high on a minimum $G$ and supported on $T$ after the change already suffice by (10). There is also a direct low test with the opposite polarity. On a minimum $G$, force one or two groups on arbitrary sources **low** and suppose the result vanishes off $T$. Feed each group the conjunction of its source with the common $`\neg z\lor x`$. Two gates for that common signal and at most two more gates give a one-selector realization, even with many changed pins on the contracted graph.

In particular a superpolynomial collection of different supported answers from **any one** of these sufficient tests on the stipulated mass would decide the large-list direction. Conversely a superpolynomial list requires many answers under (11) at excess at most three. For that necessary test the number of syntactic choices except for the ordinary circuit and the subsets of uses is polynomial. If the number of ordinary graphs under consideration can be covered by polynomially many representatives preserving these answers, a superpolynomial count requires fan-out exceeding every fixed multiple of $L$ on the corresponding sequence. No such cover or bound on fan-out is assumed. These tests separate variation among near-minimum circuits from variation among consumer subsets of a fixed circuit.
