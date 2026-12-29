# Reconstructing long trajectories with few exact names

Use the [restricted rows and parameters](face.md). A position in $W$ has at most one regular arrow for each letter $S,P$. An arrow costs one membership probe to evaluate on an arbitrary bit mask of its destinations. Its complement bit is known. Reading its complete destination costs $\ell$ probes. We use the order of letters **from left to right** along a walk.

For a specified word of length $q$, the validity of the walk, the parity of its complement bits and any given bit of its destination can be learned at **all** starts in $`O(mq)`$ probes. Start with a mask of the destination bits. Work back one letter at a time, reading the previous mask at each specified regular input. Propagate validity and sign by two further masks, setting missing walks invalid. This description only uses masks already computed. It neither follows a hidden wire for free nor requires an oracle for a composition.

## Samples and short walks

Select each position of $W$ independently for a set $H$ with probability

```math
p=\frac{\lceil24\log_2 B\rceil}{B^2}.
```

We use large enough $B$ that $p\le1$. Since $B$ is a power of two, $`2\log_2 B`$ fair bits per position suffice. Independently assign each position a string of $`b=\lceil24\log_2 B\rceil`$ independent fair bits. These labels are only used to suggest coincidences. A false coincidence can never supply a recurrence.

Consider the walks

```math
S^h(SP)^j .
```

Write $e$ for the terminal position and $\sigma$ for the sign parity of a valid walk from $i$. On the actual path, with $`d+h+1\le t\le L-d`$,

```math
v_t(i)=\sigma\oplus v_{t-h}(e).
```

Each initial $S$ moves one time back. The alternating part only visits times $t-h$ and $t-h-1$. Hence the extra margin is one even for very long alternating parts.

Compute the following arrays, with existence and sign in each case.

* For $h=1$ and $`0\le j\lt D`$, compute the destination membership in $H$. At each start outside $H$ select the first valid walk hitting $H$, if any. Let $F$ consist of starts in $`W\setminus H`$ with no such walk. We retain the selected words of letters for the other starts, with no need to read their intermediate names.
* For $`1\le h\le B`$ and $`0\le j\lt B`$, compute the destination membership in $H$ and the full $b$-bit label. Use these arrays at the starts in $H$.

Even computing every word of letters separately costs $`O(mD^2+mB^3(1+b))`$. The first walks have length at most $2D-1$ and the second at most $3B-2$. Both fit the budget $M$ in the [good-start argument](face.md#consequence-for-short-walks). At a good start each fixed $h$ gives distinct destinations as $j$ varies. Therefore a given good start has probability at most $`(1-p)^D\le B^{-24}`$ of belonging to $F$.

## Which exact names to read

Store trajectories explicitly only for $`K=H\cup F`$ at first. The following rules specify which records to learn. All tie breaking uses public order.

1. At $`i\in H`$ with a valid second-array walk to $H$, read the exact names along one such walk, at cost $`O(B\ell)`$. This gives the recurrence above with $`e\in H`$ and positive delay $h$, even if $e=i$.
2. If no such walk exists, look for two valid second-array walks from $i$ with equal destination labels and different initial lengths $`h\gt h'`$. Read **both** walks, still costing $`O(B\ell)`$. Use them only if the actual terminal positions are identical. In that case use the recurrence

```math
v_t(i)=\sigma\oplus\sigma'\oplus v_{t-(h-h')}(i)
\qquad(d+B+1\le t\le L-d).
```

Indeed apply the first walk at $t$ and the second at $`t-(h-h')`$. Both end at time $t-h$, both visit only times at least $t-h-1$ and the delay is strictly positive.

3. Put in $E$ every start in $F$ and every start in $H$ for which neither rule succeeded. For these starts learn the restricted successor row by its at most two full names. It computes the next value from the previous time with all outside positions fixed. For each such input in $`W\setminus K`$ read its selected first-array walk all the way to $H$. Each start in $E$ therefore costs an additional $`O(D\ell)`$ probes.

To bound $E$, fix a good position before any sampling. In its second array, if all $`B^2`$ destinations differ, then the probability of missing $H$ on all of them is at most $`B^{-24}`$. This is an unconditional bound, so it remains an upper bound on the event of being **in** $H$ and missing all destinations. If two destinations agree, their initial lengths must differ. The probability of **any** equal label on unequal positions among the $`B^2`$ entries is at most $`B^4 2^{-b}\le B^{-20}`$. In the absence of such an accident a real coincidence is found whenever needed. All these estimates hold for each fixed input. There is no conditioning on how other starts fared.

The [few other starts](face.md#consequence-for-short-walks) can all be charged to $E$ in the bound. Consequently

```math
\mathbb E|H|\le mp,\qquad
\mathbb E|F|\le\mathbb E|E|=O(m/B^{20}).
```

In particular one may halt with an arbitrary answer if $`|H|\gt128mp`$ or $`|E|\gt m/B^4`$. The failure probabilities are at most $1/128$ and $o(1)$ respectively by Markov. Compute $E$ after rules 1 and 2 and before rule 3. Thus **even on failure** costs are bounded. The exact walks and rows read here take

```math
O((B|H|+D|E|)\ell)=O(m\ell\log_2 B/B)
```

probes on continuing branches. This use of different walk lengths matters. Only the sampled starts pay for tracing the two short walks to check a possible period. Ordinary starts share parallel tests of longer walks.

## An implicit sequence and two ways to inspect it

Set $`T=3m+1`$. A source path has length at most $3m$ by the [two-read bound](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc`. For completeness, a path longer than $3m$ would force all rows to be affine on the face of the middle words. Indeed the distances between any two words shifted in tandem satisfy $`D_{i-1}+D_{i+1}\le2D_i`$ by the joint use count. For two words at least $m$ steps from both ends, any strict rise immediately before or strict fall immediately after them would exhaust the range $[1,m]$ in $m$ steps by concavity. Equality precludes two simultaneously changing inputs in any row. Any two varying positions on a list of binary words change together on some pair, by projecting to the square. Hence the maps restrict to unary or constant rows on the middle face. Among $m+2$ consecutive middle words take the first affine dependence. The affine span of all earlier words in this list is closed under $S$, and $`P\circ S`$ is the identity there by checking generators. Finiteness makes this a union of cycles, impossible on a path from a source.

Define words $`w_d,\ldots,w_T`$ mathematically. Use the already known actual words through $d+B$. Outside $W$ use $`v_d`$ throughout. For later times on $K$ use the certified recurrences of rules 1 and 2 and the successor rows of rule 3. At any time above $d+B$, the value at an ordinary start $`i\in W\setminus K`$ is defined by its selected first-array walk with sign and delay one. In rule 3 any ordinary value required for the preceding time is either in the known prefix or obtained using the exact destination already read. Thus all stored trajectories on $K$ are determined in time order with **no further probes**. No equality has to be solved simultaneously at a given time.

Induction on time gives $`w_t=v_t`$ for $`d\le t\le L-d`$. For the step, the face lemma justifies every restricted operation, the certified walks have the required time margin, and every referenced time is earlier. Beyond this interval the words are merely candidates, directly defined even if some equations are false.

* **One coordinate, entire trajectory.** For any specified index we can obtain every candidate time value by reading at most one ordinary walk to $H$, costing $`O(D\ell)`$ probes. The stored sequence, fixed outside values and prefix require none.
* **One time parity, all coordinates.** For any prescribed subset $I$ of times, compute $`\bigoplus_{t\in I} w_t(i)`$ for all positions $i$. On ordinary starts the prefix contribution is known. The later contribution uses just the parity of the later subset size times the sign, and the parity on $H$ for the later times shifted back by one. Put that latter mask on $H$ and propagate along **every** first-array word as above. At each start use its selected word. This costs $`O(mD^2)`$ probes total, even if every ordinary start made a different choice. A singleton subset gives an entire candidate word.

These two services suffice for the [verification step](verify.md). In particular, the construction has not read an exact name at every position to materialize the candidate sequence.
