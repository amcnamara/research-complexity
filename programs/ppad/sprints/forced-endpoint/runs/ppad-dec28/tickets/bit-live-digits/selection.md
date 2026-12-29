# Simultaneous placement of the two-record tests

We prove the missing placement claim connecting the [capacity inequalities](capacity.md) to the [source-segment obstruction](arms.md). Under $`n\le2.51m`$ the printer allows $`\Omega(m/w^4)`$ disjoint arms, each with its own region of successor outputs, avoiding colour. Changing an arm can have no effect outside its region except through the predecessor checks already charged in the obstruction. This number contradicts (2) of the obstruction since a target record has length $`C=2w+O(1)`$.

All assignments below are to the **source** print. The printer is already fixed. We use probability only to exhibit settings of this deterministic layout. The argument keeps the two directions of the printed map separate.

## 1. Choice order and helpers

As in the capacity argument let $`k=\lceil\log_2m\rceil-12`$. Use the first $`m_0=2as`$ indices, where

```math
          s=2^k,\qquad a=\lfloor m/(2s)\rfloor .
```

Here $a$ is bounded above and below by positive constants, and $`m_0\ge(1-1/1024)m`$. Split these indices into two halves of $a$ aligned blocks each, with $s$ indices in each block. Use each ordinary name in column zero in the first half and each name in column one in the second. This makes **every** choice of low digits sorted and distinct.

Fix the four special coordinates of [the arm test](arms.md#old-records). Reserve $`o(m)`$ other indices as helpers of four types $`0,t,r,t\oplus r`$. We can arrange the following uniform property. Put $`h=\lceil12\log_2 w\rceil`$.

- In each block, fixing all but any $h$ digits still allows a choice of any single helper type.
- Allow two further distinct designated digits initially zero. For some common choice of the $h$ digits the four indices reached by the two designated bits in order $`00,10,01,11`$ are helpers of types $`0,r,t\oplus r,t\oplus r`$, respectively.

To see this, label each nonspecial index independently with probability $`w^{-2}`$ for each type, leaving it unlabelled otherwise. The expected number labelled is $`O(m/w^2)`$. For each request of the second kind there are at least $`2^h-4`$ disjoint squares avoiding the special indices, and each succeeds with probability $`w^{-8}`$. Thus failure costs at most $`\exp(-(2^h-4)w^{-8})`$. The single-helper requests have even smaller failure probability. There are only $`\exp(O(w))`$ requests in all, so a union bound and Markov give the required sparse choice.

Now obtain the kept fields and adjustable digits of [capacity Section 3](capacity.md#3-private-digits-and-retained-fields), excluding the reserved coordinates there. Eligibility is determined by **positions**, before any further settings. On eligible ordinary records choose XOR for successor tables, AND for predecessor tables. On ineligible records choose zero. Use full records throughout with ignored arguments if needed. The total number of reserved or ineligible records, counting both maps, is at most $`0.103m`$.

## 2. Compatible pairs before deleting any rows

In a name of an eligible record at most $`d=\lfloor w/5\rfloor`$ low digits are not adjustable. For each of its names mark a fixed set of exactly $d$ positions including all of these. The extra marked digits serve only to propose reciprocal names. They remain free on a name **unless it is used for a reciprocal pointer**.

Independently for each name select a uniform block in its prescribed half and independent uniform bits at its $d$ marked positions. For counting only, run the same experiment with arbitrary $d$ marked positions for each ineligible and reserved record. These dummy samples impose no requirements on reserved records. Define a bipartite graph with left indices $i$ for the successor and right indices $j$ for the predecessor, both below $`m_0`$. Include $`(i,j)`$ if the following two tests hold.

1. The name at $`S_i`$ in the half containing $j$ can point to $j$ under its block and marked bits.
2. The name at $`P_j`$ in the half containing $i$ can point to $i$ under its block and marked bits.

Call those two names the ports of the edge and the other two names at these records its offsets. In counting degrees we include even $`i=j`$.

For every slot the number of incident edges using that slot as port has mean

```math
                    D=\frac{s}{a\,2^{2d}}=\Theta(m^{3/5}).
```

In fact, condition on its own sample. Exactly $`s/2^d`$ candidates remain and each reciprocal test succeeds independently with probability $`1/(a2^d)`$. The same holds on both sides. With positive probability all slot degrees are between $`0.999D`$ and $`1.001D`$. For example a sum $Z$ of independent indicators of mean $D$ has $`\mathbb E e^{uZ}\le\exp(D(e^u-1))`$ by multiplication. Substitution of $`u=\log(1\pm0.001)`$ using natural logs in the upper and lower tail estimates gives $`\exp(-\Omega(D))`$ for each, so the union bound suffices. An offset slot also has degree in this interval because its incident role as offset uses the opposite port of its record.

Fix such a sample. Fix the high block bits and the truly nonadjustable low bits accordingly for eligible records. Set any remaining nonadjustable positions legally. All choices outside the adjustable set now stay fixed. In particular the set $R$ of [capacity Section 4](capacity.md#4-the-second-image) is fixed. It can depend on this entire sample. The degree estimates hold for **any subsequent deletion** at the costs below.

## 3. Realizing the baseline before choosing the arms

Here is a way of making unplanted eligible names select their prescribed helpers while keeping the successor address fields concentrated. We will also use this argument after planting.

Suppose every unplanted eligible slot has at least $`0.7w`$ still available private digits, and every kept field needing concentration has at least $`\kappa w`$ available adjustable positions, where $`\kappa=10^{-5}`$. An available private digit here has its sole occurrence in the successor in one of the fields needing concentration. Digits of ignored old names can be used freely in these fields.

First set the available positions of each such field all to zero or all to one, choosing the weight farther from $`w/2`$. This can be done independently in the source by privacy, inverting bits at negative occurrences. For each unplanted eligible name reserve $h$ of its available private digits to correct the resulting value. If it switches, also reserve the two designated digits in advance, choosing the $h$ from the others. There will be at most two designated positions in any one field, as ensured below. We may arrange that **each** field is touched by $`o(w)`$ corrections including all simultaneous switch choices.

Indeed choose the $h$ positions of each name uniformly without replacement, independently between names. For any $u$ specified positions of a field the probability all are selected is at most $`(h/(0.69w))^u`$, by the product of the sampling ratios grouped by name. For $`u=\lceil w/\sqrt{\log_2 w}\rceil`$ the probability of at least $u$ selections is at most

```math
                \binom wu \left(\frac{h}{0.69w}\right)^u
                \le\left(\frac{e h}{0.69u}\right)^u
                =\exp(-\omega(w)).
```

The union bound over $2n$ fields proves the assertion. Use the universal helper property for the resulting subcubes. All words of the corrected fields still lie in the fixed weight tails $`\mathcal P`$, even under all settings of the switches. In this procedure the two designated bits are available for the initial extreme setting and are then overwritten along with the corrections.

For the baseline use no ports and no switches. Every eligible slot has at least $`k-d\ge0.799w`$ available digits for large $m$ and every kept field at least $`0.01w`$. Give every eligible slot a zero helper. This is the third test in the capacity note. Hence the number $V$ of kept fields whose **output row** is in $R$ satisfies $`V\le1.082m`$.

## 4. The deletion budget

Say a kept field is dominated by a slot if **fewer than** $`\kappa w`$ of its adjustable positions are outside that slot. No field is dominated by two slots because it has at least $`0.01w`$ adjustable positions. Each slot dominates at most $101$ fields because each such field takes more than $`(0.01-\kappa)w`$ of its digits.

Reject a slot as a port if it dominates a kept field whose output row belongs to $R$. At most $V$ slots are rejected as ports. Reject it as a switching offset if at least $`0.79w`$ of its adjustable positions have outputs in $R$. At most $`V/0.79`$ slots are rejected as switching offsets. We need both ports but only **one** of the two offsets to switch.

There are at least $`2m_0(0.999D)\ge1.995mD`$ candidate edges. The following charges overcount the deletions.

| Reason | Loss in units of $`1.001D`$ |
|---|---:|
| Reserved or ineligible endpoint record | $`2(0.103m)`$ |
| Either port rejected | $V$ |
| Both switching offsets rejected | $`V/(2\cdot0.79)`$ |

For the last row count incidences at rejected offsets and divide by two. Thus more than $`0.020mD`$ edges remain, since

```math
      1.995-1.001\left(0.206+1.082+\frac{1.082}{1.58}\right)\gt0.020 .
```

Neither endpoint needed to know the read set before the sampling. This accounting permits even an adversarial choice of the charged slots after that sampling.

## 5. Avoiding indirect interactions

Make a graph on **old coordinate indices**. Join two different indices if private adjustable digits from their records occur in the same target successor record. An index has at most $4k$ such digits and a target record has at most $2w$ name positions. The maximum degree is $`O(w^2)`$.

Discard pairs with equal indices or adjacent indices in this graph. This loses $`O(mw^2)=o(mD)`$ edges. Greedily keep a family of pairs with distance at least three between every endpoint of one pair and every endpoint of another. Choosing one pair removes at most $`O(w^4D)`$ pairs by the degree estimates for the two bipartite sides. We obtain $`\Omega(m/w^4)`$ pairs. Their endpoint neighbourhoods of radius one are disjoint across pairs. In particular an output record touched by private positions from one pair cannot be touched by those from another.

For each pair tentatively plant the two ports at their reciprocal indices. For every kept field dominated by either port, call it exceptional, and fix all its other adjustable source digits to zero. The compatibility tests ensure that the fixed nonadjustable digits already have their required values. No field can contain adjustable digits of both planted ports because we deleted adjacent endpoints. There are at most $202$ exceptional fields per pair, and their addresses are now determined, including all signs and fixed bits.

A given unplanted slot loses at most $`202\kappa w`$ adjustable digits to these extra zeros. Indeed, whenever it loses any, its old index is equal or adjacent to an endpoint of the responsible pair, so only one pair can charge it. The loss from each exceptional field is less than $`\kappa w`$. An eligible slot therefore retains more than $`0.7w`$ positions. For a surviving switching offset there are additionally at least

```math
                  (0.799-0.79-202\kappa)w
```

remaining adjustable digits with output row outside $R$. Choose either qualifying offset and designate two of these digits to change its helper. The other offset will name a helper of value $t$. This enables either the XOR or the AND version of (1) in [the arm test](arms.md#old-records).

For a pair $`s'`$ define $`U_{s'}`$ as the target output indices of its exceptional fields and of its two designated digits. These sets are disjoint by the separation above, and avoid $R$. Draw an arrow from one pair to another if any exceptional read of the first hits the region of the second. There are at most $202$ outgoing neighbours per pair. In any induced subgraph some vertex has total degree at most $404$, by summing incoming and outgoing degrees. Repeatedly keep such a vertex and delete it and its neighbours. At least a $`1/405`$ fraction survives without arrows in either direction.

Keep **only** those surviving pairs planted. Undo the tentative settings of the others. The surviving exceptional field values and designated positions are unchanged, since their fixed digits were disjoint. Reserve no other digits of discarded pairs. An exceptional address of a surviving pair can now read only its own region or the complement of all surviving regions.

Every remaining kept field contains adjustable positions of at most one planted port and is not dominated by it. It thus retains at least $`\kappa w`$ available adjustable positions. No other fixed positions used up its supply, because a private digit in an exceptional field occurs nowhere else in $F$. A field contains designated digits from at most one pair. Apply Section 3 to set all unplanted eligible slots to their required helpers, with zero helpers on unused records and the stipulated fixed and switching helpers on the arms. Read values of all these fields stay in $`\mathcal P`$ on every switch setting. The extra marked digits in the initial sampling were never binding for unplanted slots.

## 6. Verification of the isolation property

Every nonkept read is fixed in $R$, and every kept read other than an exceptional one lies in $`\mathcal P`$, hence in $R$ when used. Every exceptional read has the restriction just proved. Changing a switch alters only the two designated source positions, whose successor occurrences are private and in its region. Thus no successor record outside that region changes or reads into the region. This is exactly the sufficient condition in [the two-region argument](arms.md#separating-the-effects-of-different-arms). That argument counts the full predecessor record without placing any restriction on its copies.

Consequently $`\Omega(m/w^4)`$ arms would obey $`L(L-1)\le n(3+5C)^2`$ with $`C=2w+O(1)`$. This is impossible for sufficiently large $m$. All trials are legal old descriptions. If a target name were invalid when required to be active, the purported projection would already fail.

### A one-digit change

The proof can use the three helper indices $`00,10,01`$ with the first as idle. The extra corner $11$ lets the active contrast use $10$ versus $11$ instead. This changes one printed digit, with all other bits in the old print fixed. At tag one the two named inputs there carry opposite values of the free bit. With the other argument set to one for AND, or either value for XOR, the single chosen output changes. The reciprocal endpoint of this test can be chosen among the compatible pairs. Used against another active arm, this one change toggles the existence of the detached crossings. The predecessor count needs just three settings per arm in either version.

### Verification scope

[Footprints.lean](Footprints.lean) verifies the predecessor set bound, the escaping pair and the independent-set estimate for sparse directed conflicts. Each theorem reports `propext`, `Classical.choice` and `Quot.sound`. [Budget.lean](Budget.lean) verifies the numerical margins. The probability estimates, selection order, correspondence of the two graphs and physical placement are by hand.

[adverse.py](adverse.py) checks 144 changes of a prescribed old output by varying a single name digit, including both choices of old direction. It checks compatibility on the reduced mutuality equations for the square variant. It also tests 63,369 settings of 7,041 record and pair combinations in a synthetic collection of predecessor rows. One row reads the second arm only after the first changes its name. Counting only the idle addresses misses this case. The asymptotic existence claim rests on the argument above.
