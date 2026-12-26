# The exact cost of leaving the even thresholds free at sublinear width

**HOST · family · deterministic candidate.** We can characterize the problem with arbitrary redesigned ranks solely by a boundary condition on the raw gates and an ordinary size condition. The loss in width in one direction is $`O(m\ell/L)=o(m)`$. This use of the even cuts will allow a signed test to be wrong away from the boundary.

Use [the same seed and positive gate model](consensus.md). On the $m$-cube a boundary edge joins $X$ to $`X\cup\{v\}`$ for $`v\notin X`$ when the seed $h$ changes from zero to one. Call a nondecreasing integer score $s$ with $`s(\varnothing)=0`$ and maximum $`v_*`$ admissible if

* all its threshold cuts have polynomial price in raw positive OR, AND, OR, AND, OR form, with one exponent across lengths and thresholds, and
* $s$ strictly increases at **every boundary edge** of $h$.

Only scores of polynomial span are considered. Equivalently, use an ordered list of $`v_*`$ raw functions and take the largest true index, with zero for no hit. Each threshold is the OR of a suffix and keeps the form. A rise requires a hit beyond every index already active at the lower word. Separate unranked tests distinguishing the two words need not meet this requirement.

**Equivalence.** On any common length set, the following eventual conditions with a fixed polynomial exponent in each are equivalent.

1. Some one nondecreasing rank $r$ of width $`u=o(m)`$ has all odd comparisons in the raw model and all even comparisons in arbitrary positive binary DAGs.
2. Ordinary size $`C(h)`$ is polynomial in $n$ and there is an admissible score of span $`v_*=o(m)`$.

In particular the implication from 1 to the score uses no even wires or price hypothesis on the even cuts. There is no assertion that the even outputs of the **same** arbitrary score come cheaply.

## Necessity

Let $`s=r+h`$. Its cuts $`[s\ge i+1]`$ are exactly the odd cuts $`G_i=[2r+h\ge 2i+1]`$. It is nondecreasing and strictly increases at each boundary edge. Since $`h(\varnothing)=0`$ and $`h([m])=1`$, its span is $`u+1`$. To see the ordinary condition, recover $h$ by OR of $`G_i\land\neg E_{i+1}`$, where $`E_i=[r\ge i]`$ and $`E_{u+1}=0`$. This uses at most polynomially many ordinary gates.

## Sufficiency and finite price

Strictness on edges implies strictness at every comparable false and true pair, by taking an increasing path. Consequently $`s\ge h`$ and $`r_0=s-h`$ is nondecreasing. Let $`z\ge1`$ be an integer, let $`j(X)=\lfloor |X|/z\rfloor`$ and take

```math
r(X)=s(X)-h(X)+j(X),\qquad
u=v_*-1+\lfloor m/z\rfloor . \qquad (1)
```

For both constructions below $l$ ranges from zero to $`\lfloor m/z\rfloor`$. The odd comparisons are

```math
G_i=\bigvee_l \big([|X|\ge lz]\land [s(X)\ge i+1-l]\big). \qquad (2)
```

Thresholds beyond a range have their natural constant values. Weight thresholds have raw form by [the group tests](consensus.md#from-signed-cnfs-to-odd-cuts). Intersecting two raw ORs of terms just pairs the terms and concatenates their lists of requirements. This is polynomial even after taking the OR in (2). It gives the exact raw form at every address.

For the even comparisons use the increasing functions $`F_{i,l}=[r_0+l\ge i]`$. Each has a small **ordinary** circuit from the signed complement of $h$ and the cuts at $`i-l`$ and $`i-l+1`$ of $s$. Write $`C_{i,l}`$ for a positive computation vanishing below weight $lz$, agreeing with $`F_{i,l}`$ at weights $lz$ through $`(l+1)z-1`$ and one above. We give an implementation below. Set

```math
E_i=\bigvee_l \big([s(X)\ge i-l]\land C_{i,l}(X)\big). \qquad (3)
```

At $`l=j(X)`$ the inner clip is exact and implies its guard. At larger $l$ the clip is zero. At smaller $l$, a passing guard gives $`s(X)+j(X)\ge i+1`$, enough even after subtracting $`h(X)`$. The guard prevents the automatic upper acceptance of an earlier clip from spoiling an even answer.

### Paying for the positive computations in (3)

Use the [labels](consensus.md#a-label-and-two-scales-of-subsets) with excess $`z-1`$ and a **single** group on all positions. For each weight $p$ in the interval and each label, require existence of a $p$-subset of the input with that label. For every position test existence again with presence or absence from that subset imposed. Here depth is free. With one state per prefix of the positions, size so far and label so far, OR the skip transition and the take transition, gating the latter by the raw bit. At the designated index suppress whichever transition is forbidden. Start with the empty prefix, size zero and label zero. This gives all requests using $`m^{O(1)}2^{O((z-1)\log(m+1))}`$ positive gates, including repetitions for every label.

On the interval, whenever the existence guard passes, the signs are those of one actual $p$-subset by uniqueness. Evaluate the ordinary circuit for $`F_{i,l}`$ positively on these signs by propagating both polarities through each gate. AND and OR use their De Morgan partners, and NOT exchanges the two wires. A successful guarded answer implies $`F_{i,l}(X)`$ by monotonicity. For completeness take the label of the input itself at its actual weight. OR over all these tests and include the upper threshold. This proves the clip specification. It is a global version of the constant-weight class argument in [BAND](https://github.com/amcnamara/research-complexity/blob/4ae0de811a5311caaa00a8a4a2ac81d592da6459/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/advice.md#sharp-leading-term-with-free-monotone-maps), with an explicit positive state computation. The unrestricted positive DAG is used only for even cuts.

Let $S$ bound the price of a raw score cut and its list of gates, counting a distinct reused gate only once. Use a fixed layered presentation, removing repeated and duplicate constant inputs. Its wires and occurrences after expansion through five layers number at most $`(S+m+2)^{O(1)}`$. All comparisons together in (1)–(3) cost at most

```math
(C(h)+S+m+v_*+2)^{O(1)}
\left(n^{O(1)}+2^{O(z\log(m+1))}\right)
```

binary gates, with the $n$ term for the raw weight thresholds. Take $`z=\max(1,\lfloor L/\ell\rfloor)`$. Then (1) gives the asserted additive cost and one polynomial degree suffices. The construction uses no free evaluations at any address.

## What an inexact test would suffice to do

Partition the weights into consecutive nonempty intervals $`I_0,\ldots,I_{N-1}`$. On each let $`B_j`$ be a raw increasing test that is zero below its interval, one above, accepts the upper endpoint and rejects the lower endpoint of **each boundary edge internal to the interval**. No accuracy is requested on any of its other words. One valid score before subtracting the constant at the empty word is

```math
s(X)=2j+B_j(X),\qquad |X|\in I_j . \qquad (4)
```

Its even-indexed thresholds are weight comparisons and its odd-indexed thresholds are the $`B_j`$ themselves. It increases across intervals and it increases on every boundary edge within one. It has span at most $`2N-1`$. Singletons can always use a weight threshold. Thus $`o(m)`$ intervals suffice, assuming polynomial ordinary size and one polynomial price for the tests. In particular up to $`o(m)`$ arbitrarily placed exceptional weights can be left to the even computation if the remaining runs split into $`o(m)`$ solvable intervals. This is a sufficient way to build a score, while the equivalence allows arbitrary redesign.

[Boundary.lean](Boundary.lean) verifies the arithmetic behind ordering, the odd and even constructions and the two kinds of increase in (4), using at most `propext`, `Classical.choice` and `Quot.sound`. The lift and gate counts are hand proofs. Run `python3 -B boundary.py`. [The finite check](boundary.py) uses every nonconstant monotone predicate on three bits and every normalized nondecreasing score of span one through three. Of 12924 pairs, 2664 meet the boundary condition. It checks 350784 comparison pairs at all widths one through four. Omitting the guard in (3) causes 43092 errors.
