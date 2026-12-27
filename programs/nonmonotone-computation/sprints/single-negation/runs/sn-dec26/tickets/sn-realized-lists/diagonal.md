# How much does a matching cost to realize?

This tests [the two reference prices](blocks.md#the-two-earlier-price-scales) using **actual** weighted positive tests. We give both lower and upper estimates on one sequence of tagged promises (11). All four subproblems below use the same target, the same split, the same price per unit of source and the same input length. Only the prescribed incidence requirements, lists and their number change. Throughout this experiment $`b=1`$.

## A choice of four sizes

Start with the [padded sequence from the earlier interval argument](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#a-sequence-on-which-the-losses-diverge). Write $`f_0`$ for its increasing bit on $n$ inputs, $`M_0=S_0(f_0)`$, $`a_0=1+S_1(f_0)`$ and $`F_0=M_0/a_0`$. We need $`a_0\ge n`$ and $`F_0`$ growing faster than every polynomial in $n$. This example uses the [dense matching lower bound of Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) and polynomial general size via that argument. It gives no polynomial upper bound on $`a_0`$.

Use the following four scales, with integer counts $`r_\theta`$.

```math
E_0=\sqrt{a_0 M_0},\qquad r_\theta=\lfloor F_0^\theta\rfloor,\qquad
E_\theta=r_\theta E_0\quad(\theta=1/8,1/4),\qquad E_{\rm top}=M_0 .
\qquad (18)
```

For each such $E$ there is a restriction $g$ of $`f_0`$ with $`E\le S_0(g)\le 2E+2`$. Follow the child with larger positive size as one variable is fixed at a time, stopping at the last size at least $E$. A positive parent is the low child OR the high child AND the split variable, costing at most twice the larger size plus two. At the top scale use $`f_0`$ itself. Retain fixed-out variables as unused inputs. In all cases $`S_1(g)\le a_0-1`$.

Use the standard reduction of duality to self-duality with two extra inputs, as in [Gaur, Section 4.2](https://citeseerx.ist.psu.edu/document?doi=a53f129316a2de84b1c48fd78f12ea8b65db8e08&repid=rep1&type=pdf#page=65). With $`g^*(x)=1-g(\bar x)`$ put

```math
f_E(x,p,q)=(p\land q)\lor(p\land g(x))\lor(q\land g^*(x)).
\qquad (19)
```

Complementing all inputs interchanges the two valid choices and exchanges double high with double low. Thus $`f_E`$ is self-dual. Its minimal winners correspond bijectively to its maximal losers by complementation, including any unused coordinates. The cofactor at $`(1,0)`$ gives $g$, and dualizing positive gates costs the same, so $`E\le S_0(f_E)\le 4E+9`$.

The price with one NOT is $`O(a_0)`$. Write $`g=F(x,\neg G(x))`$ with $`F,G`$ positive by cutting open the NOT, allowing an unused port. Then $`g^*=F^*(x,\neg G^*(x))`$, with the port dualized as an input. Feed both open circuits the complement of the **one** signal $`(p\land G)\lor(q\land G^*)`$. Mask as in (19). On invalid choices the port has no effect. This uses one inversion in all.

## A common source

Use two more pairs of rails as a four-way selector $j$. On valid choices compute the corresponding $`f_E`$ on shared raw inputs $`w=(x,p,q)`$. Any double high forces one. In its absence an incomplete selector forces zero. Call this base $f$ and set $d$ equal to its length plus one. Each valid address is recognized positively there by two rails. One can positively select the guard, invert it once and select the open answer, with the invalid rule applied last. Restricting to the top address and then to $`(p,q)=(1,0)`$ recovers $`f_0`$. Hence

```math
M=S_0(f)=\Theta(M_0),\qquad 1+S_1(f)=\Theta(a_0).
```

Use the tags, total extension $H$, $`L=2^k`$ and balanced $`U,V`$ of [the block argument](blocks.md#setup). Then $`k=O(d)`$ and the full charge $`a=1+S_1(H)=\Theta(a_0)`$. Use **all** of (11), namely the base extrema with plus tags on winners and minus tags on losers. At a valid selector these extrema are exactly the corresponding $`f_E`$ extrema, since lowering a required selector rail forces zero and raising a low one forces one. Invalid selector extrema are included too.

Choose the split also to satisfy (12) for the top address alone with base price $`S_0(f_{E_{\rm top}})`$. The same bound on the failure probability applies by fixing its address and counting circuits as there. The finite extra union keeps positive probability of success. The minimum separator price on (11) is $`\Theta(M_0)`$ already from this address by (12) with $`J=0`$. The upper bound ignores the tags.

## A matching forcing price

Fix a valid address $j$ for $E$. Choose any matching $`\mathcal D`$ of at least $`L/8`$ pairs $`u\in U,v\in V`$. At each matched pair require just the following exceptional pairs, where $y$ runs through the minimal winners of $`f_E`$.

```math
\left((y,j,u),(\bar y,j,v)\right).
\qquad (20)
```

These form a matching of individual inputs. Within a matched block they account for at most $`O(d/E)`$ of the uniform pairs at that address, since listing all its minimal winners by minterms would cost at most $`O(d)`$ per winner. The relation inside a block is fixed independently of any list.

Let $`\mathcal I`$ be any group of lists required to witness (20) by its **union**, with $`T(\mathcal I)=2\sum_{i\in\mathcal I} T_i`$. Then

```math
T(\mathcal I)\ge\Omega(E/d^3).
\qquad (21)
```

Indeed, we may suppose $`T(\mathcal I)`$ is below a sufficiently small constant times $`E/d^3`$. Use the single OR of the comparisons [(2)](signals.md#why-real-lists-allow-this-substitution) of size $`O(d^3 T(\mathcal I))`$. The [reverse correction (13)](blocks.md#two-simultaneous-counting-properties) discards $`O(d^4 T(\mathcal I))=o(L)`$ tags, so at least one matched pair survives. Here we used the count (13) directly, which only needs this deletion estimate. At those two tags write the comparison as $C$ and substitute

```math
w\longmapsto C((w,j,u),(w,\bar j,\bar v)).
\qquad (22)
```

Tags and selectors in this formula are encoded rail vectors. Both occurrences of $w$ are raw wires. On winning extrema it accepts by (20), since the second formal input contains the complement of the second word. On losing extrema it rejects by (13), since the complement of a losing extremum is a winning extremum at this same address. Thus it computes $`f_E`$ everywhere by positivity. This contradicts $`S_0(f_E)\ge E`$ for the chosen small constant. The argument works even if a different list witnesses each pair. It also works with $`B_i\le 2g_i`$ in the requirement by using twice the threshold in the comparison at constant relative cost.

A positive wire strictly ordering one matched pair has no obligation to reject the reversed **base** inputs at these two tags. Without (13) the conclusion of (22) fails even for the constant answer one on this block.

## Realizing arbitrary pairs at that price

There is also an upper bound. One list realizes **any** prescribed graph within the chosen address on (11), and no edges outside it, for $`\mathrm{poly}(d) E`$. Here and below a law of tests means a finite weighted list, with the weights of any split atoms divided accordingly.

**Ordinary list.** Use [the signed Walsh and noise list (12)](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/tags.md#a-cheap-unit-solution-on-the-split). Let $I$ be the largest power of two at most $a$, and $`K=L/I`$. Regard the tag sign table as $I$ rows of $K$ entries. The normalized Walsh coefficients of each row have absolute sum at most $`\sqrt K`$ by Parseval. With probabilities given by these absolute values divided by $`\sqrt K`$, use the corresponding signed characters, filling the remaining mass by a fair constant. Choose one such test per row, use the paired rails to select the row, and give the law total weight $`\sqrt K`$. Each test costs $`O(ad)`$ including the charge, since both signs of parity can be maintained using paired inputs. Add weight $`\sqrt K`$ of a uniform character of the entire tag with independent fair sign. Scores are $`\sqrt K\pm 1/2`$ at the respective tags. This second law alone gives $`B=\sqrt K/4\gt1`$ between distinct tags for sufficiently large $n$. The list has price $`O(ad\sqrt K)=O(d^{7/2} E_0)`$ and no exceptions.

**Changing votes at one address.** For each ordinary atom, split its weight in half and give it a fair constant on the designated address, keeping its original action outside. Next add the following two sets of votes at that address, each extended by a fair constant outside by the same splitting rule.

1. Use the exact $`f_E`$ with weight one.
2. Use a uniform signed character of the whole tag with weight four.

The outside of the designated address includes invalid selector extrema. Here is an explicit positive switch there. For the four addresses $l$ write $`S_l`$ for the AND of their required rails, and $A$ for the OR of the two double-high indicators. Denote by $`P_l`$ the intended test at address $l$ and by $`P_{\rm out}`$ the ordinary outside choice for this atom. Use

```math
\left((\bigvee_i w_i)\land(\bigvee_l(S_l\land P_l))\right)
\lor
\left(\left(A\lor\bigwedge_i w_i\right)\land P_{\rm out}\right)
\qquad (23)
```

where the first parenthesis means the AND of the two indicated disjunctions. At a valid selector no extremal data word $w$ is all zero or all one. Indeed (19) has a winning input strictly below all one and a losing input strictly above all zero. At a double-high minimal winner $w$ is all zero. At an incomplete maximal loser $w$ is all one and no $`S_l`$ holds. Thus (23) implements the desired behavior throughout (11). The extra gates are linear in $d$ aside from the tests selected.

Subtracting half the total mass, the scores are $`+1/2`$ at every winner and $`-1/2`$ at every loser, including the mixed cases. Throughout the chosen address the reverse weight is exactly one, since opposite tag classes always have distinct tags. Elsewhere it exceeds one. In a mixed pair the uniform noise term of the ordinary list gives $`\sqrt K/4`$ by the independent fair split, and between two outside inputs it gives the same by distinct tags. The additional cost is $`O(E+ad)`$ aside from the ordinary list and its linear overhead per draw.

The two sides together in (11) form an antichain. The base extrema on either one side form an antichain, and distinct valid tags are incomparable. Apply [the perturbation (17)](ties.md#a-construction-with-two-point-sets) to retain precisely the desired pairs, paying arbitrarily little extra. Every test is positive on all raw inputs. This uses freedom to introduce atoms and choose nonnegative real weights, including very small ones. It imposes no tests of exact success away from the prescribed sets.

## The two budgets and the remaining product

More generally require $c$ disjoint groups among $t$ lists to cover a matching (20) each at the same address, with possibly different matchings. Within each group only its union is specified. Additional arbitrary pairs at this address may be prescribed in that union. The least total price up to polynomial factors in $d$ is

```math
t E_0 + c E .
\qquad (24)
```

The lower bound sums (21) over the groups and uses [the individual list bound in (21)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/power.md#the-price-inequality-for-actual-lists) on every list with separator price $`\Theta(M_0)`$ and charge $`\Theta(a_0)`$. The maximum of the two lower bounds is within a factor two of their sum. For the upper bound use one changed list per group and ordinary lists in the remaining places. Each changed list can realize its entire required union exactly, regardless of the number of matchings it contains. The lower bound even permits extra edges at other addresses. The upper bound requires none.

Take either $`\theta`$ in (18), $`r=r_\theta`$ and $`t=2kr`$. These have the same orders as in [the first calibration](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/graphs.md#parameters-and-a-genuine-price-for-comparison) and [the second](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/power.md#a-sharp-exponent-for-the-graph-argument). Use the very same $r$ perfect matchings on tags as in the abstract test. Keep only the complementary data pairs in (20) in each matched block.

* At $`E_0`$ one can assign a different group of $`2k`$ lists to each matching for aggregate price at most $`\mathrm{poly}(d)r E_0`$. Even the split into parts by differing rail can be realized separately by using the upper construction at each part.
* At $`E_\theta`$ one changed list can carry their entire union for the same order of aggregate price. That list alone must cost at least $`\Omega(r E_0/d^3)`$ if it witnesses a whole matching. Requiring a distinct group per matching now costs at least $`\Omega(r^2 E_0/d^3)`$ in total. Hence one must distinguish assigned groups from unrestricted witnesses.
* At $`E_{\rm top}`$ even one matching costs at least $`\Omega(M_0/d^3)`$ in the union, beyond both budgets. The complete blocks of the graph control contain it.

For the affordable constructions the product at the top address remains entirely free of edges and costs $`\Omega(M_0)`$ by the simultaneous choice of split. Thus $`R=\Theta(M_0)`$ even at the higher budget. On this same promise, giving the abstract matchings complete blocks instead leaves maximum price $`\widehat R\le\mathrm{poly}(d)M_0/r`$ by [the earlier (18)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/graphs.md#matchings-as-a-test-of-the-estimates) for a suitable choice of the matchings. The abstract upper bound comes from listing one small projection on tags. It ceases to apply to partial blocks.

These conclusions distinguish graph specification, actual realization, and preservation of an expensive product. All price comparisons here concern (11), with the source price taken from the total $H$. The construction does not give unit gaps on **all** extrema of $H$. It yields no counterexample to a better total exponent.
