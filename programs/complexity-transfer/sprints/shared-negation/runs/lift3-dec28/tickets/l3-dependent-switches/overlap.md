# A necessary overlapping family of tests for every small residual

Use the [same fixed comparison](transfer.md). The following implication allows **arbitrary producers, reuse and flags**. It uses only the residual's actual values in the reviewed disagreement set, even if that residual makes arbitrary errors elsewhere.

Fix one wiring for which the projected choices are a translate of $`K\subseteq\mathbb F_2^m`$, $`m=\Theta(P)`$. Freeze all other data and translate the coordinates once so that this translate is $K$. For $`c\in K`$ let $`X(c,S)`$ be the word offering its address on each permission leaf and both addresses in $S$. Its other physical ports are fixed. Writes of both signs here mean two permission ports. They are not supplied complements of a raw Boolean input. Assume all nonzero directions have weight greater than $`d_0=\lfloor\delta P\rfloor`$, for fixed $`\delta\gt0`$. Use only $`|S|\le d_0`$.

For $`i\notin S`$ put $`X^-(c,S,i)`$ equal to $X(c,S)$ with the singleton at $i$ replaced by its opposite. When $`|S|+1\le d_0`$ this is negative. A solution would differ from $c$ at $i$ and only within $`S\cup\{i\}`$. Opening $i$ repairs it. Assume all these positive and negative words lie in the residual. This holds in [the construction](connected.md#inside-the-actual-disagreement-set) by the two local tests, including at all translated starts. More generally the same argument applies to a full decision without any residual hypothesis.

## One potential, all masks

Use the integer $`J=2p+f`$ from [the cut conversion](transfer.md#two-records-without-replaying-the-merger) of any correct residual circuit of size $`s\le P^8`$ with $k$ NOTs. Set $`M=2^k`$ and

```math
 r(S)=\mathbb E_{c\in K}p(X(c,S)).
```

This is an increasing function of $S$ with range in $`[0,M-1]`$. For every opening edge $`S\to T=S\cup\{i\}`$, the true and false endpoints with the singleton kept both lie below $`X(c,T)`$. Hence

```math
 \mathbb E_c J(X(c,S))=2r(S)+1,\qquad
 \mathbb E_c J(X^-(c,S,i))\le 2r(T).
 \qquad (2)
```

In particular, whenever $`S\subseteq T`$ and $`r(T)-r(S)\le1/4`$, **every** positive with mask in this interval has mean score at least $`2r(S)+1`$ under shifts by $K$. Every negative obtained by a wrong singleton with its repaired mask inside this interval has mean score at most $`2r(S)+1/2`$. For the latter assertion the wrong word itself can even have fewer openings than $S$, by monotonicity below its repair. The statement about the means on individual words follows because shifts act transitively on the supplied $c$ values.

There is one common list of at most $`8M+1`$ monotone comparisons, independent of $S,T$. For each interval with the indicated small rise, some one comparison from this list simultaneously separates **all** its positives from **all** its negatives. For each multiple $b$ of $`1/4`$ between zero and $`2M`$ build a threshold for the empirical mean score at $b$. Use the **same** $`N=\lceil 2048 PM^2\rceil`$ independent uniform shifts by $K$ for all thresholds. A shift swaps the two permission wires wherever its bit is one. The score in $`[0,2M]`$ on each of at most $`2^P`$ raw words has empirical error less than $`1/16`$ simultaneously for some list. Indeed the two-sided bounded-sum tail gives failure at most $`2\exp(-N/(512M^2))`$ per word. Fix such shifts. The displayed half-unit gap contains a multiple of $`1/4`$ at distance at least $`1/8`$ from both ends after choosing the nearest multiple to its midpoint.

For physical cost take the unary cuts of $J$ at each shift, no extra signs. Count their sum by a quadratic positive table. The resulting joint cost is

```math
 O(NMs+(NM)^2)=O(P^{12}) \quad\text{for }M\le 2P .
```

This is an **auxiliary** polynomial comparison. It is not being installed under the eighth power. Each constituent cut still costs at most $s$ and uses the same signed circuit. One may retain the exact average as a distributional test instead.

## The scale of unavoidable overlap

Choose a positive integer $t$ with $`4Mt+t\le d_0/2`$. Start at **any** $S_0$ of size at most $`d_0/2`$. While some set of at most $t$ additional positions raises $r$ by more than $`1/4`$, add such a set. Fewer than $`4M`$ additions are possible. Thus one reaches a superset $S$ within $`4Mt`$ positions at which the same comparison works through **every** superset by at most $t$ further positions. This follows from (2) with the same lower endpoint for all the tests, so even the threshold is common to all these extensions. Every order and every choice of values at the frozen singleton positions coming from any $c$ is allowed. No independence between steps or guesses is used.

If $`M=o(P/\sqrt\ell)`$, choose $`t=\lceil C\sqrt\ell\rceil`$ for any fixed $C$. If $`M=o(P)`$, take any fixed $t$, or any growing $t$ with $`Mt=o(P)`$. In either case **every** starting set of size $`\lfloor d_0/2\rfloor`$ lies within $`o(P)`$ additions of a working base. Each base can account for only $`2^{o(P)}`$ such starts by the binomial bound on a ball of radius $`o(P)`$. There must be $`2^{\Omega(P)}`$ bases, even after retaining just the most frequent comparison from the list. Also, averaged over a uniform maximal chain on the permission positions, the sum of all single-step rises is at most $`M-1`$. For $t$-step rises the sum is at most $`t(M-1)`$. A uniformly chosen early starting layer and uniform permutation therefore give rise exceeding $`1/4`$ with probability $`O(tM/P)`$ for a single random extension. The simultaneous guarantee at the greedy bases is stronger in the choice of extension.

A contradiction to this **common family** for $`t=C\sqrt\ell`$ (rounded up) forces the midpoint lower bound on arbitrary residuals, and for fixed $t$ forces the constant-gap lower. The quantifiers matter. It would suffice to disprove the stated cover of **all starting masks**, not necessarily to exclude every large collection in isolation. Conversely, proving hardness only for a fixed mask with a different reference for every extension does not establish this contradiction. See [the common menu escape](menus.md).

## An observation with an arbitrary decoder

Replace $p$ in the potential argument by the length of a longest chain of strict $H$ changes from the singleton $c$ to $`X(c,S)`$ within its opening cube. Average over $c$. A change between comparable endpoints increments this potential by at least one for that $c$. Thus with maximum positive height $h$, and $`h+1`$ in place of $M$, every sparse starting mask extends to a base where, for every tested enlargement, $H$ agrees with the base on at least three quarters of the uniformly chosen $c$ values. On the other hand, $H$ **always** differs between a wrong singleton and its repair by sufficiency. This is a direct test of the two reports, with no price put on the decoder.

For example compare a repaired word and the word with permission $i$ set to one prescribed singleton. If that choice is correct, the two reports agree except on a set of measure at most $`1/4`$ before conditioning on the bit. If it is wrong they never agree. Equivalently test both choices at once. The correct one agrees on at least three quarters of the full law and the wrong one never does. This follows whenever the repaired mask and the mask retaining the singleton are in the same tested interval. The report has arbitrary width and need not be totally ordered. In particular the mean-score threshold construction for $J$ does not apply to this arbitrary vector. Confusing height with the number of values on an antichain would invalidate that step.
