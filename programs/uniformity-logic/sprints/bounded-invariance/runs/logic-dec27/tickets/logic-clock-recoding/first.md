# Through-bound preservation can hold when exact recoding fails

CLOCK · [charged model](oracle.md#interface) · candidate

Here is a second recursive membership oracle $Z$, with the same costs. It separates preservation of **every inclusive answer** from preservation of the exact spectrum. In particular, it is possible in this model to have all four of the following at once.

* $`\mathrm E^Z=\mathrm{NE}^Z`$.
* One effective compiler taking unrestricted blank machines to promised verifiers and strictly increasing unary polynomial-time maps with, for all $n$,

```math
 A_M\cap[0,n]\ne\varnothing
 \quad\Longleftrightarrow\quad
 B_V\cap[0,F(n)]\ne\varnothing.
```

* Deterministic polynomial inspection per description, even of exact time.
* No effective exact recoding $`R^Z`$ of the stated generality.

The displayed equivalence is the through-bound condition. We use ordinary effective compilation and allow the caller and verifier the charged common oracle. Neither oracle separation here asserts an ordinary separation.

## Change the short summaries

Keep the raw hidden bits $`H_x`$ and long table $T$ of [the common construction](oracle.md#layout-and-the-long-summaries), including its decreasing query lengths. Allow an explicit program tag for our blank model. For this tag and empty input, the start configuration is exactly the blank one. A reply still costs one step after all the writes. The table then includes the exact through-bound test for a blank machine with **no extra initialization time**. Other uses of $T$ can include fixed simulation overheads. Index binary program codes $e$ by the positive integer $a$ with binary expansion $`1e`$.

For each dyadic $k$, set

```math
 w_k=\lfloor k^{1/4}\rfloor.
```

Use only the first $`w_k`$ columns of the same $`2^{16k}`$ rows. Require the parity of column $a$, $`1\le a\le w_k`$, to be $`T(k,e,\varepsilon)`$, taking zero for invalid codes. All these programs have code length at most $k$. The unused columns need no condition.

The [one-row estimate](oracle.md#changing-one-row) still holds with factor $`2^{-w_k}`$ in place of $`2^{-k}`$. Flip only the first $`w_k`$ bits of one row by a uniform mask there. Again the least changed table level must have a true path touching that row. The normalized weights now have exponent

```math
 s(K)=\sum_{k\le K,\ k\ {\rm dyadic}} w_k\le \min(2K,8K^{1/4}).
```

For the second bound group descending scales in fours. The first group costs at most $`4K^{1/4}`$ and each following bound halves. The same summable normalized error $`2^{4-11k}`$ applies. For any event $C$ with no dependence on arrays above $u$ we can consequently use

```math
 W(C)\le (2^{8u^{1/4}}+1)\Pr(C).
```

## Protect a tally language

At each dyadic $`b\ge2^{20}`$, test all programs of code length at most $`b/4`$ for agreement on the entire list

```math
 (H_{1^n})_{b\le n\lt2b}.
```

As before use nondeterministic acceptance with at most $`b^3`$ cells per tape. Let $`A_b`$ be the event of some agreement on this whole list. Its machine predictions depend only on free bits at addresses through $`b^3`$, by induction through the long table. Each of the $b$ tested hidden bits has length at least $`2^{b+4}\gt b^3`$. Under the initial distribution $`\Pr(A_b)\le2^{1+b/4-b}`$. The event uses no short arrays above $`b^3`$, so

```math
 W(A_b)\le (2^{8b^{3/4}}+1)2^{1+b/4-b}\le2^{2-b/2}.
```

Here $`8b^{3/4}\le b/4`$. This effective tail sums to less than $`1/100`$. Apply the [positive-prefix construction](oracle.md#obtaining-a-recursive-choice) to these events in place of the binary ones. All coarse equations hold and no such agreement occurs. Any fixed simultaneous decider eventually fits these bounds on every tested input of each block. The tally language which reads $`H_{1^n}`$ and rejects nonunary inputs is therefore in $`\mathrm E^Z`$ and outside $`\mathcal S^Z`$. The [two-count necessity](tally.md#necessity-by-two-separated-counts) rules out $`R^Z`$. The long table still gives the deterministic collapse. In particular one joint binary exact-time language is deterministically decidable in single exponential time, giving polynomial time per description on converting the unary input. Looping over all smaller sizes gives inclusive inspection too.

## A compiler preserving all inclusive answers

Given a blank program of index $a$, consider the dyadic scales $k$ starting at the least one with $`k\ge a^4`$. At each such scale, column $a$ gives its exact answer through $`2^k`$. Choose the **first** qualifying positive scale if any. Define the intermediate target to contain $`2^k`$ just for this first scale.

On a binary intermediate index check the power form and the threshold, compute the column parity at $k$ and require a negative answer at $`k/2`$ if that preceding scale qualifies. The through-bound predicate is monotone, so these two tests suffice. The fixed threshold is an effective constant. Column evaluation takes $`2^{O(k)}`$ time and $`O(k)`$ space including all question cells. Thus use the [literal interfaces](literal.md#three-interfaces-reused-from-the-clock-results) with oracle access to turn this intermediate predicate into a promised verifier via a strictly increasing polynomial $P$ dominating its argument. Its spectrum is empty or the singleton $`\{P(2^{k_0})\}`$ at the first such $`k_0`$.

The caller tests whether a first accepting time $`t_0\le n`$ exists by the joint deterministic procedure. If it exists, find it by scanning all times through $n$. This uses single exponential time on the binary description and time argument, hence polynomial time on unary $n$ for each fixed description. The first qualifying $`k_0`$ is the least dyadic $`k\ge a^4`$ with $`t_0\le2^k`$, so it too can be computed. Use

```math
 F(n)=
 \begin{cases}
 n & \text{no acceptance through }n,\\[0pt]
 P(2^{k_0})+n-t_0 & \text{otherwise}.
 \end{cases}
```

The only change of formula is at $`t_0`$. Since $`P(2^{k_0})\ge t_0`$, strict increase holds even across this change, also with an immediate initial acceptance. The first eligible scale is a description constant. Above it $`2^{k_0/2}\lt t_0`$, so $`2^{k_0}\lt t_0^2`$. This pays the full unary output cost. For empty spectra the first branch applies everywhere. Otherwise the first accepted length is reached precisely at the first accepting time. Every through-bound answer therefore transfers. A source with several accepting times already shows the loss of exactness for this particular compiler. The tally obstruction rules out **every** exact compiler at this oracle.
