# One set of masks and selectors for all coordinate substitutions

This is a second, nonuniform construction for the [separator question](source.md#separator-and-allowed-uses). Allow every signal to substitute a constant or **any raw coordinate** for every argument, including repetitions. There is no bound on the number moved. The next lemma chooses the address functions for the [resulting lower bound](projections.md). It is a counting argument. It requires no efficient procedure for finding a good choice.

## Parameters and test words

Use $`N=4^j`$, $`n=4^{\lfloor j/60\rfloor}`$ and $`p=\lfloor n^{1/126}/2\rfloor`$. Thus $`N=\Theta(n^{60})`$. Let $`q=n^8`$. Keep the same placement of a guard $W$ on $n$ coordinates, padding and payload in the full alternating guard as in [the first construction](source.md#guard-and-data), with $`W=C_{\log_4 n}`$. Replace the address and check fields by just $n$ rail pairs representing an index $`c\in\{0,1\}^n`$. Use a data table $b$ of $n$ rows and $q$ columns. These $`nq+2n+2`$ payload positions including the selectors fit even in the retained positions, although that layout is unnecessary here.

Associate to each $c$ two words $`X(c)\subseteq Y(c)`$ in the [block experiment](transfer.md#choosing-the-interval), and $n$ column numbers $`s_i(c)\in[q]`$. Use test words $`l_c(x)\le h_c(x)`$ as before. The address pairs encode $c$ identically at both words. The guard ports are $`X(c)`$ and $`Y(c)`$ respectively. Table entries are zero except for $`b_{i,s_i(c)}=x_i`$. Call these $n$ **positions** live, including when their current bit is zero. All other raw inputs have the fixed test settings in [the ordered tests](source.md#ordered-tests).

## What will hold simultaneously

A prescription maps the $n$ guard arguments, the $2n$ address arguments and the $nq$ table arguments to individual raw coordinates or constants. It has an ordinary or complemented mode. In ordinary mode use the prescription on $`l_c(x),h_c(x)`$ in that order. In complemented mode feed the bitwise complements of $`h_c(x),l_c(x)`$ in that order, absorbing any flips of pinned constants in the prescription. The two resulting words are ordered in both cases. Write $`w_0,w_1`$ for their new guard ports. A control position is a **distinct original table position** feeding one or more guard or address arguments.

**Lemma.** One can fix the functions $`X,Y,s`$ so that for **each** prescription, outside at most an $`n^{-p}`$ fraction of indices $c$, all the following properties hold together.

1. Fewer than $p$ control positions are live.
2. The two events $`W(w_0)=1,\ w_1\subseteq Y(c)`$ and $`W(w_1)=0,\ X(c)\subseteq w_0`$ are both impossible.
3. If the new address pairs encode a common $`c'\ne c`$ on the two words, look at the $n$ **new** table arguments $`(i,s_i(c'))`$. Their images under the prescription use fewer than $p$ distinct live positions of the **original** table.

The last two properties hold for **every** $x$. Each bit of all three functions and its opposite on valid addresses can be computed by a positive formula on the address rails. All these binary formulas together have $`O(n^{54})`$ gates.

## Limited independence with short formulas

Put $`M=n^{12}`$. For the moment use independent random maps for two groups of output bits. The first group supplies three fair bits per bottom block for the two choices in $Y$ and the erasure for $X$. The second supplies $`\log_2 q`$ fair bits per row for its column. Within each group require the output vectors at any $2M$ distinct indices to be independent uniform strings. Here is a direct construction.

Use $`R=4nM`$ binary linear maps from $n$ bits to $`b_0=\lceil\log_2(8M^2)\rceil`$ bits such that each set of $2M$ indices has at least one map injective on it. For a fixed set a random binary matrix fails with probability at most $`\binom{2M}{2}2^{-b_0}\le1/4`$ by considering each difference. A union bound over at most $`2^{2nM}`$ sets proves existence using independent matrices. This covers smaller sets as well.

Give each map its own independent table of $`2^{b_0}`$ uniform output vectors per group. XOR the retrieved vectors over the $R$ maps. For the prescribed indices condition on all tables except one for a map injective on them. The remaining table supplies independent uniforms, as required.

Balanced parity on $v$ inputs and its complement have positive formulas of size $`O(v^2)`$ on paired rails, by the four recursive occurrences at each split of an XOR into halves after padding. For a table bit, OR over matching labels whose stored bit is one, using $`b_0`$ such parity tests per label. Make its opposite the same way. One final output bit therefore needs $`O(R^2 2^{b_0}b_0 n^2)`$ gates, including copied tests. There are $`O(n\log n)`$ outputs, both signs included. The total is $`O(n^{53}\log^2 n)=O(n^{54})`$, also allowing the constant-size Boolean tests turning the three block bits into the two endpoint masks. Opposite values need only be correct on valid encodings. Use fresh formula copies for the two groups so conditioning on the first leaves all the second group's randomness.

## A simultaneous estimate

A counting fact will be useful. Let there be $`K=2^n`$ indices. On a fixed subset of them suppose that for any $M$ distinct indices the probability that all are bad is at most $`\lambda^M`$. Put $`\tau=n^{-4p}`$. For large $n$, $`K\tau\ge2M`$. If at least $`K\tau`$ indices in that subset are bad then at least $`(K\tau/2)^M`$ ordered tuples of distinct bad indices occur. Their expected number is at most $`K^M\lambda^M`$. Hence this many bad indices costs probability at most $`(2\lambda/\tau)^M`$. We use $`\lambda\le n^{-6p}`$.

Fix a prescription. There are at most $3n$ control positions. To analyze the new guard and address arguments also fix a pattern giving the original table entries at these positions, with at most $p$ ones. Complement only after fixing the pattern in complemented mode. There are at most $`(4n)^p\le n^{2p}`$ such patterns for large $n$. The pattern is hypothetical and imposes no conditioning on either table of functions.

**First freeze the endpoint masks.** For each prescription and pattern and each fixed $c$, (3) in [the block estimate](transfer.md#choosing-the-interval) applies to property 2 with the following justification. In ordinary mode $`w_0`$ is fixed given $`X(c)`$ and $`w_1`$ given $`Y(c)`$. For the first bad event $`w_0`$ must be high and contained in $`Y(c)`$. For the second $`w_1`$ must be low and contain $`X(c)`$. In complemented mode it is $`w_1`$ that is fixed given $`X(c)`$, and $`w_0`$ given $`Y(c)`$. The first event forces $`w_1`$ high inside $`Y(c)`$ and the second forces $`w_0`$ low containing $`X(c)`$. Thus in either mode the probability is at most $`2^{1-\sqrt n/2}\le n^{-6p}`$. This reasoning allows duplicated input coordinates. Each test depends on one index's endpoint draw, so the counting fact applies.

There are at most $`2(N+2)^{nq+3n}`$ prescriptions. The log count including patterns is $`O(n^9\log n)`$. Since $`(2n^{-2p})^M`$ times the total number of tests tends to zero, fix the masks with at most $`K\tau`$ failures for each test.

**Now freeze the columns.** For property 1 the probability of at least $p$ live control positions is at most $`(3n)^p q^{-p}\le n^{-6p}`$. Distinct positions sharing a row cannot both be live. Otherwise apply independence of the rows. This event at $M$ origins uses only their column draws.

For property 3, for a fixed prescription and pattern the new address on the two words is already determined by $c$ and the frozen masks. Whenever it is valid and the same on the two words, draw an arrow $`c\to c'`$ if $`c'\ne c`$. The graph has outdegree at most one. Its underlying simple graph is three-colorable, since every induced subgraph has at most as many edges as vertices and thus has a vertex of degree at most two. Remove such vertices successively and color in reverse order.

In one color class take any $M$ distinct origins with arrows. All their destinations are outside the class. Condition on the columns at these at most $M$ destinations, allowing repeated destinations. By $2M$-wise independence the column vectors at the origins are still independent uniforms. For each origin the list of at most $n$ queried original table positions is fixed by the destination columns and the prescription. The chance of at least $p$ distinct live hits there is at most $`\binom np q^{-p}\le n^{-7p}`$. These bounds multiply across origins and therefore hold jointly even after removing the conditioning. This argument only counts positions. It places no conditions on their bit values.

Apply the counting fact separately to property 1 and each of the three classes for property 3. Use the same union bound to fix the columns. For each prescription discard at most a fraction

```math
\tau+(4n)^p(\tau+3\tau)\ \le\ n^{-p}.
```

On all remaining indices property 1 ensures the patterns used include the actual one for every $x$. This proves the lemma.
