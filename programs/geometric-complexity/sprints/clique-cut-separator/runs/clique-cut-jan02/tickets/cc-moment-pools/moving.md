# Arbitrarily many overlapping pools with moving fixed labels

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate polynomial lift.** The [fixed sample list](design.md) removes both the rank restriction and the weight comparison on the old blocks of the [tilted layers](probe.md) at `1c68722221190074591cd10e46c98ad4d49a82aa`. It can handle full-dimensional variation of the old blocks on their available labels and exponentially many different fixed sets. Only a larger set of frequent labels needs to be found. A second version permits several such sets.

## One set of frequent labels

Use the [registered grid](../../../../MODEL.md#the-registered-test) with mask size $`R=s^3`$, $`r=s+2`$, $`k=3R`$, $`n=2R-2r-1`$, for sufficiently large $s$. Suppose a genuine probability law giving the measured pairs has the following construction.

1. There is a set $U$ with complement $V$ of size at least $R$. Pick **any** old block $`O\subseteq V`$ of size $`3r`$ with any distribution.
2. Given $O$, pick a fixed set $`F\subseteq U`$ of size $`R-r+1`$. Each label in $U$ occurs in $F$ with conditional probability at least $`1/2`$ for every used $O$. The choices can be correlated.
3. Take all of $F$ and one uniform member $i$ of $O$. Take $s$ further labels from $`P=[k]\setminus(F\cup O)`$ of size $n$. Given $`O,F,i`$ their distribution has density within $`1/(64k^6)`$ of one relative to uniform. No exchangeability is assumed.

The [original exact tilts](../cc-moment-superposed/limits.md#the-added-law) at `fb4841f747d14613e82612fa5ea6a9ee64165f40` meet this density condition. The four stratum sizes in that example are at least $`\binom{n-2}{s-2}`$ eventually, and the sum of absolute signed masses added is below $`1/2`$. Thus the unit counting weight of any one atom changes by at most $`1/(2\binom{n-2}{s-2})`$, and normalization changes the density by a further factor $`1+O(1/\binom ns)`$. Both errors are smaller than every inverse polynomial.

A polynomial list works for this family. In the case of a common $F$, take $`U=F`$. There is no restriction on how many different sets $O$ occur or on the smallest mixing weight. As another example take $U$ of size $`\lfloor 3R/2\rfloor`$, all $`3r`$-subsets of $V$ and independent uniform fixed sets inside $U$. Both indicator tables have full column span on their respective label sets, by subtracting sets differing in one label. All three families of roles may move and all of the small perturbations may depend on the roles. A common marker is unnecessary.

## A list generated from the input

Read $U$ by the singleton threshold $`h_x\ge1/2`$ after subtracting the fields and normalizing by positive mass. Indeed every outside singleton is at most $`1/(3r)+2s/n`$. Handle zero separately. If dimensions fail, omit the corresponding proposals. For each $`i\in V`$ and $`0\le l\le s`$, make the design in [the fixed list theorem](design.md#deterministic-lists) with

```math
         v=|V|-1,\qquad h=3r-1,\qquad \text{ground } V\setminus\{i\}.
```

The generator knows these numbers and uses the observed order of labels. For every listed $l$-set $T$ propose the support

```math
                            U\cup\{i\}\cup T.                            \qquad (1)
```

Use [the homogeneous slots](../cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` with cutoff six. The exclusion $`O\setminus\{i\}`$ is never a parameter of this generator.

## The simultaneous change of law

Fix $`O,i`$ in the proof only. First use the uniform reference for the $s$ extra labels. Condition on the number $l$ selected outside $U$. Its probability depends on $`|U|-|F|`$ and $`|V|-|O|`$, independent of which $F$ was chosen. Given $`F,l`$, select an inside set $`A\subseteq U\setminus F`$ of size $`s-l`$ uniformly. The remaining $l$-set is uniform on $`V\setminus O`$.

For the actual law keep the **reference** masses of $`F,l,A`$ in this formula and attach the actual density as an unnormalized factor to each outside sample. The resulting measure on the outside slice, relative to its uniform probability, has density within $`1/(64v^6)`$ of one. With hidden exclusion $`O\setminus\{i\}`$ the design theorem represents all its pairs and singletons and total mass by listed samples avoiding that exclusion. For $`l=0,1`$ take the direct rule there. This preserves the entire pair array, since the inside mask $`F\cup A\cup\{i\}`$ is fixed inside this calculation. In particular mixed pairs and the mass of the inside mask are exact.

For each usable $T$ its weight multiplier over the reference mass of $`F,l,A`$ lies between $`(1/2)w_T/p`$ and $`(3/2)w_T/p`$, with $p$ the common avoidance probability. Average over $A$ for fixed $F$. The ratio of these bounds is three and the reference probability of $l$ is common. Consequently among the measures assigned to this $T$, each member of $U$ still has probability at least $`(1/2)/3=1/6`$ of being selected just through $F$. Both $i$ and $T$ are fixed. This gives exactly the floor on (1) and zero elsewhere. Add assignments for the same support over all hidden choices. The floor is linear in the slot mass, so adding is valid. No hypothesis that reweighting a given law produces these readings is used.

## Several hidden frequent sets

The construction also works for a mixture of groups with different $`U_j`$, each as above except that the inclusion floor inside $`U_j`$ is $`1-\xi\ge1/2`$. Write $`w_*`$ for the least group weight and $d$ for the rank of the binary rows $`(1,(\mathbf1_{x\in U_j})_j)`$. Assume

```math
                4d^2(2\xi+1/(3r)+2s/n)\lt w_* .                       \qquad (2)
```

Use [the anchor enumeration](probe.md#recovering-binary-roles-without-knowing-the-weights) for two roles, inside and outside each $`U_j`$. This gives the same row rank. Use as ideal pair the aggregate weight of groups where both labels are inside. The error bound in (2) follows by a union bound on missed fixed labels, or by the upper bound on an exterior singleton. The quadratic form on different valid binary roles is the sum of weights where they disagree, at least $`w_*`$. Hence all true $`U_j`$ occur in the generated proposals. For each one use its own version of (1). The total input is never divided by a proposed group weight. A fixed number of groups of comparable weights with sufficiently small fixed $`\xi`$ fits. For polylogarithmic group counts and inverse-polylogarithmic lower weights one may allow a suitably small inverse-polylogarithmic $`\xi`$, or take a single fixed set within each group.

## Safety and cost

For a proposed support with forced bits $`u_x`$ use a mass $`0\le a\le M=\binom k2 2^w`$, pair entries $`0\le y_{xy}\le a`$ of total $`a\binom R2`$, and singleton variables $`z_x`$ given by the incident sums divided by $`R-1`$. Use $`0\le z_x\le a`$, $`z_x\le M u_x`$ and $`6 z_x\ge a-M(1-u_x)`$. Require every slot loss $`a-z(S)+y(E(S))`$ nonnegative on words through size twelve. Finally require exact addition to the **whole** input on every pair. At binary corners, inactive labels have zero incident entries. At positive slot mass on $`m\gt12`$ active labels let $`H,Z`$ denote their singleton and pair totals. Summing the twelve-label tests with the usual common normalization yields

```math
      0\le m(m-1)a-12(m-1)H+132 Z
       =132(a-H+Z)+(m-12)((m+11)a-12H).
```

The last term is nonpositive by $`6H\ge ma`$. Thus every feasible slot, including a real redesign, pays every word. A zero slot has zero entries. The entry signs and simultaneous sum preserve cancellations, ties and the common winner and exclude every strict negative reading. The free region can receive either answer. All weights zero cover all encodings of zero.

Here $`lh/v=O(1/s)`$ and $`v=\Theta(s^3)`$, so $`t=20`$ in [the design bound](design.md#deterministic-lists) suffices for all large $s$. For smaller sizes use the direct finite fallback. Per proposed $U$ at most $`k(s+1)\sum_{j\le24}\binom kj`$ supports and $`O(k^2+\sum_{j\le12}\binom kj)`$ inequalities per support suffice. Use every output including zero-padded slots for invalid proposals. Generate designs on abstract positions for every size of $V$ in advance by the deterministic compression there. Map ranks to the actual labels by scans costing $`O(k^3)`$ gates per support. Add $`O(k^3(w+\log k)^2)`$ gates for exact integer comparisons, and for several groups [the price (4)](probe.md#the-laws-and-the-price) through the partition step. Charge the input cube, wire bounds, at most four inequalities per AND and free equations for NOT. Coefficients have $`O(w+\log k)`$ bits beyond the partition generator. Uniform generation is polynomial in these budgets, giving polynomial size for a single $U$ or bounded $d$ and quasipolynomial size for polylogarithmic $d$ in (2). The large exponents are existence bounds.

The reduced check in [design.py](design.py) uses two different exclusions, twelve changing fixed and tilted contributions, 920 positive slots and verifies all 231 pair entries using exact arithmetic. It tests the averaging and positivity implication at smaller parameters. [Design.lean](Design.lean) includes the scalar floor implication. The general moving-set argument is a hand proof. The comparison with previous completions and coverage of external sources are in [the design note](design.md#verification-and-sources). No independent verdict or priority claim is made.
