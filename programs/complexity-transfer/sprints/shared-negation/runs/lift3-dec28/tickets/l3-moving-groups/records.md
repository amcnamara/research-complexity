# Conditional records across independently placed gates

Use [the new laws](law.md) at a fixed positive pool fraction $`\lambda`$. Fix $`2\le h\le c\ell`$ dense pools as there. In this note write $`D_h=P\,2^{-C_1 h}`$ for a scale with a sufficiently large fixed $`C_1`$. Reduce $c$ so $`D_h\ge P^{3/4}`$ throughout. All constants can be chosen before choosing the implementations.

## Physical observation

Take any collection of raw circuits, including arbitrary signed implementations. For each chosen output use its own cut of its computing cone. Give each raw input one position per cut. Include every incoming value of every distinct crossing source, both ways, including raw bypasses, reused results and **actual** feedback. Only the [specified constant replies](law.md#exposure-and-sign-conditioning) may be omitted. All gates count in the physical budget. One gate may take part in multiple analyses without being built multiple times.

Assign each side of each cut to any pool **entirely absent from that side's raw inputs**. Use any grouping of the sides into $g$ receivers, provided members of each group are assigned the same pool. One receiver per pool or one per side are both allowed. Every receiver can evaluate its local gates from its raw inputs and a proposed complete incoming record. Expose no internal values to the signed decoder by this convention.

Give receiver $j$ raw data $`W_j`$ up to and including all inputs outside its assigned pool and let $`R_j`$ be its incoming tuple. Within a receiver, repetitions from the same physical source on the same input may be predicted once and expanded into all occurrences. A receiving occurrence must still agree with its actual sender. Give arbitrary probabilities $`p_j(r\mid W_j)`$ summing to at most one separately per receiver and raw view. Set

```math
                       S=\sum_{j=1}^g -\log_2 p_j(R_j\mid W_j).
```

No independence of these predictions is assumed. Let $E$ be the intersection of any local conditions on the actual executions. One condition can constrain many answers of the same receiver at once. With integer $`t\ge0`$ we have

```math
          \mu(E)\ \le\ \nu(E)+\mu(E,S\gt t)
                    +2^{-\Omega(D_h)}+2^{2t+3g-D_h}.                 \qquad (1)
```

This includes the case of $h=2b$ for **any** $b$ balanced cuts in range. Use their two sides as pools. The side containing the output gate need not be chosen consistently. Nothing requires the partitions to agree on the layout or data. The same statement for a union of $m$ disjoint local cells costs a factor $m$ on the last two errors only. The receivers and predictions are fixed across that union.

## Proof using local lists

Use the fair exposed product of [the installation](law.md#exposure-and-sign-conditioning). The classical [Babai, Nisan and Szegedy estimate](https://doi.org/10.1016/0022-0000(92)90047-M), in the norm formulation of [Viola and Wigderson, Corollary 3.11 and Theorem 3.16](https://www.khoury.northeastern.edu/home/viola/papers/GF2%2BCC.pdf#page=27), gives for any product of functions bounded by one in magnitude, each missing one column,

```math
  \left|\mathbb E\,\sigma\prod_j f_j\right|
   \le (1-2^{1-h})^{d/2^h}\le 2^{-D_h}.
```

Indeed combine factors missing the same column. Apply Cauchy successively, removing the factor missing the next column and duplicating that column independently, keeping the other columns fixed while squaring the inner average. After $h$ steps the $`2^h`$ power is bounded by the expectation of the product of signs on the resulting box. In each row the parity of all corner products is the product of the $h$ differences modulo two. It is one with probability $`2^{-h}`$. Independence of rows gives the stated bound. This argument permits overlapping raw pools since the exposed columns themselves are disjoint.

Conditional predictions can depend on local raw bits. Charging only a single fixed list of full joint records would miss this feature. At each receiver sort nonzero candidates into classes $`k_j=\lceil-\log_2 p_j\rceil`$. At most $`2^{k_j}`$ candidates occupy that class for its current local input. A true record with $`S\le t`$ lies in the union over $`\sum k_j\le t+g`$. This union is contained in $`S\le t+g`$ and includes all the desired cheap events.

For a fixed class vector proceed as follows.

1. For each ordered pair of different receivers give each possible whole message tuple on that channel an independent fair sign. All positions of outgoing references to deduplicated inputs are specified. A candidate incoming list entry fixes all outgoing values by deterministic local evaluation in the old topological orders, using the constants for omitted crossings. Enforce consistency internally for any links in a single group.
2. At each receiver sum over entries satisfying its local condition, multiplying for each entry the signs of its proposed incoming and computed outgoing channel tuples. This local sum has magnitude at most $`2^{k_j}`$ and misses the receiver's whole column. Channel signs are tools of the proof. No random bits, lists or protocol simulation are added to the circuit.
3. Multiply the local sums and average over the public signs. For every expanded term the expected product on a channel is one for matching tuples and zero otherwise. For simultaneous agreement on all channels, induction along each DAG forces **exactly** the actual computation, including feedback in both directions. Omitted replies are fixed throughout this exposure. Conversely its unique list entry survives whenever the actual class vector and conditions hold. Jointly predicted repeated values cause no extra multiplicity. Thus the expectation is the indicator of this class and event.

Apply the product bound for each fixed public choice after rescaling. The log cost per vector is at most $t+g$. There are $`\binom{t+2g}{g}\le 2^{t+2g}`$ vectors. Summation costs at most $`2^{2t+3g-D_h}`$ in absolute fair sign correlation. Integrate with the sign normalizations and charge bad exposures as in the law proof. The factor two converting correlation to a difference of probabilities can be absorbed by enlarging $`C_1`$ once. The included union of class events costs at most $`\nu(E)`$ on negatives by uniqueness. On positives it misses at most $`\mu(E,S\gt t)`$. This proves (1). The choice of constants also covers bounded small values of $h$.

## What is inevitably communicated

With $`g\le D_h/16`$ take $`t=\lfloor D_h/8\rfloor`$. For a positive hit of mass $u$ with negative mass $v$ this gives, using true predictions conditioned on the positive hit,

```math
 u\sum_j H_\mu(R_j\mid W_j,E)
         \ \ge\ \lfloor D_h/8\rfloor\big(u-v-2^{-\Omega(D_h)}\big).     \qquad (2)
```

Use zero on the left for an empty hit. One can sum over overlapping events to charge excess with multiplicity. The right side can be positive even for moving leak sets. Against $`2^{o(D_h)}`$ individually sound events, almost every positive hit at **every** available choice has long descriptions, by the same union bound. All these conclusions use the one pair of laws.

For another consequence take the entire score bank $`a=\sum A_i,b=\sum B_i`$, $`T=O(P)`$ terms, and **arbitrary decoding from just these two counts** on $X,Y$. Put the output gates into their assigned groups. With one receiver per pool the tuple of local partial counts has at most $`(T+1)^{2h}`$ values. The union of the cells giving a positive must have masses one and zero. Since $`h\log_2(T+1)=o(D_h)`$, apply (1) with true unconditional predictions and get

```math
             \sum_{j=1}^h H_\mu(R_j\mid W_j)=\Omega(D_h).             \qquad (3)
```

This holds even if the counts are subsequently processed at unlimited cost. It charges actual incoming values after local raw data, allowing joint compression across outputs. Shared gates and fixed fan-outs inside each incoming tuple need only one value each. A bound $w$ on the log range **per producer** on positives gives the upper estimate $4Tw$ on the left, since each of $2T$ cuts is seen from both sides. A joint log range of $W$ for all records gives $hW$ instead. With a joint list one can also charge just $W$ by enumerating it, splitting by local partial counts, and testing the whole candidate by local consistency for each listed value. This uses all positives and discards unlisted negatives.

Thus if every individual record is constant on positives, **no number of producers** of polynomial total count suffices while all their placements can use $h$ pools in this range. In particular at least $`\Omega(\ell)`$ distinct marked partitions are needed for constant transcripts, even before measuring conflicts. The same holds with $`P^{1/2}`$ total bits in the joint list. Arbitrary many cuts and different unmarked placements can be covered, for example by unions of a fixed number of linear marked classes with the remaining positions split afresh. There is no premise of a common bisection.

## Arbitrary unrelated cuts, without a common collection of pools

Use a different list of up to $2b$ pools for every choice of $b$ producers. If each producer supplies its own balanced cut with log range $`w\le P^{1/2}`$ on positives, then for $`b\le c\ell/2`$ **every** event in those $b$ answers has discrepancy $`2^{-\Omega(P^{3/4})}`$ on the same laws. Indeed use one receiver per side and the uniform list of its positive records. Here $`2bw+6b=o(D_{2b})`$. Use (1) on the event and its complement, allowing $`2^b`$ cells. This works also with local predictions and an additional tail error for the selected receivers.

* With polynomially many producers, except for probability $`2^{-\Omega(P^{3/4})}`$ under either sign, **every** observed partial assignment on up to $`c\ell/2`$ producers occurs under the other sign. Union over the at most $`2^{O(\ell^2)}`$ possible assignments. An adaptive probe tree on the producers, even with unrestricted choice of the next index, therefore needs $`\Omega(\ell)`$ answers on almost all inputs of either sign to decide exactly. This applies to all certificates, irrespective of the order of probing.
* The discrepancy estimate extends to any polynomial of degree at most $`c\ell/2`$ in the outputs by charging the sum of absolute coefficients. For example, let $`d_0=a-b`$ be the number of hits in an ordered-pair bank. Suppose on negatives it always belongs to a set $J$ of $`j\le c\ell/4`$ integers, with **arbitrary variation of the indices and multiplicities**. Then on positives $`d_0\in J`$ except with probability $`2^{-\Omega(P^{3/4})}`$. Use $`\prod_{q\in J}(d_0-q)^2`$, zero on negatives and at least one on exceptions, with coefficient sum at most $`(3T)^{2j}`$ after deleting values outside the possible range. This generalizes the [earlier second moment](../l3-score-cuts/scores.md#a-second-moment-for-independently-chosen-partitions). It also applies to a union of bounded-degree integer relations between both counts when the total squared degree and coefficient sum meet these bounds.
* In particular, suppose on the negatives leakage always takes at most $j$ values but with probability at least $`1/P`$ positives have a different value. Then **some** choice of at most $2j$ producers requires total log range $`\Omega(D_{4j})`$ on their individually chosen balanced cuts, at $`1\le j\le c\ell/4`$. Otherwise apply the same proof with $`t\le D_{4j}/8`$ using the sum of the per-side log ranges. This conclusion allows different layouts of the gates for each term of the expansion. It does not require one missing pool for the whole bank.

Thus leakage can move without making low-order evidence of the sign free. A decoder relying on an alternating succession of equal differences can evade this last test. The conflict estimate below needs more control of the projections for high-order products.
