# A fixed catalogue on which repeated choices cause failure

Use the [sampled experiment](paths.md) with any fixed table. Suppose every path accepts at the marker in time at most $T$ and uses at most $b$ fair bits, possibly requesting them adaptively. For each catalogue sample one independent run per word. Count success only if the supply meets the timed convention and is closed as entire histories under both rules. Allow arbitrary computation on those bits within the time bound. Assume $`2\le M`$ and $`h=\lceil\log_2 M\rceil\le N/32`$.

Write

```math
B=\sqrt{T(1+\lceil\log_2 N\rceil)},\qquad
G=\left\lfloor\frac{N}{16CB}\right\rfloor,\qquad R=2^b .
```

For a sufficiently large constant $C$ depending only on the control bound, suppose $`B\le N/(32C)`$ and $N$ is sufficiently large. If every fixed catalogue succeeds with probability at least $`0.99`$, then

```math
R^2\ge \frac{97}{2}\binom M2\min\{G,R\},
\qquad
b\ge\min\{2h,\ h+\tfrac12\log_2 G\}-O(1). \qquad (1)
```

In particular $`\Omega(h)`$ bits are necessary in strongly subquadratic time. The proof will give **one** adverse catalogue per table and parameters before drawing any private bits. It will only use one assembly of two sampled paths, against the same reference throughout.

## Balanced simultaneous substitution

Complete each possible stream of choices with unused fair bits up to length $b$. This sampling convention does not add any steps or change any history. For an index $`u\in\{0,1\}^b`$ fix the resulting path on each word. We first claim a record of at most $`CB`$ bits for such a path with the following property. Two paths with the same record determine a common set $J$ of between a quarter and three quarters of the input positions. A legal assembly takes the second word on $J$ and the first on its complement.

Here are details adapting the [balanced record](../tape-window-local/menu.md) and [visit substitution](../tape-window-local/blank.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. Let $`w=\lceil B\rceil`$ and $`H=\lfloor N/2\rfloor`$. Partition the work cells into tiles of width $w$ with a possibly truncated first tile. Classify every step by its departure tile. Choose one of the $w$ translates with at most $`T/w`$ crossings, breaking ties deterministically. Each unit move crosses in at most one translate. In each tile, divide the number of real input advances already made **in that tile** by $H$ and take the floor to get the current local part. The tile together with the local part is a slot. A visit is a maximal consecutive interval of steps of a slot. Keep pauses, initial choices, the final decision and all work after reaching the marker. There are at most $`F\le N/H`$ part changes summed over the tiles and at most $`1+T/w+F`$ visits.

Include in the record the translate, duration and the list of slots with visit counts, earlier and later part flags and the following data.

* For each visit record both public ports, including absolute time, control state, both head positions and exposed input symbol. Include the number of coins consumed so far at each port. For the halt cut one may use a terminal state and the marker.
* In each tile record the contents at the end of each part with a successor and at the start of each part with a predecessor. Store full snapshots at these cuts, with fixed padding on the left.
* In tile and part order select whole slots until they account for at least $`N/4`$ input advances. Include the selection bit for each slot. Each slot consumes at most $H$ bits. The endpoint cursors determine the selected set $J$ of positions advanced over, so $`N/4\le |J|\le 3N/4`$.

Use fixed-width fields and pad the whole record. Times, positions, counts and signed indices are bounded by $`O(N^2+1)`$ since $`N\le T\le N^2`$ and at most one coin is drawn per step. There are at most two snapshots per part change. Thus the cost including headers is

```math
O\big((1+T/w+F)(1+\log N)+2wF\big)=O(B).
```

Now use the first path as reference. Replace **all** the selected visits by the corresponding visits from the second path. Absolute time intervals and endpoints coincide. Each tile is used only by its own visits. Within one part they all come from the same donor, starting from the common initial contents or a matched snapshot. At part changes, the matching end and start contents allow any change of donor. In particular, if consecutive visits to an individual bit change donor, the bit agrees with the reference at an intervening part boundary. From the end of the earlier visit to the beginning of the later one there is no actual write to that bit. No snapshot is needed after its final use. These observations also prove by induction that the copied steps can make their recorded reads and writes.

The ports give all required control matches. During a pause the exposed bit stays fixed through every change up to and including its advance, or the marker persists to halt. This gives legal reads on exactly the asserted hybrid. When both words used the same stream, the counts at endpoints even ensure the choices agree with that stream, regardless of when draws take place inside the visits. All steps form a legal accepting history. It suffices that the pair have the same duration, as encoded. If the global sample violates the equal-duration convention it has already failed.

## One catalogue, many strings, all pairs

Fix any $`g\le\min\{G,R\}`$ distinct indices, with $`g\ge1`$. Classify each of the $`2^N`$ words by its vector of records for these indices. It costs at most $`gCB\le N/16`$ bits. Some class contains at least $`2^{15N/16}`$ words. The class fixes one $J$ per index, possibly different across indices.

Select $M$ words from that class so that the restriction to **each** of these sets and **each** of their complements is injective. Each time a word is chosen, discard all words agreeing with it on any such projection. This includes itself and discards at most $`2g\,2^{3N/4}`$ words, since each projection specifies at least a quarter of the bits. There is room because

```math
M\cdot 2g\,2^{3N/4}
\le 2N\,2^{25N/32}
\lt 2^{15N/16}.
```

Fix this catalogue. If any two of its words draw the same one of the selected indices, the substitution gives an absent word. Indeed, membership would force equality with the second word on the strength of the first projection and with the first word on the strength of the complementary projection. The sources were distinct. This rules out a third catalogue word, and one does not have to reserve separate pairs in advance.

## Turning the obstruction into probability

Take $`g=\min\{G,R\}`$. Draw the independent padded streams only now. Let $X$ count unordered pairs drawing the same selected index. Its mean and second moment satisfy

```math
\begin{aligned}
\mu&=\binom M2\frac{g}{R^2},\\[0pt]
\mathbb E X^2
&\le \mu+\mu^2+6\binom M3\frac{g}{R^3}
=\mu+\mu^2+2\mu z,\qquad z=\frac{M-2}{R}.
\end{aligned}
```

The diagonal contributes the mean, disjoint pairs are independent and two distinct overlapping pairs require a triple with the same selected index. There are six ordered choices of overlapping pairs per triple. Since $`(M-2)^2\le M(M-1)`$ and $`g\ge1`$, we have $`z^2\le2\mu`$ and $`2z\le1+2\mu`$. Thus $`\mathbb E X^2\le\mu(2+3\mu)`$. Cauchy–Schwarz applied on the event of failure gives

```math
\Pr[\text{failure}]\ge\frac{\mu^2}{\mathbb E X^2}\ge\frac{\mu}{2+3\mu}.
```

Equivalently, let $I$ indicate failure and expand $`\mathbb E[(X-(2+3\mu)I)^2]\ge0`$, using $`XI=X`$. This last form is checked in [Lean](Private.lean). For failure probability at most $`1/100`$ it forces $`97\mu\le2`$, proving the first bound in (1). If $`R\le G`$, cancel one factor of $R$ to get $`R=\Omega(M^2)`$. Otherwise $`R=\Omega(M\sqrt G)`$. The second bound follows.

## What time dependence is essential?

For any $`T=o(N^2/\log N)`$ in the sparse range of the theorem, (1) applies eventually. This includes every fixed power saving. It yields an order match to the private bit count $`O(1+h)`$ from [independent labels](paths.md) whenever the latter time bound also lies in this range. The two bounds on the extra bits above $h$ need not agree.

* For $`h=\lfloor N^{1/3}\rfloor`$, the upper time is $`O(N^{4/3})`$. At this time scale the lower bound is $`h+\tfrac16\log_2 N-\tfrac14\log_2\log_2 N-O(1)`$, while the construction needs at most $`h+\tfrac13\log_2 N+O(1)`$ bits.
* For $`M=\Theta(N^\alpha)`$, constant $`\alpha\gt0`$, and time $`N\,\mathrm{polylog}(N)`$, the lower bound is $`\min\{2\alpha,\alpha+1/4\}\log_2 N-O(\log\log N)`$. The construction costs at most $`\min\{2\alpha,\alpha+1/2\}\log_2 N+O(1)`$ bits in $`O(N\log N)`$ time. When $`0\lt\alpha\lt1/4`$ the lower bound is actually $`2h-O(1)`$, by taking the first term in (1).

If “subquadratic” means merely $`o(N^2)`$, **zero coins can suffice**. The [deterministic delayed sweeps](../tape-window-local/blank.md) take $`O(N^2/(1+\log N))`$ time and close every supply. The header can be ignored using a spare track. Conversely (1) forbids zero coins already for $`B\le N/(32C)`$. The near-quadratic deterministic time is relevant when considering time alone. In particular the no-coin construction does not meet the requested near-linear bound for polynomial catalogues.
