# How many common prefixes can have separate positive witnesses?

This is an obstruction to a proof by positive references on a [particular actual machine](packets.md). It uses only a part of that machine's behavior. Use [the guarded parameters](screen.md#domain-and-observations) and the fixed power of two $J\ge2$, with $r=K/J$. Let $v'$ be any prefix within $aRB$ of the original $v$ for fixed $a$. Keep the actual matching suffixes $`s_T`$. Call index $i$ **covered** on $v'$ if some genuine MCSP YES on that same suffix has the same emitted observations as $`v's_T`$. One can use just the header, the nominal frame messages and their flags. Equivalently for the bounds it suffices that some YES reproduces those data, even if its storage, crossings elsewhere, early comparison results and stopping time differ. Matching the indicated filtered lists on a dense edge set implies this necessary condition. Allow the witness to depend on both $i$ and $v'$.

## A pointwise test even for one negative

Assume that some positions of $v'$ alone exclude every YES. They may include any nonfield data and early raw data, and, in the field, positions within distance $nW$ of at most $f$ **altered field frames**. Then at most $fr$ columns are covered. In particular if $f\lt J$, no choice of separate genuine references supplies the observations on all $K$ columns.

Indeed, at most $r$ indices miss any particular altered field frame, while every flag discloses its neighborhood. At least $K-fr$ see the entire forbidden pattern. The same argument works if on each column one also needs the unmodified suffix as part of that column's negative certificate. It even works if the actual positions inside the same neighborhoods vary with the column. There is no motion sum over the continuations.

For example, after fixing any positive integer $f$, take $J\gt f$. This defeats **every** argument requiring these observations on a common negative whose forbidden projection lies in $f$ intervals of length at most $nW$ in the field with at least one changed bit in each, even if there is just one such negative. The [dispersed marker construction](screen.md#dispersing-the-failures) is defeated on every column, since its entire forbidden projection is nonfield. A position forced by a negative certificate far from any changed frame in the field need not be exposed. The pointwise result does not assert locality of all MCSP certificates.

## Counting with the full YES catalogue

Fix the original row. Let $M_i$ count all YES words on the specified suffix for column $i$ whose recovered header contains the true seed $U$ in the slot for $q$, with the true width and $A$. No structural promise is imposed. For any specified set $I$ of $t\gt r$ indices let $C_I$ count all nearby common prefixes covered on $I$, including any that are positive. Then

```math
C_I^{\,t-r}\ \le\ \prod_{i\in I} M_i .
\qquad (5)
```

In particular, with $M$ from [the gate count](screen.md#two-estimates-on-actual-gates),

```math
\log_2 C_{\mathrm{all}}\ \le\ \frac{J}{J-1}\log_2 M
\ \le\ \frac{J}{J-1}(B+O(S)) .
\qquad (6)
```

Logarithmic conclusions for empty sets are vacuous. The factor is $t/(t-r)$ for any $t$ columns with the upper bound $M$ for each. Allowing the subset to vary with the prefix adds at most $K=o(B)$ bits by union. No price proportional to the number of changed positions occurs here.

**Why the dependence of flags on the word is harmless.** For each regular field frame form a binary coordinate for each possible raw value different from its original value. Its indicator is one exactly when the frame has that value. The correct word gives the all-zero vector on that frame. For fully exposed data one can use ordinary bit coordinates. This is a finite analytical representation, never stored by the machine. It is injective on prefixes.

Give index $i$ the **fixed coordinate set** consisting of all fully exposed bits, and, in each field frame, the indicators of *every possible value that the test would flag on this index*. The fixedness follows from parameter recovery and the frame rule in [the implementation](packets.md#charging-an-actual-frame). The raw value in a flagged packet determines all these indicators. A clear packet determines all of them as zero. This handles the locations of the errors as well as their values. In particular the observed coordinate projection has at most $M_i$ possible values among the covered prefixes. A fixed positive word on this suffix gives just one packet sequence. Even partial crossing matching requires the same complete packet from that word for each ordinal.

Every coordinate is in at least $t-r$ of the specified sets. For completeness take a uniform supported prefix among the $C_I$ possibilities. Expand the entropy of each coordinate projection in the same fixed order. Conditioning each term on **all** preceding coordinates can only decrease it. Each nonnegative term of the full chain rule is now counted at least $t-r$ times. The resulting inequality is

```math
(t-r)\log_2 C_I\le\sum_{i\in I}H(\text{projection at }i)\le\sum_{i\in I}\log_2 M_i .
```

This is the fractional covering bound, for example [Madiman and Tetali, Proposition II, (8)](https://arxiv.org/pdf/0901.0044#page=6). It applies after the indicator expansion. Simply counting actual flagged **frames** as if every prefix had the same set of flagged locations would leave a gap.

## Original-seed and payload quantifiers

The following bounds also hold for the stronger condition of matching all observations. Fix any $`\eta\gt0`$. Outside original seed mass at most $`2^{-\eta B}`$, simultaneously for every $`u,A,\beta`$ and every $i$,

```math
\log_2 M_i \le B-q^2+\eta B+O(S).
\qquad (7)
```

Indeed each YES word of length $N$ can emit at most one value in the true seed slot. Sum the numbers of YES words by recovered seed alone and apply the counting bound to their mean. This remains valid for any subset subject to the original early cap. No conditional law on capped histories is used.

For a uniform pair $`(U,u)`$ the stronger bound is

```math
\log_2 M_i \le B-q^2-m+\eta B+O(S)
\qquad (8)
```

off joint mass at most $`2^{-\eta B}`$, still simultaneously over the masks, experiments and indices. Group each YES by its recovered seed and its literal first $m$ suffix bits. The cut is fixed and $u$ sits there on every matching column. For a nested statement use Markov once more. Off seed mass $`2^{-\eta B/2}`$, at most $`2^{-\eta B/2}`$ of the payloads are exceptional. One may take $`\eta B=S`$ in the same calculation for an $O(S)$ error and $`2^{-\Omega(S)}`$ exceptions. For a uniform claim over all payloads use (7).

Since $J$ can be any fixed sufficiently large power of two, for every fixed $`\zeta\gt0`$ a single machine makes $`2^{(1+\zeta)B}`$ covered nearby alternatives impossible on **any** original row. On the original-seed quantifiers one can replace the exponent by $`B-q^2+\zeta B`$. This changes the [parent batch test](../tape2-prefix-rectangle/rectangle.md#how-many-actual-bits-change). There one could first produce $`2^{a'B}`$ alternatives for arbitrarily large fixed $a'$ and then delete the catalogue. Here even fresh YES witnesses cannot sustain that many alternatives through these observations. The [matching examples](roots.md) explain why this still permits individual genuine negatives.

The bound uses actual deterministic observations and actual MCSP labels. It supplies no fast way to infer nonexistence of a compatible YES from the record. A method that does not need these observations to agree could still yield a longer **time** lower bound.
