# How much can one entry of a support list cover?

**Supervisor result on [signed reuse](../../../../../OBLIGATIONS.md).** In the [list question](../tickets/po-sum-links/lists.md) on $k$ bits, polynomially many lists require width $`2^{k-O(\sqrt{k}\log k)}`$ or larger. This holds even if only disjoint positives and singleton negatives are specified. It applies to arbitrary assignments, with or without stability. There is also a physical consequence under stability. On one ordered history we can force nearly $`k\log_2 k`$ different comparisons to become strict within the winning traces of **one substantial supplier per step**, even when no individual supplier has to cover the entire step.

The list bound is nearly sharp in its exponent. A cubic control passes even a test of whether the selected supplier stays away from every forbidden contact throughout its positive component. The size decision remains **Open**.

## A bound allowing arbitrary overlaps

Let $`A,x\subseteq[k]`$. There are $g$ lists, each containing at most $K$ subsets of the word space. For each $A$ select one set from each list. Their union must include every $x$ disjoint from $A$ and exclude every $x$ with $`|A\cap x|=1`$. Repetitions, empty sets and overlaps are allowed. For any positive integer $q$ and $`0\le t\le1`$ put $`w=1-t-(1-t)^q`$. Then

```math
                          (1+w)^k\ \le\ g^q K .                                   \qquad (1)
```

For $`q=\lceil\sqrt{k}\rceil`$ and $`t=\ln(q)/q`$ we have $`(1-t)^q\le1/q`$. This proves the stated bound for polynomial $g$. More generally $`\log_2 g=o(k)`$ implies $`K\ge2^{k-o(k)}`$ by taking $q$ tending to infinity slowly enough that $`q\log_2 g=o(k)`$. The upper bound $`1+\lceil 2^k/g\rceil`$ follows by distributing rows among lists, as in [SUM's comparison](../tickets/po-sum-links/lists.md#first-unpaid-step). In a finite example with $`k=65536`$ and $`g=k^2`$, use $`q=64`$, $`t=1/16`$ and round $w$ down to $`943/1024`$. Then $`K\ge 2^{59672}`$.

### Proof by a weighted moment

For a **single** set $S$ of words, sample $x$ by independently including each position outside $A$ with probability $t$ and none inside $A$. Define $`p_S(A)`$ as the probability that $`x\in S`$, except set it to zero if **any** member of $S$ has singleton intersection with $A$. We claim

```math
                    \sum_{A\subseteq[k]} w^{|A|} p_S(A)^q\le1 .                     \qquad (2)
```

This also holds for any smaller nonnegative $w$. It is immediate at length zero. Split $S$ by the leading word bit, giving two sets of tails $`S_0,S_1`$. At a fixed row tail $a$ let $`u=p_{S_0}(a)`$ and $`v=p_{S_1}(a)`$. The row with initial zero satisfies

```math
                      p_S(0a)\le(1-t)u+t v .
```

Indeed a permissible row has both tail sets permissible, and a forbidden row contributes zero. If the row $`1a`$ is forbidden, convexity gives the next estimate directly. If it is permissible, $`p_S(1a)=u`$ and $`v=0`$, since **any** word of $`S_1`$ disjoint from $a$ would give a singleton intersection on the full words. Hence in both cases

```math
 \begin{aligned}
             w\,p_S(1a)^q + p_S(0a)^q
                 &\le (1-t)u^q + t v^q .
 \end{aligned}                                                                      \qquad (3)
```

The permissible case uses $`w+(1-t)^q\le1-t`$. Multiply by $`w^{|a|}`$ and sum, applying induction to the two tail sets. This proves (2).

For a fixed row its selected sets are all permissible. Their probabilities sum to at least one by coverage, even if the same pair is covered many times. By convexity the sum of their powers of order $q$ is at least $`g^{1-q}`$. Sum with the row weights. Counting every entry on every row only increases the sum, and (2) bounds this by $gK$. The total row weight is $`(1+w)^k`$, giving (1).

### Comparison with ordinary rectangle covers

[Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) count disjoint pairs per valid set. [Sergeev, v1, Theorem 2](https://arxiv.org/pdf/2607.27014v1#page=4) gives an OR-rank upper bound of $`k^{O(1)}(3/2)^k`$ for partial unique disjointness. Here one must control the number of entries used **at a row**. For instance in any cover by $R$ rectangles, let $`d_A`$ be the number whose row side contains $A$. Repeating the convexity argument on those rectangles gives

```math
                   \sum_A w^{|A|}d_A^{1-q}\le R .                                   \qquad (4)
```

For even $k$, $`q=8`$, $`t=1/4`$ and weight rounded down to $`5/8`$, the maximum degree among middle rows in a cover of the quoted size is at least $`(\sqrt{10}/3)^{k/7}/k^{O(1)}`$. Indeed there are at least $`2^k/(k+1)`$ such rows. Thus at that scale some middle row belongs to exponentially many rectangles. The previous [shattering estimate](ordered-menus.md#counting-all-the-continuations) restricts the rows sharing an entire common menu. Here individual entries can be mixed independently across menus. No priority claim is made.

## Implication for the actual graph

Use the [smaller wall problem](../tickets/po-sum-centers/sections.md) and [nonnegative identities](../tickets/po-sum-centers/moves.md#exact-load-accounting) at `3383abdb236b32a7d2bcea2534994f72bce66141`. There are $g$ binary maxima with arbitrary addition, depth and sharing, each physical gate charged once. For every generic simple apex wall some maximum must expose a nonpoint face. No output correctness or bound on a residual is assumed. Write

```math
 H_x(y)=\alpha-\sum_{i\in x}y_i-\sum_{\{i,j\}\subseteq x}y_{ij},\qquad
 X=\{y:H_x(y)\ge0\text{ for all }x\}.
```

For the subset price $`y_A`$ with apex one, singles one in $A$, pairs $-2$ within $A$ and zero otherwise, $`H_x(y_A)=(1-|A\cap x|)^2`$. On any chosen incident full high chamber, take each supplier's set of words with positive weight in the nonnegative identities. Replace that set by the empty set whenever the physical gap is zero at the price. These are the required selections by evaluation. Thus **one** comparison must have at least $`(1+w)^k/g^q-1`$ distinct sets on the chosen chambers. This direction uses no lifting or compatibility premise. [SUM's reverse implication](../tickets/po-sum-links/lists.md#the-two-implications) at `19b537d44e1c17a1d6394f221d1eace426c937e4` concerns a polynomial redesign of a **supplied** full graph. The exponential variation is a requirement on coefficients, which are free.

## One supplier at a time

Use the ordered approach of [winning comparisons](winning.md#setup-and-result), with $l$ disjoint groups of size $r$ and $`lr\le k`$. Fix a prefix of groups, let $U$ be its union, and $D$ the set of their least elements. For the next group $b$ and a payload $a$ in the remaining $n$ positions use $`x(a)=D\cup a`$. At step $j$ take the truncated price

```math
              u_b=\sum_{i\lt j} \epsilon^{i-1}y_{A_i}+\epsilon^{j-1} y_b .
```

Take a common sufficiently small positive $`\epsilon`$ so all finite sign tests have their eventual signs. All previous readings vanish for these words, and $`H_{x(a)}(u_b)=\epsilon^{j-1}(1-|a\cap b|)^2`$. Once a comparison becomes strict it remains strict on later truncations by the leading-sign argument there.

For a maximum first strict here, take the path component $C$ of its **positive absolute gap inside $X$** containing $`u_b`$. Use the intrinsic set

```math
               S_C=\{a:H_{x(a)}(y)\gt0\ \text{for every }y\in C\}.
```

It is permissible at $b$ by evaluation at $`u_b`$. With stable identities, every positively weighted payload of the comparison on the approaching chamber belongs to this set. Indeed the support propagates along the component by [the strict link argument](../tickets/po-sum-links/components.md#two-facts-about-full-chambers), including through boundary ties. A zero of the word gap anywhere there would contradict nonnegativity. A comparison already strict earlier cannot contribute, since the identity then had value zero for that word. Consequently at least one newly strict supplier covers probability at least $`1/g`$ on the disjoint payloads for $`t=1/2`$. Call a comparison **eligible** if it is newly strict and $`p_{S_C}(b)\ge1/g`$. This test makes sense without knowing any coefficients.

For that **one comparison**, count itself and newly strict maxima in its winning input, following winners at strict maxima and both inputs at ties and sums. Use the union of physical gates. At a fixed prefix the number of next groups admitting any eligible comparison of cost at most $d$ is at most

```math
                              2^d\,g^3\,4^r .                                     \qquad (5)
```

To prove this, for each such group choose one qualifying comparison. Give all maxima common fair bits, overriding signs already forced by the prefix. With probability at least $`2^{-d}`$ the counted choices agree with the winners. By induction, the resolved winning input attains at this price. For a fixed bit string and a fixed successful comparison, **all** the corresponding prices lie in one component. The common resolved input is a linear lower bound, strict over the opposite convex input at both endpoints, hence throughout their segment in $X$. Thus they use one fixed intrinsic set, without choosing common coefficients. By (2) at $`q=2`$, $`w=1/4`$, at most $`4^r g^2`$ groups of size $r$ can have probability at least $`1/g`$ for that set. Sum over the $g$ comparisons and double count the bit strings.

As in the [common history estimate](winning.md#a-common-history), except for at most a fraction $`l/k^2`$ of uniform ordered histories, **every** eligible comparison at **each** step has cost at least

```math
                   \log_2\binom nr-2r-3\log_2 g-2\log_2 k .                       \qquad (6)
```

For $`r=\lceil\log_2 k\rceil`$, $`l=\lfloor k/r\rfloor`$ and polynomial $g$, choose just one such supplier at each step. No charges repeat. Summing (6) gives $`k\log_2 k-k\log_2\log_2 k-O(k)`$ since the binomial factors telescope to $`k!/((r!)^l(k-rl)!)`$. This localizes a charge even when **no single supplier covers the whole step**. It does not exceed the existing quadratic ambient bound on total maxima.

## Adverse test on entire positive components

The [earlier ratio test](winning.md#why-selected-chambers-still-do-not-pay-for-full-coverage) distinguishes groups but does not exclude contacts elsewhere on a component. Here is a stronger failure test. For each $h$ put $`z=y_h`$. Let $E$ be the maximum of zero, all pair prices and the following numbers, taking distinct indices different from $h$.

```math
 \begin{aligned}
  &\min\{|y_{hi}|,\ |y_{hi}+2z|+|y_i-z|\} &&(i\ne h),\\[0pt]
  &\min\{|y_{hi}|,\ |y_{hj}|,\ |y_{ij}+2z|\} &&(i,j\ne h,\ i\lt j).
 \end{aligned}
```

Use a comparison of signed difference $`f_h=\min(z,2z-8(k+1)E)`$. This test costs $`O(k^3)`$ physical gates in total by [signed pairs](../tickets/po-transfer/audit.md), including all auxiliaries. The comparisons can feed a doubled sum without changing parity. There is no contribution from the apex coordinate.

At each step choose $h$ in the current group $b$. At all previous truncations $`E=z=0`$. At the current one $`E=0`$ and $`z\gt0`$, so $`f_h=z`$ even on an open neighborhood. On the entire positive-gap component through it, $`f_h\gt0`$ and $`4(k+1)E\lt z`$. For each other index either $`|y_{hi}|\le E`$ or $`|y_{hi}+2z|+|y_i-z|\le E`$. The alternatives are separated by $`y_{hi}=-z`$, so the second group together with $h$ stays exactly $b$. Every within-group pair has price at most $`-2z+E`$ by the second minimum or by the direct test at $h$.

* If a word misses the group, adding $h$ increases its linear score by at least $`z-kE\gt0`$.
* If it meets the group at least twice, one included group index has single price at most $`z+E`$, one incident selected pair at most $`-2z+E`$ and all other selected incident pairs at most $E$. Deleting that index increases the score since $`-z+(k+2)E\lt0`$.

In $X$ either increase proves strict loss to the apex. For an intersection of size one the tested payload has a zero at $`u_b`$ itself. Thus the intrinsic set is **exactly** the required set, giving probability one. This test works on **all** ordered histories. All comparison faces are points at generic simple apex walls because every nonzero slope difference has zero apex coordinate. Even appending this family to the [selected-chamber control](../tickets/po-sum-centers/levels.md#adverse-test-for-all-reorderings) cannot repair the missed generic walls of weight at least two. On those selected approaches the least marker can use the new row $`f_h=z`$ in the published identity.

**Decision.** Retire the step from the number of intrinsic components or their payload sets alone to high cost. Reopen on a bound for simultaneous choices of winning traces after a paid redesign of a graph covering **all** walls. For example the sufficient upper bound in [the previous test](winning.md#why-selected-chambers-still-do-not-pay-for-full-coverage) could now count only one eligible supplier per step. The same square-root group substitution in (6) works. The adverse graph fails the full hypothesis and does not preclude this upper bound on redesigned full graphs. No class consequence follows.

## Verification

[Lean](RowMoments.lean) proves (1) from the two finite cover conditions, including the biased distribution, (2), (3), convexity and arbitrary independent selections. It checks the fixed-size count for one item and the local inequalities in the adverse test. The transfer to chambers, (4)–(6), propagation, circuit costs and asymptotics are written arguments. [Exact replay](row_moments.py) sweeps all 65,536 items on four bits at three choices of bias and power, factors the check of 59,049 simultaneous two-label selections over rows, and checks 1,081 ordered histories, 115,232 contact identities and 134,852 strict inequalities. Geometry and resource accounting are not formalized in full. Independent review and priority remain open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/row_moments.py"
node graph/github_math.cjs "$r/row-moments.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/RowMoments.lean"
)
```
