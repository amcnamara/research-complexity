# A ceiling on a single common negative

This test concerns arbitrary recodings. It uses **one** candidate at a time, with no bound on the number of minimum circuits for its protected data. Combining it with [the intact restriction](restriction.md) separates the budget of a positive supplier from the possible price of their common negative.

## Pointwise statement

Use the [nested observations](../tape2-prefix-donors/levels.md#nested-tests) at `c81485025e7d302848af8f2509e1f9b1c797097d`. Write $v$ for the original guarded prefix and $V$ for a single candidate within $bRB$ bit changes, with notation and conventions from [the restriction](restriction.md#model-and-source). Suppose that on every original matching column there is a YES on that **same suffix** matching the header and frame messages through level $`J\in\{2,4,\ldots,K\}`$. As required, all words preserve the adjustments and lie within the radius. Put

```math
 r=K/J,\quad \ell=2^{\lceil\log k\rceil},\qquad
 l_0=1+\lfloor\log_J(\max(1,bRB))\rfloor .
```

Then on **each** matching suffix, including a column absent from the selection below,

```math
 C(Vs_T) \ \le\ O_{\mu,\epsilon,b}\left(S\,r\ell\,l_0\right)
 =O_{\mu,\epsilon,b}\left(S\,\frac KJ\,\frac{L^2}{\log J}\right).
\qquad (6)
```

In particular an all-negative with the desired suppliers must have size **strictly above** $S$ but at most $`O(SK L^2)`$ at $J=2$, and at most $O(SL)$ at $J=K$. The estimate applies to every seed and payload. Its upper side needs only the observations, radius on the candidate and true positive labels for the suppliers. Its separate [gate loss bound](restriction.md#the-loss-bound-on-one-circuit) uses the intact data for each supplier. Neither bound assumes the suppliers run a membership test for their own observed data.

## Reading the difference from a local measurement

For a given address in a regular field frame use its low argument $x$, block of second coordinates and XOR permutation from the [field test](../tape2-prefix-donors/packets.md#a-short-test-that-respects-the-field-permutations). The chosen field size $Q$ is recovered from data and need not equal $q$. It gives the true prediction on the field. The predicted bit $F$ is the original field bit with the original mask in the second half and zero on inactive slices. For a circuit we can compute $F$ from the original seed or just one fixed original matching word of size at most $S$.

At fixed other address bits, fixed $x$ and an aligned block of $`K\ell`$ second coordinates, use the resulting $K$ coefficients of $`\ell`$ bits. Split them at $`sr+1`$ for $`1\le s\lt J`$. Call one nonempty interval of coefficients at one such location a unit. The units partition the regular tested field positions. Every interval has at most $r+1$ coefficients. Frame boundaries here align with these blocks, since $`QK\ell\mid t_j`$ in the remaining dyadic intervals. Early raw pieces and all reserves are handled by their literal messages.

For a word $Y$ let $`P_{Y,d}`$ be the polynomial of the raw bits of unit $d$ XOR the corresponding prediction, using degrees starting at zero in that interval. The code uses binary field addition, so the evaluation is the difference of the two evaluations in the test. For the actual point $`\alpha_i`$ of index $i$ the following implication is crucial.

```math
 P_{Y,d}(\alpha_i)\ne 0
 \quad\Longrightarrow\quad
 \text{the frame containing }d\text{ is exposed in full on }i .
\qquad (7)
```

This holds for the candidate and each matching supplier. Structural failure already exposes the frame. For an earlier interval the checked periodic codes propagate agreement to all repetitions at the same phases. Each period preserves the high batch, phase and prediction for that row. In a second-half regular frame the checked combinations of code, template part and mask status propagate agreement to every piece. In both cases the block alignment keeps the local arguments unchanged. A literal remainder is checked at its actual phase. Thus a clear message requires **every** relevant unit to have zero evaluation, including occurrences skipped by the head. This uses the [actual representative rules](../tape2-prefix-donors/packets.md#charging-an-actual-frame).

If either side of a matched observation exposes the frame, both raw arrays agree. Consequently for the selected YES $`Y_i`$ at index $i$,

```math
 P_{Y_i,d}(\alpha_i)\ne 0
 \ \Longleftrightarrow\ P_{V,d}(\alpha_i)\ne 0,
 \qquad
 P_{Y_i,d}(\alpha_i)\ne 0\ \Longrightarrow\ Y_i|_d=V|_d .
\qquad (8)
```

The notation $V$ inside a field expression refers to prefix positions only. If both evaluations vanish, $`Y_i`$ may differ from $V$ on the unit. A majority vote on individual raw letters is not justified.

## A short subcollection suffices

There are at most $bRB$ nonzero candidate difference polynomials since every such unit contains an edit. For any one, the proportion of missed indices is at most $`r/K=1/J`$. Choose $`l_0`$ indices independently with replacement **only for the existence proof**. The expected number missed by all is at most $`bRB/J^{l_0}\lt1`$. Fix a successful list $I$ and the corresponding genuine YES words. Nothing strictly smaller than the full set is needed when the estimate exceeds $K$.

Now for an address $`p'`$ in a tested unit $d$, recover the bit by

```math
 V(p')=F(p')\ \oplus\space
 \bigvee_{i\in I}\big(
    [P_{Y_i,d}(\alpha_i)\ne 0]\ \land\ [Y_i(p')\ne F(p')]
 \big).
\qquad (9)
```

For an unchanged unit all terms vanish. For a changed one the list gives a nonzero measurement and (8) makes every enabled answer correct. The list was chosen for **all** addresses at once. In other prefix positions use any of the selected YES words, because the nonfield and literal messages determine the raw values. The actual target suffix can be read from the fixed original matching circuit on that suffix. This rule assembles the candidate table, independent of whether any assembled suffix is accepted.

## Circuit price

All parameters, selected indices and circuits are fixed for this nonuniform gate estimate. Compute the dyadic interval, frame, reserve status and field type from the address by polynomial in $n$ gates. Compute the high and low block indices and per-argument XOR permutation with the chosen $Q$. For slot $j$ of the current interval, compute the address supplying its bit after normalization by leaving $x$ and the high block unchanged and inverting the low XOR. The $`\ell`$ bits of a coefficient may come from distinct addresses. Use the slot ordinal inside the corresponding polynomial, with out-of-interval slots padded by zero. This requires polynomial in $n$ routing per bit including the interval endpoints. The [nested partition](../tape2-prefix-donors/levels.md#nested-tests) has endpoints given by shifts, addition and truncation, even at $r=1$.

Use at most $`(r+1)\ell`$ parallel copies each of $`Y_i`$ and the original prediction circuit per selected index, plus a direct lookup at the actual address. Multiplication by a fixed coefficient in the evaluation field and addition cost polynomial in $n$ per slot, absorbed by $S$. Select prefix and suffix outputs with a final multiplexer. This proves (6). It is a Boolean circuit size estimate. A one-head machine is neither given the list nor charged as if one copy of a circuit could answer simultaneous queries for free.

## Nonvacuity at the prescribed radius

There is a sharper comparison than the size of the entire unmodified table. Fix a positive small constant $`b'`$ below $b$. In the unmasked field alone there are $`\Omega(N)`$ available prefix positions. Flip exactly $`m'=\lfloor b'RB\rfloor`$ there. The log number of prefixes is at least $`m'\log(\Omega(N)/m')=\Omega(nRB)`$. The log count of words of circuit size at most $`c'RB`$ is $`O(c'nRB)`$ for small fixed $`c'\gt0`$ by labelled gate lists. Delete every prefix having such an extension, allowing arbitrary suffixes. For $`c'`$ sufficiently small this leaves $`2^{\Omega(nRB)}`$ intact negatives with **every** extension above that size. In the other direction all nearby displayed words cost $O(RB)$ gates.

Split the $n$ address bits into a constant number of groups of at most $`\lfloor\log S\rfloor`$ bits. Decode each group to all indicators by prefix trees, with $O_\mu(S)$ gates total. Each individual exceptional address now costs $O_\mu(1)$ gates as a conjunction, so an OR of these indicators XOR the original word costs $O_\mu(RB)$ including the original circuit. Thus the worst price within the radius is $`\Theta(RB)`$. Compared with this, the matching condition at $J=2$ rules out even one candidate above a ceiling smaller by a factor of order $`R/(KL)=32K^3/L`$ or greater. This deterministic exclusion from (6) concerns a specified candidate with a high price, irrespective of any distribution on candidates. It does not imply a cheap way to certify that price.
