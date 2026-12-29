# A lower bound for checking simultaneous reads with short fields

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

Even a single bit can encode a nonlinear function of many variable names. We charge a bit by the number of high-address groups whose data can affect it **at the given input**. An exact verifier needs

```math
\Omega\left(\frac{p\log^2 p}{\log\log p}\right)
```

such bit and group incidences for $p$ reads. In particular $`O(p\log p)`$ bits fail if each bit can depend at once on only $`o(\log p/\log\log p)`$ groups. This covers arbitrary fields internal to one group, arbitrary fragments of comparator records, and the routed answers themselves. The verifier can use shared gates across all groups.

The [earlier bound](../bit-log-address/address.md#what-the-lower-bound-charges) priced whole words in a separately verifiable forward sort. Here no sort, intermediate values, prefix checker, uniqueness or order of routing are required. The only output condition is correctness of **every returned bit**. There is a locality assumption on one possible encoding of the supplied fields. The model and its quantitative limit follow.

## Exact test

Let $`b=2^k`$, $`p=b^2`$ and let $b$ grow. Logs are binary. There is one public bit $`X_{g,j}`$ for each $`0\le g,j\lt b`$. Row $i$ has public name $`h_i b+z_i`$, written in binary, and claimed return $`y_i`$. A correct history satisfies

```math
y_i=X_{h_i,z_i} \qquad(1\le i\le p). \qquad (1)
```

The public table and rows are in fixed positions. A fixed Boolean circuit takes these, auxiliary bits and possibly further controls depending only on $h$. For every legal instance some history is accepted, and every accepted history satisfies (1). The depth $d$ of unbounded AND and OR is constant, with negations on wires permitted. Count all input ports with repetitions and the acceptance port in $`W\le p\log^c p`$ for fixed $c$. Include an acceptance OR with a single input if necessary. Predictions, equality tests or an explicit decoding of returns must fit this budget. All choices of wiring are made before seeing $h$. Controls can feed arbitrary paid ports. No uniformity is needed for the lower bound. A verifier of final tape states is included if those states certify the returns, even if it also performs many other checks.

The following restrictions concern only the **test distribution**.

1. In each half of the row list assign exactly $`b/2`$ rows to each high name $g$. Take $h$ uniformly among these assignments.
2. For each group independently, take its $b$ table bits uniformly. In each half permute the low names $`0,\ldots,b/2-1`$ uniformly over the assigned rows, independently in both halves. Write $`Z_g`$ for the entire resulting group, including the table, and $Z$ for their product. Every used address is requested twice, once in each half. The remaining addresses still have arbitrary data.

Soundness in (1) must hold also when a single requested name changes, breaking this repetition pattern. The argument uses precisely such a splice.

## The supplied fields

Fix $h$. Permit a selector $`u=u(h,Z)`$ of at most $`\log^{O(1)}p`$ bits, even chosen after seeing all the data. For each frozen $`h,u`$, prescribe every auxiliary bit by a total Boolean function $`f_j(Z)`$ on the test product. At the selected index they must give **one** accepted history with the true returns. Fix any such choice as a function of the sample. All records and probabilities below refer to this choice. Away from the selected index their values need not make sense together. Arbitrary additional accepting histories are allowed. The selector can, for example, name a routing schedule, encode checks of the whole table, or resolve ambiguous ties. It gives no free wiring. Any of its bits physically used by the circuit occupy ordinary input positions.

At a point $Z$ call group $g$ active for bit $j$ if replacing $`Z_g`$ alone, with $`h,u`$ frozen, can change $`f_j`$. Let $`a_j(Z)`$ count its active groups, suppressing $`h,u`$. Assume for each frozen choice and every point

```math
a_j(Z)\le s\le \log^a p
```

for some fixed $`a\ge1`$, allowing constant factors. A bit allowed to inspect up to $s$ groups adaptively qualifies, since any change to a group outside its query path leaves it unchanged. It may have every group in its global support. All functions of the complete contents of one group qualify with $`s=1`$.

**Claim.** Except for a $`2^{-\Omega(p\log p)}`$ fraction of the high assignments, with probability $`1-o(1)`$ over $Z$,

```math
I(h,u,Z)=\sum_j a_j(Z)
  = \Omega\left(\frac{p\log^2 p}{\log\log p}\right). \qquad (2)
```

Here $u$ is the actually selected index. Thus with $q$ auxiliary bits, $`qs`$ obeys the same lower bound. At target length $`q=O(p\log p)`$ even the **average over bits** must reach order $`\log p/\log\log p`$ on typical instances, or the assumptions must fail. The bound does not exclude that length for arbitrary encodings.

## Summarizing the large gates

Mark every gate with more than $`T=\lceil\log^A p\rceil`$ input ports and mark the acceptance gate. Choose $A$ sufficiently large as specified below. In a fixed port order record the first controlling input of each mark, or null. A controlling input means one at OR and zero at AND, after wire signs. The whole record $R$ has

```math
r\le (1+W/T)\lceil\log(W+1)\rceil
```

bits. The size of $R$ alone is insufficient. We need to describe it separately for each group, given the others, with **total** expected length $`o(p)`$ over all $b$ descriptions.

Fix $h$. Draw two independent samples of each group, then independent fair bits $`\xi_g`$ choosing one member of each pair. For frozen pairs and a frozen $u$, every auxiliary bit as a function of $`\xi`$ has ordinary sensitivity at most $s$. Public inputs and true reports depend on at most one choice bit apiece. Use [Huang, Theorem 1.4](https://arxiv.org/pdf/1907.00847v2#page=3) and [Midrijanis, Theorem 4](https://arxiv.org/pdf/quant-ph/0403168v2#page=3) to bound the deterministic decision-tree depth of each auxiliary bit by $`2s^6`$. Indeed exact real multilinear degree is at most squared sensitivity and the decision depth is at most twice cubed degree. Expanding the leaves gives a DNF for either polarity. For bits depending on fixed lists of at most $s$ groups, the direct truth table suffices without these two premises.

For any one bit of the record, test the possible first ports by parallel conjunctions and combine them by an OR. Thus for each frozen index it has depth at most $`d+4`$ and log size $`O(\log^{6a}p)`$ after substitution and polarity duplication. This is only an analysis of the record. The physical graph used below is still the original one.

Apply [the selected sensitivity estimate](../bit-short-address/entropy.md#selecting-a-sensitive-predicate) to this bit with index $u$ conditional on the sample pairs. The external restriction result is [Rossman, 21 June 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6). For a common free probability $`\delta=\Omega(\log^{-6a(d+4)}p)`$, the restricted decision depths $`D_v`$ of the fixed-index predicates obey $`\mathbb E 2^{D_v}\le3`$ by the $`e^{-t}`$ tail. To recall the selection step, hide independent free positions after drawing $`\xi`$ and choosing $u$. Every surviving sensitive position of the chosen predicate must be read on the tree path at $`\xi`$. Conditional on selecting $v$ with probability $`q_v\gt0`$, Jensen bounds the expected depth by $`\log(3/q_v)`$. Averaging bounds the expected sensitivity by $`(H(u)+\log 3)/\delta`$, with entropy here conditional on the pairs.

Averaging over pairs turns a flip of $`\xi_g`$ into independent resampling of $`Z_g`$ while retaining the original selector. Thus for each record bit $l$,

```math
\sum_g \Pr\left[R_l^u(Z)\ne R_l^u(Z^{[g]})\right]
   = O(\log^D p), \qquad (3)
```

where $`Z^{[g]}`$ denotes independent replacement and $D$ is a fixed exponent depending on depth, the activity cap exponent and the selector length exponent, independent of $A$. For example with selector length $`O(\log^e p)`$, $`e\ge1`$, take $`D=6a(d+4)+e`$.

To describe $`u,R`$ for group $g$, the recipient knows $`h,Z_{-g}`$. Send the selector in a fixed-length field. Predict each record bit by its modal value under independent resampling of that group at the frozen selector, with a fixed tie rule. When the prediction misses the actual bit, resampling differs from that bit with probability at least one half. Encode the exceptions by their count and a list of positions, using $`O(\log p)`$ bits per integer. No efficient predictor is required. By (3) the sum of expected description lengths is

```math
O\bigl(b(\log^e p+\log p)+r\log^{D+1}p\bigr)=o(p)
```

for $`A\gt c+D+4`$. Call a description cheap if its length is at most $`b/256`$. Markov now gives, with probability tending to one, fewer than $`b/8`$ groups without cheap descriptions. This step charges the large gates even when a selector, or a different choice of auxiliary history, correlates many of their inputs.

## The graph of possible changes

Make one terminal vertex per row, grouping its low name and its return together. Make a separate vertex per data bit and per auxiliary bit. High controls are fixed throughout a test. From **each individual input port** of each marked gate follow the circuit backwards, stopping at earlier marks or terminals. Join the terminals reached from that port into a clique. The resulting undirected graph has at most $`WT^{2d}`$ edges, since each such cone sees at most $`T^d`$ terminals. This graph is fixed by the physical wiring.

For each group keep its rows, its table terminals and the auxiliary bits active for it, taking the induced graph. At fixed $`h,u,Z_{-g}`$ this graph is independent of $`Z_g`$. In fact a bit is active exactly when its restriction to the entire fiber of that group is nonconstant. This observation is needed for input-dependent routing.

For a row $i$ in this graph a separator is a set of auxiliary vertices whose deletion leaves the row disconnected from every other row and every table terminal of the group. The empty set is allowed. Say the row has a small separator if there is one of size at most $`t=\lfloor k/4\rfloor`$. Choose a canonical such set whenever one exists, independently of $`Z_g`$ given the fixed data above.

Fix a description for the group, so the selector and marked record are fixed. Fix also the bits of the chosen separator. Among all successful samples with those choices and the same outside, consider one row's possible pairs of low name and return. **Every table in this class must give every one of these answers at its stated name.**

To prove this, take the component of the row after deleting the separator. Insert its terminal values from one sample into the other sample. The outside groups and the frozen selector are identical. Inactive bits are constant along this fiber. Thus all terminals outside the group graph and all separator bits agree. At a particular port all differing terminals in its support belong to one clique, so they cannot lie on both sides of the cut. By induction on the marks the port has one of its two original values. Each mark still has its common controlling port or still has none. The acceptance bit therefore stays true. The table is from the second sample and the request and answer are from the first. Applying soundness even to this possibly malformed history proves the assertion. Equality of marked outputs without the forcing-port record would not justify the induction.

[Rectangle.lean](Rectangle.lean) proves the splice and the forced answer for an arbitrary pair of assignments satisfying these hypotheses. It also proves the fiber invariance of activity.

## Why many small separators would reveal the table

Fix $h$, one group and all other groups' data. For each cheap description there are at most $`b2^t`$ patterns, one for each row with a small separator and each setting of its separator bits. Discard empty classes. A pattern is a partial assignment to the table on the set of all names attainable in that class, with the unique forced values proved above. These patterns are fixed by the description and the outside data. They may overlap. A pattern used by the actual sample must agree with its table.

For any given cheap description and actual table, greedily select compatible patterns adding at least $`256k`$ new table positions each, until none does. Write $E$ for the union of their domains. We use two counting estimates.

1. Except with probability $`2^{-\Omega(b)}`$ for the random table, **no** cheap description admits such a list with $`|E|\ge b/32`$. Indeed there are fewer than $`2^{b/256+1}`$ descriptions. A list has length at most $`b/(256k)`$. The log number of possible lists per description is at most $`(b/(256k)+1)(k+t)+O(\log b)`$. Agreement with a fixed consistent list covering $`b/32`$ or more costs probability at most $`2^{-b/32}`$, and an inconsistent list has probability zero. The two counting exponents sum to less than $`b/32`$ by a linear margin for large $b$.
2. For a maximal list with $`|E|\lt b/32`$, each actually used pattern adds fewer than $`256k`$ positions outside $E$. For fixed description and $E$, list for each small row all names outside $E$ from its patterns adding fewer than $`256k`$ such positions, **without** filtering by agreement with the actual table. This gives a fixed list of at most $`256k2^t`$ names per row. If $`b/4`$ rows had small separators, fewer than $`b/16`$ requests could be in $E$ because each used name occurs twice. At least $`b/8`$ of the rows would therefore hit their fixed lists. For a specified subset of $`b/8`$ rows, expose the two half permutations on those rows in order. Each next draw has at least $`3b/8`$ possibilities. The probability of all hits is at most

```math
\left(\frac{256k2^t}{3b/8}\right)^{b/8}.
```

The last bound is $`2^{-\Omega(b\log b)}`$. Even allowing $`2^b`$ choices each for $E$ and the row subset and all cheap descriptions keeps it negligible. This accounts for sets selected after seeing the table and the names. Neither independence conditional on a successful certificate nor distinctness of all requests is presumed.

These bounds hold uniformly for any fixed outside data. Union over the $b$ groups and combine with (3). With probability tending to one, at least $`7b/8`$ groups have cheap descriptions and each of these has fewer than $`b/4`$ rows with small separators. Thus more than $`5p/8`$ rows have no small separator.

## Why many layers are necessary

Replace each auxiliary vertex of the fixed graph by $`\lceil s\rceil`$ copies and each incident edge by all corresponding edges between copies, retaining the identity of every row and data terminal. For a given sample assign different copies to the active groups of each bit. This embeds all the induced group graphs disjointly, with exactly $I$ auxiliary vertices used. The **available** enlarged graph has at most $`F=p\log^{O(1)}p`$ edges. It depends on no sample or high assignment.

Let $`\rho=\lfloor\gamma\log p/\log\log p\rfloor`$ for a small constant $`\gamma\gt0`$. In the induced graph of its group call a row close if its distance to another row or a data terminal is at most $`\rho`$. Suppose at least $`p/4`$ rows are close. Take a shortest path for each of these rows, stopping at the first other terminal. The union has at most $`l=p\rho`$ edges, and the number of possible edge sets is at most

```math
\sum_{j=0}^l\binom{F}{j}
 \le\binom{F+l}{l}\le\left(\frac{e(F+l)}{l}\right)^l .
```

Pad with a canonical choice of unused dummy edges for the first inequality. The log is at most $`O(\gamma p\log p)`$ for large $p$, with leading constant independent of fixed $`\gamma\in(0,1)`$. Every connected component in the union lies in one group. If it contains a table terminal its high name is fixed. Otherwise it contains at least two rows and their high names must all agree. Hence at least $`p/8`$ independent row choices are lost even allowing all unconstrained assignments, giving at most $`b^{p-p/8}`$ high assignments per edge set.

The number of allowed balanced assignments is

```math
\left(\frac{(p/2)!}{((b/2)!)^b}\right)^2
    =2^{p\log b-O(b\log b)}.
```

Taking $`\gamma`$ small proves that outside a fraction $`2^{-\Omega(p\log p)}`$ of the high assignments, fewer than $`p/4`$ rows can be close for **any** choice of induced graphs and copies. This counts the union of paths, so no bounded fan-out or unshared-gate assumption is needed.

Consequently more than $`3p/8`$ rows are far and have no small separator on the event above. The layers at distances one through $`\lfloor\rho/2\rfloor`$ from each such row consist entirely of auxiliary vertices. Each is a separator, hence has more than $t$ vertices. These balls are disjoint in each group by the distance condition, and between groups by construction. Thus

```math
I\ \ge\ (3p/8)\lfloor\rho/2\rfloor(t+1)
   =\Omega(p\log^2 p/\log\log p).
```

This proves (2). No word width was charged as a unit, and a single vertex may have arbitrarily many incident edges.

## What would evade the proof?

At the target length a successful encoding can violate the activity cap, mix enough groups on average, or require a larger global choice before the fields separate. An unrestricted circuit can also seek to decide an aggregate with no sound individual returns. The result prices an exact certificate, including any prefix representation whose full state certifies (1). It supplies no lower bound on the common colour alone.

For comparison, Wang and Yin, [*Certificates in Data Structures*, Lemma 4](https://arxiv.org/pdf/1404.5743#page=5), derive a monochromatic rectangle from static cell certificates. Here the separating bits can be arbitrary joint functions of requests and data. Splicing gives many partial assignments to a common table, and their collective coverage is what is charged. The [uniform multiselection circuits of Holmgren and Rothblum, Section 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=16) compute the returns at logarithmic depth. Their circuit size is a different resource from the short fields of a constant-depth verifier.
