# A threshold recurrence using only ordinary tests on deletion cards

Let $A,B$ be any [ordered graph pair](flag.md) with no containment, on $n$ vertices and $`m=\binom n2`$ edge coordinates. Write $`t=|A|`$, $`|B|=t+d`$, $`d\ge0`$. The following recurrence needs an ordinary test **only on the lower layer**.

Assume a Boolean circuit of size $s$ accepts all labellings of $A$ and rejects all $t$-edge subgraphs of all labellings of $B$. Call the latter subgraphs deletion cards. The circuit may use NOT gates, including on input bits. It can take arbitrary values anywhere else. A positive separator costs

```math
O\!\left(
\binom md(s+m^3+1)
+(m+1)^2\sum_{j=0}^{d-1}\binom mj
\right).
\qquad (3)
```

In fact the proof works on arbitrary lower and upper families of these weights, replacing deletion cards by all $t$-subsets of upper words. Conversely every positive separator already rejects all these cards by monotonicity. The only loss in this comparison is the cost of enforcing the promise across the two weights.

## A gate for each set

Use one gate output $`H_S`$ for every subset $S$ of positions with $`|S|\le d`$. Its two obligations are to accept every lower word missing all of $S$ and reject every upper word containing all of $S$. It sees the original input. At $`|S|=d`$ clear the bits of $S$ to zero and use the ordinary separator on that input. Both obligations now have weight exactly $t$. The [slice construction](flag.md#equal-weights) gives cost $`2s+O(m^3+1)`$ per such $S$.

At $`|S|=j\lt d`$ set

```math
H_S=\left[\sum_{i\notin S} H_{S\cup\{i\}}\ \ge\ m-t-j\right] .
\qquad (4)
```

On a lower word missing $S$ there are exactly $`m-t-j`$ missing positions outside $S$. Every corresponding child passes. On an upper word containing $S$, each child from a present position fails. There are only $`m-t-d\lt m-t-j`$ missing positions in all. These bounds allow adversarial outputs on all unconstrained children. An ordinary unary prefix counter uses at most $`2m^2`$ positive gates per internal set. Share the child computed for a given set across all parents. This proves (3) at the empty set.

Compare [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10). That result starts with ordinary computation of a monotone function and covers its whole band using restricted functions and substitutes for complemented inputs. Here the bottom test need only distinguish the two indicated families. The internal gates in (4) use just the count of successful children.

## Consequences for the pair question

* For any **constant** bound on $d$, a common polynomial bound for ordinary separation on each pair of nonisomorphic graphs is sufficient. Use one such test for $A$ versus each isomorphism type of card and AND them. There are at most $`\binom{t+d}d`$ such types, none isomorphic to $A$. Conversely a positive separator even at a prescribed fixed surplus implies the ordinary pair bound. To see this for equal-weight nonisomorphic inputs, first use [the construction (1)](flag.md#construction) at even order. Use the padding below to force exactly the specified surplus.
* At $`d=O(\log m)`$, an unconditional **quasipolynomial** positive price suffices. Use ordinary isomorphism with the hardwired graph $A$ as the one test for every card. [Babai's quasipolynomial theorem](https://doi.org/10.1145/2897518.2897542) gives ordinary size $`\exp((\log m)^{O(1)})`$ by the polynomial-size simulation in the time bound. The count of states in (3) is at most $`(d+1)m^d`$. Thus this use of the theorem does not give polynomial price at the requested width.
* For $`d=\lfloor C\log_2 m\rfloor`$ with fixed $`C\gt0`$, even the last level of this construction has at least $`(m/d)^d`$ sets for large $m$. This is a limitation of the construction. A different positive circuit may share more or avoid these sets entirely.

For the padding in the first item, take $2d$ additional independent vertices and $2d$ additional universal vertices. The padding changes the order by $4d$ and raises the threshold by $2d$. Keep the independent vertices anticomplete to the original graph and insert the $d$ matching edges among them on the no side. Outside the universal vertices a clique is confined to the original graph or to at most two padding vertices. The original threshold is larger than two. Both HC answers are unchanged, the surplus is exactly $d$, and the two padded input orbits contain all the extended old labellings. To recover a separator for the old pair, put the matching edges at zero on **both** inputs. On an old negative this gives a subgraph of a padded negative, so a positive separator still rejects. This accounts for using a **single** substitution on the two sides.

## Checks

[Lift.lean](Lift.lean) proves the two interior count inequalities, and [lift.py](lift.py) checks 51,531 promised states including 20,018 tight comparisons through nine coordinates with adversarial off-promise values. Use the [replay commands](flag.md#prior-and-checks) with these file names. Both declarations passed with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The gate construction, asymptotics, padding and the external isomorphism theorem are outside that check.
