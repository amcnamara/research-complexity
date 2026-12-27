# Supports force a bound in the number of distinct references

Assume a fixed finite control bound. For length $N$ let $`U=2^N`$, $`1\le r\le M\le U`$, $`h=\log_2 M`$. A successful catalogue of size $M$ has a preparation of at most $a$ contiguous bits and positive paths within time $T$, under [the timed rules](guard.md). We prove both lower tests even when **both** restrictions must hold with one active reference per cut. Each adverse assembly uses at most $r$ reference paths in total, so a cap per batch permits it regardless of seams. Requiring closure in the control-only or the cell-only experiment includes these same assemblies.

Let $B$ bound the number of possible single-step records. For arbitrary head schedules one may take

```math
B=C(T+1)^2(N+1).
```

Use absolute time, both pre- and post-step public ports including the currently exposed input symbols, the scanned and written work bits, motions and decision, with a terminal flag. After time, starting work position and cursor, the remaining information has constant range. Positions at the next cut follow from the motions. For paths confined to the first $W$ work cells one can take $`B=C(T+1)W(N+1)`$. A path's support consists of its records, one per time. For the second lower test alone, if positions at every time are common throughout a catalogue, $`B=C(T+1)`$ suffices on that catalogue. These estimates use the actual number of possible records, not their log.

## If the records of one path are covered

Suppose a history on $x$ from the same preparation and with the same duration as the supplied paths has its support contained in the union of the supports of at most $r$ supplied paths. Choose a realizing donor for each record. The history itself guarantees legal execution with the same tape and input. Immediately after each step, let the reference be the donor of **that step**. The outgoing and incoming donors agree at switches with this reference, including the newly exposed symbol. For the vertical link to the next visit, use the cut immediately after the writing step. The reference then contains the bit just written. This works even for visits on successive steps or separated by a batch boundary. The initial cut needs no switch and may use the first donor.

Thus closure implies $x$ is supplied. An upper bound on **references** never restricts ordinary donors in this argument. Here a particularly small donor set suffices to break closure. The support need only be covered. Equality with the entire union is unnecessary.

## Count only a variable part

Fix $`M-r`$ common padding words. Choose the other $r$ from the $`U-M+r`$ remaining words. For each successful choice, describe its preparation and the union of just the $r$ variable supports, using a subset of the $B$ records. The duration is determined by the last time represented, since $`r\ge1`$ and the decision counts as a step. Two different choices with the same description are impossible. Take a variable word absent from the second choice. Its path in the first has all its records covered by the second variable part. The padding is disjoint from that word. The preceding assembly contradicts closure of the second supply.

There are fewer than $`2^{a+1+B}`$ possible descriptions per padding set. Choosing the padding uniformly and then extending it uniformly gives a uniform $M$-subset, since each catalogue occurs with the same number of padding sets. The fraction of successful catalogues is therefore at most

```math
\frac{2^{a+1+B}}{\binom{U-M+r}{r}}. \qquad (1)
```

In particular universality requires $`a+1+B\ge r\log_2((U-M+r)/r)`$ by the product formula. At $`h=\lfloor\sqrt N\rfloor`$, $`a=O(1+h+\log N)`$, even with unrestricted motion this implies $`T=\Omega(\sqrt r)`$. For $r$ growing faster than every polynomial in $`s=1+h+\log_2 N`$, every fixed $`N\,\mathrm{poly}(s)`$ bound fails on a fraction tending to one. This is the supervisor's padding test applied to the [previous support count](../tape-window-local/switches.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`.

## Deleting each word separately forces a disjunct matrix

A second argument strengthens the dependence on $r$ over much of the range. Give each successful catalogue one successful preparation, chosen arbitrarily. Fix a preparation and consider the class of catalogues assigned to it. Call a member $Y$ replaceable if for each $`x\in Y`$ a different member of the class contains $`Y\setminus\{x\}`$. The replacement may depend on $x$. For every member failing this property, mark a deletion of size $`M-1`$ that is contained in no other member of the class. Such marks are distinct. Hence the fraction of all catalogues that are successful but fail this property under their selected preparation is at most

```math
\frac{2^{a+1}\binom{U}{M-1}}{\binom{U}{M}}
 =\frac{2^{a+1} M}{U-M+1}. \qquad (2)
```

In a replaceable catalogue form the matrix with columns the words of $Y$ and rows the possible records. Put a one at each occurrence. For each column $x$ and **any** set of at most $r$ other columns there must be a row present in $x$ and absent from the set. Otherwise replace $x$. The retained columns have identical histories in the replacement, by determinism under that same preparation. A covering set cannot be empty, so a retained path fixes the common duration there too. The covered history on $x$ is an admissible assembly under the replacement but $x$ is missing. This contradiction is exactly the $r$-disjunct or cover-free condition. We use “at most” even when $`r\ge M`$.

For completeness the classical Bassalygo bound, recorded by [Shangguan and Ge, p. 2](https://arxiv.org/pdf/1501.03566v2#page=2), now gives

```math
B\ge \min\left\{M,\binom{r+2}{2}\right\}. \qquad (3)
```

Here is the short proof. A private row of a column occurs in that column alone. If all columns have one there are at least $M$ rows. Otherwise choose a column with none. Its weight is at least $`r+1`$ since one other column per occupied row could otherwise cover it. Remove this column and all its occupied rows. The remaining matrix is $`(r-1)`$-disjunct since any cover there could be augmented by the removed column in the original. At $`r=0`$ nonempty columns require one row when there is any column. Induction adds $`r+1`$ to the minimum of $`M-1`$ and $`\binom{r+1}{2}`$, which proves (3). If (3) fails, (2) bounds **all** successes.

## Consequences for the actual resource

Take $`h=\lfloor\sqrt N\rfloor`$ and $`a=O(s)`$. The right side of (2) is $`2^{-N+O(\sqrt N)}`$. Thus outside at most this fraction of catalogues, any successful preparation must obey (3), with the record count appropriate to its paths. Write $`J=\min\{M,r^2\}`$. Up to fixed positive constants the resulting lower bounds are

| Resource promise | Necessary time |
|---|---|
| No extra promise on the tape | $`T=\Omega(\sqrt{J/N})`$, in addition to (1) and reading the input |
| All paths in the first $W$ physical cells | $`T=\Omega(J/(WN))`$ |
| Work and input positions independent of the word within each catalogue | $`T=\Omega(J)`$ |

The last statement does **not** require a common trajectory across different catalogues. Only the support matrix of the single replaceable catalogue is priced. The argument with (1) charges absolute positions across catalogues instead. In particular, when $`W=O(s)`$, $`N=\Theta(s^2)`$ here, so the cost in $r$ is at least $J$ divided by a fixed polynomial in $s$. A machine using unrestricted space or word-dependent schedules should only be charged the applicable weaker bound. The estimates concern worst-case catalogue universality and the stated fractions. They are silent about a particular named circuit language.
