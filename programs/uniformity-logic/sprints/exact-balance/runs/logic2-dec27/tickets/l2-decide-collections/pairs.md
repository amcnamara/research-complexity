# Two positive labels can beat disjunctions on exact supports

DECIDE · [Finite model](cover.md#what-the-decoder-knows) · [Disjunction construction](attain.md) · [Lean checks](Pairs.lean) · [Controls and comparisons](checks.md) · candidate

**Counterexample to extending (4) to all positive tests.** Keep the same $`N,W,E`$ and $`0\lt\gamma\lt1/2`$, $`0\lt\sigma\lt1-\gamma`$. Consider only exact supports $S$ with labels full or empty. Allow each report before corruption to be the OR of any fixed family of conjunctions of at most two positive label bits. All rows are fixed in advance. Then $`O(N^\sigma)`$ collections suffice for every support of size at most

```math
 d=\left\lfloor L h^3/n\right\rfloor,\qquad
 n=\lceil\log_2 N\rceil,\qquad h=\lceil N^{\sigma/5}\rceil,\qquad
 L=\left\lfloor\frac{W}{2E+1}\right\rfloor . \qquad (8)
```

All patterns of up to $E$ flips per collection are allowed. Here $`d=\Theta(N^{\gamma+3\sigma/5}/\log N)`$, which exceeds $`N^{\gamma+\sigma/2}`$ by a factor tending to infinity. Width one gives just disjunctions and constants. Thus width two is already enough to leave the disjunction bound. No optimal exponent for width two is claimed.

## One good partition among a fixed family

Let $`B=16dh`$. There exist $h$ maps $`g:X\to\{1,\ldots,B\}`$ such that **every** support $S$ of size at most $d$ admits at least one map with

```math
 Y_g(S)=\{i\in S:\exists j\in S\setminus\{i\},\ g(j)=g(i)\},
 \qquad |Y_g(S)|\le s=\lceil 2dn/h\rceil. \qquad (9)
```

The map can depend on $S$ and does not have to be identified. Work at large $N$ so $`1\le d\lt N`$, since $`\gamma+3\sigma/5\lt1`$. It suffices to check size exactly $d$, as removing labels cannot increase $`Y_g`$ under inclusion.

Choose all map entries independently and uniformly. For a fixed support of size $d$, expose the values on its members in order within each map. Count a repeat if a value in this map has already appeared. Conditional on the past, each repeat indicator $Z$ has probability at most $`d/B=1/(16h)`$. Thus the conditional expectation of $`4^Z`$ is at most $`1+3/(16h)`$. For the total repeats $T$ over the $`dh`$ positions, successive conditioning and Markov's inequality give

```math
 \mathbb E\,4^T\le(1+3/(16h))^{dh}\le e^{3d/16}\lt2^d,\qquad
 \Pr(T\ge dn)\lt 2^{d-2dn}. \qquad (10)
```

There are at most $`N^d\le2^{dn}`$ supports to check. The total failure probability is strictly less than $`2^{d-dn}\le1`$. Fix a family for which each support has $`T\lt dn`$. In a bucket of load $`u\ge2`$ there are $u$ colliding labels but only $`u-1`$ repeats, and $`u\le2(u-1)`$. Summing over buckets and maps, some map has fewer than $`2dn/h`$ colliding labels, proving (9). This argument does not assume independence of the repeat indicators.

## Two sets of fixed reports

The following reports are made **for every map**, without inspecting earlier replies to choose later rows. Assign separate collections to the two sets of reports and to different maps. They all use the original budgets.

**Recognize singleton buckets.** Give each label a distinct binary name of $n$ bits. For each map and bucket, and for every bit position, take two disjunctions over bucket members, one for each possible value of that bit. Repeat each disjunction $`2E+1`$ times within a collection, with $L$ such batches per collection except possibly the last. Majority recovers each bit exactly even if every allowed error is concentrated there. Empty buckets have all zeros. Exactly one occupied side at every position identifies one member, since two distinct labels differ somewhere. Any larger bucket shows both sides occupied at some position. We therefore obtain the exact set $`A_g(S)=S\setminus Y_g(S)`$ of labels alone in their occupied buckets. When discussing bucket loads, only members of $S$ count.

**Report colliding labels.** For each map use the [disjunction layout (6)](attain.md#finite-construction-at-specified-budgets) for a support bound at least $s$, applied to the label indicators of $`Y_g(S)`$. For a pool $P$ write $`x_i=\mathbf1_{\{i\in S\}}`$. Use the following fixed row in the actual experiment.

```math
 \bigvee_{i\in P}\ \bigvee_{\substack{j\ne i\\ g(j)=g(i)}}(x_i\land x_j). \qquad (11)
```

The second label can lie outside $P$. This is exactly the disjunction on the colliding labels in $P$. There is no observation of a negated bit, of bucket multiplicity or of a list supplied by another stage. Rule (3) gives a set $`Z_g`$ containing $`Y_g(S)`$ for every map. It gives equality whenever $`|Y_g(S)|\le s`$. In particular an overcrowded map can admit spurious labels but cannot remove a true one.

Output

```math
 \bigcap_g (A_g(S)\cup Z_g). \qquad (12)
```

Every set in this intersection contains $S$. By (9) at least one equals $S$. Thus all labels are recovered under the separate budgets. This argument uses a common exact support across all reports.

## Cost and scope

* The first reports use at most $`h\lceil 2nB/L\rceil\le32h^5+h`$ collections by (8).
* For the second reports choose $q$ as in (6), with $`L/8\lt q\le L/4`$. Choose fixed integers $`D_i\gt1/\gamma`$ and $`D_o\gt5/(2\sigma)`$. For a fixed integer $`K\ge64D_iD_o`$ take a prime $`Kh^2\lt Q\le2Kh^2`$. Then $`q^2\le W`$, $`q^{D_i},Q^{D_o}\ge N`$ eventually. Since $`s\le2Lh^2`$, the bound (6) suffices. This uses $`hQ^2\le4K^2h^5`$ collections.
* Each collection contains at most $W$ positions. The total collection count is $`O(h^5)=O(N^\sigma)`$. If a particular positive leading coefficient is required, decrease $h$ by a fixed factor with integer rounding and use that value throughout. The strict digit exponents still suffice.

Only the **existence of a finite layout** was proved. A literal listing of the maps can use $`O(hN\log B)`$ bits. The construction gives no uniform short description, common table interpreter or clocked sampling guarantee for these maps. Width counts distinct positive label requirements per certificate. It places no bound on the number of alternatives in a row.

In the intermediate experiment a competitor can choose its replies anywhere between the lower and upper vectors separately for each position. Then the complementary disjunctions need not describe a single support and the singleton argument can fail. In particular every row (11) vanishes on singleton inputs, so it contributes nothing to the necessary separation (2). This explains how (8) coexists with the sharp interval bound. For actual probability reports or other constraints coupling unforced positions, the applicable observation model must be justified separately.
