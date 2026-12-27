# Fixed width with growing witness length

Keep the partial band model of [the comparison](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#the-band-description). In particular $`N\ge4`$ charges all input lengths, verification bits and gates, $`K\lceil\log_2 N\rceil^2`$ bounds each witness length, $`0\le k\le k+w\lt\ell`$ and the two exterior circuits $L,H$ are positive. Require a **total code on all $\ell$ inputs agreeing with every prescribed answer**. After this construction one can also precompose with any positive image map and retain the original raw inputs as spares.

For any fixed maximum width $`w_0\ge1`$ there are exact polynomial equivalences.

| Domain of the prescriptions, $`0\le w\le w_0`$ | Equivalent ordinary separator bound of [the decision comparison](decision.md#which-ordinary-decision-is-needed) |
| --- | --- |
| Every word prescribed | $T$, total pairs |
| Holes allowed | $P$, arbitrary disjoint pairs |

The implication to the ordinary assertion in each row follows from the single-layer construction there. The reverse direction below allows unrestricted positive exterior circuits. Fixed **width** here can still represent an unbounded **deficit** by [omission blocks](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs). These are subclass results. When the target need only agree after the raw map, the second row gives a sufficient condition. Its necessity uses the stronger specification.

## From an ordinary separator to a positive switch

On the middle layers let $Y'$ consist of words containing any prescribed one and $Z'$ of words contained in any prescribed zero. They are disjoint. Each has an ordinary verifier of size polynomial in $N$ with an additional $`O((w+1)\log(\ell+1))`$ bits of witness. For the first, delete at most $w$ coordinates, then verify a middle one or a low one at weight $k$. Any lower one inside the word can be padded to $k$ by monotonicity of $L$. For the second add at most $w$ coordinates to reach a middle zero or a high zero at weight $`k+w+1`$, using monotonicity of $H$ in reverse. Check range, presence or absence, distinctness and the claimed layer. Outside the middle one can prescribe a fixed side. Thus $P$ gives an ordinary separator $G$ for these two sets. If all words are prescribed $T$ suffices, since the pair then covers.

Here is a finite statement given **any** such separator with $g$ ordinary gates. Write $`D_j(U,a)`$ for depth $j$ of [COMPOSITION's pruning](https://github.com/amcnamara/research-complexity/blob/763e3e4b42dce84f804b017fc1d9e0daecf13ee5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#a-positive-test-through-a-chosen-number-of-layers), with budget $a$ on $\ell$ labels. It preserves short accepting sets and agrees with their upward closure through weight $`a+j`$.

For $`k+1\le i\le k+w`$ let $`C_i`$ be a positive circuit agreeing with $G$ on layer $i$ and zero below. Use threshold $i$ on the other coordinates for each complemented input, propagate both polarities and AND with $`[|z|\ge i]`$. This costs $`O(g+\ell^3+1)`$. Define

```math
\begin{aligned}
J &= [|z|\ge k+w+1]\lor\bigvee_{i=k+1}^{k+w}D_{k+w-i}(C_i,i),\\[0pt]
R &= D_w(H^*,\ell-k-w-1),\\[0pt]
A &= J\land R^*,\qquad B=A\lor L .
\end{aligned}
\qquad (9)
```

Use $B$ at weights through $k$, $A$ above. All components including both dualizations are positive.

* On the low exterior $`J=0`$, so the output is $L$. On the high exterior $`J=1`$ and $`R^*=H`$ exactly by the budget on the complementary word.
* In the middle, $J$ is one precisely if some middle subword is accepted by $G$. This follows by exactness of the corresponding pruning and the lower cutoff in $`C_i`$. At any point in $Y'$ the word itself witnesses this. No high zero lies above it. Hence $`R^*=1`$ by exactness through complementary weight $`\ell-k-1`$. At any point in $Z'$ every middle subword is in $Z'$, so $`J=0`$.
* A low one lies below only ones on the other side of the switch, by the middle assertion and order consistency at high weights. Each branch is positive. This proves increase everywhere. In particular different holes can be comparable. No monotonicity of $G$ on them was needed.

Implement the switch by [the paid projection](https://github.com/amcnamara/research-complexity/blob/32534ef1588b275e82f3b41349632ecb02f92cbe/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/traces.md#one-unweighted-majority) with $\ell$ systematic spares, $\ell$ counted features and threshold $`k+1`$. An additional positive map from $n$ raw inputs may instead use $n$ spares and $\ell$ counted features. With $`n\le N`$ a bound for all ports and gates is

```math
O\left(N^4+(w+1)^2(g+N^3+1)
\sum_{j=0}^{w}\binom{\ell}{j}\right).
\qquad (10)
```

Indeed there are $`w+1`$ prunings, each of depth at most $w$. The bound includes $`O(N^2)`$ ports and the binary threshold circuit. For $`w=0`$ no call to a separator is needed. For $`w=O(\log N)`$ the additional witness length still fits the quadratic logarithmic scale, but (10) does not yield the requested polynomial in general.

**Constant exterior variant.** For $`L=0,H=1`$ the circuit $J$ alone is a positive extension. Thus the same two ordinary assertions are equivalent to **positive** extension for the respective classes with these exteriors and fixed maximum width at least one. For general exteriors the proof uses one switch.

## Boundary and checks

Replacing $`R^*`$ by $H$ in (9) need not work. On three bits with $`k=0,w=2`$, use $`L=0`$, $`H=[|z|\ge3]`$ and prescribe ones on both middle layers. The separator can be constant one there. The untreated $H$ still rejects each middle one. The pruned dual accepts them because the high exterior has no zero.

[Join.lean](Join.lean) proves order and agreement of the combined switch assuming the positive components, order consistency, the separator conditions and the exact ranges used above. The axiom report contains only `propext`. The construction of these components and the cost bounds are hand arguments. [fixed.py](fixed.py) checks all three-bit choices of $`k,w`$, positive exterior circuits as functions, compatible middle prescriptions and separators on the middle layers. It checks 167,297 tables with exterior choices and 602,872 choices including the separator. Of these, 156,313 have a fall between middle words. Replacing $`R^*`$ by $H$ loses at least one prescribed one in 207,451 choices. The tests check the pre-projection switch. The [separate projection checks](traces.md#checks) deal with independent replicated ports.
