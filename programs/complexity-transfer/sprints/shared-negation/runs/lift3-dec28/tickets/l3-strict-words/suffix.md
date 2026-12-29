# A removable suffix even when every single NOT has both witnesses

The [dense example](replacement.md#dense-records-with-opposite-replacement-behavior) resists all simultaneous changes. Here is a different **single** implementation for which testing gates one at a time and testing sets of gates give opposite conclusions. The record uses only positive thresholds at the price required in [the full-tail experiment](tails.md). This example uses the WINDOW transfer with the joint library price. It does not assert a lower bound on inversion complexity from testing individual gates.

## An allowed record

Use a power of two $g$ of order $`\ell`$ no larger than $`\lfloor\ell/128\rfloor`$. Let $`w=|x|`$ and let $F$ be the port span bit on the full cube. For the next formulas take $`\delta=1`$ if $`\lfloor P/g\rfloor`$ is a power of two, otherwise zero. Set

```math
 \begin{aligned}
 u&=\lfloor w/g\rfloor+\delta[w\ge1],\\[0pt]
 R&=3g(\lfloor w/g\rfloor+F)+4g\delta[w\ge1],\\[0pt]
 p&=w+R=4gu+3gF+(w\bmod g).
 \end{aligned}                                                     \qquad (7)
```

The notation involving $F$ specifies the **value** of the record. No signed computation of $F$ is used in its positive construction. Indeed for the original columns without a record take the positive tests (1) for starts $`(i-1)g`$. For $`1\le i\le1+\lfloor P/g\rfloor`$ the thresholds of $`\lfloor w/g\rfloor+F`$ are

```math
 [w\ge ig]\lor
   \left([w\ge(i-1)g]\land C_{(i-1)g}\right).
```

This is equality on the **whole** cube by the target span interpretation. Compute (7) by repeating these wires and the nonempty bit in a unary count. At the [joint price](tails.md#joint-physical-price) with both WINDOW improvements this uses $`P^{6+37/128+o(1)}+O(P^3)=o(P^7)`$ gates. Thus $R$ meets even the required threshold budget, has linear range and starts at zero. Using its unary bits next in the full decision is acyclic. In particular this example does not delegate a free decision to an auxiliary record.

## Single replacements

Choose any divisor $b$ of $g$ with $`d=g/b\ge4`$, including $`b=1`$. Use (2), (3) and the continuation (5) of [the replacement criterion](replacement.md#attain-all-directions-together). The actual word everywhere is

```math
        q=Q_b=4du+3dF+\lfloor(w\bmod g)/b\rfloor .
```

The high prefix is $u$. The last $`\log_2(4d)`$ places contain two copies of $F$, at $2d$ and $d$, and a remainder in $`[0,d-1]`$. All the prefix places have both direct witnesses. Indeed the largest prefix $`J=\lfloor P/g\rfloor+\delta`$ is not a power of two for large $P$. Let $m$ be its highest power of two. The missing-vertex chain has all prefixes from $`\delta`$ through at least $`J-1\ge m`$, using $`g\ge16`$. In particular it visits each place value. The coherent chain has all prefixes from $`\lfloor v/g\rfloor+\delta`$ through $J$. Its start is at most $`m/2`$ eventually. The labels $m$ and $`m/2`$ supply all the required zeros. The two chains each contain complete $g$-blocks of weights, so all places below $d$ also have both direct witnesses.

For either copy of $F$, use a positive with remainder zero for replacement by one and a negative with remainder $`d-1`$ for replacement by zero. The lower suffix of the positive is not all ones and that of the negative is not all zeros. The opposite adjacent boundary label is absent. At place $2d$ the preceding suffix would be $`2d-1`$ and the next one $2d$. At place $d$ the respective values would be $`3d-1`$ and $d$. None has the two copies equal. These are precisely the two alternative cases of the criterion. Apply the masks of (5) for these four witnesses. Every individual replacement by either constant now breaks a promised sign. Every paid NOT lies on a path to the sole decision and all the physical costs fit the previous budget.

## Joint replacement

Leave all gates in place except for assigning the last $`\log_2(4d)`$ NOT **outputs** the complements of the digits of $`d+1`$ in that suffix. Earlier digits remain genuine. The decoded suffix now lies strictly below all positive suffixes and strictly above all negative ones. The basic comparator (3) therefore returns the correct decision independently of the internal vote.

Check the masks too. The lower $`\log_2 d`$ bits of $`d+1`$ are neither all ones nor all zeros. Every forbidden predecessor has these bits all ones and hence cannot be a bitwise subset of the new decoded label. Every injecting successor has them all zeros and cannot contain that label. Thus the **very same** continuation (5) keeps the correct answer. In fact the two-copy description holds even in the original gap, so these replacements compute the span bit there as well. Once fixed, one can delete all dead gates and the new implementation has only the prefix NOTs.

This erases $`\log_2(g/b)+2`$ NOTs together. For strict words it erases $`L+O(1)`$. Under the original three lower premises, **any** surviving constant substitution from a decision of width $b$ in this class can remove at most $`L-\log_2 b+O(1)`$ gates. Otherwise the remaining full decision would use fewer than $`\ell-L-O(1)`$ NOTs at the literal cap. Hence the joint removal scale is sharp up to constants, even among designs passing every individual test. For $`d\to\infty`$ this gives every corresponding unbounded gain with the same degree. The example itself is restricted to dyadic widths. The full-tail result for arbitrary records has no divisibility restriction.
