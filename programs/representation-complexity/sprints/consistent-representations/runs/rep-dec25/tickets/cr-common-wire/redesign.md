# Choosing tables and testing arbitrary rewrites

## The least set of column gates

For fixed proof syntax and a fixed language $K$, the [table choices](transfer.md) need no search over gate colorings. Fix a width cap $`w\ge1`$. Start with all gates with $`r_v\gt w`$. Close forward along wires of the proof DAG toward the output, including all consumers. Call the resulting set $U$.

* A choice with this width, allowing [repairs of failed products](price.md), exists exactly when every $`v\in U`$ has $`c_v\le w`$.
* In that case compute the number $`t_*`$ of missed prime columns at ANDs whose **two** inputs lie in $U$. This is the minimum number of missed columns among all such choices. The criterion with no extra repairs holds at this cap exactly when $`t_*=0`$.

Indeed every permissible choice must use columns throughout $U$ because row parents take only row children. This forces every counted failure. Choosing columns on $U$ and rows everywhere else incurs exactly these failures. Prime columns that are duplicates agree on every pair of valid subproofs, so picking a different representative does not change the test. This is a forward scan given the finite matrix and product data. Forming those data may take exponential time or more. [Choice tests](choice.py) compare the rule to enumeration, and include the case of one large prime row count on a gate with many consumers.

In particular the obstruction at a fixed cap has two possible forms. There can be a path from an excessive row count to an excessive column count, allowing a path of length zero. Otherwise the only obstruction to the uncharged rule is an actual failed product reached on both sides from excessive row counts. Two paths may come from the same gate. This statement applies to the specified local rules.

## Consequence that permits redesign before choosing the tables

The following implication uses the **deterministic** case of the published [neighboring budget comparison, (13)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md) at `b324db8a895f2e73ae287de5ba46b7959a931809`, with deletion count one. Its [pinned review](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) at `05f3ab61e48a1b7f2d13c730c6dfb838bf67d134` covers that input. The premise uses the external [degree-three host theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L85-L97). I checked the statement and the published application. I did not rebuild the external development. No part of the construction or counting example in (2)–(20) needs this input.

**Imported input.** For fixed $`\alpha\gt1`$ and integer $`p=p(n)\ge0`$ with $`p=o(\log n)`$, at infinitely many lengths there is an increasing total bit with a circuit of size at most $`S=n^\alpha`$ using at most $`p+1`$ NOTs, for which every circuit with at most $p$ NOTs costs at least $`S^{2-o(1)}`$. This input counts NOTs in the total. Subtracting $p$ gives the same bound for $`B_p(f)`$.

**Deduction here.** At each such length permit **every** implementation of this same bit with at most $`p+1`$ NOTs and size $`S^{1+o(1)}`$, with a common bound on the little-oh. Eventually it must use $`p+1`$ NOTs. Choose any topological order, any positive producer of size $`b\le S^{1+o(1)}`$ on the retained wires and raw bits, and **any** one language of its complete proofs whose enabled-proofs test is sound on all realizations and covers the pivotal positives. The default (4)–(6) always supplies one such instance. The source, producer, language and order may all depend on the function.

For any feasible table cap $w$ on this instance,

```math
S w^3+t_*N_w\ \ge\ S^{2-o(1)}. \qquad (21)
```

Indeed (1) holds since the target is increasing. Apply (14) with the original binary count $`B\le S^{1+o(1)}`$ and the minimum-failure choice above. Absorb the common subpower factors and absolute constants on the right of the comparison. The lower bound applies to the actual output of this redesign, which keeps only $p$ NOTs. It allows any other design as well.

Hence every choice with no missed columns needs $`w\ge S^{1/3-o(1)}`$. At $`w\le S^{1/3-\delta}`$ for fixed $`0\lt\delta\lt1/3`$, either the path obstruction occurs or the forced failures satisfy $`t_*N_w\ge S^{2-o(1)}`$. Since $`t_*\le bw`$ and $`N_w\le2^w`$, any feasible width is at least $`(1-o(1))\log_2 S`$. For the last assertion it suffices to examine $`w\le\log_2 S`$, where $`w=S^{o(1)}`$. The quantifier over rewrites is essential. A bad choice on the supplied DAG alone could not prove any of these assertions for other implementations.

The unconditional sharp example in (15) and the conditional consequence (21) are different families. The former charges a guard already expensive in the source. The latter imports a genuine neighboring-budget separation to deduce structural restrictions on **all** economical sources and their proof systems.

## The specified fixed-data control

At `4a70c256a84d8588b8c95538b141699f5a1ba60d` the [repair comparison](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md) cuts the **first** NOT. Its positive test $M$ from raw data matches $f$ wherever $`g\ne f`$, with $g$ the first guard. The stated price is $`B+\mu(f,g)+4`$, with the four gates unnecessary if the continuation is nondecreasing in its replacement bit. Its worst continuation gives a fixed-data oracle lower bound. I use no such lower bound for redesign.

For a single NOT, the pivotal sets are contained in that disagreement set. Our default $J$ in fact satisfies the stronger test too, since $`J=D`$ below the guard and $`J\le f`$ everywhere. For several NOTs the retained history matters, and (14) computes a sufficient test on the actual earlier wires without requiring a monotone replacement for an arbitrary first NOT ahead of later inversions.

**Strict difference between the tests.** Let $W$ be the OR of $`m\ge1`$ raw bits, with two further independent bits $`g,b`$. Use the two consumers in

```math
H(z)=W\lor(gb)\lor(gz)\lor(bz),\qquad z=\neg g.
```

The answer is $`f=W\lor b`$. Both consumers are pivotal for some inputs. The raw wire $b$ itself works for both, with zero new gates. In contrast $`\mu(f,g)=m`$. For fixed other inputs a true answer forces the test to accept at $`g=0`$, a false answer forces it to reject at $`g=1`$, and order forces both evaluations to equal $f$. Connecting $`m+1`$ essential bits requires $m$ binary gates, attained by OR. The unrestricted positive minimum is exactly $m$ as well. This compares the costs of two specified tests. It does not give a lower bound of $m$ on **added** gates when the original prefix is available.
