# How much can an interval entropy argument certify?

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate limit on a proof method

The [dyadic argument](deadlines.md) uses a tree to avoid charging the same probe twice. Here we allow arbitrary overlapping interval pairs with nonnegative real weights. The totals below measure **available entropy in bits** before paying for address fields, control, missed answers, gaps or reconstruction. They place no upper bound on the time of an algorithm.

## Scope

Index $n$ binary arrivals by $`0,\ldots,n-1`$. For each test $v$, take nonempty contiguous intervals $`L_v,R_v`$, in that order, of lengths $`l_v,r_v`$, with $`g_v`$ slots between them. Use weight $`\lambda_v\ge0`$. The pair multiplicity is

```math
B=\max_{i\lt j}\sum_{v:\ i\in L_v,\ j\in R_v}\lambda_v .
```

Assume $`n\ge 2`$ and $`B\gt0`$. For example, the lowest common ancestor of two probe slots gives $`B=1`$ for the unit-weight sibling pairs of any ordered binary interval tree. For adjacent intervals, charging the first right probe of a shared cell to that probe and its predecessor costs at most $B$ per probe. With gaps one needs to exclude or separately price cells used in the gap.

Consider entropy arguments whose positive term is at most

```math
A=\frac1B\sum_v\lambda_v
H(Y_{R_v}\mid X_{\overline{L_v}}).
```

Here $X$ has any single joint law and the labels $Y$ are fixed deterministic functions of the data. The outside includes all fixed side information. The labels can be granted even when the task need not emit them. For a budget of $q$ bits per slot use at most $`2^q`$ values per label, with any timing distinctions included in this alphabet. The elementary bound on each term is $`\min(l_v,q r_v)`$, including for correlated inputs. The calculation also applies to any numerical awards satisfying that bound. It does not grant a way to decode the labels. To turn $A$ into a time bound requires an actual inequality charging a constant cost per recovered bit with this multiplicity. Arguments using additional computation, special restrictions on realizable probe pairs, or a separate source of amplification are outside this class.

## One terminal answer

Assign all output to the last slot and make every earlier label constant. Only $`R_v`$ containing $`n-1`$ can contribute. Even if the terminal message is long, its conditional entropy is at most $`l_v`$. Thus for **any** gaps,

```math
A\le \frac1B\sum_{v:\ n-1\in R_v}\lambda_v l_v
=\frac1B\sum_{i=0}^{n-2}
\sum_{v:\ i\in L_v,\ n-1\in R_v}\lambda_v
\le n-1.
\qquad (7)
```

Equality already holds for a single parity of independent fair bits and the unit-weight pairs $`L_i=\{i\}`$, $`R_i=[i+1,n)`$. Each missing bit is recovered from the same parity given a **different** outside. This is an entropy equality. A finite-control parity machine needs no shared-cell charge for it. The sharper ceiling for one balanced tree in [the online comparison](deadlines.md#the-first-unforced-read) uses fewer intervals.

## Arbitrary adjacent pairs

For integer $`q\ge1`$ put

```math
C_q=\frac{q}{(q+1)\ln(q+1)-q\ln q},
\qquad \Phi(t)=C_q\,t\ln t,\qquad \Phi(0)=0.
```

If every gap is zero then

```math
A\le\Phi(n).
\qquad (8)
```

For $`q=1`$ this is $`n\log_2 n/2`$. At dyadic lengths the [power-of-two convolution](deadlines.md#which-bits-have-to-cross) with $`m=n`$ attains it. Each split has full conditional entropy on its right half, even for halves of length one. Each level contributes $`n/2`$ and $`B=1`$.

**Proof.** The increment $`\Phi(l+r)-\Phi(l)-\Phi(r)`$ increases in either positive argument when the other is fixed, by differentiation. It equals $`qr=l`$ when $`l=qr`$. Moving to this ratio by decreasing just the larger side in the comparison of $l$ and $`qr`$ proves that the increment is at least $`\min(l,qr)`$.

Give each ordered pair $`i\lt j`$ the nonnegative weight

```math
a_{j-i}=\Phi(j-i+1)-2\Phi(j-i)+\Phi(j-i-1).
```

Nonnegativity follows by convexity. Summing over all pairs in any interval of length $t$ telescopes to $`\Phi(t)`$, since $`\Phi(0)=\Phi(1)=0`$. Subtraction of the two within-half sums shows that an adjacent rectangle $`L\times R`$ gets precisely the increment above. Multiply by the test weights and sum. Each pair's weight is used at most $B$ times, giving (8) after division.

**Sharpness at larger output sizes.** The leading coefficient in (8) is attained up to an additive $`O(nq)`$ in the entropy total. Recursively split any interval of length $`t\ge q+1`$ into a right part of length $`r=\lfloor t/(q+1)\rfloor`$ and a left part of length $`l=t-r`$. The smaller capacity is $`qr`$. For fixed $t$, the increment is increasing in $r$ up to $`t/2`$, so the increment at this split is at most its value $`qt/(q+1)`$ at the unrounded split. The loss relative to the increment is at most $q$ per split. There are fewer than $n$ splits. The remaining potentials at leaves sum to at most $`C_q n\ln q\le nq`$.

One causal label family realizes these credits simultaneously. Use independent fair input bits. At each split match $`qr`$ distinct left indices to the $`qr`$ right output coordinates, one to each, and add those bits by XOR into the coordinates, initially zero. All contributions come from earlier slots. For a given split, the only contributions from its left to its right are its own matches, by uniqueness of the lowest common ancestor. Conditioning on the outside therefore leaves exactly $`qr`$ independent bits. No reset, efficiency or uniformity of the implementation is needed to demonstrate sharpness of the **statistic**.

## Short gaps and an external comparison

Suppose $`g\le\gamma\min(l,r)`$ for a fixed $`\gamma\ge0`$. Then $`A=O_\gamma(C_q n\ln n)`$. To see this, write $`s=\min(l,r)`$ and $`t=\max(l,r)`$. For each slot on the short side, order the long side from nearest to farthest. The distance to its slot numbered $k$ from zero is at most $`g+s+k`$. Consequently,

```math
\sum_{i\in L,\ j\in R}\frac1{j-i}
\ \ge\ s\ln(1+t/(g+s))
\ \ge\ \frac{s}{1+\gamma}\ln(1+t/s).
```

The two inequalities use integral comparison and concavity of the logarithm. The increment from the adjacent calculation is

```math
C_q\big(s\ln(1+t/s)+t\ln(1+s/t)\big)
\ \le\ C_q(1+1/\ln 2)s\ln(1+t/s).
```

Bound each award by this expression and sum the harmonic pair weights with multiplicity at most $B$. Their total before multiplicity is at most $`n(1+\ln n)`$.

[Clifford, Jalsenius and Sach, ESA 2016, §§2.1–3.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.31/LIPIcs.ESA.2016.31.pdf#page=5) use left length $`\ell\log_2\ell`$, right length $`\ell`$ and gap $`4\ell/\log_2 n`$, up to rounding. Their selected offsets separate right intervals on a fixed scale. Across scales the larger gap spans more than the entire smaller test, so no ordered pair can occur at both scales. These are the geometric properties in Lemmas 2–3. Their Lemma 4 and equation (1) divide the positive entropy term by $`2w`$ for cells of $w$ bits with addresses fitting in a cell, then account separately for probes in the gap. An integer squared rearrangement cost on $n$ positions is at most $`n(n-1)^2`$ when finite, with one further symbol for infinity. Thus $`q=O(\log n)`$ suffices.

As $`C_q=\Theta(q/\ln(q+1))`$, the most such a normalized positive term can provide at $`q=\Theta(\log n)`$ is $`O(n\log^2 n/(w\log\log n))`$ probes. This matches the **order of the lower-bound calculation** in their Theorem 1 for that problem, after multiplying their amortized bound by $n$. Their theorem treats randomized algorithms in worst-case expected cost with $`w=\Omega(\log n)`$. The comparison covers the entropy sum for the selected quick gaps. The alternative in the proof of Lemma 7 charges excessive work in the gaps directly. The comparison gives no algorithm or general cell-probe upper bound.

At a single delayed bit, (7) applies instead. Even granting a fixed number of hidden binary answers at each position of an $N$-bit truth table, bounded cost per bit from this normalized short-gap statistic gives at most $`O(N\log N)`$. It cannot by itself produce a fixed power gain in [the target time comparison](../../../../../../STATE.md).

**Why specify the gap?** For unrestricted gaps take one pair of singleton intervals for each $`i\lt j`$ and use the cumulative parity at $j$ on fair input. Each conditional entropy is one and $`B=1`$, giving $`n(n-1)/2`$ for the raw sum. The parity is computed in finite control. Information can pass through the intervening computation. A proof using large gaps must price how much is lost or already available there. Counting pairs alone has ceased to constrain the sum at the short-gap scale.
