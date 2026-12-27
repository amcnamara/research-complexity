# Aggregate price at the target time

There is a useful version of [the position test](conditional.md#input-information) in terms of **total** description length. It allows some expensive excursions. The literal price in this comparison is sharp, even with a small constant in the move budget.

## Sufficient total length

Use the same law as in [the common choice](conditional.md#one-common-choice). At a fixed index $i$, take **any** separate exact code for the interval list of each observed tile given its port record $u$. The dictionary can depend on $n$ and $u$. For each $u$, distinct lists must have distinct strings. No prefix condition is necessary. The dictionaries must be fixed before drawing the seed. Sum the lengths on one reference over all tiles with advances to obtain $`L_i`$. Port records themselves are free here.

Except on seed mass $`2^{-\Omega_i(Q)}`$, the same pair guarantees both verdicts at least $`P_i`$ moves from the common cut whenever

```math
L_i\le jB/(10Q),\qquad j=Ci . \qquad (5)
```

For the proof, set $`h=\lfloor Q/j^2\rfloor`$. Given $u$, the probability that some list of information greater than $h$ occurs there with code length at most $h/2$ is at most $`2^{1-h/2}`$, by counting all the short strings. The sum over records of their occurrence probabilities is at most $B$, the maximum number of tiles with an advance. Thus this conflict anywhere costs at most $`B\,2^{1-h/2}=2^{-\Omega_i(Q)}`$. The bound is for each fixed code family, with a possibly different exception.

By [the overload proof](conditional.md#discarding-overloaded-tiles), at index $i$ tiles with $`v\ge V_i`$ take at most $`O(B/j^4)+o_i(B)\le B/(2j^2)`$ advances off the joint exception, taking $C$ large. Consequently (4) requires more than

```math
B/(2j^2 V_i)\ \ge\ Bj^3/(2Q^2)
```

other high-information tiles. Each costs at least $`Q/(3j^2)`$ bits outside the conflict. Their total exceeds (5), proving the assertion.

For example, predict the start and length of each nonempty visit using $u$ and the earlier decoded entries of that tile. Denote the sum of absolute errors for the two integers in entry $k$ by $`e_k`$. Signed residuals with a unary length followed by binary digits use at most $`8+4\log_2(1+e_k)`$ bits for the pair. Thus a sufficient test is

```math
8X_i+4\sum_k\log_2(1+e_k)\le jB/(10Q).
```

This includes adaptive intervals with bounded average log error when the constant is small enough relative to $j^5$. The enumeration can repeat each reader at arbitrarily large fixed indices. For example a common bound on mean log error valid at all those grids and stops, independently of the index, suffices at some fixed index. This allows long intervals, many advances per visit, and a data-dependent algorithm after the marker.

## Matching the literal price on a small budget

For a fixed checking reader and a fixed index $i$, there is a schedule built into the reader **before** knowing the index or budget with the following property. For any fixed $`\gamma\gt0`$, on an infinite progression of even exponents each actual read from the cut costs at most $`\gamma BQ`$ moves and fits before stop (3). Still, for every family of the above dictionaries,

```math
L_i=\Omega_{i,\gamma}(Bn/Q)
\quad\text{outside probability }\ 2^{-\Omega_{i,\gamma}(nQ)} . \qquad (6)
```

The exception can depend on the family. Literal endpoints achieve $`O_i(n X_i)=O_i(Bn/Q)`$. Thus the loss in (5) cannot in general be repaired by compressing sorted coordinates locally even at arbitrarily small fixed budget coefficients.

Use [the checker design](balance.md#turning-a-field-symbol-into-relative-input-counts), with

```math
g=4,\qquad r=\nu_2(n/2),\qquad p=\lfloor 2^{-r}\sqrt q\rfloor .
```

As before, use ordinary storage if a size test fails or $p=0$. On the progression with $r$ fixed, $`p=\Theta_r(\sqrt q)`$. The upper bound (2) is at most $`A_\mu B(K+2^{-r}Q)`$ for an absolute implementation at the given exponent, independently of the fixed $r$. This follows directly from $`s\ge\sqrt q/2`$ and $`K=Q/(as)`$. Choose $r$ large enough to beat both $\gamma$ and $`1/j^{12}`$ strictly. Its progression works from some length onward.

Now withhold the private bits of **any fixed set of $p$ rows** instead of one. In the two slabs, each chunk still has at least $`31Q/32`$ private bits and they are all distinct. Given the other seed bits, the $p$ checks recover these rows in every reported column by the invertible system in (1). This is [the row lemma](Rows.lean) applied to two possibilities agreeing off those rows. The private-bit count on the gap edge therefore grows from $`31H/32`$ to $`31pH/32`$, requiring order $`pH/m=\Theta_\mu(n)`$ bits per trip on average even for growing $p$.

For any qualifying intersection in [the data-tile proof](information.md#failure-on-tiles-that-consume-data), all $p$ checks are known for the complete slots, from the unique missing offsets. Each of the $p$ rows supplies at least $`\eta_i H/2`$ full-chunk positions there, of which at least a $31/32$ fraction are private. A fixed list on a fixed such tile therefore has probability at most $`2^{-\rho_i pH}`$ for some $`\rho_i\gt0`$. With at most $`\epsilon_i pH`$ visits the port length is at most $`\rho_i pH/4`$ for small enough $`\epsilon_i`$. Even allowing another $`\rho_i pH/4`$ bits for the interval list, union over the strings costs at most $`2^{2-\rho_i pH/2}`$. This uses the fixed dictionary for each port. No information from another tile is a free input to that decoder.

The number of tiles exceeding the visit cap has only decreased. Taking $`\delta=1/8`$ in the same geometry, at least $B/4$ advances lie on qualifying tiles below that cap for large lengths. Each such tile carries $`O_i(D)`$ data advances. Summing the necessary code lengths gives

```math
L_i=\Omega_i(BpH/D)=\Omega_{i,r}(Bn/Q)
```

with the claimed tail because $`pH=\Theta_r(Qn)`$. The same argument with conditional rank in place of any supplied dictionary gives this order for the sum of the interval informations. The schedule of [the growing locality test](balance.md#two-conclusions) instead yields $`\Omega_i(Bn/(Q\log^2 q))`$ with a vanishing budget fraction. It is useful when the widths tested are arbitrary fixed multiples of $D$.

This price is for **separate exact decoding**. The ordered lists of all tiles together are functions of the $D$-bit seed. Their joint entropy cannot justify adding their individual lengths. Conversely, giving that seed to each decoder does not supply any nontrivial change preserving the demanded records.
