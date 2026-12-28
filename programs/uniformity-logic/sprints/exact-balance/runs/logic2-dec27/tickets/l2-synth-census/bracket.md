# One decreasing threshold per proposed census

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Finite implications](Bracket.lean) · [Exhaustive tests](bands.py)

## Finite statement

On $N$ labels let $`0\le p_i\le1`$ be the actual success fractions. With $`1\le K\le N`$ suppose

```math
H=\{i:p_i\ge2/3\},\qquad S=\{i:p_i\gt 1/3\},\qquad |S|\le K .
\qquad (1)
```

An acceptable answer is any one set $D$ with $`H\subseteq D\subseteq S`$. There can be $K$ arbitrary intermediate fractions and many labels exactly at $`1/3`$. The observations use empirical estimates $`g_i`$ on one common uniform seed, with

```math
\delta=\frac1{12K},\qquad
\Pr\{\max_i|g_i-p_i|\lt \delta\}\ge 11/12 .
\qquad (2)
```

We only use access to **positive** certificates for $`g_i\ge x`$. The hidden set, its size and the fractions are unavailable to the decoder.

Use one table per $`t=1,\ldots,K`$. Every table has $W$ positions, with $W$ even. Call its first half markers and its second half data. Each position represents a probability over the seed. The clean bit is forced to zero up to probability $`1/3`$ and to one from $`2/3`$ inclusive, with an arbitrary reply between. At most $`W/128`$ forced replies per table may be wrong. No common error positions are required.

* A marker asks whether **some** $t$ distinct labels all pass the marker threshold $`u_t`$ on that seed.
* A data position asks whether **some** sorted $t$-tuple of distinct labels all pass the data threshold $`v_t`$ on that seed **and** the code of this very tuple has a one at the position. Use a code for each $t$ that corrects $`W/128`$ bit errors on the data half. The existence quantifier includes all tuples satisfying the bit test.

All positions in one half need only realize these probabilities. Answers on distinct positions may be corrupted differently. The empirical event in (2) concerns an input to the compiled table, not a random choice by the outer procedure.

Use the thresholds

```math
u_t=2/3-(4t-3)\delta,\qquad
v_t=u_t-2\delta,\qquad
u_{t+1}=v_t-2\delta .
\qquad (3)
```

**Conclusion.** The marker majorities and data from at most one table suffice. One can query all $K$ tables in parallel or use at most $`\lceil\log_2(K+1)\rceil`$ adaptive marker halves, followed if necessary by the data half of an already queried table.

## Why an ambiguous marker is safe

Let $`y_t`$ be the strict majority of the marker replies at $t$. The probability guarantee and marker budget give

```math
\begin{aligned}
y_t=1&\ \Longrightarrow\ |\{i:p_i\gt u_t-\delta\}|\ge t,\\[0pt]
y_t=0&\ \Longrightarrow\ |\{i:p_i\gt u_t+\delta\}|\lt t .
\end{aligned}
\qquad (4)
```

For the first implication, fewer than $t$ possible labels means on every good seed the marker is false. Thus its probability is at most $`1/12`$ at every marker position and even all the errors in this table cannot produce a positive majority. For the second, at least $t$ such labels would force probability at least $`11/12`$. These are implications from the **observed** bits. No conclusion about the cleanliness of the marker itself is needed. In the second line one could even count equality.

Set $`y_0=1`$ and $`y_{K+1}=0`$ without queries. Use the last positive marker, or any $t$ with $`y_t=1,\ y_{t+1}=0`$. If $`t=0`$, return the empty set. Any high label would pass the first marker on all good seeds since $`u_1+\delta=2/3`$. This covers equality at the high promise.

For $`t\ge1`$ put

```math
A_t=\{i:p_i\gt v_t+\delta\},\qquad
B_t=\{i:p_i\gt v_t-\delta\}.
```

The positive marker gives $`|A_t|\ge t`$. If $`t\lt K`$, the next negative marker gives $`|B_t|\le t`$, using integrality and (3). At $`t=K`$ this follows instead from $`v_K-\delta=1/3`$ and (1). In particular equality at $`1/3`$ costs no slot. Consequently

```math
A_t=B_t,\qquad |A_t|=t,\qquad H\subseteq A_t\subseteq S .
\qquad (5)
```

On every good seed the passing data set lies between $`A_t`$ and $`B_t`$. There is now **exactly one** sorted tuple to witness. All its true code bits have probability at least $`11/12`$ and all its false ones have probability at most $`1/12`$. Decoding that table is valid. Other data halves may be arbitrary. This proves the finite claim, including when many path histories witness the same labels. [Bracket.lean](Bracket.lean) proves the empirical inclusions, exact count and positive certificate equivalence.

For adaptivity, retain a left endpoint with value one and a right endpoint with value zero. Query the midpoint rounded down whenever these are nonadjacent. Replace only the endpoint with the returned value. The gap becomes at most its previous ceiling half, as checked in `halve`. No monotonicity of $`y_t`$ is required, and the chosen adjacent pair can differ from the last positive.

## Why the thresholds move

The [parallel census technique, proof of Theorem 2.6 and Section 3](https://arxiv.org/pdf/cs/0007025v1#page=3) already exploits the unique ordered list when a correct census is guessed. Compare the [earlier use for paths](https://github.com/amcnamara/research-complexity/blob/d51712d6b0f0b5aa862aabcdac77f7f4bb53a0b7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-density/uniform.md) and [the finite rank version](https://github.com/amcnamara/research-complexity/blob/71dfafd4de829a96d902fc59f9016a7254531b32/lean/ParallelBucketAnswers.lean). Here the set being counted changes with the guess. The distance between the two marker thresholds leaves an intervening threshold at which even the forced and possible counts agree. Thus one index suffices. A separate grid of order $K$ thresholds with all $K$ censuses per threshold would use order $`K^2`$ indexed tables.

One threshold per count with no margin is not justified by (2). For instance, in units of $`1/24`$ take $`K=1`$, one fraction 13 and marker threshold 14. Estimates 12 and 14 both differ by less than two. Equal mass on these estimates gives an unforced marker that can be reported positive. Using 13 even for the lowered data threshold would leave the only possible codeword's one positions unforced as well. The actual data threshold in (3) is 10.

[The test](bands.py) takes all $K$ from one through four in units of $`1/(24K)`$. All relevant endpoints are even integers there. It includes an interior point between successive endpoints, the extreme cases, repeated labels with identical fractions and extra low labels. It enumerates every marker vector allowed by the inclusive tail constraints, even if some are unrealizable. Among 77,670 sorted fraction profiles there are 146,598 allowed transcripts and 229,197 positive to negative adjacencies. The transcripts include 78,243 nonmonotone cases. Bisection differs from the last-positive choice 49,610 times. Both always meet (5) or correctly report no high label at zero.
