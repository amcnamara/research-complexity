# What one scalar of a shared update has to read

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidates · [transfer and assumptions](transfer.md) · [tests](switches.py) · [Lean](Disclosure.lean)

Use one positive fixed-mean image of a grouped array as in [the transfer](transfer.md#grouped-images), **without** first expanding positions. Let $M$ be its positive transversal mass, constant across each family below. Fix three binary groups and one option $a,b,c$ in each. Every safe first update satisfying the common triple condition has to give the same value of

```math
 T(a,b,c)=t_{a^+b^+c^+}/M .
```

Here and below uniqueness is asserted on the constructed inputs. Other entries of the update need not be unique. Two consequences hold even when the rule operates on individual bits.

* In a family with $l$ local choices and physical size $`R=O(l)`$, the scalar distinguishes their parity. All incident rows of the three labels are fixed. A single exact rational formula in all the input bits needs numerator and denominator degrees **summing** to at least $l$. Error below half the gap still forces maximum degree at least $`l/2`$.
* At physical size $`R=O(d)`$, a different family requires order $`d^2`$ adaptive probes of whole pair fields to distinguish $T=0$ from $T=1/4$. This holds also for success probability $2/3$ on each input with private random coins. Singletons and the three rows can be given for free.

These are limits on **how the update is specified**. The second bound is only linear in the number of pairs. Neither bound rules out a polynomial circuit reading the whole input.

## Equality from two cuts

After a positive option reveal use the normalized child profile from the transfer restricted to remaining data groups. Write $p(D)$ for its mean on an event, meaning any subset of one group, and $p(D,H)$ for a pair sum between groups. A group has total one. Two event descriptions $D,F$ on distinct groups that agree in the input, with $`p(D,F^c)=p(D^c,F)=0`$ there, still agree in the child by zero inheritance. By group totals their child means coincide. For any event $L$ of a third remaining group, safety on $`D\cup F^c\cup L`$ gives

```math
 0\le 1-p(D)-(1-p(F))-p(L)+p(D,L)+p(L)-p(F,L)
       =p(D,L)-p(F,L).
```

The opposite cut with $`D^c,F,L`$ gives equality. The same proof works for agreements created within the child by further zero means. Thus a deterministic change of description may be made inside a triple by conditioning on a third option and using the equality against the other coordinate. Sums over several options follow by linearity. This step uses the **conditional** cut requirements. An arbitrary extension supplying only consistent pair marginals need not have them.

## Independent switches in disjoint blocks

Take $l\ge2$ and $m=l+1$. Use binary groups for a flag and the two ends, and $m$ four-option groups. Add $m$ deterministic singleton groups, giving old size $`n_0=2m+3`$. Their $5m+6$ labels fit. Fix switches $`s_1,\ldots,s_l`$ and put $`s_0=0`$. For bits $`U_0,\ldots,U_m`$, the end groups report $`U_0,U_m`$ and group $j$ reports

```math
 (U_j\mathbin{\oplus}s_j,U_{j+1})\qquad (0\le j\lt m).
```

First use independent fair bits, calling this distribution $u$. All pair observations among these groups are constant except consecutive four-option groups. Their shared bit agrees or reverses according to the single switch at the junction. The end groups are unaffected.

For the conditional law $v$ at flag one take the two equally weighted paths on which every reported pair has equal coordinates. They are complements. Each group is fair on its two diagonal options, and each end is fair. We want these restrictions on a positive part of the mass while keeping the unconditional observations exactly as under $u$.

Let $`\mathcal S`$ contain all subsets of the union of the bit scopes of any two four-option groups, taking the union of these collections over all such pairs. It includes the empty set. Its size is at most $`16\binom m2`$. Write

```math
 \chi_I(U)=(-1)^{\sum_{j\in I} U_j},\quad
 D(U)=\sum_{I\in\mathcal S}(\mathbb E_v\chi_I)\chi_I(U),\quad
 L=1+|\mathcal S|.
```

Give flag one the subprobability $v/L$ and flag zero the subprobability $`(1-D/L)u`$. The latter is positive since $`|D|\le L-1`$. The total has mass one. For any function of at most two reported groups, including end groups, the expectation under $v$ equals its integral against $Du$ by orthogonality of the characters on its scope. Thus all unconditional observations remain as required. The flag pairs are constant too, by the one-group laws under $v$ and $u$. Integer mass $`2^{m+1}L`$ suffices.

Take $a$ to be flag one, $b,c$ the zero ends. In the child for $a$ only the two diagonal options in each four-option group have positive mean, by (3) of the transfer. The original impossible pairs persist. The event of state $00$ in group zero agrees with $b$. At each junction the next such event copies or complements the preceding one. Finally the last one agrees with $c$. Applying the two cuts above propagates each intersection with $b$ as either its previous value or $1/2$ minus that value. The initial value is $1/2$ by the pair support. By (4) of the transfer this forces

```math
 T(a,b,c)=\frac{1}{2L}\mathbf1\{s_1\oplus\cdots\oplus s_l=0\}.
```

This conclusion holds for every safe symmetric choice. Merely computing the triple in one hidden law would not prove it.

Use the pinned embedding with its actual dilation. All singleton masses and the total are fixed across switches. Thus only the disjoint junction rectangles of original data pairs change. All other adjustments, including all filler rows outside these rectangles, are constant because nonfiller row sums are fixed. Take the admissible unsigned representation $`(Az^0+\Delta,0)`$ edge by edge. Every single bit in it is constant or depends on **one switch**. Any rule working for every signed encoding must handle this one. The physical common triple values are separated by $`M/(2L)`$. The signal $`1/(2L)`$ in extracted units need not be large in physical units.

In particular suppose a ratio $P/Q$ in the input bits has nonzero denominator and error strictly below $`1/(4L)`$ for the extracted scalar. On these inputs the sign of $`(P-Q/(4L))Q`$ represents parity. Each monomial missing a switch has zero correlation with parity under uniform switches. Strict sign agreement gives nonzero correlation. So

```math
 \max(\deg P,\deg Q)+\deg Q\ \ge\ l .
```

For the stronger sum bound under exact evaluation, $P$ vanishes on odd inputs and is a nonzero constant times $Q$ on even inputs. Then $PQ$ has positive correlation with parity. For two-sided error the displayed maximum bound applies.

## A hidden triangle

Use three binary groups reporting $A,B,C$ and three pools of $d$ four-option groups. Add $2d$ deterministic groups. The old size $5d+3$ fits the $14d+6$ used labels. Select one group in each pool. On independent fair bits $U,V,W$ and a fixed flip $e$, let the three selected groups report respectively

```math
 X=(U,V),\qquad Y=(V,W),\qquad Z=(W,U\oplus e).
```

The binary observations are the differences modulo two of the corresponding coordinates. The remaining groups in each pool report $`(P,P\oplus D)`$, with $D$ that pool's binary observation and $P$ a fresh independent fair bit for each group.

For comparison use a genuine baseline with independent binary observations and *every* group filled by the fresh-bit rule. Use the same integer total $`2^{3d+3}`$ throughout. The three observed bits in the selected construction are pairwise independent. A selected group is uniform conditional on its own difference among the two corresponding choices and is independent of each other binary observation separately. Hence every observed pair agrees with baseline except between two of the three selected groups. This includes pairs of two groups in the same pool, by conditional independence of the fresh draws given the pool bit. All singleton and total masses stay fixed. As above, the positive embedding preserves this confinement to three rectangles, even at the bit level with the indicated representation.

Take $a,b,c$ to report zero. The three selected groups encode the three binary observations deterministically. Inside the extracted triple replace each binary event in turn by its selected group's diagonal event using the two-cut equality, conditioning on one of the other two groups at each step. The joint array on $X,Y,Z$ is nonnegative, symmetric and recovers the pair laws by (2)–(4) in the transfer. Thus each positive triple satisfies the three shared-coordinate identifications, by their pair supports. Its three differences have parity $e$. The event that the first two differences vanish has probability $1/4$ by the corresponding pair. Consequently

```math
 T(a,b,c)=\tfrac14\mathbf1\{e=0\}.
```

A probe may read both unsigned fields of any pair, using arbitrary computation and the previous transcript. There is no other input-dependent advice. Choose the three selected groups independently and uniformly, and the flip by an independent fair bit. For a fixed random tape follow the baseline transcript up to $q$ probes. A specified pair lands in a selected rectangle with probability at most $`1/d^2`$. Until this happens the transcript is identical to baseline, independently of the flip. Hence success at distinguishing the two forced answers is at most $`1/2+q/(2d^2)`$, including after averaging the private random tape. A worst-case budget with success at least $2/3$ per input requires $`q\ge d^2/3`$. This also applies to error strictly less than $1/8$ in the extracted value. All three incident rows are already available on the baseline. Shared preprocessing using the whole array would itself count as observations.

## Verification and context

[Exact checks](switches.py) enumerate 124 switch settings at lengths two through six, with the signed background correction, verify the affected rectangles and propagate the forced masses. They also compare all sixteen two-member-pool triangle cases with baseline and check every supported triple of selected groups. These are checks before the affine embedding. [Disclosure.lean](Disclosure.lean) checks the two-cut implication and finite copy or complement propagation. The signal and query arguments are by hand.

For background on the difference between local pair constraints and triangle constraints see [Wainwright and Jordan, sections 4.1 and the discussion of cycle inequalities](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf#page=86). The character argument is the elementary parity degree obstruction, related to the [threshold degree literature](https://web.cs.ucla.edu/~sherstov/pdf/hshs.pdf#page=2). The claim here concerns the *forced* one-entry readout from a conditionally safe transition on the positive slice. No general lower bound on the price of a separator follows.
